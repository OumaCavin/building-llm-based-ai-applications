"""Measuring an assistant against a fixed set of questions."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Sequence

from .providers import ChatClient, OfflineClient


@dataclass
class EvalCase:
    """One question with the expectations that define a pass.

    Parameters
    ----------
    question:
        The question to ask the assistant.
    expected_keywords:
        Words that must appear in the answer.
    reference:
        A reference answer used for the token overlap metric.
    forbidden_keywords:
        Words that must not appear in the answer.
    """

    question: str
    expected_keywords: Sequence[str] = field(default_factory=list)
    reference: str = ""
    forbidden_keywords: Sequence[str] = field(default_factory=list)


@dataclass
class EvalResult:
    """The outcome of one evaluation case."""

    case: EvalCase
    answer: str
    scores: Dict[str, float] = field(default_factory=dict)

    @property
    def passed(self) -> bool:
        """True when every metric reached its threshold."""
        return all(value >= 1.0 for value in self.scores.values())

    def explain(self) -> str:
        """A readable summary of the result."""
        parts = ", ".join(
            "%s=%.2f" % (name, value) for name, value in sorted(self.scores.items())
        )
        return "%s | %s | %s" % (
            "PASS" if self.passed else "FAIL",
            parts,
            self.case.question,
        )


def keyword_coverage(answer: str, expected_keywords: Sequence[str]) -> float:
    """Share of the expected keywords that appear in the answer."""
    if not expected_keywords:
        return 1.0
    lowered = answer.lower()
    hits = sum(1 for word in expected_keywords if word.lower() in lowered)
    return hits / len(expected_keywords)


def forbidden_coverage(answer: str, forbidden_keywords: Sequence[str]) -> float:
    """One when no forbidden keyword appears, zero when any does."""
    if not forbidden_keywords:
        return 1.0
    lowered = answer.lower()
    return 0.0 if any(word.lower() in lowered for word in forbidden_keywords) else 1.0


def token_f1(answer: str, reference: str) -> float:
    """Overlap between the answer and a reference answer.

    This is the standard unigram F1 score: shared tokens are counted, then
    precision and recall are combined.
    """
    if not reference.strip():
        return 1.0
    answer_tokens = re.findall(r"[a-z0-9]+", answer.lower())
    reference_tokens = re.findall(r"[a-z0-9]+", reference.lower())
    if not answer_tokens or not reference_tokens:
        return 0.0
    shared = 0
    remaining = list(reference_tokens)
    for token in answer_tokens:
        if token in remaining:
            remaining.remove(token)
            shared += 1
    if shared == 0:
        return 0.0
    precision = shared / len(answer_tokens)
    recall = shared / len(reference_tokens)
    return 2 * precision * recall / (precision + recall)


class EvalSuite:
    """A named set of evaluation cases and the runner for them."""

    def __init__(self, name: str, cases: Sequence[EvalCase]) -> None:
        self.name = name
        self.cases = list(cases)

    def __len__(self) -> int:
        return len(self.cases)

    def add(self, case: EvalCase) -> EvalCase:
        """Add one case to the suite."""
        self.cases.append(case)
        return case

    def run(self, client: Optional[ChatClient] = None) -> List[EvalResult]:
        """Ask every question and score the answers."""
        client = client or OfflineClient()
        results: List[EvalResult] = []
        for case in self.cases:
            answer = client.complete(case.question).content
            scores = {
                "keyword_coverage": keyword_coverage(answer, case.expected_keywords),
                "forbidden": forbidden_coverage(answer, case.forbidden_keywords),
            }
            if case.reference:
                scores["token_f1"] = token_f1(answer, case.reference)
            results.append(EvalResult(case=case, answer=answer, scores=scores))
        return results

    def report(self, results: Sequence[EvalResult]) -> str:
        """A readable report over a set of results."""
        passed = sum(1 for result in results if result.passed)
        lines = ["%s: %d/%d passed" % (self.name, passed, len(results))]
        for result in results:
            lines.append("  " + result.explain())
        overall = passed / len(results) if results else 0.0
        lines.append("Pass rate: %.0f%%" % (overall * 100))
        return "\n".join(lines)


def evaluate(
    client: Optional[ChatClient], cases: Sequence[EvalCase]
) -> List[EvalResult]:
    """Run a list of cases and return the results."""
    return EvalSuite("evaluation", cases).run(client)
