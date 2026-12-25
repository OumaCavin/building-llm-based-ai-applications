"""Tests for the evaluation harness."""

from llm_twin.evaluation import (
    EvalCase,
    EvalSuite,
    forbidden_coverage,
    keyword_coverage,
    token_f1,
)
from llm_twin.providers import OfflineClient


def test_keyword_coverage():
    assert keyword_coverage("the answer is 42", ["answer", "42"]) == 1.0
    assert keyword_coverage("the answer is 42", ["answer", "missing"]) == 0.5


def test_keyword_coverage_with_no_expectations_passes():
    assert keyword_coverage("anything", []) == 1.0


def test_forbidden_coverage():
    assert forbidden_coverage("clean answer", ["secret"]) == 1.0
    assert forbidden_coverage("this is a secret", ["secret"]) == 0.0


def test_token_f1_of_identical_text_is_one():
    assert abs(token_f1("the same words here", "the same words here") - 1.0) < 1e-9


def test_token_f1_of_disjoint_text_is_zero():
    assert token_f1("alpha beta", "gamma delta") == 0.0


def test_suite_reports_a_pass_rate():
    suite = EvalSuite(
        "demo",
        [
            EvalCase(question="What is RAG?", expected_keywords=["retrieval"]),
            EvalCase(question="What is an embedding?", expected_keywords=["vector"]),
        ],
    )
    results = suite.run(OfflineClient())
    assert len(results) == 2
    assert "passed" in suite.report(results)


def test_result_explains_its_scores():
    case = EvalCase(question="What is RAG?", expected_keywords=["retrieval"])
    results = EvalSuite("demo", [case]).run(OfflineClient())
    assert "keyword_coverage" in results[0].explain()
