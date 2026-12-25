"""Retrieval-augmented generation over the local knowledge base."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence

from .chunking import RecursiveCharacterTextSplitter
from .embeddings import Embedder
from .providers import ChatClient, OfflineClient
from .vectorstore import InMemoryVectorStore, Match


@dataclass
class RAGAnswer:
    """An answer plus the passages it was grounded in."""

    query: str
    answer: str
    citations: List[Match] = field(default_factory=list)
    prompt: str = ""

    @property
    def cited_ids(self) -> List[str]:
        """Identifiers of the passages used to build the answer."""
        return [match.id for match in self.citations]


class RAGPipeline:
    """Chunk, embed, index, retrieve and answer.

    Parameters
    ----------
    client:
        Chat client used to write the final answer. Defaults to the
        deterministic offline engine.
    embedder:
        Embedder used for both documents and queries.
    splitter:
        Splitter used to break documents into chunks.
    top_k:
        How many chunks to place in the prompt.
    """

    def __init__(
        self,
        client: Optional[ChatClient] = None,
        embedder: Optional[Embedder] = None,
        splitter: Optional[RecursiveCharacterTextSplitter] = None,
        top_k: int = 3,
    ) -> None:
        self.client = client or OfflineClient()
        self.embedder = embedder or Embedder()
        self.splitter = splitter or RecursiveCharacterTextSplitter()
        self.top_k = top_k
        self.store = InMemoryVectorStore(self.embedder)

    def add_documents(
        self,
        documents: Sequence,
        document_ids: Sequence[str] = (),
        metadata: Optional[Dict[str, object]] = None,
    ) -> int:
        """Index documents and return the number of chunks stored."""
        chunks = self.splitter.split_documents(documents, document_ids)
        for chunk in chunks:
            chunk_id = "%s#%d" % (chunk.document_id, chunk.index)
            chunk_meta = dict(chunk.metadata)
            chunk_meta.update(metadata or {})
            self.store.add(chunk_id, chunk.text, chunk_meta)
        return len(chunks)

    def retrieve(self, query: str, top_k: Optional[int] = None) -> List[Match]:
        """Return the passages most relevant to the query."""
        return self.store.search(query, top_k or self.top_k)

    def build_prompt(self, query: str, matches: Sequence[Match]) -> str:
        """Assemble the grounded prompt sent to the model."""
        lines = [
            "Answer the question using only the context below.",
            "If the context does not contain the answer, say so.",
            "",
            "Context:",
        ]
        for index, match in enumerate(matches, start=1):
            lines.append("[%d] %s" % (index, match.text))
        lines.extend(["", "Question: " + query, "Answer:"])
        return "\n".join(lines)

    def ask(self, query: str, top_k: Optional[int] = None) -> RAGAnswer:
        """Retrieve, prompt and answer in one call."""
        matches = self.retrieve(query, top_k)
        prompt = self.build_prompt(query, matches)
        if matches:
            context = "\n".join(match.text for match in matches)
            grounded_query = (
                query
                + "\n\nUse this context in the answer:\n"
                + context
            )
            response = self.client.complete(grounded_query)
        else:
            response = self.client.complete(query)
        return RAGAnswer(
            query=query,
            answer=response.content,
            citations=list(matches),
            prompt=prompt,
        )
