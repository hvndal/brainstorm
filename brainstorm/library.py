import json
from pathlib import Path
from typing import Any

from .models import ResearchState
from .utils import slugify


def json_block(value: Any) -> str:
    return "```json\n" + json.dumps(value, indent=2, ensure_ascii=False) + "\n```"


class MarkdownResearchLibrary:
    def __init__(self, root: Path):
        self.root = root

    @property
    def niches_dir(self) -> Path:
        return self.root / "niches"

    @property
    def decision_log_path(self) -> Path:
        return self.root / "decision_log.md"

    def page_names(self) -> list[str]:
        if not self.niches_dir.exists():
            return []
        return [path.name for path in sorted(self.niches_dir.glob("*.md"))]

    def snapshot(self, max_chars: int = 50000) -> str:
        parts = []
        for path in sorted(self.niches_dir.glob("*.md")):
            parts.append(f"## Stored page: {path.name}\n\n{path.read_text(encoding='utf-8')}")
        if self.decision_log_path.exists():
            parts.append(
                f"## Stored master decision log\n\n{self.decision_log_path.read_text(encoding='utf-8')}"
            )
        text = "\n\n---\n\n".join(parts)
        if not text:
            return "No research library pages yet."
        if len(text) > max_chars:
            return text[:max_chars] + "\n\n[Library snapshot truncated for prompt size.]"
        return text

    def sync(self, state: ResearchState) -> None:
        self.niches_dir.mkdir(parents=True, exist_ok=True)
        self.root.mkdir(parents=True, exist_ok=True)
        for niche_id, niche in state.niches.items():
            path = self.niches_dir / f"{slugify(niche_id)}.md"
            path.write_text(self.render_niche(state, niche_id, niche), encoding="utf-8")
        self.decision_log_path.write_text(self.render_decision_log(state), encoding="utf-8")

    def render_niche(self, state: ResearchState, niche_id: str, niche: dict[str, Any]) -> str:
        score = state.scores.get(niche_id, {})
        decision = state.niche_decisions.get(niche_id, "pending")
        lines = [
            f"# {niche.get('title', niche_id)}",
            "",
            f"- Niche ID: `{niche_id}`",
            f"- Status: {decision}",
            f"- Hypothesis: {niche.get('hypothesis', 'Not recorded')}",
            f"- Target audience: {niche.get('target_audience', 'Not recorded')}",
            f"- Value proposition: {niche.get('value_proposition', 'Not recorded')}",
            f"- Differentiation: {niche.get('differentiation', 'Not recorded')}",
            f"- Keywords: {', '.join(niche.get('keywords', [])) or 'Not recorded'}",
            "",
            "## Score",
            "",
        ]
        if score:
            lines.append(f"- Total: {score.get('total', 0):.2f}")
            for category, value in score.get("categories", {}).items():
                lines.append(f"- {category.replace('_', ' ').title()}: {value:.2f}/10")
            for reason in score.get("weak_reasons", []):
                lines.append(f"- Weakness: {reason}")
        else:
            lines.append("No score recorded yet.")
        lines.extend(["", "## Keyword evidence", ""])
        evidence = niche.get("keyword_evidence", [])
        if evidence:
            for item in evidence:
                lines.append(
                    f"- {item.get('keyword', 'Unknown keyword')}: volume={item.get('volume', 'unknown')}, "
                    f"trend={item.get('trend', 'unknown')}, source={item.get('source', 'unknown')}"
                )
        else:
            lines.append("No keyword evidence recorded.")
        lines.extend(
            [
                "",
                "## Competitor and monetization check",
                "",
                json_block(state.competitor_check.get(niche_id, {})),
                "",
                "## Decision",
                "",
                f"- Decision: {decision}",
                f"- Reason: {state.decision_reasons.get(niche_id, 'Not recorded')}",
                "",
                "## iOS app blueprint",
                "",
            ]
        )
        if state.selected_niche_id == niche_id and state.blueprint:
            lines.append(json_block(state.blueprint))
        else:
            lines.append("Blueprint not started.")
        lines.extend(["", "## Recent refinements", ""])
        recent = state.refinement_history[-5:]
        lines.append(json_block(recent) if recent else "No refinements recorded.")
        lines.extend(["", "## Open questions", ""])
        lines.extend(f"- {question}" for question in state.open_questions)
        if not state.open_questions:
            lines.append("- None recorded.")
        lines.append("")
        return "\n".join(lines)

    def render_decision_log(self, state: ResearchState) -> str:
        lines = ["# Master decision log", ""]
        for entry in state.decision_log:
            lines.extend(
                [
                    f"## Round {entry['round']} — {entry['stage']}",
                    "",
                    "- Decision:",
                    json_block(entry.get("decision", {})),
                    f"- Reason: {entry.get('reason', '')}",
                    f"- Unsupported claims: {json.dumps(entry.get('cross_check', {}).get('unsupported_claims', []), ensure_ascii=False)}",
                    f"- Conflicts: {json.dumps(entry.get('cross_check', {}).get('conflicts', []), ensure_ascii=False)}",
                    "",
                ]
            )
        if not state.decision_log:
            lines.append("No decisions recorded.")
            lines.append("")
        return "\n".join(lines)
