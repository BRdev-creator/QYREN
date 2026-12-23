import pytest
from pydantic import ValidationError

from app.schemas.chat import ChatRequest


def test_accepts_user_message_as_latest_message() -> None:
    request = ChatRequest(messages=[{"role": "user", "content": "Hello QYREN"}])
    assert request.messages[-1].content == "Hello QYREN"


def test_rejects_assistant_as_latest_message() -> None:
    with pytest.raises(ValidationError):
        ChatRequest(messages=[{"role": "assistant", "content": "Hello"}])


def test_rejects_empty_message_content() -> None:
    with pytest.raises(ValidationError):
        ChatRequest(messages=[{"role": "user", "content": ""}])


def test_rejects_message_over_4000_characters() -> None:
    with pytest.raises(ValidationError):
        ChatRequest(messages=[{"role": "user", "content": "x" * 4001}])


def test_rejects_conversation_over_12000_characters() -> None:
    with pytest.raises(ValidationError):
        ChatRequest(messages=[
            {"role": "assistant", "content": "x" * 4000},
            {"role": "assistant", "content": "y" * 4000},
            {"role": "user", "content": "z" * 4000},
            {"role": "user", "content": "extra"},
        ])


def test_rejects_more_than_30_messages() -> None:
    messages = [{"role": "user", "content": "Hi"} for _ in range(31)]
    with pytest.raises(ValidationError):
        ChatRequest(messages=messages)
