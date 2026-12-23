import tempfile
import unittest
from pathlib import Path

from brainstorm.crosscheck import CrossChecker
from brainstorm.library import MarkdownResearchLibrary
from brainstorm.models import ResearchState


class StaticRunner:
    def __init__(self, response: str):
        self.response = response
        self.prompt = ""

    def run(self, prompt: str) -> str:
        self.prompt = prompt
        return self.response


class CrossCheckerTests(unittest.TestCase):
    def test_invalid_cross_check_flags_claims_and_uses_library(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            library = MarkdownResearchLibrary(root / "library")
            library.niches_dir.mkdir(parents=True)
            (library.niches_dir / "existing.md").write_text("# Existing niche\n", encoding="utf-8")
            runner = StaticRunner("not json")
            state = ResearchState(preset={}, topic="test", audience=None, refinement_rounds=20)
            result = {"claims": ["Unsupported claim"], "sources": []}
            check = CrossChecker(runner, library).check("verify_search_demand", result, state)
            self.assertIn("Unsupported claim", check["unsupported_claims"])
            self.assertIn("not valid JSON", check["notes"][0])
            self.assertIn("Existing niche", runner.prompt)

    def test_sources_prevent_automatic_unsupported_flag(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            library = MarkdownResearchLibrary(Path(temporary_directory) / "library")
            runner = StaticRunner(
                '{"unsupported_claims": [], "conflicts": [], "verified_claims": ["Supported"], "notes": []}'
            )
            state = ResearchState(preset={}, topic="test", audience=None, refinement_rounds=20)
            result = {"claims": ["Supported claim"], "sources": [{"title": "Source", "url": "https://example.com"}]}
            check = CrossChecker(runner, library).check("discover_niches", result, state)
            self.assertEqual(check["unsupported_claims"], [])
            self.assertEqual(check["verified_claims"], ["Supported"])


if __name__ == "__main__":
    unittest.main()
