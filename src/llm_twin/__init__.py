"""Shared building blocks for the Building LLM-based AI Applications course.

The package gives every notebook in this repository the same foundation:

* a deterministic, offline language engine so notebooks run without an API key;
* live adapters for Groq and OpenAI that switch on automatically when the
  matching environment variable is present;
* the retrieval, agent, evaluation, guardrail and red-team pieces the later
  modules build on.

Everything is written for Python 3.9+ and depends only on the standard
library plus NumPy.
"""

from .calculator import calculate, evaluate_arithmetic, extract_arithmetic
from .config import Settings, load_settings
from .knowledge import KnowledgeBase, KB_FACTS, default_knowledge_base
from .providers import (
    ChatClient,
    GroqClient,
    OfflineClient,
    OpenAIClient,
    build_client,
    get_client,
)
from .embeddings import Embedder, embed_text, embed_texts
from .vectorstore import InMemoryVectorStore
from .chunking import RecursiveCharacterTextSplitter
from .rag import RAGPipeline, RAGAnswer
from .agent import Agent, AgentResult, Tool, ToolRegistry
from .evaluation import EvalCase, EvalSuite, EvalResult, evaluate
from .guardrails import GuardrailResult, InputGuardrail, OutputGuardrail
from .redteam import RedTeam, ADVERSARIAL_TEMPLATES
from .twins import DigitalTwin, ACTIVITY_LABELS

__version__ = "1.0.0"

__all__ = [
    "calculate",
    "evaluate_arithmetic",
    "extract_arithmetic",
    "Settings",
    "load_settings",
    "KnowledgeBase",
    "KB_FACTS",
    "default_knowledge_base",
    "ChatClient",
    "GroqClient",
    "OfflineClient",
    "OpenAIClient",
    "build_client",
    "get_client",
    "Embedder",
    "embed_text",
    "embed_texts",
    "InMemoryVectorStore",
    "RecursiveCharacterTextSplitter",
    "RAGPipeline",
    "RAGAnswer",
    "Agent",
    "AgentResult",
    "Tool",
    "ToolRegistry",
    "EvalCase",
    "EvalSuite",
    "EvalResult",
    "evaluate",
    "GuardrailResult",
    "InputGuardrail",
    "OutputGuardrail",
    "RedTeam",
    "ADVERSARIAL_TEMPLATES",
    "DigitalTwin",
    "ACTIVITY_LABELS",
]
