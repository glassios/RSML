def build_prompt(messages: list[dict[str, str]]) -> str:
    """
    Преобразует список сообщений в raw-text prompt.

    Формат:
    <system> ... </system>
    <user> ... </user>
    <assistant> ... </assistant>
    """
    parts = []
    for msg in messages:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        parts.append(f"<{role}> {content} </{role}>")

    # Добавляем тег для генерации ответа ассистентом
    parts.append("<assistant>")
    return "\n".join(parts)
