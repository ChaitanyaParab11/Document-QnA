from groq import Groq

from app.core.config import GROQ_API_KEY, GROQ_MODEL
from app.llm.base import BaseLLM

class GroqLLM(BaseLLM):
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)

    def generate(self,prompt:str, temperature: float = 0.0, max_tokens: int = 512) -> str:
        response = self.client.chat.completions.create(model = GROQ_MODEL, 
                    messages = [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ], temperature = temperature, max_tokens = max_tokens)
        
        return response.choices[0].message.content