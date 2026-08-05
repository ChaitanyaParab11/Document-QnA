from app.llm.base import BaseLLM

class LLamaCPPClient(BaseLLM):
    def generate(self, prompt:str, temperature: float = 0.0, max_tokens: int = 512) -> str:
            raise NotImplementedError("LLamaCPPClient is not implemented yet. Please use VLLM or GroqLLM instead.")