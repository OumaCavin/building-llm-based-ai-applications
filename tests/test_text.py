"""Tests for the shared text utilities."""

from llm_twin.text import STOP_WORDS, expand, stem, tokenise


def test_tokenise_drops_stop_words_and_lowercases():
    tokens = tokenise("The Quick brown Fox")
    assert "the" not in tokens
    assert "quick" in tokens
    assert "fox" in tokens


def test_tokenise_stems_plurals():
    assert tokenise("embeddings") == tokenise("embedding")


def test_stem_leaves_short_words_alone():
    assert stem("is") == "is"
    assert stem("gas") == "gas"


def test_expand_adds_synonyms():
    expanded = expand("rag")
    assert "rag" in expanded
    assert "retrieval" in expanded


def test_expand_of_unknown_token_is_itself():
    assert expand("kayak") == ["kayak"]


def test_stop_words_are_a_frozenset():
    assert isinstance(STOP_WORDS, frozenset)
    assert "the" in STOP_WORDS
