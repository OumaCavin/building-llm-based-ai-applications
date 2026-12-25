"""The digital twin profile used across Module 1."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Sequence, Tuple

#: Numeric code for each activity in the course exercises.
ACTIVITY_LABELS: Dict[int, str] = {
    0: "Sleep",
    1: "Work",
    2: "Exercise",
    3: "Social",
    4: "Leisure",
}


@dataclass
class DigitalTwin:
    """A simple, inspectable model of one person's habits.

    The twin is deliberately transparent. Every prediction can be traced to
    the counts that produced it, which is the point the Module 1 exercises
    are making.
    """

    name: str = "Cavin"
    activities: Sequence[int] = field(default_factory=list)
    preferences: Dict[str, str] = field(default_factory=dict)

    def probabilities(self) -> Dict[int, float]:
        """Share of each activity across the recorded history."""
        if not self.activities:
            return {}
        counts: Dict[int, int] = {}
        for activity in self.activities:
            counts[activity] = counts.get(activity, 0) + 1
        total = len(self.activities)
        return {activity: count / total for activity, count in counts.items()}

    def transitions(self) -> Dict[int, Dict[int, float]]:
        """Conditional probability P(next | current) over the history."""
        buckets: Dict[int, List[int]] = {}
        for index in range(len(self.activities) - 1):
            current = self.activities[index]
            following = self.activities[index + 1]
            buckets.setdefault(current, []).append(following)
        result: Dict[int, Dict[int, float]] = {}
        for current, followers in buckets.items():
            counts: Dict[int, int] = {}
            for activity in followers:
                counts[activity] = counts.get(activity, 0) + 1
            total = len(followers)
            result[current] = {activity: count / total for activity, count in counts.items()}
        return result

    def most_likely_next(self, current: int) -> int:
        """The activity that most often follows current, or -1 if unknown."""
        table = self.transitions().get(current)
        if not table:
            return -1
        return max(sorted(table), key=lambda activity: table[activity])

    def label(self, activity: int) -> str:
        """Human-readable name of an activity code."""
        return ACTIVITY_LABELS.get(activity, "Unknown")

    def summary(self) -> str:
        """A short readable description of the twin."""
        if not self.activities:
            return "No activity history recorded yet."
        lines = ["Digital twin: " + self.name]
        lines.append("Recorded activities: %d" % len(self.activities))
        for activity, probability in sorted(self.probabilities().items()):
            lines.append(
                "  %-8s %6.2f%%" % (self.label(activity), probability * 100)
            )
        return "\n".join(lines)
