from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class ResearchState:
    preset: dict[str, Any]
    topic: str
    audience: str | None
    refinement_rounds: int
    niches: dict[str, dict[str, Any]] = field(default_factory=dict)
    selected_niche_id: str | None = None
    keyword_evidence: list[dict[str, Any]] = field(default_factory=list)
    competitor_check: dict[str, Any] = field(default_factory=dict)
    scores: dict[str, dict[str, Any]] = field(default_factory=dict)
    niche_decisions: dict[str, str] = field(default_factory=dict)
    decision_reasons: dict[str, str] = field(default_factory=dict)
    decision_log: list[dict[str, Any]] = field(default_factory=list)
    open_questions: list[str] = field(default_factory=list)
    sources: list[dict[str, Any]] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)
    last_cross_check: dict[str, Any] = field(default_factory=dict)
    blueprint: dict[str, Any] = field(default_factory=dict)
    refinement_history: list[dict[str, Any]] = field(default_factory=list)
    next_prompt: str = ""
    status: str = "running"
    current_round: int = 0

    @property
    def selected_niche(self) -> dict[str, Any] | None:
        if not self.selected_niche_id:
            return None
        return self.niches.get(self.selected_niche_id)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ResearchState":
        return cls(**data)
