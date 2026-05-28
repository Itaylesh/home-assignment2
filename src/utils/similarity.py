"""
Semantic similarity using sentence-transformers.

Encodes two English sentences into 384-dimensional vectors (all-MiniLM-L6-v2)
and computes cosine similarity.  Runs fully locally — no API key required.

The model is downloaded from HuggingFace on first use (~80 MB) and then
cached locally for all subsequent runs.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

import numpy as np

DEFAULT_MODEL = os.getenv("SIMILARITY_MODEL", "all-MiniLM-L6-v2")

# Thresholds for interpretation labels (lecture concept: semantic distance)
_THRESHOLD_HIGH = 0.90
_THRESHOLD_PARTIAL = 0.70


@dataclass
class SimilarityResult:
    """Holds the full output of a semantic comparison."""

    sentence_a: str
    sentence_b: str
    similarity: float
    distance: float
    interpretation: str
    vector_a: list[float]
    vector_b: list[float]

    def as_dict(self) -> dict:
        return {
            "sentence_a": self.sentence_a,
            "sentence_b": self.sentence_b,
            "similarity": round(self.similarity, 4),
            "distance": round(self.distance, 4),
            "interpretation": self.interpretation,
        }


def _interpret(similarity: float) -> str:
    if similarity >= _THRESHOLD_HIGH:
        return "High preservation — the meaning was mostly preserved through the chain"
    if similarity >= _THRESHOLD_PARTIAL:
        return "Partial preservation — the meaning shifted somewhat across translations"
    return "Significant change — the broken telephone effect was strong"


def compare(
    sentence_a: str,
    sentence_b: str,
    model_name: str = DEFAULT_MODEL,
) -> SimilarityResult:
    """
    Compute semantic similarity between two sentences.

    Parameters
    ----------
    sentence_a  : Original English sentence.
    sentence_b  : Back-translated English sentence.
    model_name  : HuggingFace model identifier for sentence-transformers.

    Returns
    -------
    SimilarityResult with similarity, distance, interpretation, and raw vectors.
    """
    try:
        from sentence_transformers import SentenceTransformer  # type: ignore[import]
    except ImportError as exc:
        raise ImportError(
            "sentence-transformers is required.  Run: pip install sentence-transformers"
        ) from exc

    model = SentenceTransformer(model_name)

    # Encode both sentences into vectors
    embeddings = model.encode([sentence_a, sentence_b], convert_to_numpy=True)
    vec_a: np.ndarray = embeddings[0]
    vec_b: np.ndarray = embeddings[1]

    # Cosine similarity
    dot = float(np.dot(vec_a, vec_b))
    norm_a = float(np.linalg.norm(vec_a))
    norm_b = float(np.linalg.norm(vec_b))
    similarity = dot / (norm_a * norm_b) if (norm_a > 0 and norm_b > 0) else 0.0
    # Clamp to [0, 1] to handle floating-point rounding near 1.0
    similarity = max(0.0, min(1.0, similarity))
    distance = 1.0 - similarity

    return SimilarityResult(
        sentence_a=sentence_a,
        sentence_b=sentence_b,
        similarity=similarity,
        distance=distance,
        interpretation=_interpret(similarity),
        vector_a=vec_a.tolist(),
        vector_b=vec_b.tolist(),
    )
