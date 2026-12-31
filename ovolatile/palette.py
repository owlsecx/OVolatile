from __future__ import annotations

import os
import re
import sys

# ════════════════════════════════════════════════════════════════
#   TERMINAL COLORS & STYLES
# ════════════════════════════════════════════════════════════════

class C:
    # Core
    RED      = "\033[91m"
    GREEN    = "\033[92m"
    YELLOW   = "\033[93m"
    BLUE     = "\033[94m"
    MAGENTA  = "\033[95m"
    CYAN     = "\033[96m"
    WHITE    = "\033[97m"
    # Styles
    BOLD     = "\033[1m"
    DIM      = "\033[2m"
    ITALIC   = "\033[3m"
    UNDERLINE= "\033[4m"
    BLINK    = "\033[5m"
    REVERSE  = "\033[7m"
    # Extended
    ORANGE   = "\033[38;5;208m"
    PURPLE   = "\033[38;5;141m"
    TEAL     = "\033[38;5;87m"
    GOLD     = "\033[38;5;220m"
    CRIMSON  = "\033[38;5;196m"
    LIME     = "\033[38;5;154m"
    PINK     = "\033[38;5;213m"
    NAVY     = "\033[38;5;27m"
    GRAY     = "\033[38;5;245m"
    DGRAY    = "\033[38;5;238m"
    # Backgrounds
    BG_RED   = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_CYAN  = "\033[46m"
    BG_BLACK = "\033[40m"
    BG_BLUE  = "\033[44m"
    RESET    = "\033[0m"

if not sys.stdout.isatty() or os.environ.get("NO_COLOR"):
    for _name in [n for n in vars(C) if n.isupper()]:
        setattr(C, _name, "")

def c(text, *styles) -> str:
    return "".join(styles) + str(text) + C.RESET

def strip_ansi(text: str) -> str:
    return re.sub(r'\033\[[0-9;]*m', '', text)

def term_width() -> int:
    try:
        return max(80, os.get_terminal_size().columns)
    except Exception:
        return 100

