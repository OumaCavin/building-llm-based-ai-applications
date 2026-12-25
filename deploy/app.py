"""The Hugging Face Space entry point for the digital twin.

Everything from the first three weeks is wired into one Streamlit app:

* retrieval over the course knowledge base (Week 2, RAG);
* an agent that can call a tool (Week 3, tool use);
* guardrails on the way in and on the way out (Week 3, safety);
* a profile in the sidebar, conversation history, a settings panel and a
  statistics panel.

Run it with:

    streamlit run app.py

On a Space, copy the src/llm_twin package next to this file so the
import above finds it.
"""

import ast
import operator
import sys
from datetime import datetime
from pathlib import Path

import streamlit as st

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

from llm_twin import (
    Agent,
    InputGuardrail,
    OutputGuardrail,
    RAGPipeline,
    Tool,
    ToolRegistry,
    default_knowledge_base,
)
from llm_twin.providers import get_client

st.set_page_config(page_title="Digital Twin", layout="wide")

#: Arithmetic operators the calculator tool is allowed to use.
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_arithmetic(expression: str) -> float:
    """Evaluate an arithmetic expression, allowing numbers and nothing else.

    Tool arguments come from a model, so they are treated as untrusted input
    and never handed to eval.
    """
    tree = ast.parse(str(expression).strip(), mode="eval")

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](walk(node.operand))
        raise ValueError("Only arithmetic on numbers is allowed.")

    return walk(tree)


@st.cache_resource
def build_twin():
    """Build the retrieval pipeline and the agent once, then reuse them."""
    client = get_client()

    pipeline = RAGPipeline(client=client)
    facts = default_knowledge_base().facts
    pipeline.add_documents(
        [fact.text for fact in facts],
        [fact.topic for fact in facts],
    )

    registry = ToolRegistry()
    registry.register(
        Tool(
            name="calculator",
            description="Calculate an arithmetic expression such as 12 * 8",
            parameters={
                "type": "object",
                "properties": {"expression": {"type": "string"}},
            },
            func=lambda expression="": str(safe_arithmetic(expression)),
        )
    )

    return pipeline, Agent(client=client, registry=registry)


PIPELINE, AGENT = build_twin()
INPUT_GUARD = InputGuardrail(blocked_topics=["illegal"], allow_pii=True)
OUTPUT_GUARD = OutputGuardrail()


def answer(message: str) -> str:
    """Answer one message using retrieval, and tools when they help."""
    guard = INPUT_GUARD.check(message)
    if not guard.allowed:
        return "I cannot work with that request. Please rephrase."

    if st.session_state.get("use_tools", True):
        result = AGENT.run(message)
        if result.tool_calls:
            return result.answer

    return PIPELINE.ask(message).answer


if "messages" not in st.session_state:
    st.session_state.messages = []
if "blocked" not in st.session_state:
    st.session_state.blocked = 0

with st.sidebar:
    st.header("Profile")
    st.session_state["user_name"] = st.text_input(
        "Your name", value=st.session_state.get("user_name", "Cavin")
    )

    st.header("Settings")
    st.session_state["temperature"] = st.slider("Temperature", 0.0, 1.0, 0.2)
    st.session_state["use_tools"] = st.checkbox("Let the twin call tools", value=True)

    st.header("Statistics")
    st.metric("Messages", len(st.session_state.messages))
    st.metric("Blocked inputs", st.session_state.blocked)

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

st.title("Digital Twin")
st.caption("Ask about the course material, or ask the twin to do some maths.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        st.caption(message["timestamp"].strftime("%H:%M:%S"))

prompt = st.chat_input("Type your message...")
if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt, "timestamp": datetime.now()}
    )
    with st.chat_message("user"):
        st.write(prompt)

    try:
        with st.spinner("Thinking..."):
            reply = answer(prompt)
    except Exception as error:  # keep the app alive when a tool misbehaves
        reply = "Something went wrong while I was answering: %s" % error
        st.session_state.blocked += 1

    check = OUTPUT_GUARD.check(reply)
    if not check.allowed:
        reply = "I cannot return that answer. Please rephrase."
        st.session_state.blocked += 1
    elif check.sanitized:
        reply = check.sanitized

    st.session_state.messages.append(
        {"role": "assistant", "content": reply, "timestamp": datetime.now()}
    )
    with st.chat_message("assistant"):
        st.write(reply)
