import json
from typing import Any

from .library import MarkdownResearchLibrary
from .models import ResearchState
from .runners import PromptRunner
from .utils import parse_json_object


def string_list(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []
    return [item if isinstance(item, str) else json.dumps(item, ensure_ascii=False) for item in value]


class CrossChecker:
    def __init__(self, runner: PromptRunner, library: MarkdownResearchLibrary):
        self.runner = runner
        self.library = library

    def check(self, stage: str, result: dict[str, Any], state: ResearchState) -> dict[str, Any]:
        claims = result.get("claims") or [result.get("summary") or f"{stage} completed"]
        prompt = f"""Cross-check task
Stage: {stage}

You are verifying a new research stage against the existing Markdown research library.
Flag unsupported claims and conflicts with earlier niche pages or master decisions.
Do not invent sources. Treat estimates and assumptions as unsupported unless a source is provided.

New stage result:
{json.dumps(result, indent=2, ensure_ascii=False)}

Current selected niche and scores:
{json.dumps({'selected_niche_id': state.selected_niche_id, 'scores': state.scores}, indent=2, ensure_ascii=False)}

Existing research library:
{self.library.snapshot()}

Return only a JSON object in this shape:
{{
  "unsupported_claims": ["claim that lacks evidence"],
  "conflicts": ["conflicting claim and the earlier page or decision"],
  "verified_claims": ["claim supported by the library or sources"],
  "notes": ["any other cross-check note"]
}}
"""
        raw = self.runner.run(prompt)
        parsed = parse_json_object(raw)
        if parsed is None:
            return {
                "stage": stage,
                "unsupported_claims": string_list(claims),
                "conflicts": [],
                "verified_claims": [],
                "notes": ["Cross-check response was not valid JSON; all claims were flagged unsupported."],
                "library_pages": self.library.page_names(),
            }
        unsupported = string_list(parsed.get("unsupported_claims"))
        if not result.get("sources"):
            for claim in claims:
                text = claim if isinstance(claim, str) else json.dumps(claim, ensure_ascii=False)
                if text not in unsupported:
                    unsupported.append(text)
        return {
            "stage": stage,
            "unsupported_claims": unsupported,
            "conflicts": string_list(parsed.get("conflicts")),
            "verified_claims": string_list(parsed.get("verified_claims")),
            "notes": string_list(parsed.get("notes")),
            "library_pages": self.library.page_names(),
        }
