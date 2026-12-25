"""Runtime configuration read from the environment.

The course notebooks must run on a laptop with no API key and on CI with a
real key, so every key lookup goes through :func:"load_settings". A .env
file in the working directory is read when python-dotenv is installed.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

#: Provider used when no API key is configured.
DEFAULT_OFFLINE_MODEL = "offline-deterministic"

#: Default Groq model used across the course.
DEFAULT_GROQ_MODEL = "llama-3.3-70b-versatile"

#: Default OpenAI model used across the course.
DEFAULT_OPENAI_MODEL = "gpt-4o-mini"


def _load_dotenv() -> None:
    """Read a .env file if python-dotenv happens to be installed."""
    try:
        from dotenv import load_dotenv  # type: ignore
    except Exception:  # pragma: no cover - optional dependency
        return
    load_dotenv(Path.cwd() / ".env", override=False)


@dataclass
class Settings:
    """Resolved settings for one notebook run.

    Attributes
    ----------
    provider:
        "groq", "openai" or "offline".
    api_key:
        The key for the selected provider, or None in offline mode.
    model:
        Model identifier passed to the provider.
    temperature:
        Default sampling temperature. The offline engine is deterministic and
        ignores this value.
    """

    provider: str = "offline"
    api_key: Optional[str] = None
    model: str = DEFAULT_OFFLINE_MODEL
    temperature: float = 0.0
    groq_model: str = DEFAULT_GROQ_MODEL
    openai_model: str = DEFAULT_OPENAI_MODEL
    base_url: str = ""
    source: str = "default"

    @property
    def is_live(self) -> bool:
        """True when a real provider is configured."""
        return self.provider in ("groq", "openai") and bool(self.api_key)

    def describe(self) -> str:
        """One-line summary suitable for printing at the top of a notebook."""
        if self.is_live:
            return f"provider={self.provider} model={self.model} (live API)"
        return (
            "provider=offline model=offline-deterministic "
            "(set GROQ_API_KEY or OPENAI_API_KEY to use a live API)"
        )


def load_settings(
    provider: Optional[str] = None,
    model: Optional[str] = None,
    temperature: float = 0.0,
) -> Settings:
    """Resolve the provider to use.

    Resolution order for provider:

    1. the explicit provider argument;
    2. LLM_TWIN_PROVIDER from the environment;
    3. Groq when GROQ_API_KEY is set;
    4. OpenAI when OPENAI_API_KEY is set;
    5. the deterministic offline engine.
    """
    _load_dotenv()

    groq_key = os.environ.get("GROQ_API_KEY", "").strip()
    openai_key = os.environ.get("OPENAI_API_KEY", "").strip()

    chosen = (provider or os.environ.get("LLM_TWIN_PROVIDER", "") or "").strip().lower()
    if not chosen:
        if groq_key:
            chosen = "groq"
        elif openai_key:
            chosen = "openai"
        else:
            chosen = "offline"

    if chosen == "groq":
        return Settings(
            provider="groq",
            api_key=groq_key or None,
            model=model or os.environ.get("GROQ_MODEL") or DEFAULT_GROQ_MODEL,
            temperature=temperature,
            base_url=os.environ.get("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
            source="environment" if not provider else "argument",
        )

    if chosen == "openai":
        return Settings(
            provider="openai",
            api_key=openai_key or None,
            model=model or os.environ.get("OPENAI_MODEL") or DEFAULT_OPENAI_MODEL,
            temperature=temperature,
            base_url=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
            source="environment" if not provider else "argument",
        )

    return Settings(
        provider="offline",
        api_key=None,
        model=model or DEFAULT_OFFLINE_MODEL,
        temperature=temperature,
        source="fallback",
    )
