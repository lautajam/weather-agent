from langchain.llms.base import LLM
from typing import Optional, List
from model.qwen_model import QwenLocalModel

class QwenLocalLLM(LLM):
    def __init__(self, model_path='src/model/qwen2.5-transformers-0.5b-v1'):
        self.local_model = QwenLocalModel(model_path)

    @property
    def _llm_type(self) -> str:
        return "qwen_local"

    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        # Podés manejar el parámetro stop si querés, por ahora no lo usamos
        return self.local_model.generate(prompt)
