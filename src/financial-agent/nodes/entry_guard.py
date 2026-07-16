from __future__ import annotations

from states.main_state import MainState
from services.logger import log_node, log_state


MAX_INPUT_LENGTH = 8_000


def entry_guard_node(state: MainState) -> dict:
    """
    Validações baratas antes de qualquer chamada ao Bedrock.
    """
    log_node("ENTRY GUARD")

    text = state.get("user_input", "").strip()

    if not text:
        result = {
            "blocked": True,
            "error": "Envie uma mensagem para que eu possa ajudar.",
        }
        log_state("Saída", result)
        return result

    if len(text) > MAX_INPUT_LENGTH:
        result = {
            "blocked": True,
            "error": (
                f"A mensagem ultrapassa o limite de {MAX_INPUT_LENGTH} caracteres. "
                "Divida o conteúdo em partes menores."
            ),
        }
        log_state("Saída", result)
        return result

    result = {
        "blocked": False,
        "error": "",
        "user_input": text,
    }
    log_state("Saída", result)
    return result
