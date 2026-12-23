import argparse
from pathlib import Path
from typing import Sequence

from .config import available_presets, load_preset
from .runners import CommandPromptRunner
from .workflow import ResearchWorkflow


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="brainstorm")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("presets", help="List available industry presets")
    run_parser = subparsers.add_parser("run", help="Run the iOS niche research workflow")
    run_parser.add_argument("--preset", default="everything", choices=available_presets())
    run_parser.add_argument("--output", help="Output directory; defaults to research/<preset>")
    run_parser.add_argument("--runner-command", required=True, help="Command that reads a prompt on stdin and writes a response on stdout")
    run_parser.add_argument("--rounds", type=int, default=20, help="Refinement rounds from 20 to 30; default 20")
    run_parser.add_argument("--topic", help="Custom topic, especially for the everything preset")
    run_parser.add_argument("--audience", help="Custom initial audience")
    run_parser.add_argument("--timeout", type=float, default=120, help="Timeout in seconds for each model command")
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "presets":
        for preset in available_presets():
            print(preset)
        return
    if not 20 <= args.rounds <= 30:
        parser.error("--rounds must be between 20 and 30")
    preset = load_preset(args.preset)
    output = Path(args.output) if args.output else Path("research") / args.preset
    runner = CommandPromptRunner(args.runner_command, timeout=args.timeout)
    workflow = ResearchWorkflow(
        runner=runner,
        output_root=output,
        preset=preset,
        topic=args.topic,
        audience=args.audience,
        refinement_rounds=args.rounds,
    )
    state = workflow.run()
    print(f"Status: {state.status}")
    print(f"Output: {output.resolve()}")
    if state.selected_niche_id:
        print(f"Selected niche: {state.selected_niche_id}")
    print(f"Refinement rounds: {len(state.refinement_history)}")


if __name__ == "__main__":
    main()
