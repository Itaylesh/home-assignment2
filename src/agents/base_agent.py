"""
BaseAgent — abstract foundation for all agents in the chain.

Each agent loads a SKILL.md file at startup to establish its identity and
prompt template.  This directly demonstrates the lecture concept of Skills:
the same agent class can "wear" a different skill to become a different expert.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from pathlib import Path


class BaseAgent(ABC):
    """
    Abstract base class for all chain agents.

    Parameters
    ----------
    skill_path : Path to the SKILL.md file for this agent.
    demo       : If True, agents run in offline demo mode.
    """

    def __init__(self, skill_path: Path, demo: bool = False) -> None:
        self.skill_path = skill_path
        self.demo = demo
        self._skill_content: str = self._load_skill(skill_path)
        self.skill_name: str = self._parse_skill_name(self._skill_content)
        self.prompt_template: str = self._parse_prompt_template(self._skill_content)

    # ------------------------------------------------------------------
    # Skill loading
    # ------------------------------------------------------------------

    @staticmethod
    def _load_skill(path: Path) -> str:
        """Read and return the raw SKILL.md content."""
        if not path.exists():
            raise FileNotFoundError(f"SKILL.md not found: {path}")
        return path.read_text(encoding="utf-8")

    @staticmethod
    def _parse_skill_name(content: str) -> str:
        """Extract the backtick-quoted skill name from the SKILL.md."""
        match = re.search(r"`([^`]+)`", content)
        if match:
            return match.group(1)
        # Fallback: use the first H2 line after "## Skill Name"
        for line in content.splitlines():
            line = line.strip()
            if line.startswith("#"):
                name_candidate = line.lstrip("#").strip()
                if name_candidate:
                    return name_candidate
        return "unknown-skill"

    @staticmethod
    def _parse_prompt_template(content: str) -> str:
        """Extract the prompt template code block from the SKILL.md."""
        match = re.search(r"## Prompt Template\s*```[^\n]*\n(.*?)```", content, re.DOTALL)
        if match:
            return match.group(1).strip()
        return "{input}"

    # ------------------------------------------------------------------
    # Abstract interface
    # ------------------------------------------------------------------

    @abstractmethod
    def run(self, input_text: str) -> str:
        """Execute the agent's task and return the result."""

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def build_prompt(self, input_text: str) -> str:
        """Substitute {input} in the skill's prompt template."""
        return self.prompt_template.replace("{input}", input_text)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(skill={self.skill_name!r}, demo={self.demo})"
