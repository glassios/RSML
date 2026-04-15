import os

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from core.config import get_model_name
from models.prompt import build_prompt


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

    def generate(
        self,
        messages: list[dict[str, str]],
        temperature: float,
        top_p: float,
        max_new_tokens: int,
    ) -> tuple[str, dict[str, int]]:
        """
        Полный цикл генерации:
        1. Сборка prompt через _build_prompt
        2. Токенизация
        3. Вызов model.generate с параметрами
        4. Декодирование только сгенерированной части
        5. Возврат (answer, usage)
        """
        prompt = build_prompt(messages)

        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        input_ids = inputs["input_ids"]
        prompt_length = input_ids.shape[1]

        with torch.no_grad():
            output_ids = self.model.generate(
                input_ids=input_ids,
                temperature=temperature,
                top_p=top_p,
                max_new_tokens=max_new_tokens,
                pad_token_id=self.tokenizer.eos_token_id,
            )

        # Декодируем только сгенерированную часть (без prompt)
        generated_ids = output_ids[0, prompt_length:]
        answer = self.tokenizer.decode(generated_ids, skip_special_tokens=True)

        # Считаем токены
        prompt_tokens = prompt_length
        completion_tokens = len(generated_ids)
        total_tokens = prompt_tokens + completion_tokens

        usage = {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": total_tokens,
        }

        return answer.strip(), usage


_model_cache: dict[str, LocalLLM] = {}


def get_model(model_name: str) -> LocalLLM:
    """Возвращает кэшированный экземпляр LocalLLM."""
    resolved_name = get_model_name() or model_name
    if resolved_name not in _model_cache:
        _model_cache[resolved_name] = LocalLLM(resolved_name)
    return _model_cache[resolved_name]
