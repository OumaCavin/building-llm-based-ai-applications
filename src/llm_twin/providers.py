"""Chat clients: one deterministic offline engine plus live Groq and OpenAI adapters.

The five universal API components taught in Module 1 are visible in this
module:

1. base URL - the address of the model server;
2. API key - proof that the caller is allowed to use it;
3. authorisation header - how the key travels with the request;
4. model string - which model should answer;
5. messages list - the conversation, oldest turn first.

The function build_client returns the right client for the environment, so a
notebook never has to care whether a key is present.
"""

from __future__ import annotations

import hashlib
import json
import random
import re
from typing import Any, Dict, List, Optional, Sequence

from .config import Settings, load_settings
from .knowledge import KnowledgeBase, default_knowledge_base
from .text import tokenise

#: The default Groq endpoint used by the course.
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

#: The default OpenAI endpoint used by the course.
OPENAI_BASE_URL = "https://api.openai.com/v1"


class ChatResponse:
    """The result of one chat call."""

    def __init__(
        self,
        content: str,
        model: str = "",
        provider: str = "offline",
        prompt_tokens: Optional[int] = None,
        completion_tokens: Optional[int] = None,
        total_tokens: Optional[int] = None,
        raw: Optional[Dict[str, Any]] = None,
    ) -> None:
        self.content = content
        self.model = model
        self.provider = provider
        self.prompt_tokens = prompt_tokens
        self.completion_tokens = completion_tokens
        self.total_tokens = total_tokens
        self.raw = raw

    def __str__(self) -> str:
        return self.content

    def __repr__(self) -> str:
        return (
            f"ChatResponse(provider={self.provider!r}, model={self.model!r}, "
            f"tokens={self.total_tokens})"
        )


