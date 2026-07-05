# Hardware AI Assistant V1.1 規格書（修訂版）

## 修訂摘要

本版依據設計審查補強以下內容：

-   明確定義 Ollama API 錯誤處理流程。
-   README 新增 `.env.example` 初始化步驟。
-   明確指定 Python 版本為 `>=3.12,<3.13`。
-   建議所有 HTTP Request 加入 Timeout（30 秒）。

------------------------------------------------------------------------

# 技術要求

-   Python \>=3.12,\<3.13
-   Poetry
-   psutil
-   requests
-   python-dotenv

## Poetry

`pyproject.toml`

``` toml
[tool.poetry.dependencies]
python = ">=3.12,<3.13"
```

------------------------------------------------------------------------

# .env

保留 `config.py` 的預設值（Fallback），即使沒有 `.env` 仍可執行。

`.env.example`

``` env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
```

README 必須新增：

macOS / Linux

``` bash
cp .env.example .env
```

Windows CMD

``` cmd
copy .env.example .env
```

PowerShell

``` powershell
Copy-Item .env.example .env
```

說明使用者可依需求修改 `.env`，若未建立 `.env`，程式將使用 `config.py`
的預設值。

------------------------------------------------------------------------

# local_llm.py 錯誤處理規格

所有 HTTP Request 建議：

``` python
requests.post(..., timeout=30)
```

## Case 1：Ollama 未啟動

捕獲：

``` python
requests.exceptions.ConnectionError
```

提示：

``` text
無法連線至 Ollama。

請確認：

1. 已安裝 Ollama
2. Ollama 已啟動
3. 預設位址：http://localhost:11434

若尚未啟動，可執行：

ollama serve
```

------------------------------------------------------------------------

## Case 2：Model 不存在

若：

-   HTTP 404
-   或 JSON 含有 `error`

提示：

``` text
找不到指定模型：

llama3.1

請先執行：

ollama pull llama3.1
```

------------------------------------------------------------------------

## Case 3：HTTP Status 非 200

印出：

-   HTTP Status Code
-   Response Body

方便除錯。

------------------------------------------------------------------------

## Case 4：JSON 格式錯誤

捕獲：

``` python
ValueError
```

或 JSON Decode Error。

提示：

``` text
Ollama 回傳資料格式異常。
```

------------------------------------------------------------------------

## Case 5：Timeout

捕獲：

``` python
requests.exceptions.Timeout
```

提示：

``` text
Ollama 回應逾時。

請確認：

- 模型是否仍在載入
- 電腦資源是否不足
```

------------------------------------------------------------------------

# README 執行流程

``` text
1. Clone Repository
2. poetry install
3. 建立 .env
4. 啟動 Ollama
5. 下載模型
6. 執行專案
```

範例：

``` bash
poetry install

cp .env.example .env

ollama serve

ollama pull llama3.1

poetry run python main.py
```

------------------------------------------------------------------------

# 驗收條件

執行：

``` bash
poetry run python main.py
```

應完成：

1.  顯示本機硬體資訊。
2.  建立 Prompt。
3.  呼叫本地 Ollama。
4.  顯示繁體中文分析結果。
5.  遇到上述錯誤時，依規格提供友善訊息。
