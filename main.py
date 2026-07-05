from src.local_llm import generate_response
from src.prompt_builder import build_rag_suitability_prompt
from src.system_info import get_system_info


def print_system_info(system_info: dict) -> None:
    print("System Info")
    print("-----------")
    for key, value in system_info.items():
        print(f"{key}: {value}")


def main() -> None:
    system_info = get_system_info()
    prompt = build_rag_suitability_prompt(system_info)
    analysis = generate_response(prompt)

    print_system_info(system_info)
    print()
    print("Model Analysis")
    print("--------------")
    print(analysis)


if __name__ == "__main__":
    main()
