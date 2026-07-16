from __future__ import annotations

import json
from typing import Any

from rich.console import Console
from rich.panel import Panel


console = Console()


def log_node(name: str) -> None:
    console.rule(f"[bold cyan]{name}[/bold cyan]")


def log_state(title: str, data: Any) -> None:
    console.print(
        Panel(
            json.dumps(
                data,
                ensure_ascii=False,
                indent=2,
                default=str,
            ),
            title=title,
            border_style="blue",
        )
    )
