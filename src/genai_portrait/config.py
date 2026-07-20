from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


def load_environment() -> None:
    load_dotenv(Path.cwd() / ".env", override=False)


def require_api_key(provider: str) -> str:
    keys = {
        "gemini": ("GEMINI_API_KEY", "GOOGLE_API_KEY"),
        "openai": ("OPENAI_API_KEY",),
        "glm": ("GLM_API_KEY", "DASHSCOPE_API_KEY"),
        "deepseek": ("DEEPSEEK_API_KEY",),
        "gemma": ("GEMMA_ENDPOINT",),
    }

    if provider not in keys:
        raise RuntimeError(f"Unknown provider: {provider}")

    for key_name in keys[provider]:
        value = os.getenv(key_name)
        if value:
            return value

    fallback_key = keys[provider][0]
    raise RuntimeError(f"Missing {fallback_key}. Configure it in the environment before a live edit.")


def default_model(provider: str) -> str:
    if provider == "gemini":
        return os.getenv("GEMINI_PRO_IMAGE_MODEL", "gemini-3-pro-image-preview")
    elif provider == "openai":
        return os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-2")
    elif provider == "glm":
        return os.getenv("GLM_IMAGE_MODEL", "qwen-vl-plus")
    elif provider == "deepseek":
        return os.getenv("DEEPSEEK_IMAGE_MODEL", "deepseek-vision")
    elif provider == "gemma":
        return os.getenv("GEMMA_IMAGE_MODEL", "gemma2")
    else:
        raise RuntimeError(f"Unknown provider: {provider}")
