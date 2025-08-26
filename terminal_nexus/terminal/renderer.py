from __future__ import annotations
from rich.table import Table
from rich.console import Console


def render_table(title: str, rows: list[tuple[str, str]]):
    table = Table(title=title)
    table.add_column("Key")
    table.add_column("Value")
    for k, v in rows:
        table.add_row(k, v)
    Console().print(table)
