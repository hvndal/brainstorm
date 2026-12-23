import json
import tempfile
import unittest
from pathlib import Path

from brainstorm.config import load_preset
from brainstorm.state import StateStore
from brainstorm.workflow import ResearchWorkflow
from tests.fakes import FakeRunner


class WorkflowTests(unittest.TestCase):
    def test_full_workflow_writes_all_round_artifacts_library_and_blueprint(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "research"
            runner = FakeRunner()
            workflow = ResearchWorkflow(
                runner=runner,
                output_root=output,
                preset=load_preset("everything"),
                refinement_rounds=20,
            )
            state = workflow.run()
            self.assertEqual(state.status, "complete")
            self.assertEqual(state.selected_niche_id, "strong-niche")
            self.assertEqual(state.niche_decisions["weak-niche"], "reject")
            self.assertEqual(len(state.refinement_history), 20)
            round_directories = sorted((output / "rounds").glob("round_*"))
            self.assertEqual(len(round_directories), 31)
            required_files = {
                "prompt.md",
                "result.md",
                "result.json",
                "keyword_evidence.json",
                "competitor_check.json",
                "score.json",
                "decision.json",
                "open_questions.json",
                "cross_check.json",
                "sources.json",
                "assumptions.json",
                "round_summary.md",
                "next_prompt.md",
            }
            for round_directory in round_directories:
                for filename in required_files:
                    self.assertTrue((round_directory / filename).exists(), f"Missing {filename} in {round_directory}")
                summary = (round_directory / "round_summary.md").read_text(encoding="utf-8")
                next_prompt = (round_directory / "next_prompt.md").read_text(encoding="utf-8")
                self.assertIn("## Sources", summary)
                self.assertIn("## Assumptions", summary)
                self.assertIn("## Unresolved questions", summary)
                self.assertIn(next_prompt, summary)
            first_next_prompt = (round_directories[0] / "next_prompt.md").read_text(encoding="utf-8")
            self.assertIn("Unverified discovery claim", first_next_prompt)
            self.assertIn("Discovery conflicts with later demand evidence", first_next_prompt)
            self.assertTrue((output / "library" / "niches" / "strong-niche.md").exists())
            self.assertTrue((output / "library" / "niches" / "weak-niche.md").exists())
            self.assertTrue((output / "library" / "decision_log.md").exists())
            blueprint_files = list((output / "blueprint").glob("*.json"))
            self.assertEqual(len(blueprint_files), 1)
            blueprint = json.loads(blueprint_files[0].read_text(encoding="utf-8"))
            self.assertEqual(len(blueprint["refinement_history"]), 20)
            self.assertEqual(blueprint["blueprint"]["value_proposition"]["headline"], "Headline 20")
            loaded_state = StateStore(output / "state.json").load()
            self.assertEqual(loaded_state.status, "complete")
            self.assertEqual(len(loaded_state.refinement_history), 20)

    def test_refinement_rounds_must_be_between_20_and_30(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            with self.assertRaises(ValueError):
                ResearchWorkflow(
                    runner=FakeRunner(),
                    output_root=Path(temporary_directory),
                    preset=load_preset("ai"),
                    refinement_rounds=19,
                )


if __name__ == "__main__":
    unittest.main()
