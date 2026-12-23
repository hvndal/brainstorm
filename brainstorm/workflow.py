import json
from dataclasses import replace
from pathlib import Path
from typing import Any

from .crosscheck import CrossChecker
from .library import MarkdownResearchLibrary, json_block
from .models import ResearchState
from .prompts import REFINEMENT_SPEC, RESEARCH_STAGES, PromptBuilder, StageSpec
from .runners import PromptRunner
from .scoring import score_niche
from .state import StateStore
from .utils import extend_unique, parse_json_object, slugify, write_json


class ResearchWorkflow:
    def __init__(
        self,
        runner: PromptRunner,
        output_root: Path,
        preset: dict[str, Any],
        topic: str | None = None,
        audience: str | None = None,
        refinement_rounds: int = 20,
    ):
        if not 20 <= refinement_rounds <= 30:
            raise ValueError("refinement_rounds must be between 20 and 30")
        self.runner = runner
        self.output_root = Path(output_root)
        self.library = MarkdownResearchLibrary(self.output_root / "library")
        self.store = StateStore(self.output_root / "state.json")
        self.builder = PromptBuilder(self.library)
        self.crosschecker = CrossChecker(runner, self.library)
        self.state = ResearchState(
            preset=preset,
            topic=topic or preset.get("name", "custom topic"),
            audience=audience,
            refinement_rounds=refinement_rounds,
        )

    def run(self) -> ResearchState:
        self.output_root.mkdir(parents=True, exist_ok=True)
        self.state.next_prompt = self.builder.build(RESEARCH_STAGES[0], self.state)
        for index, spec in enumerate(RESEARCH_STAGES):
            next_spec = RESEARCH_STAGES[index + 1] if index + 1 < len(RESEARCH_STAGES) else None
            self._run_round(spec, next_spec=next_spec)
            if self.state.status == "no_viable_niche":
                return self.state
        for round_number in range(1, self.state.refinement_rounds + 1):
            spec = replace(
                REFINEMENT_SPEC,
                title=f"Refinement iteration {round_number} of {self.state.refinement_rounds}",
            )
            self._run_round(spec, refinement_number=round_number)
        self._write_final_blueprint()
        return self.state

    def _run_round(
        self,
        spec: StageSpec,
        next_spec: StageSpec | None = None,
        refinement_number: int | None = None,
    ) -> None:
        self.state.current_round += 1
        prompt = self.state.next_prompt or self.builder.build(spec, self.state)
        raw = self.runner.run(prompt)
        parsed = parse_json_object(raw)
        parse_error = None if parsed is not None else "Stage response was not valid JSON."
        data = parsed or {}
        self._apply_stage_result(spec.key, data)
        if parse_error:
            self.state.open_questions.append(parse_error + " The raw response was saved for review.")
            extend_unique(
                self.state.assumptions,
                ["The stage response could not be parsed; downstream claims may be incomplete."],
            )
        cross_check = self.crosschecker.check(spec.key, data, self.state)
        if parse_error:
            cross_check["notes"].append(parse_error)
            cross_check["unsupported_claims"].append("Unparsed stage response")
        self.state.last_cross_check = cross_check
        entry = self._decision_entry(spec.key, data, cross_check)
        self.state.decision_log.append(entry)
        self.library.sync(self.state)
        self._set_next_prompt(next_spec, refinement_number)
        self.store.save(self.state)
        self._write_round_artifacts(spec, prompt, raw, data, parse_error, cross_check, entry)

    def _set_next_prompt(
        self,
        next_spec: StageSpec | None,
        refinement_number: int | None,
    ) -> None:
        if self.state.status == "no_viable_niche":
            self.state.next_prompt = self.builder.build_no_viable(self.state)
        elif next_spec is not None:
            self.state.next_prompt = self.builder.build(next_spec, self.state)
        elif refinement_number is not None:
            if refinement_number < self.state.refinement_rounds:
                self.state.next_prompt = self.builder.build_refinement(self.state, refinement_number + 1)
            else:
                self.state.status = "complete"
                self.state.next_prompt = self.builder.build_final(self.state)
        else:
            self.state.next_prompt = self.builder.build_refinement(self.state, 1)

    def _apply_stage_result(self, stage: str, data: dict[str, Any]) -> None:
        extend_unique(self.state.sources, data.get("sources"))
        extend_unique(self.state.assumptions, data.get("assumptions"))
        extend_unique(self.state.open_questions, data.get("open_questions"))
        if stage == "discover_niches":
            self._apply_discovery(data)
        elif stage == "verify_search_demand":
            self._apply_demand(data)
        elif stage == "check_competition_monetization":
            self._apply_competition(data)
        elif stage == "reject_weak_ideas":
            self._apply_rejection(data)
        elif stage == "refine_strongest_niche":
            self._apply_strongest_refinement(data)
        elif stage == "refine_idea":
            self._apply_refinement(data)
        else:
            blueprint_fields = {
                "define_target_user": "target_user",
                "define_value_proposition": "value_proposition",
                "define_onboarding": "onboarding",
                "define_core_screens_flow": "core_screens_flow",
                "define_visual_design": "visual_design",
                "define_art_direction": "art_direction",
            }
            field = blueprint_fields.get(stage)
            if field and field in data:
                self.state.blueprint[field] = data[field]

    @staticmethod
    def _item_niche_id(item: dict[str, Any]) -> str | None:
        value = item.get("niche_id") or item.get("id") or item.get("title")
        return slugify(str(value)) if value else None

    def _apply_discovery(self, data: dict[str, Any]) -> None:
        for item in data.get("niches", []):
            if not isinstance(item, dict):
                continue
            niche_id = self._item_niche_id(item) or f"niche-{len(self.state.niches) + 1}"
            record = dict(item)
            record["id"] = niche_id
            self.state.niches[niche_id] = record
            self.state.niche_decisions.setdefault(niche_id, "pending")

    def _apply_demand(self, data: dict[str, Any]) -> None:
        for item in data.get("demand", []):
            if not isinstance(item, dict):
                continue
            niche_id = self._item_niche_id(item)
            if not niche_id:
                continue
            niche = self.state.niches.setdefault(niche_id, {"id": niche_id, "title": item.get("title", niche_id)})
            evidence = item.get("keyword_evidence", [])
            if isinstance(evidence, list):
                niche["keyword_evidence"] = evidence
                for entry in evidence:
                    if isinstance(entry, dict):
                        extend_unique(self.state.keyword_evidence, [{"niche_id": niche_id, **entry}])
            if "demand_score" in item:
                niche["demand_score"] = item["demand_score"]

    def _apply_competition(self, data: dict[str, Any]) -> None:
        for item in data.get("competition", []):
            if not isinstance(item, dict):
                continue
            niche_id = self._item_niche_id(item)
            if not niche_id:
                continue
            niche = self.state.niches.setdefault(niche_id, {"id": niche_id, "title": item.get("title", niche_id)})
            competitors = item.get("competitors", [])
            monetization = item.get("monetization", [])
            niche["competitors"] = competitors
            niche["monetization"] = monetization
            niche["scores"] = item.get("scores", {})
            combined = {"demand": niche.get("demand_score", 0), **niche["scores"]}
            self.state.scores[niche_id] = score_niche(combined)
            self.state.competitor_check[niche_id] = {
                "competitors": competitors,
                "monetization": monetization,
            }

    def _apply_rejection(self, data: dict[str, Any]) -> None:
        model_decisions = {}
        for item in data.get("decisions", []):
            if not isinstance(item, dict):
                continue
            niche_id = self._item_niche_id(item)
            if niche_id:
                model_decisions[niche_id] = item
        for niche_id in self.state.niches:
            score = self.state.scores.get(niche_id) or score_niche({})
            self.state.scores[niche_id] = score
            model_decision = model_decisions.get(niche_id, {})
            decision = model_decision.get("decision")
            reason = model_decision.get("reason", "")
            if score["weak_reasons"]:
                final_decision = "reject"
                override = " Model keep decision overridden by scoring rules." if decision == "keep" else ""
                reason = "Weak score: " + "; ".join(score["weak_reasons"]) + override
            elif decision == "reject":
                final_decision = "reject"
            elif decision == "keep":
                final_decision = "keep"
            else:
                final_decision = "keep"
                reason = reason or "No weak-score rule triggered; retained provisionally."
            self.state.niche_decisions[niche_id] = final_decision
            self.state.decision_reasons[niche_id] = reason
        kept = [niche_id for niche_id, decision in self.state.niche_decisions.items() if decision == "keep"]
        if kept:
            self.state.selected_niche_id = max(kept, key=lambda niche_id: self.state.scores[niche_id]["total"])
        else:
            self.state.status = "no_viable_niche"

    def _apply_strongest_refinement(self, data: dict[str, Any]) -> None:
        refined = data.get("refined_niche")
        niche_id = self.state.selected_niche_id
        if not isinstance(refined, dict) or not niche_id:
            return
        niche = self.state.niches.setdefault(niche_id, {"id": niche_id})
        niche.update(refined)
        niche["id"] = niche_id
        concept_fields = ("title", "hypothesis", "target_audience", "value_proposition", "differentiation", "keywords")
        self.state.blueprint["concept"] = {field: refined[field] for field in concept_fields if field in refined}
        if refined.get("value_proposition"):
            self.state.blueprint["value_proposition"] = refined["value_proposition"]

    def _apply_refinement(self, data: dict[str, Any]) -> None:
        refinement = data.get("refinement")
        if not isinstance(refinement, dict):
            return
        self.state.refinement_history.append({"round": self.state.current_round, **refinement})
        niche_id = self.state.selected_niche_id
        if niche_id:
            niche = self.state.niches.setdefault(niche_id, {"id": niche_id})
            for field in ("title", "hypothesis"):
                if refinement.get(field):
                    niche[field] = refinement[field]
            if refinement.get("summary"):
                niche["latest_refinement"] = refinement["summary"]
            if refinement.get("scores"):
                current = self.state.scores.get(niche_id, {}).get("categories", {})
                self.state.scores[niche_id] = score_niche({**current, **refinement["scores"]})
        for field in (
            "target_user",
            "value_proposition",
            "onboarding",
            "core_screens_flow",
            "visual_design",
            "art_direction",
        ):
            if field in refinement and refinement[field]:
                self.state.blueprint[field] = refinement[field]

    def _decision_entry(
        self,
        stage: str,
        data: dict[str, Any],
        cross_check: dict[str, Any],
    ) -> dict[str, Any]:
        if stage == "reject_weak_ideas":
            decision = {
                "niche_decisions": self.state.niche_decisions,
                "selected_niche_id": self.state.selected_niche_id,
            }
            reason = data.get("summary") or "Weak ideas rejected using score thresholds."
        elif stage == "refine_idea":
            refinement = data.get("refinement", {})
            decision = {
                "summary": refinement.get("summary", ""),
                "changes": refinement.get("changes", []),
            }
            reason = refinement.get("summary", "")
        elif stage == "discover_niches":
            decision = {"niche_ids": list(self.state.niches)}
            reason = data.get("summary") or "Niches discovered."
        else:
            decision = "completed"
            reason = data.get("summary", "")
        return {
            "round": self.state.current_round,
            "stage": stage,
            "decision": decision,
            "reason": reason,
            "cross_check": {
                "unsupported_claims": cross_check.get("unsupported_claims", []),
                "conflicts": cross_check.get("conflicts", []),
            },
        }

    def _write_round_artifacts(
        self,
        spec: StageSpec,
        prompt: str,
        raw: str,
        data: dict[str, Any],
        parse_error: str | None,
        cross_check: dict[str, Any],
        entry: dict[str, Any],
    ) -> None:
        round_dir = self.output_root / "rounds" / f"round_{self.state.current_round:03d}"
        round_dir.mkdir(parents=True, exist_ok=True)
        (round_dir / "prompt.md").write_text(prompt, encoding="utf-8")
        (round_dir / "result.md").write_text(raw, encoding="utf-8")
        result_payload = data if data or parse_error is None else {"raw": raw, "error": parse_error}
        write_json(round_dir / "result.json", result_payload)
        write_json(round_dir / "keyword_evidence.json", self.state.keyword_evidence)
        write_json(round_dir / "competitor_check.json", self.state.competitor_check)
        write_json(round_dir / "score.json", self.state.scores)
        write_json(
            round_dir / "decision.json",
            {
                "stage_entry": entry,
                "niche_decisions": self.state.niche_decisions,
                "selected_niche_id": self.state.selected_niche_id,
            },
        )
        write_json(round_dir / "open_questions.json", self.state.open_questions)
        write_json(round_dir / "cross_check.json", cross_check)
        write_json(round_dir / "sources.json", data.get("sources") or self.state.sources)
        write_json(round_dir / "assumptions.json", data.get("assumptions") or self.state.assumptions)
        (round_dir / "next_prompt.md").write_text(self.state.next_prompt, encoding="utf-8")
        (round_dir / "round_summary.md").write_text(
            self._render_round_summary(spec, data, cross_check, entry),
            encoding="utf-8",
        )

    def _render_round_summary(
        self,
        spec: StageSpec,
        data: dict[str, Any],
        cross_check: dict[str, Any],
        entry: dict[str, Any],
    ) -> str:
        sources = data.get("sources") or self.state.sources
        assumptions = data.get("assumptions") or self.state.assumptions
        questions = data.get("open_questions") or self.state.open_questions
        lines = [
            f"# Round {self.state.current_round}: {spec.title}",
            "",
            f"- Stage: `{spec.key}`",
            f"- Decision: {json.dumps(entry.get('decision', {}), ensure_ascii=False)}",
            "",
            "## Sources",
            "",
        ]
        lines.extend(f"- {source}" for source in sources)
        if not sources:
            lines.append("- None recorded.")
        lines.extend(["", "## Assumptions", ""])
        lines.extend(f"- { assumption}" for assumption in assumptions)
        if not assumptions:
            lines.append("- None recorded.")
        lines.extend(["", "## Unresolved questions", ""])
        lines.extend(f"- {question}" for question in questions)
        if not questions:
            lines.append("- None recorded.")
        lines.extend(
            [
                "",
                "## Cross-check",
                "",
                f"- Unsupported claims: {json.dumps(cross_check.get('unsupported_claims', []), ensure_ascii=False)}",
                f"- Conflicts: {json.dumps(cross_check.get('conflicts', []), ensure_ascii=False)}",
                "",
                "## Next prompt",
                "",
                self.state.next_prompt,
                "",
            ]
        )
        return "\n".join(lines)

    def _write_final_blueprint(self) -> None:
        niche_id = self.state.selected_niche_id or "no-niche"
        payload = {
            "niche": self.state.selected_niche or {},
            "score": self.state.scores.get(niche_id, {}),
            "blueprint": self.state.blueprint,
            "refinement_history": self.state.refinement_history,
            "sources": self.state.sources,
            "assumptions": self.state.assumptions,
            "open_questions": self.state.open_questions,
        }
        blueprint_dir = self.output_root / "blueprint"
        write_json(blueprint_dir / f"{slugify(niche_id)}.json", payload)
        title = self.state.selected_niche.get("title", niche_id) if self.state.selected_niche else niche_id
        lines = [
            f"# {title}",
            "",
            f"- Niche ID: `{niche_id}`",
            f"- Status: {self.state.status}",
            f"- Refinement rounds: {len(self.state.refinement_history)}",
            "",
            "## Concept",
            "",
            json_block(payload["niche"]),
            "",
            "## Score",
            "",
            json_block(payload["score"]),
            "",
        ]
        for field in (
            "target_user",
            "value_proposition",
            "onboarding",
            "core_screens_flow",
            "visual_design",
            "art_direction",
        ):
            lines.extend([f"## {field.replace('_', ' ').title()}", "", json_block(self.state.blueprint.get(field, {})), ""])
        lines.extend(["## Refinement history", "", json_block(self.state.refinement_history), ""])
        for field in ("sources", "assumptions", "open_questions"):
            lines.extend([f"## {field.replace('_', ' ').title()}", ""])
            values = payload[field]
            lines.extend(f"- {value}" for value in values)
            if not values:
                lines.append("- None recorded.")
            lines.append("")
        (blueprint_dir / f"{slugify(niche_id)}.md").write_text("\n".join(lines), encoding="utf-8")
