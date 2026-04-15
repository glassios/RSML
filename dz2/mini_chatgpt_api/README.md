# Mini ChatGPT API

OpenAI-подобное API Chat Completions поверх локальной LLM.

## Структура проекта

```
mini_chatgpt_api/
├── main.py              # точка входа (FastAPI app)
├── api/
│   ├── routes.py        # эндпоинты (/v1/chat/completions)
│   └── auth.py          # авторизация по X-API-Key
├── core/
│   ├── config.py        # настройки из env
│   └── errors.py        # модели ошибок
├── models/
│   ├── llm.py           # LocalLLM класс + кэш
│   └── prompt.py        # сборка prompt из messages
└── schemas/
    └── chat.py          # Pydantic модели запроса/ответа
```

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

```bash
set API_KEY=super-secret-key
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Swagger: http://127.0.0.1:8000/docs

## Пример API-запроса

```bash
curl -X POST "http://127.0.0.1:8000/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: super-secret-key" \
  -d '{
    "model":"Qwen/Qwen2.5-1.5B",
    "messages":[
      {"role":"system","content":"Ты полезный ассистент"},
      {"role":"user","content":"Объясни, что такое REST API"}
    ],
    "temperature":0.7,
    "top_p":0.9,
    "max_tokens":120
  }'
```

## Выполненные задания

- ✅ Контракт запроса/ответа (Pydantic)
- ✅ Параметры `temperature`, `top_p`, `max_tokens`
- ✅ Авторизация по `X-API-Key`
- ✅ Преобразование `messages` в raw-text prompt
- ✅ Базовая валидация и обработка ошибок
