"""Provider-agnostic chat model, selected via the LLM_MODEL env var."""

import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from .state import RuleVerdict

load_dotenv()

DEFAULT_MODEL = "anthropic:claude-sonnet-4-5"


@lru_cache
def get_llm():
    temperature = float(os.getenv("LLM_TEMPERATURE", "0"))
    return init_chat_model(
        os.getenv("LLM_MODEL", DEFAULT_MODEL),
        temperature=temperature,
    )


@lru_cache
def get_structured_llm():
    """Cached structured-output runnable with automatic retries on transient errors."""
    return (
        get_llm()
        .with_structured_output(RuleVerdict)
        .with_retry(stop_after_attempt=3)
    )