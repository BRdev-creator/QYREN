from openai import AsyncOpenAI

from app.config import settings
from app.intelligence.personality import SYSTEM_PROMPT
from app.schemas.chat import ChatMessage

_client: AsyncOpenAI | None = None


def get_client() -> AsyncOpenAI:
    global _client
    if not settings.nvidia_api_key:
        raise RuntimeError("NVIDIA_API_KEY is not configured. Add it to backend/.env.")
    if _client is None:
        _client = AsyncOpenAI(
            base_url=settings.nvidia_base_url,
            api_key=settings.nvidia_api_key,
            timeout=30.0,
            max_retries=1,
        )
    return _client


async def generate_reply(messages: list[ChatMessage]) -> str:
    client = get_client()
    response = await client.chat.completions.create(
        model=settings.qyren_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *[{"role": item.role, "content": item.content} for item in messages],
        ],
        temperature=0.7,
        max_tokens=700,
    )
    content = response.choices[0].message.content
    if not content or not content.strip():
        raise RuntimeError("The model returned an empty response.")
    return content.strip()
