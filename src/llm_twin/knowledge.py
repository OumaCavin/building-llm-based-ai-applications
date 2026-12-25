"""A small, curated knowledge base used by the offline engine.

The offline engine is deliberately not a language model. It answers by
retrieving the statements in this module that match the question and by
adapting the shape of that answer to the style the prompt asks for. Every
answer it produces is therefore reproducible, explainable and safe to show in
a repository that anyone can read.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Sequence, Tuple

from .text import STOP_WORDS, tokenise  # noqa: F401  (re-exported)



@dataclass(frozen=True)
class Fact:
    """One retrievable statement plus the words that signal it."""

    topic: str
    text: str
    keywords: Tuple[str, ...] = field(default_factory=tuple)

    def all_terms(self) -> List[str]:
        """Topic, keywords and the words of the statement itself."""
        words = tokenise(self.text)
        return [self.topic] + list(self.keywords) + words




def _fact(topic: str, text: str, *keywords: str) -> Fact:
    return Fact(topic=topic, text=text, keywords=keywords)


#: The statements the offline engine can draw on.
KB_FACTS: Tuple[Fact, ...] = (
    _fact(
        "probability",
        "A probability is a number between 0 and 1 that describes how likely an "
        "event is, computed as the count of favourable outcomes divided by the "
        "total number of equally likely outcomes.",
        "likelihood", "chance", "distribution",
    ),
    _fact(
        "conditional probability",
        "Conditional probability asks what happens next given the current state: "
        "P(next given current) counts how often one activity follows another and "
        "divides by how often the current activity appears.",
        "markov", "transition", "context", "predict",
    ),
    _fact(
        "neural network",
        "A neural network learns by adjusting weights so that its output matches "
        "the expected answer; training repeats a forward pass, a loss calculation "
        "and a weight update until the error stops falling.",
        "perceptron", "weights", "training", "loss",
    ),
    _fact(
        "greeting",
        "Hello. It is good to meet you, and I am ready to help.",
        "hello", "hi", "greeting", "welcome",
    ),
    _fact(
        "capital of france",
        "Paris is the capital of France.",
        "paris", "france", "capital",
    ),
    _fact(
        "nairobi",
        "Nairobi is the capital city of Kenya.",
        "nairobi", "kenya", "capital",
    ),
    _fact(
        "arithmetic",
        "Two plus two is four, and two plus three is five.",
        "plus", "add", "sum", "arithmetic", "maths",
    ),
    _fact(
        "python",
        "Python is a programming language known for readable syntax and a "
        "large standard library.",
        "python", "language", "code", "programming",
    ),
    _fact(
        "digital twin",
        "A digital twin is a live virtual model of a physical or human subject that "
        "predicts behaviour, understands language and learns from interactions.",
        "twin", "simulation", "profile", "persona",
    ),
    _fact(
        "tokenisation",
        "Tokenisation splits text into the units a model actually reads, usually "
        "sub-words, so that common words cost one token and rare words cost "
        "several.",
        "tokens", "vocabulary", "subword", "bpe",
    ),
    _fact(
        "embedding",
        "An embedding is a list of numbers that places text with similar meaning "
        "close together in space, so distance can stand in for meaning.",
        "vector", "meaning", "similarity", "cosine",
    ),
    _fact(
        "context window",
        "The context window is the number of tokens a model can hold at once; once "
        "the conversation exceeds it the oldest turns are dropped or summarised.",
        "tokens", "memory", "limit", "conversation",
    ),
    _fact(
        "prompting",
        "Prompting is the practice of giving a model enough instruction, context "
        "and examples that it produces the answer you wanted.",
        "instructions", "zero-shot", "few-shot", "chain of thought",
    ),
    _fact(
        "zero-shot prompting",
        "Zero-shot prompting asks a model a task with no worked example, relying "
        "on what the model already learned during training.",
        "no example", "instruction",
    ),
    _fact(
        "few-shot prompting",
        "Few-shot prompting supplies a handful of input-output examples so the "
        "model can copy the pattern, including the format of the answer.",
        "examples", "pattern", "demonstration",
    ),
    _fact(
        "chain of thought",
        "Chain of thought prompting asks the model to reason in visible steps "
        "before the final answer, which improves accuracy on multi-step problems.",
        "reasoning", "steps", "think",
    ),
    _fact(
        "system instruction",
        "A system instruction sets the role, knowledge, constraints and tone that "
        "apply to every turn of a conversation.",
        "role", "constraints", "tone",
    ),
    _fact(
        "text processing",
        "Text processing turns messy raw text into predictable form by cleaning, "
        "normalising, splitting and removing anything that carries no signal.",
        "cleaning", "regex", "normalising", "chunking",
    ),
    _fact(
        "chunking",
        "Chunking splits a long document into pieces small enough to embed and "
        "large enough to stay meaningful, usually with an overlap so a sentence "
        "is never cut in half.",
        "split", "overlap", "segments",
    ),
    _fact(
        "retrieval",
        "Retrieval finds the passages in a corpus that best match a question, by "
        "comparing the embedding of the question with the embedding of every "
        "stored chunk.",
        "search", "similarity", "top-k", "vector store",
    ),
    _fact(
        "rag",
        "Retrieval-augmented generation fetches relevant passages at question time "
        "and puts them in the prompt, so the answer is grounded in your own data "
        "instead of the model's memory.",
        "grounded", "citations", "retrieval augmented generation",
    ),
    _fact(
        "tool use",
        "Tool use lets a model call a function that does something outside the "
        "conversation, such as reading a file or calling an API, then feed the "
        "result back into its reasoning.",
        "function calling", "tools", "agent", "schema",
    ),
    _fact(
        "agent",
        "An agent is a loop that lets a model choose tools, observe their results "
        "and keep going until the task is finished or a step budget runs out.",
        "loop", "planning", "observation", "orchestration",
    ),
    _fact(
        "evaluation",
        "Evaluation measures an agent against a fixed set of questions so that a "
        "change can be judged against a number instead of an impression.",
        "metrics", "dataset", "benchmark", "test set",
    ),
    _fact(
        "guardrails",
        "Guardrails inspect what goes into and what comes out of a model, "
        "blocking prompt injection, redacting personal data and refusing "
        "requests that fall outside the allowed scope.",
        "safety", "injection", "redaction", "filter",
    ),
    _fact(
        "red teaming",
        "Red teaming probes a system with hostile, unusual and out-of-scope inputs "
        "to find failures before a user finds them.",
        "adversarial", "attack", "jailbreak", "penetration",
    ),
    _fact(
        "frontend",
        "A front end for an LLM application is an ordinary web page or streamlit "
        "script that collects a question, calls your code and shows the answer.",
        "ui", "streamlit", "web app", "interface",
    ),
    _fact(
        "deployment",
        "Deployment means hosting the application where other people can reach "
        "it, with secrets kept in environment variables and the code kept in "
        "source control.",
        "hosting", "container", "environment variables", "production",
    ),
    _fact(
        "continuous delivery",
        "Continuous delivery rebuilds and redeploys the application every time a "
        "change is merged, so the running service always matches the repository.",
        "ci", "pipeline", "automated", "release",
    ),
    _fact(
        "storytelling",
        "Storytelling for a technical product means naming the problem, showing "
        "the tension, demonstrating the product and ending with the ask.",
        "pitch", "demo", "narrative", "audience",
    ),
    _fact(
        "creative writing",
        "A good short name is easy to say, easy to remember and connected to "
        "what the team is about.",
        "name", "suggest", "creative", "team", "brand",
    ),
    _fact(
        "branding",
        "A brand name should say what the thing is and still sound good said "
        "out loud to a stranger.",
        "brand", "name", "logo", "team", "identity",
    ),
    _fact(
        "audience",
        "An audience is who the message is for, and the same idea lands "
        "differently with a team, a customer or a regulator.",
        "audience", "customer", "stakeholder", "team",
    ),
    _fact(
        "football",
        "Football is played by two teams of eleven players on a pitch, and "
        "training usually mixes drills with small-sided matches.",
        "football", "soccer", "team", "training", "pitch",
    ),
    _fact(
        "planning",
        "A plan needs a start time, one main activity and something to eat, "
        "with room to rest between them.",
        "plan", "schedule", "weekend", "agenda",
    ),
    _fact(
        "temperature",
        "A low temperature makes a model take the safest continuation every "
        "time, and a high temperature lets it reach further from the most "
        "likely answer.",
        "temperature", "randomness", "sampling", "variety",
    ),
    _fact(
        "messaging",
        "Messaging platforms are where people already are, so a useful assistant "
        "often meets them in a chat window rather than a dashboard.",
        "whatsapp", "chat", "mobile", "conversation",
    ),
)


class KnowledgeBase:
    """Retrieval over :data:"KB_FACTS" using keyword overlap."""

    def __init__(self, facts: Sequence[Fact] = KB_FACTS) -> None:
        self.facts: Tuple[Fact, ...] = tuple(facts)

    def search(self, query: str, limit: int = 3) -> List[Fact]:
        """Return up to limit facts that best match query.

        Facts are ranked by how many distinct query terms they contain. Ties
        keep the original ordering, so the result is fully deterministic.
        """
        terms = set(tokenise(query))
        if not terms:
            return list(self.facts[:limit])

        scored = []
        for index, fact in enumerate(self.facts):
            haystack = set(fact.all_terms())
            overlap = terms & haystack
            if not overlap:
                continue
            # Reward a match on the topic or an explicit keyword more than a
            # match that only happens to appear in the sentence body.
            weighted = 0.0
            for term in overlap:
                if term == fact.topic:
                    weighted += 2.0
                elif term in fact.keywords:
                    weighted += 1.5
                else:
                    weighted += 1.0
            scored.append((-weighted, index, fact))

        scored.sort(key=lambda item: (item[0], item[1]))
        return [fact for _, _, fact in scored[:limit]]


def default_knowledge_base() -> KnowledgeBase:
    """Return a knowledge base backed by :data:"KB_FACTS"."""
    return KnowledgeBase(KB_FACTS)
