# Task 3：整合 Ollama 與錯誤處理（V1.1）

## 目標
完成本地 Ollama 呼叫並符合 V1.1 錯誤處理規格。

## API
POST /api/generate

Request：
```json
{
 "model":"llama3.1",
 "prompt":"...",
 "stream":false
}
```

所有 requests 必須設定：

```python
timeout=30
```

## Error Handling

### Case 1
ConnectionError

提示：
請確認 Ollama 已啟動（ollama serve）。

### Case 2
HTTP 404 或 JSON 包含 error

提示：
請先執行：

```bash
ollama pull llama3.1
```

### Case 3
HTTP 非 200

印出：
- Status Code
- Response Body

### Case 4
JSON Decode Error / ValueError

提示：
Ollama 回傳格式異常。

### Case 5
Timeout

提示：
模型回應逾時，請確認模型載入或系統資源。

## main.py
完整流程：

1. 取得硬體資訊
2. 建立 Prompt
3. 呼叫 Ollama
4. 印出繁體中文回應

## 驗收

```bash
poetry run python main.py
```

需符合：
- 顯示硬體資訊
- 顯示模型分析
- 所有錯誤皆有友善提示
