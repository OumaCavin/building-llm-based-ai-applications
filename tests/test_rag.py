"""Tests for the retrieval pipeline."""

from llm_twin.rag import RAGPipeline


def build_pipeline():
    pipeline = RAGPipeline()
    pipeline.add_documents(
        [
            "Retrieval augmented generation fetches passages before answering.",
            "Embeddings turn words into vectors that can be compared.",
            "A digital twin predicts behaviour from recorded activity.",
        ],
        ["doc-a", "doc-b", "doc-c"],
    )
    return pipeline


def test_documents_are_chunked_and_indexed():
    pipeline = build_pipeline()
    assert len(pipeline.store) >= 3


def test_retrieve_returns_the_most_similar_chunk():
    pipeline = build_pipeline()
    hits = pipeline.retrieve("how do embeddings compare words", top_k=1)
    assert hits
    assert "embedding" in hits[0].text.lower()


def test_ask_grounds_the_answer_in_the_retrieved_text():
    pipeline = build_pipeline()
    answer = pipeline.ask("What does retrieval augmented generation do?")
    assert answer.citations
    assert answer.prompt
    assert answer.answer


def test_citations_reference_stored_chunks():
    pipeline = build_pipeline()
    answer = pipeline.ask("What is a digital twin?")
    assert all(citation.startswith("doc-") for citation in answer.cited_ids)
