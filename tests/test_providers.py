"""Tests for the chat clients."""

import json

from llm_twin.providers import (
    GroqClient,
    OfflineClient,
    OpenAIClient,
    build_client,
    get_client,
)
from llm_twin.config import load_settings


def test_offline_client_is_the_default_without_keys():
    client = get_client()
    assert client.provider == "offline"


def test_offline_client_is_deterministic():
    client = OfflineClient()
    first = client.complete("What is RAG?").content
    second = client.complete("What is RAG?").content
    assert first == second
    assert "Retrieval-augmented generation" in first


def test_offline_client_numbers_a_list_request():
    client = OfflineClient()
    answer = client.complete("List 3 points about probability, embeddings and RAG").content
    lines = answer.splitlines()
    assert lines[0].startswith("3 point(s)")
    assert lines[1].startswith("1. ")
    assert lines[3].startswith("3. ")


def test_offline_client_produces_chain_of_thought():
    client = OfflineClient()
    answer = client.complete("Explain embeddings step by step").content
    assert "Step 1" in answer
    assert "Step 3" in answer


def test_offline_client_produces_json_when_asked():
    client = OfflineClient()
    answer = client.complete(
        "Answer as JSON: what is a digital twin?",
        json_schema={"properties": {"answer": {"type": "string"}}},
    ).content
    payload = json.loads(answer)
    assert "digital twin" in payload["answer"].lower()


def test_offline_client_uses_the_keys_named_in_the_prompt():
    client = OfflineClient()
    answer = client.complete(
        'Answer as JSON with the keys "summary" and "next_step". '
        "What is a digital twin?"
    ).content
    payload = json.loads(answer)
    assert sorted(payload) == ["next_step", "summary"]
    assert "digital twin" in payload["summary"].lower()


def test_offline_client_returns_prose_when_no_format_is_requested():
    client = OfflineClient()
    answer = client.complete("What is a digital twin?").content
    assert not answer.lstrip().startswith("{")


def test_offline_client_recalls_a_name_from_an_earlier_turn():
    client = OfflineClient()
    answer = client.chat(
        [
            {"role": "user", "content": "My name is Alex."},
            {"role": "assistant", "content": "Hello Alex!"},
            {"role": "user", "content": "What is my name?"},
        ]
    ).content
    assert "Alex" in answer


def test_offline_client_answers_a_general_question():
    answer = OfflineClient().complete("What is the capital of France?").content
    assert "Paris" in answer


def test_offline_client_answers_arithmetic_in_words():
    answer = OfflineClient().complete("What is two plus two?").content
    assert "four" in answer.lower()


def test_offline_client_is_stable_at_a_given_temperature():
    first = OfflineClient().complete("How do agents work?", temperature=1.2).content
    second = OfflineClient().complete("How do agents work?", temperature=1.2).content
    assert first == second


def test_offline_client_changes_with_temperature():
    client = OfflineClient()
    cold = client.complete("How do agents work?", temperature=0.0).content
    warm = client.complete("How do agents work?", temperature=1.4).content
    assert cold != warm


def test_offline_client_samples_differ_between_calls_above_zero():
    client = OfflineClient()
    prompt = "Suggest a name for a football team in Nairobi"
    answers = {
        client.complete(prompt, temperature=1.4).content for _ in range(4)
    }
    assert len(answers) > 1


def test_offline_client_is_greedy_at_zero_temperature():
    client = OfflineClient()
    prompt = "Suggest a name for a football team in Nairobi"
    first = client.complete(prompt, temperature=0.0).content
    second = client.complete(prompt, temperature=0.0).content
    assert first == second


def test_offline_client_fills_a_next_field_in_a_few_shot_shape():
    client = OfflineClient()
    answer = client.complete(
        "Examples:\n"
        "Input: Finished gym, lunch, coffee\n"
        'Output: {"next":"Work","confidence":0.82}\n'
        "Input: Dinner, watched TV\n"
        'Output: {"next":"Sleep","confidence":0.91}\n'
        "Now:\n"
        "Input: Finished work, had dinner, now\n"
        "Output:"
    ).content
    payload = json.loads(answer)
    assert "next" in payload
    assert payload["next"] in (
        "Sleep", "Work", "Exercise", "Social", "Leisure",
    )


def test_offline_client_recalls_only_the_name():
    client = OfflineClient()
    answer = client.chat(
        [
            {"role": "user", "content": "My name is Ama and I play football."},
            {"role": "user", "content": "What is my name?"},
        ]
    ).content
    assert "Ama" in answer
    assert "football" not in answer


def test_offline_client_answers_from_a_supplied_context():
    client = OfflineClient()
    prompt = (
        "Answer the question using only the context below.\n"
        "Context:\n"
        "[1] The Maasai Mara receives 1.5 million wildebeest each year.\n"
        "Question: How many wildebeest?"
    )
    answer = client.complete(prompt).content
    assert "1.5 million" in answer


def test_offline_client_reports_token_counts():
    response = OfflineClient().complete("What is an embedding?")
    assert response.prompt_tokens and response.prompt_tokens > 0
    assert response.completion_tokens and response.completion_tokens > 0
    assert response.total_tokens == response.prompt_tokens + response.completion_tokens


def test_offline_client_truncates_to_max_tokens():
    answer = OfflineClient().complete("What is RAG?", max_tokens=5).content
    assert len(answer.split()) <= 5


def test_live_clients_require_a_key():
    settings = load_settings(provider="groq")
    settings.api_key = None
    assert isinstance(build_client(settings), OfflineClient)


def test_live_client_classes_expose_their_provider():
    assert GroqClient("key").provider == "groq"
    assert OpenAIClient("key").provider == "openai"


def test_chat_response_is_printable():
    response = OfflineClient().complete("What is RAG?")
    assert str(response) == response.content
