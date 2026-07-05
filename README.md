# Model Config Safety

Model Config Safety 是一個本地端硬體 AI 助手，用來收集目前電腦的硬體資訊，建立 RAG 適用性分析 Prompt，並透過 Ollama 呼叫本地語言模型產生繁體中文分析結果。

此專案適合用來快速判斷一台電腦是否適合執行 RAG 工作負載，例如文件檢索、向量資料庫、本地 Embedding 模型與本地 LLM 推論。

## 功能

- 收集本機硬體資訊：
  - OS
  - CPU 實體核心數
  - CPU 邏輯核心數
  - RAM 容量
  - 磁碟總容量
  - 磁碟剩餘容量
- 根據硬體資訊建立 RAG 適用性 Prompt。
- 使用 Ollama 呼叫本地模型。
- 要求模型以繁體中文分析：
  - 是否適合做 RAG
  - 可執行的 RAG 等級
  - 主要限制
  - 建議模型與架構
- 提供友善的 Ollama 錯誤處理訊息。

## 技術需求

- Python >=3.12,<3.13
- Poetry
- Ollama

主要 Python 套件：

- psutil
- requests
- python-dotenv

開發工具：

- pytest
- ruff
- black

## 專案結構

```text
model_config_safety/
├── docs/
│   ├── ModelConfigSafety.md
│   ├── Task_1_Project_Setup_v1.1.md
│   ├── Task_2_System_Info_And_Prompt_v1.1.md
│   └── Task_3_Ollama_Integration_v1.1.md
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── local_llm.py
│   ├── prompt_builder.py
│   └── system_info.py
├── tests/
│   └── test_local_llm.py
├── .env.example
├── .gitignore
├── main.py
├── poetry.lock
├── pyproject.toml
└── README.md
```

## 安裝

安裝 Poetry 相依套件：

```bash
poetry install
```

確認 Poetry 使用 Python 3.12：

```bash
poetry run python --version
```

預期版本需符合：

```text
Python 3.12.x
```

## 環境設定

建立 `.env` 檔案。

macOS / Linux：

```bash
cp .env.example .env
```

Windows CMD：

```cmd
copy .env.example .env
```

PowerShell：

```powershell
Copy-Item .env.example .env
```

`.env.example` 預設內容：

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
OLLAMA_TIMEOUT_SECONDS=180
```

可以依需求修改 `.env`：

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
OLLAMA_TIMEOUT_SECONDS=180
```

如果沒有建立 `.env`，程式仍會使用 `src/config.py` 中的 fallback 預設值：

- `OLLAMA_BASE_URL=http://localhost:11434`
- `OLLAMA_MODEL=llama3.1`
- `OLLAMA_TIMEOUT_SECONDS=180`

## Ollama 準備

啟動 Ollama：

```bash
ollama serve
```

下載預設模型：

```bash
ollama pull llama3.1
```

如果你在 `.env` 中指定其他模型，請改成下載對應模型，例如：

```bash
ollama pull qwen2.5
```

## 執行專案

```bash
poetry run python main.py
```

也可以使用啟動指令檔：

```bash
./start.sh
```

如果沒有執行權限，先執行：

```bash
chmod +x start.sh
```

程式會依序執行：

1. 取得本機硬體資訊。
2. 建立 RAG 適用性分析 Prompt。
3. 呼叫本地 Ollama 模型。
4. 顯示繁體中文分析結果。

範例輸出：

```text
System Info
-----------
OS: macOS-14.4-arm64-arm-64bit
CPU Physical Cores: 8
CPU Logical Cores: 8
RAM GB: 16.0
Disk Total GB: 460.43
Disk Free GB: 272.54

Model Analysis
--------------
這台電腦可以執行中小型 RAG 工作負載...
```

## 錯誤處理

程式會針對 Ollama 常見問題顯示友善訊息。

### Ollama 未啟動

如果無法連線到 Ollama，請確認：

```bash
ollama serve
```

### 模型不存在

如果指定模型不存在，請先下載模型：

```bash
ollama pull llama3.1
```

### API 回傳非 200

程式會顯示：

- HTTP Status Code
- Response Body

方便除錯。

### JSON 格式異常

如果 Ollama 回傳資料不是預期 JSON 格式，程式會提示：

```text
Ollama 回傳資料格式異常。
```

### Timeout

每個 HTTP request 都會設定 timeout，預設為 `180` 秒。若模型回應逾時，可以在 `.env` 調高：

```env
OLLAMA_TIMEOUT_SECONDS=300
```

如果模型第一次載入較慢，建議先執行 `ollama run llama3.1` 暖機一次，再重新執行專案。

## 測試與品質檢查

執行單元測試：

```bash
poetry run pytest
```

執行 lint：

```bash
poetry run ruff check .
```

檢查格式：

```bash
poetry run black --check .
```

## 模組說明

- `main.py`：程式入口，串接硬體資訊、Prompt 建立與 Ollama 呼叫。
- `src/config.py`：讀取 `.env`，並提供預設 fallback 設定。
- `src/system_info.py`：使用 `platform` 與 `psutil` 收集硬體資訊。
- `src/prompt_builder.py`：建立繁體中文 RAG 適用性分析 Prompt。
- `src/local_llm.py`：呼叫 Ollama API，並處理連線、模型、HTTP、JSON 與 timeout 錯誤。
- `tests/test_local_llm.py`：測試 Ollama 呼叫與錯誤處理邏輯。

## 建議執行流程

```bash
poetry install
cp .env.example .env
ollama serve
ollama pull llama3.1
poetry run python main.py
```