class ChatClient:
    """Base class for every chat client in the course."""

    provider = "base"

    def __init__(self, model: str = "", temperature: float = 0.0) -> None:
        self.model = model
        self.temperature = temperature

    def chat(
        self,
        messages: Sequence[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        json_schema: Optional[Dict[str, Any]] = None,
    ) -> ChatResponse:
        raise NotImplementedError

    def complete(self, prompt: str, **kwargs: Any) -> ChatResponse:
        """Send a single user message and return the answer."""
        return self.chat([{"role": "user", "content": prompt}], **kwargs)


_EXAMPLE_MARKERS = re.compile(
    r"(?:^|\n)\s*(?:example|sample|input)\s*\d*\s*[:.\-]", re.IGNORECASE
)
_OUTPUT_MARKERS = re.compile(
    r"(?:^|\n)\s*(?:output|answer|response|result)s?\s*\d*\s*[:.\-]", re.IGNORECASE
)


class _Passage:
    """A retrieved passage treated the same way as a knowledge-base fact."""

    def __init__(self, text: str) -> None:
        self.text = text
        self.topic = "context"


class OfflineClient(ChatClient):
    """A deterministic stand-in for a hosted model.

    It is not a language model. It answers by retrieving statements from the
    bundled knowledge base and then shaping the answer to match the style the
    prompt asks for:

    * "step by step" produces visible reasoning steps;
    * "as JSON" produces a JSON object;
    * "list N" produces a numbered list;
    * a prompt that contains worked examples produces an answer in the shape
      of those examples.

    The same prompt always produces the same answer, which is what makes the
    notebooks verifiable.
    """

    provider = "offline"

    def __init__(
        self,
        model: str = "offline-deterministic",
        temperature: float = 0.0,
        knowledge_base: Optional[KnowledgeBase] = None,
    ) -> None:
        super().__init__(model=model, temperature=temperature)
        self.kb = knowledge_base or default_knowledge_base()
        # Counts the calls made with each prompt, so that a sampled answer
        # varies between calls the way a live model does while staying
        # reproducible for a given call order.
        self._call_counts: Dict[Any, int] = {}

    def chat(
        self,
        messages: Sequence[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        json_schema: Optional[Dict[str, Any]] = None,
    ) -> ChatResponse:
        system, conversation = self._split(messages)
        user_text = self._last_user(conversation)
        style = self._detect_style(user_text, system)

        recalled = self._recall_from_turns(conversation, user_text)
        if recalled:
            body = "Your name is %s." % recalled
            return ChatResponse(
                content=body,
                model=model or self.model,
                provider=self.provider,
                prompt_tokens=self._count(system) + sum(
                    self._count(message.get("content", "")) for message in conversation
                ),
                completion_tokens=self._count(body),
                total_tokens=self._count(system)
                + sum(
                    self._count(message.get("content", "")) for message in conversation
                )
                + self._count(body),
            )

        passages = self._extract_context(user_text)
        if passages:
            # A grounded prompt already carries its own evidence, so answer
            # from that instead of from the bundled knowledge base.
            body = self._compose(
                [_Passage(text) for text in passages], style, user_text
            )
        elif style == "few_shot":
            body = self._few_shot_answer(user_text)
        else:
            query = self._query_text(user_text, system)
            chosen_temperature = self.temperature if temperature is None else temperature
            facts = self.kb.search(query, limit=3)
            if style == "default" and chosen_temperature > 0:
                pool = self.kb.search(query, limit=5)
                facts = self._sample_facts(pool, user_text, chosen_temperature, 3)
            body = self._compose(facts, style, user_text, chosen_temperature)

        if json_schema is not None:
            body = self._as_json(body, json_schema)

        if max_tokens:
            body = self._truncate(body, max_tokens)

        prompt_tokens = self._count(system) + sum(
            self._count(message.get("content", "")) for message in conversation
        )
        completion_tokens = self._count(body)
        return ChatResponse(
            content=body,
            model=model or self.model,
            provider=self.provider,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
        )

    @staticmethod
    def _recall_from_turns(
        conversation: Sequence[Dict[str, str]], user_text: str
    ) -> Optional[str]:
        """Answer a direct question about something said earlier.

        The offline engine keeps no state of its own, so this works the way
        a real chat API does: the whole conversation is sent every time and
        the answer is read out of the earlier turns.
        """
        lowered = (user_text or "").lower()
        if "my name" not in lowered and "who am i" not in lowered:
            return None
        for message in reversed(list(conversation)):
            match = re.search(
                r"my name is ([A-Za-z][A-Za-z'-]{1,20})(?=\s|[.,!?]|$)",
                message.get("content", ""),
                re.IGNORECASE,
            )
            if match:
                return match.group(1).strip(" .")
        return None

    @staticmethod
    def _extract_context(user_text: str) -> List[str]:
        """Pull the evidence out of a grounded prompt.

        Two shapes are recognised: numbered passages such as "[1] ..." and
        bullets listed under a "Context:" or "Facts:" header.
        """
        passages: List[str] = []
        in_facts = False
        for line in (user_text or "").splitlines():
            numbered = re.match(r"^\s*\[(\d+)\]\s+(.*\S)\s*$", line)
            if numbered:
                passages.append(numbered.group(2))
                continue
            header = re.match(r"^\s*(?:context|facts|evidence)\s*:\s*$", line, re.I)
            if header:
                in_facts = True
                continue
            bullet = re.match(r"^\s*[-*]\s+(.*\S)\s*$", line)
            if bullet and in_facts:
                passages.append(bullet.group(1))
                continue
            if line.strip():
                in_facts = False
        return passages

    @staticmethod
    def _split(messages: Sequence[Dict[str, str]]):
        system_parts = [
            m.get("content", "") for m in messages if m.get("role") == "system"
        ]
        rest = [m for m in messages if m.get("role") != "system"]
        return "\n".join(system_parts), rest

    @staticmethod
    def _last_user(conversation: Sequence[Dict[str, str]]) -> str:
        for message in reversed(conversation):
            if message.get("role") == "user":
                return message.get("content", "")
        if conversation:
            return conversation[-1].get("content", "")
        return ""

    @staticmethod
    def _query_text(user_text: str, system: str) -> str:
        """The retrieval query drops any few-shot block from the prompt."""
        text = user_text
        marker = re.search(r"(^|\n)\s*now\s*[:.\-]", text, re.IGNORECASE)
        if marker:
            text = text[marker.end():]
        return (text + " " + system).strip()

    @staticmethod
    def _detect_style(user_text: str, system: str) -> str:
        blob = (user_text + " " + system).lower()
        if re.search(r"\bjson\b", blob):
            return "json"
        if re.search(r"step[- ]by[- ]step|let'?s think|reason", blob):
            return "chain_of_thought"
        if _EXAMPLE_MARKERS.search(user_text) and _OUTPUT_MARKERS.search(user_text):
            return "few_shot"
        if re.search(
            r"\b(list|top|bottom)\s*\d+|\d+\s+(items|points|ways|reasons)", blob
        ):
            return "numbered"
        return "default"

    def _compose(
        self, facts: List[Any], style: str, user_text: str, temperature: float = 0.0
    ) -> str:
        if not facts:
            return (
                "No statement in the local knowledge base matches that question. "
                "Add the fact to llm_twin.knowledge.KB_FACTS, or set a provider "
                "key so a hosted model can answer instead."
            )

        if style == "chain_of_thought":
            lines = ["Step 1 - understand the question:", "  " + user_text.strip()]
            lines.append("Step 2 - find the statements that bear on it:")
            for fact in facts:
                lines.append("  - " + fact.text)
            lines.append("Step 3 - combine them into an answer:")
            lines.append("  " + " ".join(fact.text for fact in facts))
            return "\n".join(lines)

        if style == "numbered":
            count = self._requested_count(user_text)
            chosen = facts[:count]
            header = "%d point(s) that answer the question:" % len(chosen)
            body = "\n".join(
                "%d. %s" % (index, fact.text)
                for index, fact in enumerate(chosen, start=1)
            )
            return header + "\n" + body

        if style == "json":
            keys = self._requested_keys(user_text) or ["answer"]
            payload: Dict[str, Any] = {}
            for index, name in enumerate(keys):
                if index == 0:
                    payload[name] = facts[0].text
                elif len(facts) > 1:
                    payload[name] = " ".join(fact.text for fact in facts[1:])
                else:
                    payload[name] = facts[0].text
            return json.dumps(payload, indent=2, ensure_ascii=False)

        return " ".join(fact.text for fact in facts)

    def _sample_facts(
        self, facts: List[Any], user_text: str, temperature: float, count: int
    ) -> List[Any]:
        """Pick facts with a seeded, temperature weighted draw.

        At temperature 0 the top facts are always taken, which is what greedy
        decoding does. Above 0 the draw reaches further down the list, and
        the seed carries the call index so that repeated calls with the same
        prompt differ, the way repeated samples from a live model differ.
        Re-running the same sequence of calls reproduces the same answers.
        """
        if not facts or temperature <= 0:
            return facts[:count]

        rng = random.Random(self._seed(user_text, temperature))
        # Rank weighted: the best fact still has the highest chance.
        weights = [1.0 / (index + 1) for index in range(len(facts))]
        chosen = []
        pool = list(facts)
        pool_weights = list(weights)
        for _ in range(min(count, len(pool))):
            picked = rng.choices(range(len(pool)), weights=pool_weights, k=1)[0]
            chosen.append(pool.pop(picked))
            pool_weights.pop(picked)
        return chosen

    def _seed(self, user_text: str, temperature: float) -> int:
        """The seed for one sampled answer."""
        key = (user_text, round(float(temperature), 4))
        index = self._call_counts.get(key, 0)
        self._call_counts[key] = index + 1
        digest = hashlib.blake2b(
            (user_text + "|" + repr(key[1]) + "|" + str(index)).encode("utf-8"),
            digest_size=8,
        ).hexdigest()
        return int(digest, 16)

    @staticmethod
    def _requested_keys(user_text: str) -> List[str]:
        """Read the key names out of a prompt that asks for JSON."""
        keys: List[str] = []
        for candidate in re.findall(r"['\"]([A-Za-z_][A-Za-z0-9_]*)['\"]", user_text):
            if candidate not in keys:
                keys.append(candidate)
        return keys

    @staticmethod
    def _requested_count(user_text: str) -> int:
        match = re.search(
            r"(?:top|bottom|first)?\s*(\d+)\s+"
            r"(?:items|points|ways|reasons|steps|things|bullets|examples)",
            user_text.lower(),
        )
        if match:
            return max(1, min(int(match.group(1)), 5))
        return 3

    def _few_shot_answer(self, user_text: str) -> str:
        """Mirror the shape of the worked examples in the prompt."""
        blocks = re.split(
            r"(?=\n\s*(?:example|sample|input)\s*\d*)",
            user_text,
            flags=re.IGNORECASE,
        )
        template = None
        for block in blocks:
            if _OUTPUT_MARKERS.search(block):
                template = block
                break
        if template is None:
            facts = self.kb.search(self._query_text(user_text, ""), 3)
            return self._compose(facts, "default", user_text)

        parts = _OUTPUT_MARKERS.split(template, maxsplit=1)
        if len(parts) < 2:
            facts = self.kb.search(self._query_text(user_text, ""), 3)
            return self._compose(facts, "default", user_text)

        shape = parts[1].strip()
        facts = self.kb.search(self._query_text(user_text, ""), limit=2)
        topic = facts[0].topic if facts else "answer"
        filled = shape.replace("{topic}", topic).replace(
            "{answer}", facts[0].text if facts else topic
        )

        # A JSON shape with a "next" field is a prediction, so fill it from
        # the activity model rather than repeating the example.
        stripped = filled.strip()
        if stripped.startswith("{"):
            try:
                payload = json.loads(stripped)
            except ValueError:
                payload = None
            if isinstance(payload, dict) and "next" in payload:
                from .twins import predict_next_activity

                label, confidence = predict_next_activity(user_text)
                payload["next"] = label
                if "confidence" in payload:
                    payload["confidence"] = round(confidence, 2)
                return json.dumps(payload)
        return filled

    @staticmethod
    def _as_json(body: str, schema: Dict[str, Any]) -> str:
        fields = list(schema.get("properties", {}).keys()) or ["answer"]
        payload: Dict[str, Any] = {}
        for name in fields:
            payload[name] = body.strip()
        return json.dumps(payload, indent=2, ensure_ascii=False)

    @staticmethod
    def _truncate(text: str, max_tokens: int) -> str:
        words = text.split()
        if len(words) <= max_tokens:
            return text
        return " ".join(words[:max_tokens])

    @staticmethod
    def _count(text: str) -> int:
        return len(text.split()) if text.strip() else 0


class _HTTPChatClient(ChatClient):
    """Shared plumbing for the OpenAI-compatible live endpoints."""

    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        temperature: float = 0.0,
        timeout: float = 60.0,
    ) -> None:
        super().__init__(model=model, temperature=temperature)
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _headers(self) -> Dict[str, str]:
        return {
            "Authorization": "Bearer " + self.api_key,
            "Content-Type": "application/json",
        }

    def _payload(
        self,
        messages: Sequence[Dict[str, str]],
        model: Optional[str],
        temperature: Optional[float],
        max_tokens: Optional[int],
        json_schema: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "model": model or self.model,
            "messages": list(messages),
            "temperature": self.temperature if temperature is None else temperature,
        }
        if max_tokens:
            payload["max_tokens"] = max_tokens
        if json_schema:
            payload["response_format"] = {"type": "json_object"}
        return payload

    def _parse(self, data: Dict[str, Any]) -> ChatResponse:
        choices = data.get("choices") or [{}]
        message = choices[0].get("message") or {}
        usage = data.get("usage") or {}
        return ChatResponse(
            content=message.get("content", ""),
            model=data.get("model", self.model),
            provider=self.provider,
            prompt_tokens=usage.get("prompt_tokens"),
            completion_tokens=usage.get("completion_tokens"),
            total_tokens=usage.get("total_tokens"),
            raw=data,
        )

    def chat(
        self,
        messages: Sequence[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        json_schema: Optional[Dict[str, Any]] = None,
    ) -> ChatResponse:
        import requests

        payload = self._payload(messages, model, temperature, max_tokens, json_schema)
        response = requests.post(
            self.base_url + "/chat/completions",
            headers=self._headers(),
            json=payload,
            timeout=self.timeout,
        )
        response.raise_for_status()
        return self._parse(response.json())


class GroqClient(_HTTPChatClient):
    """Live client for Groq's OpenAI-compatible endpoint."""

    provider = "groq"

    def __init__(
        self,
        api_key: str,
        base_url: str = GROQ_BASE_URL,
        default_model: str = "llama-3.3-70b-versatile",
        temperature: float = 0.0,
    ) -> None:
        super().__init__(api_key, base_url, default_model, temperature)


class OpenAIClient(_HTTPChatClient):
    """Live client for the OpenAI chat completions endpoint."""

    provider = "openai"

    def __init__(
        self,
        api_key: str,
        base_url: str = OPENAI_BASE_URL,
        default_model: str = "gpt-4o-mini",
        temperature: float = 0.0,
    ) -> None:
        super().__init__(api_key, base_url, default_model, temperature)


def build_client(settings: Optional[Settings] = None) -> ChatClient:
    """Return the client that matches the current settings."""
    settings = settings or load_settings()
    if settings.provider == "groq" and settings.api_key:
        return GroqClient(
            api_key=settings.api_key,
            base_url=settings.base_url or GROQ_BASE_URL,
            default_model=settings.model,
            temperature=settings.temperature,
        )
    if settings.provider == "openai" and settings.api_key:
        return OpenAIClient(
            api_key=settings.api_key,
            base_url=settings.base_url or OPENAI_BASE_URL,
            default_model=settings.model,
            temperature=settings.temperature,
        )
    return OfflineClient(model=settings.model, temperature=settings.temperature)


def get_client(provider: Optional[str] = None, model: Optional[str] = None) -> ChatClient:
    """Build a client from the environment, optionally overriding the provider."""
    return build_client(load_settings(provider=provider, model=model))
