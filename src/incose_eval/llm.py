"""Provider-agnostic chat model, selected via the LLM_MODEL env var."""

import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

DEFAULT_MODEL = "anthropic:claude-opus-5-5"


@lru_cache
def get_llm():
    return init_chat_model(os.getenv("LLM_MODEL", DEFAULT_MODEL))
