"""Box-drawing Unicode table formatter for CLI tools."""
from __future__ import annotations


def render_table(headers: list[str], rows: list[list[object]], max_col_width: int = 42) -> str:
    def _clip(val: object) -> str:
        s = str(val)
        return s if len(s) <= max_col_width else s[: max_col_width - 1] + "…"

    str_headers = [_clip(h) for h in headers]
    str_rows = [[_clip(c) for c in r] for r in rows]
    widths = [
        max([len(str_headers[i])] + [len(r[i]) for r in str_rows if i < len(r)])
        for i in range(len(str_headers))
    ]
    top = "┌" + "┬".join("─" * (w + 2) for w in widths) + "┐"
    mid = "├" + "┼".join("─" * (w + 2) for w in widths) + "┤"
    bot = "└" + "┴".join("─" * (w + 2) for w in widths) + "┘"
    hdr = "│" + "│".join(f" {str_headers[i]:<{widths[i]}} " for i in range(len(widths))) + "│"
    body = [
        "│" + "│".join(f" {(r[i] if i < len(r) else ''):<{widths[i]}} " for i in range(len(widths))) + "│"
        for r in str_rows
    ]
    return "\n".join([top, hdr, mid, *body, bot])
