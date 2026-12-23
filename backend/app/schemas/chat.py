from typing import Literal

from pydantic import BaseModel, Field, model_validator


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=30)

    @model_validator(mode="after")
    def validate_conversation(self) -> "ChatRequest":
        if self.messages[-1].role != "user":
            raise ValueError("The latest message must be from the user.")
        total_characters = sum(len(message.content) for message in self.messages)
        if total_characters > 12000:
            raise ValueError("The conversation is too long. Start a new conversation.")
        return self


class ChatResponse(BaseModel):
    reply: str = Field(min_length=1)
