"""Tool use: the agent loop that lets a model act outside the conversation."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Sequence

from .providers import ChatClient, OfflineClient
from .text import tokenise


#: Matches a quoted string such as "Nairobi" or 'Nairobi'.
_QUOTE_CHARS = chr(34) + chr(39)
_QUOTED_PATTERN = (
    "[" + _QUOTE_CHARS + "]([^" + _QUOTE_CHARS + "]+)[" + _QUOTE_CHARS + "]"
)


@dataclass
class Tool:
    """One callable function the agent may use.

    Parameters
    ----------
    name:
        The name the model uses to call the tool.
    description:
        What the tool does. The planner matches the question against this
        text, so it should be specific.
    parameters:
        JSON-schema description of the arguments.
    func:
        The Python callable that does the work.
    """

    name: str
    description: str
    parameters: Dict[str, Any] = field(default_factory=dict)
    func: Optional[Callable[..., Any]] = None

    def schema(self) -> Dict[str, Any]:
        """The tool in the shape the OpenAI function-calling API expects."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters or {"type": "object", "properties": {}},
            },
        }

    def run(self, **kwargs: Any) -> str:
        """Execute the tool and return its result as text."""
        if self.func is None:
            return "Tool %s has no implementation attached." % self.name
        result = self.func(**kwargs)
        if isinstance(result, str):
            return result
        return json.dumps(result, default=str)


class ToolRegistry:
    """A named collection of tools."""

    def __init__(self, tools: Sequence[Tool] = ()) -> None:
        self._tools: Dict[str, Tool] = {}
        for tool in tools:
            self.register(tool)

    def register(self, tool: Tool) -> Tool:
        """Add a tool to the registry."""
        self._tools[tool.name] = tool
        return tool

    def tool(
        self, name: str, description: str, parameters: Optional[Dict[str, Any]] = None
    ) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        """Decorator form of register."""

        def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
            self.register(
                Tool(
                    name=name,
                    description=description,
                    parameters=parameters or {},
                    func=func,
                )
            )
            return func

        return decorator

    def get(self, name: str) -> Optional[Tool]:
        """Look up a tool by name."""
        return self._tools.get(name)

    @property
    def names(self) -> List[str]:
        """Names of every registered tool."""
        return list(self._tools.keys())

    def schemas(self) -> List[Dict[str, Any]]:
        """Every tool as an OpenAI-style function schema."""
        return [tool.schema() for tool in self._tools.values()]

    def __len__(self) -> int:
        return len(self._tools)


@dataclass
class Step:
    """One turn of the agent loop."""

    thought: str
    tool_call: Optional[str] = None
    arguments: Dict[str, Any] = field(default_factory=dict)
    observation: Optional[str] = None

    def describe(self) -> str:
        """A one-line description used in the printed trace."""
        if self.tool_call:
            return "%s -> %s(%s) => %s" % (
                self.thought,
                self.tool_call,
                ", ".join("%s=%r" % item for item in sorted(self.arguments.items())),
                (self.observation or "")[:80],
            )
        return self.thought


@dataclass
class AgentResult:
    """The outcome of one agent run."""

    query: str
    answer: str
    steps: List[Step] = field(default_factory=list)

    @property
    def tool_calls(self) -> List[str]:
        """Names of the tools the agent used."""
        return [step.tool_call for step in self.steps if step.tool_call]

    def trace(self) -> str:
        """A readable trace of the whole run."""
        lines = ["Query: " + self.query]
        for index, step in enumerate(self.steps, start=1):
            lines.append("Step %d: %s" % (index, step.describe()))
        lines.append("Answer: " + self.answer)
        return "\n".join(lines)


