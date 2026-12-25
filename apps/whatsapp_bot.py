
"""Exercises 2 and 3: a WhatsApp bot for the digital twin.

The bot follows the structure the course teaches:

* a Flask webhook receives the message;
* every phone number gets its own conversation, so two people never share a
  history;
* the twin answers with retrieval and guardrails;
* rate limiting and friendly errors keep the bot healthy.

The Flask and Twilio imports happen inside the webhook function, so the
module can be imported and tested without those packages installed and
without a Twilio account. The tests in the course notebook call
build_reply directly.

Run it locally with:

    pip install flask twilio
    python apps/whatsapp_bot.py
"""

import os
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path

ROOT = next(
    (
        parent
        for parent in Path(__file__).resolve().parents
        if (parent / "src" / "llm_twin").is_dir()
    ),
    None,
)
if ROOT is not None:
    sys.path.insert(0, str(ROOT / "src"))

from llm_twin import InputGuardrail, OutputGuardrail, RAGPipeline, default_knowledge_base
from llm_twin.providers import get_client

#: How many messages one phone number may send per minute.
MESSAGES_PER_MINUTE = 10

#: How long a conversation is kept before it is forgotten.
SESSION_TTL_MINUTES = 30


class SessionStore:
    """Keep one conversation per phone number, with a time to live."""

    def __init__(self, ttl_minutes: int = SESSION_TTL_MINUTES):
        self.ttl_minutes = ttl_minutes
        self._sessions = {}

    def get(self, phone_number: str) -> dict:
        """Return the session for a number, creating it when needed."""
        now = datetime.now()
        session = self._sessions.get(phone_number)
        if session is None or now - session["last_active"] > timedelta(
            minutes=self.ttl_minutes
        ):
            session = {"messages": [], "created_at": now, "last_active": now}
            self._sessions[phone_number] = session
        session["last_active"] = now
        return session

    def add(self, phone_number: str, role: str, content: str) -> None:
        """Append one message to a conversation."""
        self.get(phone_number)["messages"].append(
            {"role": role, "content": content, "time": datetime.now()}
        )

    def history(self, phone_number: str) -> list:
        """The messages of one conversation."""
        return list(self.get(phone_number)["messages"])

    def clear(self, phone_number: str) -> None:
        """Forget one conversation."""
        self._sessions.pop(phone_number, None)

    def count(self) -> int:
        """How many conversations are open."""
        return len(self._sessions)


class RateLimiter:
    """Allow a limited number of messages per phone number per window."""

    def __init__(self, limit: int = MESSAGES_PER_MINUTE, window_seconds: int = 60):
        self.limit = limit
        self.window_seconds = window_seconds
        self._stamps = defaultdict(deque)

    def allow(self, phone_number: str, now=None) -> bool:
        """Record a message and report whether it is inside the limit."""
        stamp = datetime.now() if now is None else now
        queue = self._stamps[phone_number]
        while queue and (stamp - queue[0]).total_seconds() > self.window_seconds:
            queue.popleft()
        if len(queue) >= self.limit:
            return False
        queue.append(stamp)
        return True


def build_pipeline() -> RAGPipeline:
    """Build the retrieval pipeline over the course knowledge base."""
    client = get_client()
    pipeline = RAGPipeline(client=client)
    facts = default_knowledge_base().facts
    pipeline.add_documents(
        [fact.text for fact in facts],
        [fact.topic for fact in facts],
    )
    return pipeline


PIPELINE = build_pipeline()
INPUT_GUARD = InputGuardrail(blocked_topics=["illegal"], allow_pii=True)
OUTPUT_GUARD = OutputGuardrail()
SESSIONS = SessionStore()
LIMITER = RateLimiter()

GREETINGS = {"hi", "hello", "hey", "mambo", "habari"}


def build_reply(body: str, sender: str = "unknown") -> str:
    """Answer one incoming message. This is the whole bot, without the web."""
    body = (body or "").strip()
    if not body:
        return "I did not catch that. Send me a message and I will answer it."

    if body.lower() in GREETINGS:
        return "Hello! Ask me anything about the course material."

    if not LIMITER.allow(sender):
        return "That is a lot of messages at once. Give me a minute and try again."

    guard = INPUT_GUARD.check(body)
    if not guard.allowed:
        SESSIONS.add(sender, "user", body)
        return "I cannot work with that request. Please rephrase."

    SESSIONS.add(sender, "user", body)
    answer = PIPELINE.ask(body).answer

    check = OUTPUT_GUARD.check(answer)
    if not check.allowed:
        return "I cannot return that answer right now. Please try a different question."

    reply = check.sanitized or answer
    SESSIONS.add(sender, "assistant", reply)
    return reply


def create_app():
    """Build the Flask application that receives the webhook."""
    from flask import Flask, request
    from twilio.twiml.messaging_response import MessagingResponse

    app = Flask(__name__)

    @app.route("/webhook", methods=["POST"])
    def webhook():
        """Handle one incoming WhatsApp message."""
        body = request.values.get("Body", "")
        sender = request.values.get("From", "unknown")
        reply = build_reply(body, sender)
        response = MessagingResponse()
        response.message(reply)
        return str(response)

    @app.route("/health", methods=["GET"])
    def health():
        """A simple health check for the hosting platform."""
        return {"status": "ok", "sessions": SESSIONS.count()}

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
