# SKILL: Semantic Comparator

## Skill Name
`semantic-comparator`

## Purpose
Measure the semantic similarity between two English sentences using vector embeddings and cosine similarity. This skill quantifies how much meaning was preserved or lost through the translation chain, producing a human-readable interpretation alongside the numerical scores.

## When to Use
Activate this skill after the full translation chain has completed. It receives the **original English sentence** and the **back-translated English sentence**, embeds both into high-dimensional vectors, and computes their similarity.

## Input
- **sentence_a**: The original English sentence (before translation)
- **sentence_b**: The back-translated English sentence (after the full chain)

Both inputs are plain text strings in English.

## Output
A structured result containing:
- `similarity`: Float in `[0.0, 1.0]` — 1.0 means identical meaning
- `distance`: Float in `[0.0, 1.0]` — defined as `1 - similarity`; 0.0 means no drift
- `interpretation`: A short natural-language label explaining the result
- `vector_a`: The embedding vector for sentence_a (384 dimensions)
- `vector_b`: The embedding vector for sentence_b (384 dimensions)

## Method

### Step 1 — Embedding
Both sentences are encoded into 384-dimensional dense vectors using the
`all-MiniLM-L6-v2` model from the `sentence-transformers` library.
This model is trained to place semantically similar sentences near each other in the vector space.

### Step 2 — Cosine Similarity
```
similarity = dot(A, B) / (||A|| × ||B||)
```
Cosine similarity measures the angle between two vectors in high-dimensional space.
- Identical sentences → similarity ≈ 1.0
- Completely unrelated sentences → similarity ≈ 0.0

### Step 3 — Distance
```
distance = 1 - similarity
```

### Step 4 — Interpretation
| Similarity Range | Interpretation Label                                      |
|------------------|-----------------------------------------------------------|
| ≥ 0.90           | High preservation — the meaning was mostly preserved     |
| ≥ 0.70           | Partial preservation — the meaning shifted somewhat      |
| < 0.70           | Significant change — the broken telephone had a strong effect |

## Behavior Rules
1. Always use the same embedding model for both sentences to ensure comparability.
2. Normalize vectors before computing cosine similarity.
3. Return the numeric scores with 4 decimal precision.
4. Always return an interpretation label alongside the numeric result.
5. Do not attempt to "correct" the back-translated sentence — only measure the distance.

## Quality Rules
- The embedding model must not be changed mid-session; consistency is required for valid comparison.
- Scores are deterministic for a given model and input pair.
- The output is language-independent — the model handles multilingual understanding internally.

## Example

**Input A (original):**
> One for all and all for one

**Input B (back-translated):**
> One for everyone and everyone for one

**Output:**
```json
{
  "similarity": 0.9134,
  "distance": 0.0866,
  "interpretation": "High preservation — the meaning was mostly preserved"
}
```

## Notes
This is the fourth and final step of the agent chain.
The `semantic-comparator` skill implements the lecture concept of **vector distance** directly:
vectors represent meaning, proximity in vector space represents semantic similarity,
and the distance score quantifies the "broken telephone" effect.

Model: `sentence-transformers/all-MiniLM-L6-v2`
Dimensions: 384
Library: `sentence-transformers` (fully local, no API key required)
