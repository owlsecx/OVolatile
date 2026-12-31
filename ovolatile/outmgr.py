from __future__ import annotations

import csv
import json
import os
import re
from typing import Dict, List, Tuple

from .palette import C, c
from .ui import _prompt, _prompt_path, err, nfo, ok, ts_compact, warn
from .config import OVolatileConfig
from .identity import VERSION
from .page import result_page

# ════════════════════════════════════════════════════════════════
#   OUTPUT MANAGER  ─  the key interactive step
# ════════════════════════════════════════════════════════════════

def _save_txt(result: Dict, path: str):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"OVolatile {VERSION}  ─  Memory Forensics Report\n")
        f.write("=" * 70 + "\n")
        f.write(f"Date      : {result['started_at']}\n")
        f.write(f"Plugin    : {result['plugin']}\n")
        f.write(f"Memory    : {result['memory']}\n")
        f.write(f"Volatility: {result['vol_path']}\n")
        f.write(f"Command   : {result['command']}\n")
        f.write(f"RC        : {result['rc']}\n")
        f.write(f"Lines     : {result['line_count']}\n")
        if result.get("error"):
            f.write(f"Error     : {result['error']}\n")
        f.write("─" * 70 + "\n\n")
        f.write(result["output"])
        f.write("\n\n" + "─" * 70 + "\n")
        f.write(f"owlsec.org  ·  khaled.s.haddad  ·  OVolatile {VERSION}  ·  2026\n")

def parse_table(output: str) -> Tuple[List[str], List[List[str]]]:
    """Header and rows of the text Volatility prints: a line with its name, an
    empty line, then the table with one tab between two columns."""
    lines = [s for s in output.splitlines() if s.strip()]
    if lines and lines[0].startswith("Volatility 3 Framework"):
        lines = lines[1:]
    if not lines:
        return [], []
    return lines[0].split("\t"), [s.split("\t") for s in lines[1:]]

def _save_json(result: Dict, path: str):
    headers, rows = parse_table(result["output"])
    data = {**result, "columns": headers, "rows": rows}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def _save_csv(result: Dict, path: str):
    headers, rows = parse_table(result["output"])
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

def _save_html(result: Dict, path: str):
    with open(path, "w", encoding="utf-8", errors="replace") as f:
        f.write(result_page(result, *parse_table(result["output"])))

SAVERS = {"txt": _save_txt, "json": _save_json, "csv": _save_csv, "html": _save_html}

def save_result(result: Dict, out_dir: str, prefix: str, fmt: str) -> Dict[str, str]:
    """Write one format or "all"; returns the paths. Nothing is overwritten."""
    saved: Dict[str, str] = {}
    for ext, fn in SAVERS.items():
        if fmt not in (ext, "all"):
            continue
        path, n = os.path.join(out_dir, f"{prefix}.{ext}"), 1
        while os.path.exists(path):
            n += 1
            path = os.path.join(out_dir, f"{prefix}_{n}.{ext}")
        try:
            fn(result, path)
            ok(f"{ext.upper()} → {c(path, C.TEAL)}")
            saved[ext] = path
        except OSError as e:
            err(f"Failed to save {ext.upper()}: {e}")
    return saved

def prompt_output(result: Dict, cfg: OVolatileConfig) -> Dict[str, str]:
    """
    Interactive output menu — user decides exactly what to save and where.
    Returns dict of saved paths.
    """
    if cfg.auto_save:                           # chosen in the settings: no questions
        try:
            os.makedirs(cfg.output_dir, exist_ok=True)
        except OSError as e:
            err(f"Cannot create directory '{cfg.output_dir}': {e}")
            return {}
        return save_result(result, cfg.output_dir, f"ovolatile_{result['plugin'].replace('.', '_')}_{ts_compact()}", "all")
    print()
    print(c("  ╔══════════════════════════════════════════════════╗", C.CYAN, C.BOLD))
    print(c("  ║", C.CYAN) + c("   💾  OUTPUT MANAGER — What do you want to save?  ", C.GOLD, C.BOLD) + c("  ║", C.CYAN))
    print(c("  ╚══════════════════════════════════════════════════╝", C.CYAN, C.BOLD))
    print()

    plugin_safe = result["plugin"].replace(".", "_")
    ts          = ts_compact()
    default_dir = cfg.output_dir

    # Stats preview
    nfo(f"Plugin  : {c(result['plugin'], C.CYAN)}")
    nfo(f"Output  : {c(str(result['line_count']), C.WHITE)} lines  ·  {c(str(len(result['output'])), C.WHITE)} bytes")
    _rc = result.get('rc')
    _status = c('OK', C.GREEN) if _rc == 0 else c(f'RC={_rc}', C.RED)
    nfo(f"Status  : {_status}")
    print()

    print(f"  {c('[1]', C.CYAN)}  {c('TXT ', C.WHITE)}─ Plain text report")
    print(f"  {c('[2]', C.CYAN)}  {c('JSON', C.WHITE)}─ Structured JSON report")
    print(f"  {c('[3]', C.CYAN)}  {c('CSV ', C.WHITE)}─ Tabular CSV (spreadsheet-ready)")
    print(f"  {c('[4]', C.GOLD)}  {c('ALL ', C.WHITE)}─ Save TXT + JSON + CSV + HTML")
    print(f"  {c('[6]', C.CYAN)}  {c('HTML', C.WHITE)}─ One self-contained page")
    print(f"  {c('[5]', C.GRAY)}  {c('NONE', C.WHITE)}─ Discard output (no file)")
    print()

    fmt_raw = _prompt("Select output format [1-6]", "1")
    fmt_map = {"1": "txt", "2": "json", "3": "csv", "4": "all", "5": "none", "6": "html",
               "txt": "txt", "json": "json", "csv": "csv", "all": "all", "none": "none", "html": "html"}
    fmt = fmt_map.get(fmt_raw.lower(), "txt")

    if fmt == "none":
        warn("Output discarded — no file saved.")
        return {}

    # Directory
    print()
    nfo(f"Default output directory: {c(default_dir, C.CYAN)}")
    custom_dir = _prompt_path("Output directory (Enter = use default)", default_dir)
    out_dir    = custom_dir.strip() or default_dir

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as e:
        err(f"Cannot create directory '{out_dir}': {e}")
        return {}

    # Optional custom filename prefix
    default_prefix = f"ovolatile_{plugin_safe}_{ts}"
    prefix = _prompt("Filename prefix (Enter = auto)", default_prefix)
    prefix = re.sub(r"[^\w.-]+", "_", prefix).strip("._") or default_prefix

    print()
    return save_result(result, out_dir, prefix, fmt)
