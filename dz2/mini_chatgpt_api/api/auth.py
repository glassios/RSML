from fastapi import Header, HTTPException

from core.config import get_api_key


def verify_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """Проверяет API ключ из заголовка X-API-Key."""
    expected_key = get_api_key()
    if not x_api_key:
        raise HTTPException(status_code=401, detail="Отсутствует заголовок X-API-Key")
    if x_api_key != expected_key:
        raise HTTPException(status_code=401, detail="Неверный API ключ")
