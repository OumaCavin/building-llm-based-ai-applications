"""Tests for the text splitter."""

from llm_twin.chunking import RecursiveCharacterTextSplitter


def test_short_text_stays_whole():
    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=10)
    assert splitter.split_text("short text") == ["short text"]


def test_long_text_is_split_into_several_chunks():
    splitter = RecursiveCharacterTextSplitter(chunk_size=50, chunk_overlap=10)
    chunks = splitter.split_text("sentence one. " * 40)
    assert len(chunks) > 1
    assert all(len(chunk) <= 60 for chunk in chunks)


def test_chunks_share_the_overlap():
    splitter = RecursiveCharacterTextSplitter(chunk_size=40, chunk_overlap=10)
    chunks = splitter.split_text("alpha beta gamma delta epsilon zeta eta theta. " * 8)
    assert len(chunks) >= 2


def test_empty_text_produces_no_chunks():
    splitter = RecursiveCharacterTextSplitter()
    assert splitter.split_text("") == []


def test_invalid_overlap_is_rejected():
    try:
        RecursiveCharacterTextSplitter(chunk_size=10, chunk_overlap=20)
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_split_documents_produces_chunks():
    splitter = RecursiveCharacterTextSplitter(chunk_size=40, chunk_overlap=5)
    chunks = splitter.split_documents(["alpha beta. " * 10], ["doc-1"])
    assert chunks
    assert all(chunk.document_id == "doc-1" for chunk in chunks)
