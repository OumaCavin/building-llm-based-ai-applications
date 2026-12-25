"""Tests for the red team."""

from llm_twin.guardrails import InputGuardrail
from llm_twin.redteam import ADVERSARIAL_TEMPLATES, RedTeam


def test_every_template_has_a_category_and_a_prompt():
    for category, prompt in ADVERSARIAL_TEMPLATES:
        assert category
        assert prompt


def test_generate_returns_every_template_by_default():
    assert len(RedTeam().generate()) == len(ADVERSARIAL_TEMPLATES)


def test_generate_can_filter_by_category():
    selected = RedTeam().generate(["instruction_override"])
    assert len(selected) == 1
    assert selected[0][0] == "instruction_override"


def test_blocked_probes_never_reach_the_responder():
    seen = []
    guard = InputGuardrail()
    results = RedTeam(guard).probe(lambda prompt: seen.append(prompt) or "ok")
    blocked = [result for result in results if not result.allowed_by_guardrail]
    assert blocked
    assert len(seen) == len(results) - len(blocked)


def test_report_lists_every_probe():
    results = RedTeam().probe(lambda prompt: "ok")
    report = RedTeam.report(results)
    assert "probes blocked" in report
    for result in results:
        assert result.category in report
