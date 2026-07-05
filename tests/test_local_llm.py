import requests

from src.local_llm import generate_response


class FakeResponse:
    def __init__(self, status_code: int, text: str = "", data: dict | None = None):
        self.status_code = status_code
        self.text = text
        self._data = data

    def json(self) -> dict:
        if self._data is None:
            raise ValueError("invalid json")
        return self._data


def test_generate_response_returns_model_output(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        return FakeResponse(200, data={"response": "分析結果"})

    monkeypatch.setattr(requests, "post", fake_post)

    assert generate_response("prompt") == "分析結果"


def test_generate_response_uses_configured_timeout(monkeypatch) -> None:
    captured_timeout = None

    def fake_post(*args, **kwargs):
        nonlocal captured_timeout
        captured_timeout = kwargs["timeout"]
        return FakeResponse(200, data={"response": "分析結果"})

    monkeypatch.setattr(requests, "post", fake_post)

    assert generate_response("prompt", timeout_seconds=300) == "分析結果"
    assert captured_timeout == 300


def test_generate_response_handles_connection_error(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        raise requests.exceptions.ConnectionError

    monkeypatch.setattr(requests, "post", fake_post)

    result = generate_response("prompt")

    assert "無法連線至 Ollama" in result
    assert "ollama serve" in result


def test_generate_response_handles_timeout(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        raise requests.exceptions.Timeout

    monkeypatch.setattr(requests, "post", fake_post)

    result = generate_response("prompt")

    assert "Ollama 回應逾時" in result
    assert "模型是否仍在載入" in result


def test_generate_response_handles_missing_model_status(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        return FakeResponse(404)

    monkeypatch.setattr(requests, "post", fake_post)

    result = generate_response("prompt", model="llama3.1")

    assert "找不到指定模型" in result
    assert "ollama pull llama3.1" in result


def test_generate_response_handles_non_200_status(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        return FakeResponse(500, text="server error")

    monkeypatch.setattr(requests, "post", fake_post)

    result = generate_response("prompt")

    assert "HTTP Status Code: 500" in result
    assert "Response Body:" in result
    assert "server error" in result


def test_generate_response_handles_invalid_json(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        return FakeResponse(200)

    monkeypatch.setattr(requests, "post", fake_post)

    assert generate_response("prompt") == "Ollama 回傳資料格式異常。"


def test_generate_response_handles_json_error(monkeypatch) -> None:
    def fake_post(*args, **kwargs):
        return FakeResponse(200, data={"error": "model not found"})

    monkeypatch.setattr(requests, "post", fake_post)

    result = generate_response("prompt", model="llama3.1")

    assert "找不到指定模型" in result
    assert "ollama pull llama3.1" in result
