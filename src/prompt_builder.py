def build_rag_suitability_prompt(system_info: dict) -> str:
    system_info_lines = "\n".join(
        f"- {key}: {value}" for key, value in system_info.items()
    )

    return f"""你是一位熟悉本地端 AI、RAG 系統與硬體資源評估的技術顧問。

請根據以下電腦硬體資訊，以繁體中文分析這台機器是否適合執行 RAG。

硬體資訊：
{system_info_lines}

請用清楚、務實的方式回答，並包含以下項目：
1. 是否適合做 RAG
2. 可執行的 RAG 等級
3. 主要限制
4. 建議使用的模型與架構

請避免過度樂觀，並根據 CPU、RAM 與磁碟空間提出具體建議。
"""
