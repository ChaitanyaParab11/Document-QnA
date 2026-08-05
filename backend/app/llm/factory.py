from app.core.config import LLM_PROVIDER


class LLMFactory:
    @staticmethod
    def create():
        provider = LLM_PROVIDER.lower()

        if provider == "vllm":
            from app.llm.providers.vllm import VLLM
            return VLLM()
        elif provider == "groq":
            from app.llm.providers.groq import GroqLLM 
            return GroqLLM()
        elif provider == "llamacpp":
            from app.llm.providers.llamacpp import LLamaCPPClient
            return LLamaCPPClient()
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")