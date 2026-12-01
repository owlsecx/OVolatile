from __future__ import annotations

from .palette import C, c

# ════════════════════════════════════════════════════════════════
#   PROGRESS BAR
# ════════════════════════════════════════════════════════════════

def progress_bar(current: int, total: int, label: str = "", width: int = 40) -> str:
    pct   = current / total if total else 0
    filled = int(width * pct)
    bar   = c("█" * filled, C.CYAN) + c("░" * (width - filled), C.DGRAY)
    pct_s = c(f"{pct*100:5.1f}%", C.GOLD)
    lbl   = c(f"  {label}", C.GRAY) if label else ""
    return f"  [{bar}] {pct_s}{lbl}"

