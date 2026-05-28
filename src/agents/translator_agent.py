"""
TranslatorAgent — a reusable translation agent that "wears" a Skill.

The same class handles all three translation steps; the active Skill
(loaded from SKILL.md) determines the source/target language pair.
This directly implements the lecture concept: one agent, multiple costumes.
"""

from __future__ import annotations

from pathlib import Path

from src.agents.base_agent import BaseAgent
from src.utils.translation import LanguageCode, translate


class TranslatorAgent(BaseAgent):
    """
    Translates text from one language to another.

    The source/target pair is configured at construction time via the
    *source_lang* and *target_lang* parameters, which should match the
    language pair described in the agent's SKILL.md.

    Parameters
    ----------
    source_lang : ISO 639-1 code of the input language.
    target_lang : ISO 639-1 code of the output language.
    skill_path  : Path to the SKILL.md that defines this agent's role.
    demo        : Run in offline demo mode (hardcoded translations).
    """

    def __init__(
        self,
        source_lang: LanguageCode,
        target_lang: LanguageCode,
        skill_path: Path,
        demo: bool = False,
    ) -> None:
        super().__init__(skill_path=skill_path, demo=demo)
        self.source_lang = source_lang
        self.target_lang = target_lang

    def run(self, input_text: str) -> str:
        """
        Translate *input_text* according to this agent's language pair.

        Returns the translated string.
        """
        result = translate(
            text=input_text,
            source=self.source_lang,
            target=self.target_lang,
            demo=self.demo,
        )
        return result

    def __repr__(self) -> str:
        return (
            f"TranslatorAgent("
            f"skill={self.skill_name!r}, "
            f"{self.source_lang}→{self.target_lang}, "
            f"demo={self.demo})"
        )
