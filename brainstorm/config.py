import json
from importlib import resources
from typing import Any


def available_presets() -> list[str]:
    root = resources.files("brainstorm").joinpath("presets")
    return sorted(path.name[:-5] for path in root.iterdir() if path.name.endswith(".json"))


def load_preset(name: str) -> dict[str, Any]:
    if name not in available_presets():
        choices = ", ".join(available_presets())
        raise ValueError(f"Unknown preset '{name}'. Available presets: {choices}")
    path = resources.files("brainstorm").joinpath("presets", f"{name}.json")
    return json.loads(path.read_text(encoding="utf-8"))
