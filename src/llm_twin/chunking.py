"""Splitting text into overlapping chunks that are small enough to embed."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Sequence


@dataclass
class Chunk:
    """One chunk of a document."""

    text: str
    index: int
    document_id: str = ""
    metadata: Dict[str, object] = field(default_factory=dict)


class RecursiveCharacterTextSplitter:
    """Split text on the last separator that fits, then recurse.

    Parameters
    ----------
    chunk_size:
        Target maximum length of a chunk, in characters.
    chunk_overlap:
        Number of characters shared between neighbouring chunks.
    separators:
        Tried in order, from the most structural to the least.
    """

    def __init__(
        self,
        chunk_size: int = 400,
        chunk_overlap: int = 50,
        separators: Sequence[str] = ("\n\n", "\n", ". ", " "),
    ) -> None:
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive")
        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be >= 0 and smaller than chunk_size")
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.separators = list(separators)

    def split_text(self, text: str) -> List[str]:
        """Split one string into overlapping chunks."""
        text = (text or "").strip()
        if not text:
            return []
        if len(text) <= self.chunk_size:
            return [text]
        return self._merge(self._split_recursive(text, list(self.separators)))

    def split_documents(
        self, documents: Sequence, document_ids: Sequence[str] = ()
    ) -> List[Chunk]:
        """Split a list of documents into Chunk objects.

        Each item of documents may be a plain string or an object with a
        page_content attribute and an optional metadata attribute.
        """
        chunks: List[Chunk] = []
        for position, document in enumerate(documents):
            if isinstance(document, str):
                text = document
                metadata: Dict[str, object] = {}
            else:
                text = getattr(document, "page_content", str(document))
                metadata = dict(getattr(document, "metadata", {}) or {})
            doc_id = (
                document_ids[position]
                if position < len(document_ids)
                else metadata.get("source", "doc-%d" % position)
            )
            for index, piece in enumerate(self.split_text(text)):
                chunks.append(
                    Chunk(
                        text=piece,
                        index=index,
                        document_id=str(doc_id),
                        metadata=dict(metadata),
                    )
                )
        return chunks

    def _split_recursive(self, text: str, separators: List[str]) -> List[str]:
        if not separators:
            return [text]
        separator = separators[0]
        remainder = separators[1:]
        if separator not in text:
            if remainder:
                return self._split_recursive(text, remainder)
            return [text]

        pieces = [piece.strip() for piece in text.split(separator) if piece.strip()]
        results: List[str] = []
        for piece in pieces:
            if len(piece) <= self.chunk_size:
                results.append(piece)
                continue
            results.extend(self._split_recursive(piece, remainder))
        return results

    def _merge(self, pieces: List[str]) -> List[str]:
        merged: List[str] = []
        current = ""
        for piece in pieces:
            if not current:
                current = piece
                continue
            if len(current) + 1 + len(piece) <= self.chunk_size:
                current = current + " " + piece
                continue
            merged.append(current)
            tail = current[-self.chunk_overlap :] if self.chunk_overlap else ""
            current = (tail + " " + piece).strip() if tail else piece
        if current:
            merged.append(current)
        return merged
