import shlex
import subprocess
from dataclasses import dataclass
from typing import Protocol


class PromptRunner(Protocol):
    def run(self, prompt: str) -> str:
        ...


@dataclass
class CommandPromptRunner:
    command: str
    timeout: float = 120

    def run(self, prompt: str) -> str:
        arguments = shlex.split(self.command)
        if not arguments:
            raise ValueError("The prompt runner command cannot be empty")
        try:
            completed = subprocess.run(
                arguments,
                input=prompt,
                text=True,
                capture_output=True,
                timeout=self.timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as error:
            raise RuntimeError(f"Prompt runner timed out after {self.timeout} seconds") from error
        if completed.returncode != 0:
            detail = completed.stderr.strip()[-500:]
            raise RuntimeError(f"Prompt runner exited with {completed.returncode}: {detail}")
        return completed.stdout
