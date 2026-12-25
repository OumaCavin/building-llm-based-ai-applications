"""Shared text utilities: tokenising, light stemming and a small synonym map.

The course needs text handling that behaves sensibly without downloading a
model. Two small tools do most of the work:

* a light stemmer, so "embeddings" and "embedding" are the same term;
* a synonym map, so "RAG" and "retrieval augmented generation" land close
  together in embedding space.

Both are deliberately small and inspectable. They are explained in the
notebooks rather than hidden.
"""

from __future__ import annotations

import re
from typing import Dict, Iterable, List

#: Words that carry no retrieval signal.
STOP_WORDS = frozenset(
    """
    a an the and or but if then than that this these those of in on at to for from by
    with without into over under again further is are was were be been being do does
    did doing have has had having i you he she it we they them their my your our what
    which who whom how when where why can could should would may might will shall
    please tell give show explain describe list write make use using used about
    """.split()
)

#: Short course terms that stand for longer phrases.
SYNONYMS: Dict[str, List[str]] = {
    "rag": ["retrieval", "augmented", "generation", "grounding"],
    "embeddings": ["embedding", "vector", "semantic", "meaning"],
    "embedding": ["vector", "semantic", "meaning"],
    "llm": ["language", "model", "transformer"],
    "llms": ["language", "model", "transformer"],
    "agent": ["autonomous", "tool", "loop", "orchestration"],
    "agents": ["autonomous", "tool", "loop", "orchestration"],
    "guardrail": ["safety", "filter", "block"],
    "guardrails": ["safety", "filter", "block"],
    "prompt": ["instruction", "instructions"],
    "prompts": ["instruction", "instructions"],
    "retrieval": ["search", "lookup", "similarity"],
    "tokenisation": ["token", "tokens", "subword"],
    "tokens": ["token", "tokenisation", "vocabulary"],
    "token": ["tokens", "tokenisation", "vocabulary"],
    "probability": ["likelihood", "chance", "distribution"],
    "neural": ["network", "perceptron", "weights"],
    "transformer": ["attention", "architecture"],
    "attention": ["transformer", "mechanism"],
    "deployment": ["hosting", "production", "release"],
    "streamlit": ["frontend", "interface", "web"],
    "frontend": ["interface", "streamlit", "web"],
    "evaluation": ["metrics", "benchmark", "dataset"],
    "red": ["adversarial", "attack"],
    "teaming": ["adversarial", "attack"],
    "api": ["endpoint", "request", "server"],
    "weather": ["forecast", "climate"],
    "pizza": ["food", "dish"],
    "nairobi": ["kenya", "city"],
    "kenya": ["nairobi", "africa"],
}


def stem(word: str) -> str:
    """A deliberately small stemmer.

    It removes a plural ending so that "embeddings" and "embedding" collapse
    to the same token, and it turns a trailing "ies" into "y" so that
    "queries" becomes "query". It does not try to be a general-purpose
    Porter stemmer, and it leaves words such as "status" alone.
    """
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if (
        len(word) > 3
        and word.endswith("s")
        and not word.endswith("ss")
        and not word.endswith("us")
    ):
        return word[:-1]
    return word


def tokenise(text: str) -> List[str]:
    """Lower-case, stemmed word tokens with stop words removed."""
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return [
        stem(word)
        for word in words
        if word not in STOP_WORDS and len(word) > 1
    ]


def expand(token: str) -> List[str]:
    """Return the token plus any synonyms it stands for."""
    extra = SYNONYMS.get(token)
    if not extra:
        return [token]
    return [token] + list(extra)
