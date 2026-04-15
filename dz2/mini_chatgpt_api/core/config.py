import os


def get_api_key() -> str:
    """Возвращает API ключ из переменной окружения."""
    return os.getenv("API_KEY", "change-me")


def get_model_name() -> str | None:
    """Возвращает имя модели из переменной окружения."""
    return os.getenv("LOCAL_MODEL_NAME")
