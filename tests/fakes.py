import json
import re


class FakeRunner:
    def __init__(self):
        self.prompts = []

    def run(self, prompt: str) -> str:
        self.prompts.append(prompt)
        stage = self._stage(prompt)
        if "Cross-check task" in prompt:
            if stage == "discover_niches":
                return json.dumps(
                    {
                        "unsupported_claims": ["Unverified discovery claim"],
                        "conflicts": ["Discovery conflicts with later demand evidence"],
                        "verified_claims": [],
                        "notes": ["fake cross-check"],
                    }
                )
            return json.dumps(
                {
                    "unsupported_claims": [],
                    "conflicts": [],
                    "verified_claims": ["checked"],
                    "notes": [],
                }
            )
        common = {
            "claims": [f"{stage} claim"],
            "sources": [{"title": f"{stage} source", "url": "https://example.com"}],
            "assumptions": [f"{stage} assumption"],
            "open_questions": [f"{stage} question"],
            "next_prompt": f"Continue after {stage}",
        }
        if stage == "discover_niches":
            return json.dumps(
                {
                    **common,
                    "niches": [
                        {
                            "id": "strong-niche",
                            "title": "Strong niche",
                            "hypothesis": "A strong iOS workflow opportunity",
                            "target_audience": "specific users",
                            "keywords": ["strong keyword"],
                        },
                        {
                            "id": "weak-niche",
                            "title": "Weak niche",
                            "hypothesis": "A weak iOS workflow opportunity",
                            "target_audience": "broad users",
                            "keywords": ["weak keyword"],
                        },
                    ],
                }
            )
        if stage == "verify_search_demand":
            return json.dumps(
                {
                    **common,
                    "demand": [
                        {
                            "niche_id": "strong-niche",
                            "keyword_evidence": [
                                {
                                    "keyword": "strong keyword",
                                    "volume": "1k-10k",
                                    "trend": "rising",
                                    "source": "https://example.com",
                                }
                            ],
                            "demand_score": 9,
                        },
                        {
                            "niche_id": "weak-niche",
                            "keyword_evidence": [],
                            "demand_score": 2,
                        },
                    ],
                }
            )
        if stage == "check_competition_monetization":
            return json.dumps(
                {
                    **common,
                    "competition": [
                        {
                            "niche_id": "strong-niche",
                            "competitors": [
                                {
                                    "name": "Example competitor",
                                    "url": "https://example.com",
                                    "strengths": ["brand"],
                                    "weaknesses": ["workflow"],
                                }
                            ],
                            "monetization": [{"model": "subscription", "price": "$5", "evidence": "example"}],
                            "scores": {
                                "competition": 9,
                                "monetization": 9,
                                "differentiation": 9,
                                "strategic_fit": 9,
                            },
                        },
                        {
                            "niche_id": "weak-niche",
                            "competitors": [],
                            "monetization": [],
                            "scores": {
                                "competition": 1,
                                "monetization": 1,
                                "differentiation": 1,
                                "strategic_fit": 1,
                            },
                        },
                    ],
                }
            )
        if stage == "reject_weak_ideas":
            return json.dumps(
                {
                    **common,
                    "decisions": [
                        {"niche_id": "strong-niche", "decision": "keep", "reason": "Strong scores"},
                        {"niche_id": "weak-niche", "decision": "keep", "reason": "Model preference"},
                    ],
                }
            )
        if stage == "refine_strongest_niche":
            return json.dumps(
                {
                    **common,
                    "refined_niche": {
                        "id": "strong-niche",
                        "title": "Refined strong niche",
                        "hypothesis": "Refined problem and opportunity",
                        "target_audience": "specific users",
                        "value_proposition": "Save time on a specific workflow",
                        "differentiation": "Focused iOS flow",
                        "keywords": ["refined keyword"],
                    },
                }
            )
        if stage == "define_target_user":
            return json.dumps(
                {
                    **common,
                    "target_user": {
                        "segment": "specific users",
                        "jobs_to_be_done": ["finish a workflow"],
                        "pains": ["too many steps"],
                        "behaviors": ["uses iOS daily"],
                    },
                }
            )
        if stage == "define_value_proposition":
            return json.dumps(
                {
                    **common,
                    "value_proposition": {
                        "headline": "Finish the workflow faster",
                        "benefits": ["saves time"],
                        "proof": ["research evidence"],
                        "differentiation": "focused flow",
                    },
                }
            )
        if stage == "define_onboarding":
            return json.dumps(
                {
                    **common,
                    "onboarding": {
                        "steps": [{"screen": "Welcome", "purpose": "set context", "input": "one choice"}],
                        "time_to_value": "under two minutes",
                    },
                }
            )
        if stage == "define_core_screens_flow":
            return json.dumps(
                {
                    **common,
                    "core_screens_flow": {
                        "core_screens": [{"name": "Home", "purpose": "start the workflow"}],
                        "user_flow": ["Open", "Choose", "Complete"],
                    },
                }
            )
        if stage == "define_visual_design":
            return json.dumps(
                {
                    **common,
                    "visual_design": {
                        "style": "calm and direct",
                        "colors": ["blue for primary actions"],
                        "typography": "system font",
                        "components": ["large touch targets"],
                        "accessibility": ["dynamic type"],
                    },
                }
            )
        if stage == "define_art_direction":
            return json.dumps(
                {
                    **common,
                    "art_direction": {
                        "mood": "focused",
                        "references": ["minimal productivity apps"],
                        "imagery": "simple diagrams",
                        "tone": "clear",
                        "avoid": ["visual clutter"],
                    },
                }
            )
        if stage == "refine_idea":
            iteration = self._refinement_iteration(prompt)
            return json.dumps(
                {
                    **common,
                    "refinement": {
                        "summary": f"Refinement {iteration} improved differentiation",
                        "changes": [f"Change {iteration}"],
                        "title": "Refined strong niche" if iteration == 1 else "",
                        "value_proposition": {"headline": f"Headline {iteration}"} if iteration % 5 == 0 else {},
                        "scores": {
                            "demand": 9,
                            "competition": 9,
                            "monetization": 9,
                            "differentiation": 9,
                            "strategic_fit": 9,
                        },
                    },
                }
            )
        raise AssertionError(f"Unknown stage: {stage}")

    @staticmethod
    def _stage(prompt: str) -> str:
        match = re.search(r"^Stage: ([a-z_]+)", prompt, re.MULTILINE)
        return match.group(1) if match else "unknown"

    @staticmethod
    def _refinement_iteration(prompt: str) -> int:
        match = re.search(r"Refinement iteration: (\d+) of", prompt)
        return int(match.group(1)) if match else 0
