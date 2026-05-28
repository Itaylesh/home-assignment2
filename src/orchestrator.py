"""
TranslationOrchestrator — Level 4 super-agent.

This is the single entry point that manages the entire multi-agent workflow:

  1. TranslatorAgent [skill: en-to-fr-translator]  →  English → French
  2. TranslatorAgent [skill: fr-to-he-translator]  →  French  → Hebrew
  3. TranslatorAgent [skill: he-to-en-translator]  →  Hebrew  → English
  4. ComparisonAgent [skill: semantic-comparator]  →  similarity + distance

The orchestrator instantiates all agents, drives the chain step-by-step,
assembles the result, and optionally saves it to JSON.
The individual agents do NOT know about each other — only the orchestrator
controls the workflow.  This is the Level 4 architecture described in Lecture 05.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Optional

from src.agents.comparison_agent import ComparisonAgent
from src.agents.translator_agent import TranslatorAgent
from src.utils.similarity import SimilarityResult

# Resolve skills directory relative to this file's location
_SKILLS_DIR = Path(__file__).parent.parent / "skills"


@dataclass
class ChainResult:
    """Complete output of one orchestrated translation chain run."""

    original_english: str
    french: str
    hebrew: str
    back_english: str
    similarity: float
    distance: float
    interpretation: str
    demo_mode: bool
    elapsed_seconds: float
    steps: list[dict] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {
            "original_english": self.original_english,
            "french": self.french,
            "hebrew": self.hebrew,
            "back_english": self.back_english,
            "similarity": round(self.similarity, 4),
            "distance": round(self.distance, 4),
            "interpretation": self.interpretation,
            "demo_mode": self.demo_mode,
            "elapsed_seconds": round(self.elapsed_seconds, 2),
            "steps": self.steps,
        }


class TranslationOrchestrator:
    """
    Level 4 orchestrator: coordinates the full translation chain end-to-end.

    Parameters
    ----------
    demo : Run all agents in offline demo mode.
    """

    def __init__(self, demo: bool = False) -> None:
        self.demo = demo

        # Instantiate all agents, each with its own Skill
        self.agent_en_fr = TranslatorAgent(
            source_lang="en",
            target_lang="fr",
            skill_path=_SKILLS_DIR / "en-to-fr-translator" / "SKILL.md",
            demo=demo,
        )
        self.agent_fr_he = TranslatorAgent(
            source_lang="fr",
            target_lang="he",
            skill_path=_SKILLS_DIR / "fr-to-he-translator" / "SKILL.md",
            demo=demo,
        )
        self.agent_he_en = TranslatorAgent(
            source_lang="he",
            target_lang="en",
            skill_path=_SKILLS_DIR / "he-to-en-translator" / "SKILL.md",
            demo=demo,
        )
        self.agent_compare = ComparisonAgent(
            skill_path=_SKILLS_DIR / "semantic-comparator" / "SKILL.md",
            demo=demo,
        )

    # ------------------------------------------------------------------
    # Main entry point
    # ------------------------------------------------------------------

    def run(self, input_sentence: str) -> ChainResult:
        """
        Run the full translation chain for *input_sentence*.

        Steps
        -----
        1. English → French
        2. French  → Hebrew
        3. Hebrew  → English (back-translation)
        4. Semantic comparison: original vs. back-translation

        Returns
        -------
        ChainResult with all intermediate translations and similarity scores.
        """
        start = time.perf_counter()
        steps: list[dict] = []

        # Step 1 — English → French
        french = self._step(
            agent=self.agent_en_fr,
            input_text=input_sentence,
            step_number=1,
            step_label="English → French",
            steps=steps,
        )

        # Step 2 — French → Hebrew
        hebrew = self._step(
            agent=self.agent_fr_he,
            input_text=french,
            step_number=2,
            step_label="French → Hebrew",
            steps=steps,
        )

        # Step 3 — Hebrew → English (back-translation)
        back_english = self._step(
            agent=self.agent_he_en,
            input_text=hebrew,
            step_number=3,
            step_label="Hebrew → English",
            steps=steps,
        )

        # Step 4 — Semantic comparison
        comparison: SimilarityResult = self.agent_compare.compare_sentences(
            sentence_a=input_sentence,
            sentence_b=back_english,
        )
        steps.append(
            {
                "step": 4,
                "label": "Semantic comparison",
                "skill": self.agent_compare.skill_name,
                "input_a": input_sentence,
                "input_b": back_english,
                "similarity": round(comparison.similarity, 4),
                "distance": round(comparison.distance, 4),
            }
        )

        elapsed = time.perf_counter() - start

        return ChainResult(
            original_english=input_sentence,
            french=french,
            hebrew=hebrew,
            back_english=back_english,
            similarity=comparison.similarity,
            distance=comparison.distance,
            interpretation=comparison.interpretation,
            demo_mode=self.demo,
            elapsed_seconds=elapsed,
            steps=steps,
        )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _step(
        self,
        agent: TranslatorAgent,
        input_text: str,
        step_number: int,
        step_label: str,
        steps: list[dict],
    ) -> str:
        output = agent.run(input_text)
        steps.append(
            {
                "step": step_number,
                "label": step_label,
                "skill": agent.skill_name,
                "input": input_text,
                "output": output,
            }
        )
        return output

    # ------------------------------------------------------------------
    # Output helpers
    # ------------------------------------------------------------------

    def save_json(self, result: ChainResult, path: Path) -> None:
        """Save the chain result as a formatted JSON file."""
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(result.as_dict(), fh, ensure_ascii=False, indent=2)

    def agents_summary(self) -> list[dict]:
        """Return a summary of all registered agents and their active skills."""
        return [
            {"agent": repr(self.agent_en_fr), "skill": self.agent_en_fr.skill_name},
            {"agent": repr(self.agent_fr_he), "skill": self.agent_fr_he.skill_name},
            {"agent": repr(self.agent_he_en), "skill": self.agent_he_en.skill_name},
            {"agent": repr(self.agent_compare), "skill": self.agent_compare.skill_name},
        ]
