from __future__ import annotations

import csv
import json
import os
import re
from typing import Dict

from .palette import C, c
from .ui import _prompt, err, nfo, ok, ts_compact, warn
from .config import OVolatileConfig

# ════════════════════════════════════════════════════════════════
#   OUTPUT MANAGER  ─  the key interactive step
# ════════════════════════════════════════════════════════════════

def _save_txt(result: Dict, path: str):
    with open(path, "w", encoding="utf-8") as f:
        f.write("OVolatile v1.0.1  ─  Memory Forensics Report\n")
        f.write("=" * 70 + "\n")
        f.write(f"Date      : {result['started_at']}\n")
        f.write(f"Plugin    : {result['plugin']}\n")
        f.write(f"Memory    : {result['memory']}\n")
        f.write(f"Volatility: {result['vol_path']}\n")
        f.write(f"Command   : {result['command']}\n")
        f.write(f"RC        : {result['rc']}\n")
        f.write(f"Lines     : {result['line_count']}\n")
        f.write("─" * 70 + "\n\n")
        f.write(result["output"])
        f.write("\n\n" + "─" * 70 + "\n")
        f.write("owlsec.org  ·  khaled.s.haddad  ·  OVolatile v1.0.1  ·  2026\n")

def _save_json(result: Dict, path: str):
    summary = {k: v for k, v in result.items() if k != "output"}
    summary["output_preview"] = result["output"][:4000]
    summary["output_full_lines"] = result["line_count"]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

def _save_csv(result: Dict, path: str):
    """Best-effort CSV: parse tab/space-delimited output."""
    rows = []
    headers = []
    for line in result["output"].splitlines():
        if not line.strip():
            continue
        parts = re.split(r'\t|  {2,}', line.strip())
        if not headers:
            headers = parts
        else:
            rows.append(parts)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if headers:
            writer.writerow(headers)
        for row_data in rows:
            writer.writerow(row_data)

def prompt_output(result: Dict, cfg: OVolatileConfig) -> Dict[str, str]:
    """
    Interactive output menu — user decides exactly what to save and where.
    Returns dict of saved paths.
    """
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
    print(f"  {c('[4]', C.GOLD)}  {c('ALL ', C.WHITE)}─ Save TXT + JSON + CSV")
    print(f"  {c('[5]', C.GRAY)}  {c('NONE', C.WHITE)}─ Discard output (no file)")
    print()

    fmt_raw = _prompt("Select output format [1-5]", "1")
    fmt_map = {"1": "txt", "2": "json", "3": "csv", "4": "all", "5": "none",
               "txt": "txt", "json": "json", "csv": "csv", "all": "all", "none": "none"}
    fmt = fmt_map.get(fmt_raw.lower(), "txt")

    if fmt == "none":
        warn("Output discarded — no file saved.")
        return {}

    # Directory
    print()
    nfo(f"Default output directory: {c(default_dir, C.CYAN)}")
    custom_dir = _prompt("Output directory (Enter = use default)", default_dir)
    out_dir    = custom_dir.strip() or default_dir

    try:
        os.makedirs(out_dir, exist_ok=True)
    except Exception as e:
        err(f"Cannot create directory '{out_dir}': {e}")
        out_dir = default_dir
        os.makedirs(out_dir, exist_ok=True)

    # Optional custom filename prefix
    default_prefix = f"ovolatile_{plugin_safe}_{ts}"
    prefix = _prompt("Filename prefix (Enter = auto)", default_prefix)
    if not prefix:
        prefix = default_prefix

    saved: Dict[str, str] = {}
    print()

    def _do_save(ext: str, fn):
        path = os.path.join(out_dir, f"{prefix}.{ext}")
        try:
            fn(result, path)
            ok(f"{ext.upper()} → {c(path, C.TEAL)}")
            saved[ext] = path
        except Exception as e:
            err(f"Failed to save {ext.upper()}: {e}")

    if fmt in ("txt",  "all"): _do_save("txt",  _save_txt)
    if fmt in ("json", "all"): _do_save("json", _save_json)
    if fmt in ("csv",  "all"): _do_save("csv",  _save_csv)

    return saved

