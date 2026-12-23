from fastapi import APIRouter, HTTPException

from app.intelligence.model import generate_reply
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    if payload.messages[-1].role != "user":
        raise HTTPException(status_code=400, detail="The latest message must be from the user.")
    try:
        reply = await generate_reply(payload.messages)
        return ChatResponse(reply=reply)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail="The model provider request failed.") from exc
