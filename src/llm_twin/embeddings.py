"""Deterministic local embeddings.

The embeddings here are hashed character and word features projected into a
fixed number of dimensions with signed hashing, then normalised. They are
not learned vectors, but they are stable across runs and machines, and
cosine similarity between them behaves the way the lesson needs it to:
text that shares words ends up close, text that does not ends up far.
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from typing import List, Sequence

from .text import expand, tokenise

#: Default number of dimensions.
DEFAULT_DIMENSIONS = 256

def _tokenize(text: str) -> List[str]:
    """Tokens with synonyms folded in, so RAG and retrieval land close together."""
    tokens: List[str] = []
    for token in tokenise(text):
        tokens.extend(expand(token))
    return tokens


def _signed_hash(feature: str, dimensions: int):
    """Map a feature to (index, sign) deterministically.

    hashlib is used instead of the built-in hash because the built-in hash is
    randomised per process, which would make embeddings differ between runs.
    """
    digest = hashlib.blake2b(feature.encode("utf-8"), digest_size=8).digest()
    value = int.from_bytes(digest, "big")
    index = value % dimensions
    sign = 1.0 if (value >> 63) & 1 else -1.0
    return index, sign


@dataclass
class Embedder:
    """Turn text into a fixed-length vector of floats.

    Parameters
    ----------
    dimensions:
        Length of the produced vectors.
    use_char_ngrams:
        When true, character 3-grams are added to the features. This keeps
        close morphological variants close to each other.
    """

    dimensions: int = DEFAULT_DIMENSIONS
    use_char_ngrams: bool = True

    def _features(self, text: str) -> List[str]:
        tokens = _tokenize(text or "")
        features = ["w:" + token for token in tokens]
        if self.use_char_ngrams:
            padded = " " + " ".join(tokens) + " "
            for index in range(len(padded) - 2):
                features.append("c:" + padded[index : index + 3])
        return features

    def embed(self, text: str) -> List[float]:
        """Return the normalised embedding of one string."""
        vector = [0.0] * self.dimensions
        features = self._features(text or "")
        if not features:
            return vector
        for feature in features:
            index, sign = _signed_hash(feature, self.dimensions)
            vector[index] += sign
        norm = math.sqrt(sum(value * value for value in vector))
        if norm == 0.0:
            return vector
        return [value / norm for value in vector]

    def embed_many(self, texts: Sequence[str]) -> List[List[float]]:
        """Embed a sequence of strings."""
        return [self.embed(text) for text in texts]

    def similarity(self, left: str, right: str) -> float:
        """Cosine similarity between two strings, in the range -1 to 1."""
        a = self.embed(left)
        b = self.embed(right)
        return sum(x * y for x, y in zip(a, b))


def embed_text(text: str, dimensions: int = DEFAULT_DIMENSIONS) -> List[float]:
    """Convenience wrapper around the Embedder class."""
    return Embedder(dimensions=dimensions).embed(text)


def embed_texts(
    texts: Sequence[str], dimensions: int = DEFAULT_DIMENSIONS
) -> List[List[float]]:
    """Convenience wrapper around the Embedder class."""
    return Embedder(dimensions=dimensions).embed_many(texts)
