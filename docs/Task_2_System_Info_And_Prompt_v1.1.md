# Task 2：取得系統資訊與建立 Prompt（V1.1）

## 目標
完成硬體資訊收集與 Prompt 建立。

## system_info.py
建立：
```python
def get_system_info() -> dict:
    ...
```

需取得：
- OS
- CPU Physical Cores
- CPU Logical Cores
- RAM GB
- Disk Total GB
- Disk Free GB

建議使用：
- platform
- psutil

## prompt_builder.py
建立：
```python
def build_rag_suitability_prompt(system_info: dict) -> str:
    ...
```

Prompt 需要求模型以繁體中文回答：
1. 是否適合做 RAG
2. 可執行的 RAG 等級
3. 限制
4. 建議模型與架構

## main.py
流程：
1. 取得資訊
2. 印出資訊
3. 建立 Prompt
4. 印出 Prompt

## 驗收
執行後可看到硬體資訊與完整 Prompt。