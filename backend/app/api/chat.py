import logging

from fastapi import APIRouter, HTTPException
from openai import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError

from app.intelligence.model import generate_reply
from app.schemas.chat import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    try:
        reply = await generate_reply(payload.messages)
        return ChatResponse(reply=reply)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except APITimeoutError as exc:
        raise HTTPException(status_code=504, detail="The model took too long to respond. Please try again.") from exc
    except RateLimitError as exc:
        raise HTTPException(status_code=429, detail="The model provider is busy. Please wait a moment and try again.") from exc
    except APIConnectionError as exc:
        raise HTTPException(status_code=503, detail="QYREN could not reach the model provider. Please try again.") from exc
    except APIStatusError as exc:
        logger.warning("NVIDIA provider returned HTTP %s", exc.status_code)
        raise HTTPException(status_code=502, detail="The model provider could not complete the request.") from exc
    except Exception:
        logger.exception("Unexpected error while generating a QYREN response")
        raise HTTPException(status_code=500, detail="Something went wrong. Please try again.")
