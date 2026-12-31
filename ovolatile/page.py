from __future__ import annotations

from html import escape
from typing import Dict, List

from .htmlkit import html_page, html_search, html_table, html_tiles
from .identity import DEVELOPER, VERSION, WEBSITE


def _finish(title: str, meta, body: str) -> str:
    return html_page("OVolatile", VERSION, f"{DEVELOPER} · {WEBSITE}", title, meta, body)


def _state(run: Dict) -> str:
    return "good" if run.get("rc") == 0 else f"failed (exit {run.get('rc')})"


def result_page(result: Dict, headers: List[str], rows: List[List[str]]) -> str:
    """One plugin run as a self-contained page; every text is escaped."""
    body = html_tiles([("Rows", str(len(rows)), ""), ("Run", _state(result), "")])
    if result.get("error"):
        body += "<h2>Message of the engine</h2><pre>" + escape(result["error"]) + "</pre>"
    body += "<h2>Result</h2>" + (html_search("Filter the rows…") + html_table(headers, rows, True) if rows else "<p>no rows</p>")
    return _finish(result["plugin"], [("Memory dump", result["memory"]), ("Started", result["started_at"]), ("Command", result["command"])], body)


def session_page(memory: str, runs: List[Dict], tables) -> str:
    """Every run of the session on one page; tables: (headers, rows) per run."""
    body = html_tiles([("Plugins run", str(len(runs)), ""), ("Failed", str(sum(r.get("rc") != 0 for r in runs)), "")])
    body += "<h2>Runs</h2>" + html_table(["Started", "Plugin", "Run", "Rows", "Command", "Message"],
                                         [[r["ts"], r["plugin"], _state(r), len(t[1]), r["command"], r.get("error") or ""] for r, t in zip(runs, tables)])
    body += html_search("Filter every table…")
    for run, (headers, rows) in zip(runs, tables):
        body += f"<h2>{escape(run['plugin'])}</h2>" + (html_table(headers, rows, True) if rows else "<p>no rows</p>")
    return _finish("Session", [("Memory dump", memory)], body)
