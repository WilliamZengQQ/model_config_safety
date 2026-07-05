import requests

from src.config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT_SECONDS


def _build_generate_url(base_url: str) -> str:
    return f"{base_url.rstrip('/')}/api/generate"


def _connection_error_message() -> str:
    return """無法連線至 Ollama。

請確認：

1. 已安裝 Ollama
2. Ollama 已啟動
3. 預設位址：http://localhost:11434

若尚未啟動，可執行：

ollama serve"""


def _model_not_found_message(model: str) -> str:
    return f"""找不到指定模型：

{model}

請先執行：

ollama pull {model}"""


def _timeout_message() -> str:
    return """Ollama 回應逾時。

請確認：

- 模型是否仍在載入
- 電腦資源是否不足"""


def generate_response(
    prompt: str,
    base_url: str = OLLAMA_BASE_URL,
    model: str = OLLAMA_MODEL,
    timeout_seconds: int = OLLAMA_TIMEOUT_SECONDS,
) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
    }

    try:
        response = requests.post(
            _build_generate_url(base_url),
            json=payload,
            timeout=timeout_seconds,
        )
    except requests.exceptions.Timeout:
        return _timeout_message()
    except requests.exceptions.ConnectionError:
        return _connection_error_message()

    if response.status_code == 404:
        return _model_not_found_message(model)

    if response.status_code != 200:
        return (
            "Ollama API 回傳非預期狀態。\n\n"
            f"HTTP Status Code: {response.status_code}\n"
            f"Response Body:\n{response.text}"
        )

    try:
        data = response.json()
    except ValueError:
        return "Ollama 回傳資料格式異常。"

    if data.get("error"):
        return _model_not_found_message(model)

    generated_text = data.get("response")
    if not isinstance(generated_text, str):
        return "Ollama 回傳資料格式異常。"

    return generated_text
