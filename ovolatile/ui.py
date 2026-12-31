from __future__ import annotations

import os
import sys
from datetime import datetime
from typing import List

from .palette import C, c, term_width

# ════════════════════════════════════════════════════════════════
#   HELPER UI PRIMITIVES
# ════════════════════════════════════════════════════════════════

def clear():
    if sys.stdout.isatty():
        print("\033[H\033[2J\033[3J", end="", flush=True)

def pause():
    input(c("\n  [↩] Press Enter to continue … ", C.GOLD))

def print_header(title: str, subtitle: str = ""):
    w = min(term_width(), 80)
    print()
    print(c("╔" + "═" * (w - 2) + "╗", C.CYAN, C.BOLD))
    t_pad = w - 2 - 2 - len(title)
    print(c("║", C.CYAN) + c("  " + title, C.GOLD, C.BOLD) +
          " " * max(0, t_pad) + c("║", C.CYAN))
    if subtitle:
        s_pad = w - 2 - 2 - len(subtitle)
        print(c("║", C.CYAN) + c("  " + subtitle, C.GRAY) +
              " " * max(0, s_pad) + c("║", C.CYAN))
    print(c("╚" + "═" * (w - 2) + "╝", C.CYAN, C.BOLD))
    print()

def section(title: str):
    print()
    print(c("  ┌─ ", C.CYAN) + c(title, C.GOLD, C.BOLD))

def row(key: str, val, kw: int = 22, val_color=None):
    vc  = val_color or C.WHITE
    pad = kw - len(str(key))
    print("  " + c("│ ", C.CYAN) + c(str(key) + ":" + " " * max(pad, 1), C.CYAN) +
          c(str(val), vc))

def ok(msg: str):
    print("  " + c("  ✔  ", C.GREEN, C.BOLD) + c(msg, C.WHITE))

def err(msg: str):
    print("  " + c("  ✘  ", C.CRIMSON, C.BOLD) + c(msg, C.RED))

def warn(msg: str):
    print("  " + c("  ⚠  ", C.ORANGE, C.BOLD) + c(msg, C.YELLOW))

def nfo(msg: str):
    print("  " + c("  ●  ", C.TEAL) + c(msg, C.GRAY))

def hdr2(msg: str):
    print()
    print(c("  ══ ", C.CYAN) + c(msg, C.WHITE, C.BOLD) + c(" ══", C.CYAN))

def divider(ch: str = "─", clr=C.DGRAY):
    print(c("  " + ch * (min(term_width(), 78) - 2), clr))

def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def ts_compact() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def _prompt(label: str, default: str = "") -> str:
    hint = f" [{c(default, C.DGRAY)}]" if default else ""
    val = input(c("  [»] ", C.GOLD) + c(f"{label}", C.WHITE) + hint + c(": ", C.GOLD)).strip()
    return val if val else default

def _prompt_path(label: str, default: str = "") -> str:
    """A path as typed, dragged into the window (quotes) or with ~."""
    return os.path.expanduser(_prompt(label, default).strip("'\""))

def _prompt_bool(label: str, default: bool = False) -> bool:
    d   = c("Y", C.GREEN) + c("/n", C.DGRAY) if default else c("y", C.DGRAY) + c("/N", C.RED)
    raw = input(c("  [»] ", C.GOLD) + c(f"{label} [", C.WHITE) + d + c("]: ", C.WHITE)).strip().lower()
    if not raw:
        return default
    return raw in ("y", "yes", "1", "true")

def _prompt_int(label: str, default: int, lo: int = 1, hi: int = 9999) -> int:
    raw = _prompt(label, str(default))
    try:
        return max(lo, min(hi, int(raw)))
    except ValueError:
        return default

def _prompt_choice(label: str, choices: List[str], default: str = "") -> str:
    """Present numbered choices and return selected string."""
    for i, ch in enumerate(choices, 1):
        print(f"  {c(f'[{i}]', C.CYAN)}  {c(ch, C.WHITE)}")
    raw = _prompt(label, default or "1")
    try:
        idx = int(raw) - 1
        if 0 <= idx < len(choices):
            return choices[idx]
    except ValueError:
        for ch in choices:
            if raw.lower() == ch.lower():
                return ch
    return default or choices[0]

