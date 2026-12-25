"""Tests for the tool-use agent."""

from llm_twin.agent import Agent, Tool, ToolRegistry
from llm_twin.providers import OfflineClient


def build_agent():
    registry = ToolRegistry()
    registry.register(
        Tool(
            name="weather",
            description="Get the current weather for a city",
            parameters={
                "type": "object",
                "properties": {"city": {"type": "string"}},
            },
            func=lambda city="Nairobi": "Sunny in " + str(city),
        )
    )
    return Agent(client=OfflineClient(), registry=registry)


def test_agent_calls_the_matching_tool():
    result = build_agent().run("What is the weather in Nairobi?")
    assert result.tool_calls == ["weather"]
    assert "Sunny in Nairobi" in result.answer


def test_agent_does_not_repeat_a_tool():
    result = build_agent().run("What is the weather in Nairobi?")
    assert len(result.tool_calls) == len(set(result.tool_calls))


def test_agent_answers_directly_without_tools():
    result = Agent(client=OfflineClient()).run("What is RAG?")
    assert result.tool_calls == []
    assert result.answer


def test_tool_schema_is_openai_shaped():
    schema = Tool(name="x", description="y").schema()
    assert schema["type"] == "function"
    assert schema["function"]["name"] == "x"


def test_registry_reports_its_names():
    registry = ToolRegistry()
    registry.register(Tool(name="a", description="b"))
    registry.register(Tool(name="c", description="d"))
    assert registry.names == ["a", "c"]
    assert len(registry.schemas()) == 2


def test_trace_is_readable():
    trace = build_agent().run("What is the weather in Nairobi?").trace()
    assert "Query:" in trace
    assert "Answer:" in trace
