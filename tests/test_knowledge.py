"""Tests for the bundled knowledge base."""

from llm_twin.knowledge import KnowledgeBase, default_knowledge_base, tokenise


def test_search_finds_the_matching_fact():
    kb = default_knowledge_base()
    facts = kb.search("What is retrieval augmented generation?", limit=1)
    assert facts
    assert "Retrieval-augmented generation" in facts[0].text


def test_search_is_deterministic():
    kb = default_knowledge_base()
    first = [fact.topic for fact in kb.search("how do agents work", limit=3)]
    second = [fact.topic for fact in kb.search("how do agents work", limit=3)]
    assert first == second


def test_empty_query_returns_the_first_facts():
    kb = default_knowledge_base()
    assert kb.search("", limit=2) == list(kb.facts[:2])


def test_unmatched_query_returns_nothing():
    kb = default_knowledge_base()
    assert kb.search("zzzz qqqq xxxx", limit=3) == []


def test_tokenise_is_exported_from_text():
    assert tokenise("The Cat") == ["cat"]
