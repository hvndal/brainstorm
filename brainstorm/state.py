import json
from pathlib import Path

from .models import ResearchState
from .utils import write_json


class StateStore:
    def __init__(self, path: Path):
        self.path = path

    def save(self, state: ResearchState) -> None:
        write_json(self.path, state.to_dict())

    def load(self) -> ResearchState:
        return ResearchState.from_dict(json.loads(self.path.read_text(encoding="utf-8")))
