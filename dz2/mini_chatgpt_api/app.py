import time
import uuid
import os

from fastapi import FastAPI, Header, HTTPException

from model import get_model
from schemas import (
    ChatCompletionChoice,
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatMessage,
    Usage,
)

app = FastAPI(title="Mini ChatGPT API", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/chat/completions", response_model=ChatCompletionResponse)
def create_chat_completion(
    request: ChatCompletionRequest,
    x_api_key: str | None = Header(default=None),
) -> ChatCompletionResponse:
    # TODO: реализуйте проверку API-ключа через заголовок X-API-Key.
    # Ожидается:
    # - ключ читать из env переменной API_KEY
    # - при неверном ключе вернуть 401
    expected_api_key = os.getenv("API_KEY", "change-me")
    if not x_api_key:
        raise HTTPException(status_code=401, detail="TODO: implement API key auth")

    if request.stream:
        raise HTTPException(status_code=400, detail="stream=true не поддерживается в этом ДЗ")

    model = get_model(request.model)
    messages = [m.model_dump() for m in request.messages]
    answer, usage_stats = model.generate(
        messages=messages,
        temperature=request.temperature,
        top_p=request.top_p,
        max_new_tokens=request.max_tokens,
    )

    # TODO: сформируйте OpenAI-подобный response:
    # - choices[0].message с role="assistant"
    # - usage из usage_stats
    # - id/chatcmpl-..., created, model
    # Временная заглушка, чтобы контракт типов оставался корректным.
    assistant_message = ChatMessage(role="assistant", content=answer)
    return ChatCompletionResponse(
        id=f"chatcmpl-{uuid.uuid4().hex[:24]}",
        created=int(time.time()),
        model=request.model,
        choices=[ChatCompletionChoice(index=0, message=assistant_message, finish_reason="stop")],
        usage=Usage(prompt_tokens=0, completion_tokens=0, total_tokens=0),
    )
