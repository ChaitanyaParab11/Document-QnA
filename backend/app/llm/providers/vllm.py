from openai import OpenAI

from app.core.config import MODEL_NAME
from app.core.config import VLLM_BASE_URL

from app.llm.base import BaseLLM

class VLLM(BaseLLM):
    def __init__(self):
        self.client = OpenAI(api_key="EMPTY", base_url=VLLM_BASE_URL)

    def generate(self, prompt:str, temperature: float = 0.0, max_tokens: int = 512) -> str:
        response = self.client.chat.completions.create(model = MODEL_NAME, 
                    messages = [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ], temperature = temperature, max_tokens = max_tokens)

        return response.choices[0].message.content