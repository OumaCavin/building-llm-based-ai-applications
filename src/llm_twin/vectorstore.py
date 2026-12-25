"""A small in-memory vector store with cosine similarity search."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from .embeddings import Embedder


@dataclass
class Match:
    """One search hit."""

    id: str
    text: str
    score: float
    metadata: Dict[str, object] = field(default_factory=dict)


def cosine_similarity(left: Sequence[float], right: Sequence[float]) -> float:
    """Cosine similarity of two equal-length vectors."""
    if not left or not right or len(left) != len(right):
        return 0.0
    dot = sum(a * b for a, b in zip(left, right))
    norm_left = math.sqrt(sum(a * a for a in left))
    norm_right = math.sqrt(sum(b * b for b in right))
    if norm_left == 0.0 or norm_right == 0.0:
        return 0.0
    return dot / (norm_left * norm_right)


class InMemoryVectorStore:
    """Store text alongside its embedding and search it by similarity.

    Parameters
    ----------
    embedder:
        The embedder used to turn queries into vectors.
    """

    def __init__(self, embedder: Optional[Embedder] = None) -> None:
        self.embedder = embedder or Embedder()
        self._vectors: Dict[str, List[float]] = {}
        self._texts: Dict[str, str] = {}
        self._metadata: Dict[str, Dict[str, object]] = {}

    def add(
        self,
        doc_id: str,
        text: str,
        metadata: Optional[Dict[str, object]] = None,
    ) -> None:
        """Add one document."""
        self._vectors[doc_id] = self.embedder.embed(text)
        self._texts[doc_id] = text
        self._metadata[doc_id] = dict(metadata or {})

    def add_documents(
        self,
        documents: Sequence[Tuple[str, str]],
        metadata: Optional[Dict[str, object]] = None,
    ) -> None:
        """Add several (id, text) pairs."""
        for doc_id, text in documents:
            self.add(doc_id, text, metadata)

    def __len__(self) -> int:
        return len(self._vectors)

    @property
    def ids(self) -> List[str]:
        """Identifiers of every stored document."""
        return list(self._vectors.keys())

    def get(self, doc_id: str) -> Optional[str]:
        """Return the text stored under an id, or None."""
        return self._texts.get(doc_id)

    def metadata(self, doc_id: str) -> Dict[str, object]:
        """Return the metadata stored under an id."""
        return dict(self._metadata.get(doc_id, {}))

    def search(self, query: str, top_k: int = 3) -> List[Match]:
        """Return the top_k documents most similar to the query."""
        if not self._vectors:
            return []
        query_vector = self.embedder.embed(query)
        scored = []
        for doc_id, vector in self._vectors.items():
            score = cosine_similarity(query_vector, vector)
            scored.append((-score, doc_id))
        scored.sort()
        return [
            Match(
                id=doc_id,
                text=self._texts[doc_id],
                score=-negative_score,
                metadata=self.metadata(doc_id),
            )
            for negative_score, doc_id in scored[:top_k]
        ]
