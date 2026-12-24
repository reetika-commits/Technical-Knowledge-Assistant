from langchain_ollama import ChatOllama
from src.config.settings import LLM_MODEL, HF_TOKEN, LLM_PROVIDER, HF_MODEL
from huggingface_hub import InferenceClient

class LLMService:
    def __init__(self):
        if LLM_PROVIDER == "ollama":
            self.llm = ChatOllama(model=LLM_MODEL, temperature=0)
        elif LLM_PROVIDER== "huggingface":
            self.llm = InferenceClient(api_key=HF_TOKEN, model=HF_MODEL)

    def generate(self, prompt: str):
        if LLM_PROVIDER == "ollama":
            response = self.llm.invoke(prompt)
            return response.content
        elif LLM_PROVIDER== "huggingface":
            response = self.llm.chat_completion(
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1024,
                temperature=0
            )
            return response.choices[0].message.content
