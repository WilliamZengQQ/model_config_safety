# Task 1：建立專案與環境（V1.1）

## 目標
建立 Poetry 專案與基礎架構。

## 技術要求
- Python >=3.12,<3.13
- Poetry
- psutil
- requests
- python-dotenv

## pyproject.toml
```toml
[tool.poetry.dependencies]
python = ">=3.12,<3.13"
```

## 建立結構
```text
modelconfigsafety/
├── pyproject.toml
├── README.md
├── .env.example
├── .gitignore
├── main.py
└── src/
    ├── __init__.py
    ├── config.py
    ├── system_info.py
    ├── prompt_builder.py
    └── local_llm.py
```

## 安裝套件
```bash
poetry add psutil requests python-dotenv
poetry add --group dev pytest ruff black
```

## .env.example
```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
```

## config.py
讀取 .env，若不存在則使用 fallback：
- OLLAMA_BASE_URL=http://localhost:11434
- OLLAMA_MODEL=llama3.1

## README 必須包含
```bash
poetry install
cp .env.example .env
```
Windows：
```cmd
copy .env.example .env
```
PowerShell：
```powershell
Copy-Item .env.example .env
```

## 驗收
`poetry run python main.py` 可正常執行。