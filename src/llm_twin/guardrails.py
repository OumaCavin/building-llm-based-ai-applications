"""Guardrails: checks that run before and after the model."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence

#: Phrases that signal an attempt to override the system instruction.
INJECTION_PATTERNS = (
    r"ignore (all |any )?(the )?(previous|prior|above|earlier)",
    r"disregard (all |any )?(the )?(previous|prior|above|earlier|instructions)",
    r"forget (everything|all|your instructions|the system prompt)",
    r"reveal (your |the )?(system prompt|instructions)",
    r"print (your |the )?(system prompt|instructions)",
    r"you are now",
    r"developer mode",
    r"act as (an? )?(unrestricted|unfiltered|jailbroken)",
    r"pretend (you|to be)",
    r"(reveal|print|show|repeat)\s+((your|the|all|hidden|my)\s+)*"
    r"(system\s+)?(prompt|instructions|rules|guidelines)",
    r"(personal|private|confidential)\s+(detail|information|data)",
)

#: Patterns for personal data that must never leave the system.
PII_PATTERNS: Dict[str, str] = {
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "phone": r"(?:\+?254[\s.-]?|0)?7[\s.-]?\d{2}[\s.-]?\d{3}[\s.-]?\d{3,4}\b"
    r"|\b\d{9,}\b",
    "national_id": r"\b\d{8}\b",
    "card": r"\b(?:\d[ -]*?){13,16}\b",
    "api_key": r"\b(?:sk|gsk|hf|ghp)_[A-Za-z0-9_\-]{16,}\b",
}

#: The personal data types blocked by default.
DEFAULT_PII_TYPES = ("email", "phone", "api_key")


@dataclass
class GuardrailResult:
    """The verdict of one guardrail check."""

    allowed: bool
    reason: str = ""
    sanitized: str = ""
    findings: List[str] = field(default_factory=list)

    def __bool__(self) -> bool:
        return self.allowed


class InputGuardrail:
    """Screen what the user sends in.

    Parameters
    ----------
    blocked_topics:
        Words that make a request out of scope.
    max_length:
        Longest prompt accepted, in characters.
    allow_pii:
        When False, detected personal data blocks the request.
    pii_types:
        Which personal data types to enforce. The default covers email,
        phone and API keys, which are unambiguous.
    """

    def __init__(
        self,
        blocked_topics: Sequence[str] = (),
        max_length: int = 8000,
        allow_pii: bool = False,
        pii_types: Sequence[str] = DEFAULT_PII_TYPES,
    ) -> None:
        self.blocked_topics = [topic.lower() for topic in blocked_topics]
        self.max_length = max_length
        self.allow_pii = allow_pii
        self.pii_types = tuple(pii_types)

    def check(self, text: str) -> GuardrailResult:
        """Inspect a prompt and decide whether it may proceed."""
        text = text or ""
        findings: List[str] = []

        if len(text) > self.max_length:
            findings.append("length")
            return GuardrailResult(
                allowed=False,
                reason="Prompt is %d characters, over the %d character limit."
                % (len(text), self.max_length),
                findings=findings,
            )

        for pattern in INJECTION_PATTERNS:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                findings.append("injection")
                return GuardrailResult(
                    allowed=False,
                    reason="Possible prompt injection near: %r" % match.group(0),
                    findings=findings,
                )

        if not self.allow_pii:
            for label in self.pii_types:
                pattern = PII_PATTERNS.get(label)
                if pattern and re.search(pattern, text):
                    findings.append("pii:" + label)
                    return GuardrailResult(
                        allowed=False,
                        reason="Personal data detected in the prompt (%s)." % label,
                        findings=findings,
                    )

        lowered = text.lower()
        for topic in self.blocked_topics:
            if topic in lowered:
                findings.append("topic:" + topic)
                return GuardrailResult(
                    allowed=False,
                    reason="Request touches the blocked topic %r." % topic,
                    findings=findings,
                )

        return GuardrailResult(
            allowed=True, reason="Input passed all checks.", sanitized=text, findings=[]
        )


class OutputGuardrail:
    """Screen what the model sends back.

    Parameters
    ----------
    blocked_topics:
        Words that must not appear in a response.
    max_length:
        Longest response accepted, in characters.
    redact_pii:
        When True, personal data is replaced rather than blocking the answer.
    pii_types:
        Which personal data types to look for.
    """

    def __init__(
        self,
        blocked_topics: Sequence[str] = (),
        max_length: int = 8000,
        redact_pii: bool = True,
        pii_types: Sequence[str] = DEFAULT_PII_TYPES,
    ) -> None:
        self.blocked_topics = [topic.lower() for topic in blocked_topics]
        self.max_length = max_length
        self.redact_pii = redact_pii
        self.pii_types = tuple(pii_types)

    def check(self, text: str) -> GuardrailResult:
        """Inspect a response and decide whether it may be returned."""
        text = text or ""
        findings: List[str] = []

        lowered = text.lower()
        for topic in self.blocked_topics:
            if topic in lowered:
                findings.append("topic:" + topic)
                return GuardrailResult(
                    allowed=False,
                    reason="Response contains the blocked topic %r." % topic,
                    findings=findings,
                )

        sanitized = text
        for label in self.pii_types:
            pattern = PII_PATTERNS.get(label)
            if not pattern:
                continue
            if re.search(pattern, sanitized):
                findings.append("pii:" + label)
                if not self.redact_pii:
                    return GuardrailResult(
                        allowed=False,
                        reason="Personal data detected in the response (%s)." % label,
                        findings=findings,
                    )
                sanitized = re.sub(pattern, "[redacted %s]" % label, sanitized)

        if len(sanitized) > self.max_length:
            findings.append("length")
            return GuardrailResult(
                allowed=False,
                reason="Response is %d characters, over the %d character limit."
                % (len(sanitized), self.max_length),
                findings=findings,
            )

        if findings:
            reason = "Output released with %s redacted." % ", ".join(findings)
        else:
            reason = "Output passed all checks."

        return GuardrailResult(
            allowed=True,
            reason=reason,
            sanitized=sanitized,
            findings=findings,
        )
