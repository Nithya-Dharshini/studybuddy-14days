import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm(temperature: float = 0.3, max_tokens: int = 1024, model: str | None = None):
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        return ChatGroq(
            model=model or "openai/gpt-oss-120b",
            temperature=temperature,
            max_tokens=max_tokens,
        )

    if provider == "ollama":
        return ChatOllama(
            model=model or "llama3.2",
            temperature=temperature,
            num_predict=max_tokens,  # Ollama's name for max_tokens
        )

    raise ValueError(f"Unknown LLM_PROVIDER: {provider}")