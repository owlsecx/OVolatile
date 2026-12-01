from __future__ import annotations

import re

from .palette import C, c

# ════════════════════════════════════════════════════════════════
#   OUTPUT LINE COLORIZER
# ════════════════════════════════════════════════════════════════

_HEADER_PAT = re.compile(
    r'^(Offset|PID|PPID|Name|Start|End|Prot|Type|Proto|State|'
    r'CommandLine|Path|Handle|Type|Base|Module|Address|Local|Foreign|'
    r'Inode|Size|Permissions|Volatility|Process)', re.IGNORECASE
)

def _colorize_line(line: str) -> str:
    lo = line.lower().rstrip()
    if not lo:
        return c(line, C.DGRAY)
    if lo.startswith(("[+]", "success")):
        return c(line, C.LIME)
    if lo.startswith(("[!]", "error", "failed", "exception", "traceback")):
        return c(line, C.CRIMSON)
    if lo.startswith(("warning", "warn")):
        return c(line, C.YELLOW)
    if lo.startswith(("volatility", "progress", "scanning", "stacking")):
        return c(line, C.DGRAY)
    if _HEADER_PAT.match(line):
        return c(line, C.GOLD, C.BOLD)
    if re.search(r'\b(SYSTEM|Administrator|root|NT AUTHORITY)\b', line, re.I):
        return c(line, C.CRIMSON)
    if re.search(r'\b(cmd\.exe|powershell|bash|sh|python|wget|curl|nc|netcat)\b', line, re.I):
        return c(line, C.ORANGE)
    if "\t" in line or re.search(r'  +\d', line):
        return c(line, C.WHITE)
    return c(line, C.GRAY)

