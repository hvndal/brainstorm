import json
from dataclasses import dataclass, replace

from .library import MarkdownResearchLibrary
from .models import ResearchState


@dataclass(frozen=True)
class StageSpec:
    key: str
    title: str
    instruction: str
    schema: str


def json_schema(extra: str) -> str:
    common = """  "claims": ["factual claims made in this stage"],
  "sources": [{"title": "source title", "url": "https://example.com"}],
  "assumptions": ["assumption that needs validation"],
  "open_questions": ["unresolved question"],
  "next_prompt": "instruction for the next stage"
"""
    return "{\n" + extra + ",\n" + common + "\n}"


RESEARCH_STAGES = (
    StageSpec(
        key="discover_niches",
        title="Discover iOS niches",
        instruction="Discover 5-8 distinct iOS niche opportunities for the preset. Prefer specific underserved audiences and repetitive workflows. Do not invent keyword volumes, competitor facts, or sources.",
        schema=json_schema(
            """  "niches": [
    {
      "id": "kebab-case-niche-id",
      "title": "niche title",
      "hypothesis": "problem and opportunity hypothesis",
      "target_audience": "specific audience",
      "keywords": ["initial keyword hypotheses"]
    }
  ]"""
        ),
    ),
    StageSpec(
        key="verify_search_demand",
        title="Verify search demand",
        instruction="For every discovered niche, verify search demand using keyword evidence. Clearly label observed evidence versus estimates. Provide a demand_score from 0 to 10 for each niche.",
        schema=json_schema(
            """  "demand": [
    {
      "niche_id": "kebab-case-niche-id",
      "keyword_evidence": [
        {"keyword": "keyword", "volume": "observed or estimated range", "trend": "trend evidence", "source": "source"}
      ],
      "demand_score": 7
    }
  ]"""
        ),
    ),
    StageSpec(
        key="check_competition_monetization",
        title="Check competition and monetization",
        instruction="For every discovered niche, check competitors and monetization. Score competition from 0 to 10 where higher means more opportunity and less saturation. Score monetization, differentiation, and strategic_fit from 0 to 10. Include competitor URLs when available.",
        schema=json_schema(
            """  "competition": [
    {
      "niche_id": "kebab-case-niche-id",
      "competitors": [
        {"name": "competitor", "url": "https://example.com", "strengths": ["strength"], "weaknesses": ["weakness"]}
      ],
      "monetization": [{"model": "subscription", "price": "price evidence", "evidence": "evidence"}],
      "scores": {"competition": 7, "monetization": 8, "differentiation": 7, "strategic_fit": 8}
    }
  ]"""
        ),
    ),
    StageSpec(
        key="reject_weak_ideas",
        title="Reject weak ideas",
        instruction="Using the computed scores and evidence, reject weak ideas. A niche is weak when its total score is below 7.0 or any category is below 4.0. Return a keep or reject decision for every niche and do not keep a weak niche.",
        schema=json_schema(
            """  "decisions": [
    {"niche_id": "kebab-case-niche-id", "decision": "keep or reject", "reason": "decision reason"}
  ]"""
        ),
    ),
    StageSpec(
        key="refine_strongest_niche",
        title="Refine the strongest niche",
        instruction="Refine the strongest kept niche into a specific, differentiated iOS app concept. Preserve evidence, resolve contradictions where possible, and flag anything still unsupported.",
        schema=json_schema(
            """  "refined_niche": {
    "id": "kebab-case-niche-id",
    "title": "refined app concept",
    "hypothesis": "refined problem and opportunity hypothesis",
    "target_audience": "specific audience",
    "value_proposition": "primary value proposition",
    "differentiation": "why this is different",
    "keywords": ["refined keyword hypotheses"]
  }"""
        ),
    ),
    StageSpec(
        key="define_target_user",
        title="Define the target user",
        instruction="Define a specific target user for the refined concept. Focus on jobs to be done, pains, behaviors, and context rather than broad demographics.",
        schema=json_schema(
            """  "target_user": {
    "segment": "specific user segment",
    "jobs_to_be_done": ["job"],
    "pains": ["pain"],
    "behaviors": ["behavior"]
  }"""
        ),
    ),
    StageSpec(
        key="define_value_proposition",
        title="Define the value proposition",
        instruction="Define a clear value proposition with benefits, proof, and differentiation. Do not claim outcomes that the research does not support.",
        schema=json_schema(
            """  "value_proposition": {
    "headline": "value proposition headline",
    "benefits": ["benefit"],
    "proof": ["supporting evidence or proof point"],
    "differentiation": "why alternatives fall short"
  }"""
        ),
    ),
    StageSpec(
        key="define_onboarding",
        title="Define onboarding",
        instruction="Define onboarding that reaches value quickly with the minimum necessary input. Include the purpose and required input for each step.",
        schema=json_schema(
            """  "onboarding": {
    "steps": [{"screen": "screen name", "purpose": "purpose", "input": "required input"}],
    "time_to_value": "expected time to first value"
  }"""
        ),
    ),
    StageSpec(
        key="define_core_screens_flow",
        title="Define core screens and user flow",
        instruction="Define the core screens and end-to-end user flow for the iOS app. Keep the flow focused on the primary job to be done.",
        schema=json_schema(
            """  "core_screens_flow": {
    "core_screens": [{"name": "screen name", "purpose": "screen purpose"}],
    "user_flow": ["step in the primary user flow"]
  }"""
        ),
    ),
    StageSpec(
        key="define_visual_design",
        title="Define visual design",
        instruction="Define visual design direction for the iOS app, including style, colors, typography, components, and accessibility requirements.",
        schema=json_schema(
            """  "visual_design": {
    "style": "visual style",
    "colors": ["color and usage"],
    "typography": "typography direction",
    "components": ["component direction"],
    "accessibility": ["accessibility requirement"]
  }"""
        ),
    ),
    StageSpec(
        key="define_art_direction",
        title="Define art direction",
        instruction="Define art direction that supports the visual design and target user. Include mood, references, imagery, tone, and things to avoid.",
        schema=json_schema(
            """  "art_direction": {
    "mood": "art direction mood",
    "references": ["reference or reference direction"],
    "imagery": "imagery direction",
    "tone": "visual and verbal tone",
    "avoid": ["thing to avoid"]
  }"""
        ),
    ),
)

