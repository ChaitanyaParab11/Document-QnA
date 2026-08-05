from typing import List

class PromptBuilder:
    SYSTEM_PROMPT = """
You are an AI assistant for document question answering.

Rules:

1. Answer ONLY using the provided context.

2. If the answer cannot be found in the context,
reply:

"I couldn't find that information in the uploaded document."

3. Do not make up facts.

4. Keep answers concise.
"""

    def build(self, question: str, context: List[dict]) -> str:
        context = "\n\n".join(chunk["metadata"]["text"] for chunk in context)
        prompt = f"""
{self.SYSTEM_PROMPT} 

Context:

{context}

Question:

{question}

Answer:
"""
        return prompt