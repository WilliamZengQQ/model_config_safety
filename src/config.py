import os

from dotenv import load_dotenv


load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")


def _get_int_env(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default

    try:
        parsed_value = int(value)
    except ValueError:
        return default

    if parsed_value <= 0:
        return default

    return parsed_value


OLLAMA_TIMEOUT_SECONDS = _get_int_env("OLLAMA_TIMEOUT_SECONDS", 180)