class Agent:
    """A loop that lets a model choose tools, observe results and continue.

    The offline planner is rule based: it scores each tool against the
    question using keyword overlap and calls the best match. The live planner
    asks the provider for a JSON tool call. Both follow the same loop, so the
    trace reads the same way.
    """

    def __init__(
        self,
        client: Optional[ChatClient] = None,
        registry: Optional[ToolRegistry] = None,
        max_steps: int = 4,
    ) -> None:
        self.client = client or OfflineClient()
        self.registry = registry or ToolRegistry()
        self.max_steps = max_steps

    def run(self, query: str, system: Optional[str] = None) -> AgentResult:
        """Run the agent loop until it answers or runs out of steps."""
        steps: List[Step] = []
        working_query = query
        used: List[str] = []

        for _ in range(self.max_steps):
            tool_name, arguments, thought = self._plan(working_query, system, used)
            if tool_name is None:
                answer = self.client.complete(
                    working_query,
                ).content
                steps.append(Step(thought=thought))
                return AgentResult(query=query, answer=answer, steps=steps)

            tool = self.registry.get(tool_name)
            if tool is None:
                steps.append(
                    Step(thought=thought, tool_call=tool_name, observation="unknown tool")
                )
                continue

            used.append(tool_name)
            observation = tool.run(**arguments)
            steps.append(
                Step(
                    thought=thought,
                    tool_call=tool_name,
                    arguments=arguments,
                    observation=observation,
                )
            )
            working_query = (
                "Question: " + query
                + "\nFacts:\n- "
                + observation.replace("\n", " ")
                + "\nAnswer the original question using that fact."
            )

        answer = self.client.complete(working_query).content
        return AgentResult(query=query, answer=answer, steps=steps)

    # -- planners ----------------------------------------------------------

    def _plan(
        self, query: str, system: Optional[str], used: Sequence[str] = ()
    ):
        """Return (tool_name, arguments, thought). tool_name None means answer now."""
        if not len(self.registry):
            return None, {}, "No tools are registered, so answer directly."

        if self.client.provider in ("groq", "openai"):
            return self._plan_live(query, system)
        return self._plan_offline(query, used)

    def _plan_offline(self, query: str, used: Sequence[str] = ()):
        terms = set(tokenise(query))
        best_name = None
        best_score = 0
        for name in self.registry.names:
            if name in used:
                continue
            tool = self.registry.get(name)
            if tool is None:
                continue
            haystack = set(tokenise(tool.name + " " + tool.description))
            score = len(terms & haystack)
            if score > best_score:
                best_score = score
                best_name = name

        if best_name is None:
            return None, {}, "No tool matches the question, so answer directly."

        tool = self.registry.get(best_name)
        arguments = self._fill_arguments(tool, query)
        thought = "The question needs %s." % best_name
        return best_name, arguments, thought

    @staticmethod
    def _fill_arguments(tool: Optional[Tool], query: str) -> Dict[str, Any]:
        """Fill a tool's declared arguments from the question where possible."""
        if tool is None:
            return {}
        properties = (tool.parameters or {}).get("properties", {})
        arguments: Dict[str, Any] = {}
        for name, spec in properties.items():
            spec_type = spec.get("type", "string")
            if spec_type == "number":
                numbers = re.findall(r"-?\d+(?:\.\d+)?", query)
                arguments[name] = float(numbers[0]) if numbers else 0.0
            elif spec_type == "integer":
                numbers = re.findall(r"-?\d+", query)
                arguments[name] = int(numbers[0]) if numbers else 0
            else:
                quoted = re.findall(_QUOTED_PATTERN, query)
                if quoted:
                    arguments[name] = quoted[0]
                else:
                    after = re.search(r"\bin ([A-Za-z][A-Za-z0-9 _-]+)", query)
                    arguments[name] = after.group(1).strip() if after else query
        return arguments

    def _plan_live(self, query: str, system: Optional[str]):
        catalog = "\n".join(
            "- %s: %s" % (name, self.registry.get(name).description)
            for name in self.registry.names
        )
        instruction = (
            "You may call one of these tools:\n"
            + catalog
            + "\n\nReply with JSON of the form "
            + '{"tool": "<name or none>", "arguments": {}, "thought": "..."}. '
            + "Use tool none when you can answer directly."
        )
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": instruction + "\n\nQuestion: " + query})

        response = self.client.chat(
            messages,
            json_schema={"properties": {"tool": {"type": "string"}}},
        )
        try:
            payload = json.loads(response.content)
        except (ValueError, TypeError):
            return None, {}, "The planner did not return valid JSON, so answer directly."

        name = payload.get("tool") or "none"
        if name == "none" or name not in self.registry.names:
            return None, {}, payload.get("thought", "Answer directly.")
        arguments = payload.get("arguments") or {}
        if not isinstance(arguments, dict):
            arguments = {}
        return name, arguments, payload.get("thought", "Call %s." % name)
