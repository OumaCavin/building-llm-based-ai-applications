"""Tests for the shared calculator."""

import pytest

from llm_twin.calculator import (
    calculate,
    evaluate_arithmetic,
    extract_arithmetic,
)


def test_extracts_the_expression_from_a_question():
    assert extract_arithmetic("What is 12 * 8?") == "12 * 8"


def test_extracts_nothing_from_a_question_without_numbers():
    assert extract_arithmetic("What is the capital of France?") == ""


def test_evaluates_arithmetic():
    assert evaluate_arithmetic("12 * 8") == 96
    assert evaluate_arithmetic("2 + 2") == 4
    assert evaluate_arithmetic("10 / 4") == 2.5


def test_refuses_a_call_to_a_python_function():
    with pytest.raises(ValueError):
        evaluate_arithmetic("__import__('os').getcwd()")


def test_refuses_a_huge_exponent():
    with pytest.raises(ValueError):
        evaluate_arithmetic("9 ** 200")


def test_calculate_answers_a_question():
    assert calculate("What is 12 * 8?") == "96"


def test_calculate_reports_a_failure_instead_of_raising():
    answer = calculate("What is the capital of France?")
    assert "could not evaluate" in answer


def test_calculate_needs_an_expression():
    assert calculate("") == "The calculator needs an arithmetic expression."
