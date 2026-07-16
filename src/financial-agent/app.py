from __future__ import annotations

from langchain_core.messages import AIMessage, HumanMessage

from pathlib import Path
from langchain_core.runnables.graph import MermaidDrawMethod

from graphs.main_graph import build_main_graph


def main() -> None:
    graph = build_main_graph()
    
    png = graph.get_graph().draw_mermaid_png(
    draw_method=MermaidDrawMethod.PYPPETEER
)

    output_path = Path(__file__).parent / "workflow_MAIN.png"
    output_path.write_bytes(png)

    print(f"Workflow salvo em: {output_path}")
    
    
    messages = []

    print("=" * 72)
    print("Financial Agent com LangGraph + Amazon Bedrock")
    print("Digite 'sair' para encerrar.")
    print("=" * 72)

    while True:
        user_input =  "O que é CDI?".strip()

        if user_input.lower() in {"sair", "exit", "quit"}:
            print("Encerrando.")
            break

        messages.append(HumanMessage(content=user_input))

        initial_state = {
            "messages": messages,
            "user_input": user_input,
            "user_id": "user-local-001",
            "domain": "",
            "response": "",
            "blocked": False,
            "error": "",
        }

        try:
            result = graph.invoke(initial_state)
        except Exception as exc:
            print(f"\nErro ao executar o agente: {exc}")
            continue

        response = result.get("response", "Não foi possível gerar uma resposta.")
        messages.append(AIMessage(content=response))

        print(f"\nAssistente: {response}")


if __name__ == "__main__":
    main()
