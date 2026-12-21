"""Cosine similarity and top-k retrieval with toy embeddings.

Multimodal retrieval systems embed items from different modalities
into one vector space and rank candidates by cosine similarity.
The vectors below are hand-made illustrations, not model outputs.
"""

import math


def cosine_similarity(a, b):
    """Cosine similarity between two equal-length vectors."""
    if len(a) != len(b):
        raise ValueError("vectors must have the same length")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def top_k(query, candidates, k=3):
    """Return the k candidates most similar to the query vector.

    candidates maps a label to its embedding vector. Results are
    (label, score) pairs sorted by score, highest first.
    """
    scored = [(label, cosine_similarity(query, vec))
              for label, vec in candidates.items()]
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:k]


if __name__ == "__main__":
    # Toy 3-D embeddings: axes loosely stand for "animal", "vehicle",
    # and "outdoors". A text query about a dog should rank the dog
    # image first if alignment worked as intended.
    images = {
        "dog in a park": [0.9, 0.0, 0.8],
        "car on a road": [0.0, 0.95, 0.6],
        "cat indoors": [0.85, 0.0, 0.1],
    }
    query = [1.0, 0.0, 0.7]  # "a dog outside"
    for label, score in top_k(query, images):
        print(f"{label}: {score:.3f}")
