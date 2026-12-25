"""Tests for the in-memory vector store."""

from llm_twin.vectorstore import InMemoryVectorStore, cosine_similarity


def test_search_returns_the_closest_document_first():
    store = InMemoryVectorStore()
    store.add("a", "retrieval augmented generation grounds the answer")
    store.add("b", "a pizza recipe with basil and mozzarella")
    hits = store.search("how does RAG ground the answer", top_k=2)
    assert hits[0].id == "a"
    assert hits[0].score >= hits[1].score


def test_empty_store_returns_no_hits():
    assert InMemoryVectorStore().search("anything") == []


def test_metadata_round_trips():
    store = InMemoryVectorStore()
    store.add("a", "text", {"source": "notes"})
    assert store.metadata("a") == {"source": "notes"}
    assert store.get("a") == "text"


def test_cosine_similarity_of_identical_vectors_is_one():
    assert abs(cosine_similarity([1.0, 2.0], [1.0, 2.0]) - 1.0) < 1e-9


def test_cosine_similarity_handles_zero_vectors():
    assert cosine_similarity([0.0, 0.0], [1.0, 1.0]) == 0.0
