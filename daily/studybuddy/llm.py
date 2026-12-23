import os

from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODELS = {"groq": "openai/gpt-oss-120b", "ollama": "llama3.2:3b"}


def get_llm(temperature=0, provider=None, model=None):
    """Return a chat model. The provider comes from LLM_PROVIDER in .env."""
    provider = (provider or os.getenv("LLM_PROVIDER", "groq")).strip().lower()
    if provider not in DEFAULT_MODELS:
        raise ValueError(f"LLM_PROVIDER must be 'groq' or 'ollama', got {provider!r}")
    model = model or DEFAULT_MODELS[provider]

    if provider == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=model, temperature=temperature)

    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        raise ValueError("Groq API key not found. Check your .env file.")

    from langchain_groq import ChatGroq
    return ChatGroq(model=model, temperature=temperature, api_key=api_key)