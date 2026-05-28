"""
ComparisonAgent — measures semantic similarity between two English sentences.

This is the fourth agent in the chain.  It uses vector embeddings and
cosine similarity (as described in Lecture 05) to quantify how much meaning
was preserved or lost through the translation chain — the "broken telephone"
effect.
"""

from __future__ import annotations

from pathlib import Path

from src.agents.base_agent import BaseAgent
from src.utils.similarity import SimilarityResult, compare


class ComparisonAgent(BaseAgent):
    """
    Compares the original and back-translated English sentences semantically.

    Uses `sentence-transformers/all-MiniLM-L6-v2` to encode both sentences
    into 384-dimensional vectors, then computes cosine similarity.

    Parameters
    ----------
    skill_path  : Path to skills/semantic-comparator/SKILL.md.
    model_name  : HuggingFace sentence-transformers model identifier.
    demo        : If True, return a fixed demo result (no model download needed).
    """

    def __init__(
        self,
        skill_path: Path,
        model_name: str = "all-MiniLM-L6-v2",
        demo: bool = False,
    ) -> None:
        super().__init__(skill_path=skill_path, demo=demo)
        self.model_name = model_name

    def run(self, input_text: str) -> str:
        """
        Not used directly — call `compare_sentences` instead.
        Satisfies the BaseAgent interface.
        """
        return input_text

    def compare_sentences(
        self,
        sentence_a: str,
        sentence_b: str,
    ) -> SimilarityResult:
        """
        Compute semantic similarity between *sentence_a* and *sentence_b*.

        Parameters
        ----------
        sentence_a : Original English sentence.
        sentence_b : Back-translated English sentence.

        Returns
        -------
        SimilarityResult with similarity, distance, and interpretation.
        """
        if self.demo:
            return self._demo_result(sentence_a, sentence_b)

        return compare(
            sentence_a=sentence_a,
            sentence_b=sentence_b,
            model_name=self.model_name,
        )

    @staticmethod
    def _demo_result(sentence_a: str, sentence_b: str) -> SimilarityResult:
        """
        Return a plausible hardcoded result for demo/offline mode.
        Avoids loading the sentence-transformers model entirely.
        """
        from src.utils.similarity import SimilarityResult

        # Rough heuristic for demo: compute simple word-overlap score
        words_a = set(sentence_a.lower().split())
        words_b = set(sentence_b.lower().split())
        overlap = len(words_a & words_b)
        total = len(words_a | words_b)
        jaccard = overlap / total if total > 0 else 0.0
        # Scale to a realistic cosine-similarity range [0.65, 0.98]
        sim = 0.65 + jaccard * 0.33
        sim = round(min(1.0, sim), 4)
        dist = round(1.0 - sim, 4)

        from src.utils.similarity import _interpret

        return SimilarityResult(
            sentence_a=sentence_a,
            sentence_b=sentence_b,
            similarity=sim,
            distance=dist,
            interpretation=_interpret(sim) + " [demo mode — approximate score]",
            vector_a=[],
            vector_b=[],
        )
