import os

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


class LocalLLM:
    def __init__(self, model_name: str) -> None:
        self.model_name = model_name
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.torch_dtype = torch.float16 if self.device == "cuda" else torch.float32

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=self.torch_dtype,
            device_map="auto" if self.device == "cuda" else None,
        )

        if self.device != "cuda":
            self.model.to(self.device)

        self.model.eval()

    def _build_prompt(self, messages: list[dict[str, str]]) -> str:
        # TODO соберите raw-text prompt из messages.
        # Пример ожидаемой идеи:
        # <system> ... </system>
        # <user> ... </user>
        # <assistant> ... </assistant>
        raise NotImplementedError()

    def generate(
        self,
        messages: list[dict[str, str]],
        temperature: float,
        top_p: float,
        max_new_tokens: int,
    ) -> tuple[str, dict[str, int]]:
        # TODO реализуйте полный цикл генерации:
        # 1) собрать prompt через _build_prompt
        # 2) токенизировать prompt
        # 3) вызвать model.generate с параметрами temperature/top_p/max_new_tokens
        # 4) декодировать только сгенерированную часть
        # 5) вернуть (answer, usage)
        raise NotImplementedError()


_model_cache: dict[str, LocalLLM] = {}


def get_model(model_name: str) -> LocalLLM:
    env_model_name = os.getenv("LOCAL_MODEL_NAME")
    resolved_name = env_model_name or model_name
    if resolved_name not in _model_cache:
        _model_cache[resolved_name] = LocalLLM(resolved_name)
    return _model_cache[resolved_name]
