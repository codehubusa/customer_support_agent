"""LLM service module for interacting with language models."""

from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_API_KEY, MODEL_NAME


def get_llm():
    """Initialize and return the language model.
    
    Returns:
        ChatGoogleGenerativeAI: The initialized LLM instance
    """
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        api_key=GEMINI_API_KEY
    )


# Initialize the LLM
llm = get_llm()
