import time
import uuid

from fastapi import APIRouter, Header, HTTPException

from api.auth import verify_api_key
from models.llm import get_model
from schemas.chat import (
    ChatCompletionChoice,
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatMessage,
    Usage,
)

router = APIRouter(prefix="/v1", tags=["chat"])


@router.post("/chat/completions", response_model=ChatCompletionResponse)
def create_chat_completion(
    request: ChatCompletionRequest,
    x_api_key: str | None = Header(default=None),
) -> ChatCompletionResponse:
    # Проверяем API ключ
    verify_api_key(x_api_key)

    if request.stream:
        raise HTTPException(
            status_code=400,
            detail="stream=true не поддерживается в этом ДЗ",
        )

    try:
        model = get_model(request.model)
        messages = [m.model_dump() for m in request.messages]
        answer, usage_stats = model.generate(
            messages=messages,
            temperature=request.temperature,
            top_p=request.top_p,
            max_new_tokens=request.max_tokens,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка генерации: {str(e)}")

    # Формируем OpenAI-подобный response
    assistant_message = ChatMessage(role="assistant", content=answer)
    return ChatCompletionResponse(
        id=f"chatcmpl-{uuid.uuid4().hex[:24]}",
        created=int(time.time()),
        model=request.model,
        choices=[
            ChatCompletionChoice(
                index=0,
                message=assistant_message,
                finish_reason="stop",
            )
        ],
        usage=Usage(**usage_stats),
    )
