"""Tests for the deterministic embeddings."""

from llm_twin.embeddings import Embedder, embed_text, embed_texts


def test_embedding_has_the_requested_dimensions():
    assert len(embed_text("hello", dimensions=32)) == 32


def test_embedding_is_normalised():
    vector = embed_text("hello world")
    total = sum(value * value for value in vector) ** 0.5
    assert abs(total - 1.0) < 1e-9


def test_empty_text_gives_a_zero_vector():
    assert embed_text("") == [0.0] * 256


def test_similar_text_scores_higher_than_unrelated_text():
    embedder = Embedder()
    related = embedder.similarity(
        "what is retrieval augmented generation", "RAG grounds the answer"
    )
    unrelated = embedder.similarity(
        "what is retrieval augmented generation", "how to bake a pizza"
    )
    assert related > unrelated


def test_embeddings_are_stable_between_instances():
    assert Embedder().embed("deterministic") == Embedder().embed("deterministic")


def test_embed_many_matches_embed():
    texts = ["first text", "second text"]
    assert embed_texts(texts) == [embed_text(text) for text in texts]
