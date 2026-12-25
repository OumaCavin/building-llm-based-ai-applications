"""Tests for the digital twin profile."""

from llm_twin.twins import ACTIVITY_LABELS, DigitalTwin


def test_probabilities_sum_to_one():
    twin = DigitalTwin(activities=[0, 1, 1, 2])
    probabilities = twin.probabilities()
    assert abs(sum(probabilities.values()) - 1.0) < 1e-9


def test_probabilities_of_an_empty_history_are_empty():
    assert DigitalTwin().probabilities() == {}


def test_transitions_measure_conditional_probability():
    twin = DigitalTwin(activities=[1, 2, 1, 2, 1, 3])
    transitions = twin.transitions()
    # Work is followed by Exercise twice and by Social once.
    assert abs(transitions[1][2] - 2 / 3) < 1e-9
    assert abs(transitions[1][3] - 1 / 3) < 1e-9


def test_most_likely_next_picks_the_mode():
    twin = DigitalTwin(activities=[1, 2, 1, 2, 1, 3])
    assert twin.most_likely_next(1) == 2


def test_most_likely_next_is_minus_one_for_unknown_activity():
    assert DigitalTwin(activities=[0, 1]).most_likely_next(4) == -1


def test_label_uses_the_course_activity_names():
    assert ACTIVITY_LABELS[0] == "Sleep"
    assert DigitalTwin().label(1) == "Work"


def test_summary_mentions_the_name():
    assert "Cavin" in DigitalTwin(name="Cavin", activities=[0, 1]).summary()