REFINEMENT_SPEC = StageSpec(
    key="refine_idea",
    title="Iterative idea refinement",
    instruction="Improve the current iOS app idea by exactly one meaningful iteration. Address the latest cross-check findings and open questions, preserve supported evidence, and return any blueprint fields that should change. Do not repeat earlier changes without a reason.",
    schema=json_schema(
        """  "refinement": {
    "summary": "what improved and why",
    "changes": ["specific change"],
    "title": "updated title if changed",
    "hypothesis": "updated hypothesis if changed",
    "target_user": {},
    "value_proposition": {},
    "onboarding": {},
    "core_screens_flow": {},
    "visual_design": {},
    "art_direction": {},
    "scores": {"demand": 8, "competition": 7, "monetization": 8, "differentiation": 8, "strategic_fit": 8}
  }"""
    ),
)


class PromptBuilder:
    def __init__(self, library: MarkdownResearchLibrary):
        self.library = library

    def build(self, spec: StageSpec, state: ResearchState, extra: str = "") -> str:
        context = {
            "preset": state.preset,
            "topic": state.topic,
            "audience": state.audience,
            "niches": state.niches,
            "selected_niche_id": state.selected_niche_id,
            "scores": state.scores,
            "niche_decisions": state.niche_decisions,
            "decision_reasons": state.decision_reasons,
            "keyword_evidence": state.keyword_evidence,
            "competitor_check": state.competitor_check,
            "open_questions": state.open_questions,
            "assumptions": state.assumptions,
            "sources": state.sources,
            "blueprint": state.blueprint,
            "last_cross_check": state.last_cross_check,
            "recent_refinements": state.refinement_history[-5:],
            "recent_decisions": state.decision_log[-10:],
        }
        return f"""Stage: {spec.key}
Title: {spec.title}
{extra}

You are leading an iterative iOS niche research workflow using prompt chaining.
Follow the stage instruction and use the carried-forward state and research library.
Ignore localization and internationalization for now.
Do not invent sources, keyword volumes, competitor facts, or user evidence.
Flag unsupported or conflicting information in your claims and open questions.

Carried-forward state:
{json.dumps(context, indent=2, ensure_ascii=False)}

Research library:
{self.library.snapshot()}

Stage instruction:
{spec.instruction}

Return only one JSON object in this shape:
{spec.schema}
"""

    def build_refinement(self, state: ResearchState, round_number: int) -> str:
        spec = replace(
            REFINEMENT_SPEC,
            title=f"Refinement iteration {round_number} of {state.refinement_rounds}",
        )
        return self.build(
            spec,
            state,
            extra=f"Refinement iteration: {round_number} of {state.refinement_rounds}",
        )

    def build_final(self, state: ResearchState) -> str:
        return f"""Stage: final_handoff

The iOS niche research workflow and all requested refinement iterations are complete.
Use the final blueprint and research library to plan validation interviews and a lightweight prototype test.
Resolve the highest-priority open questions first and do not invent new evidence.
Ignore localization and internationalization.

Final blueprint:
{json.dumps(state.blueprint, indent=2, ensure_ascii=False)}

Open questions:
{json.dumps(state.open_questions, indent=2, ensure_ascii=False)}

Return only a JSON object with validation_plan, sources, assumptions, open_questions, and next_prompt.
"""

    def build_no_viable(self, state: ResearchState) -> str:
        return f"""Stage: restart_discovery

Every discovered niche was rejected by the scoring rules.
Start a new discovery round with different constraints, a narrower audience, or a different topic.
Do not refine a rejected niche.

Current state:
{json.dumps({'niches': state.niches, 'scores': state.scores, 'decisions': state.niche_decisions}, indent=2, ensure_ascii=False)}

Return only a JSON object with niches, claims, sources, assumptions, open_questions, and next_prompt.
"""
