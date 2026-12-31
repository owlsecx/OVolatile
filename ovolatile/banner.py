from __future__ import annotations

from .identity import VERSION
from .palette import C, c, term_width

# ════════════════════════════════════════════════════════════════
#   BANNER
# ════════════════════════════════════════════════════════════════

def banner():
    w = term_width()
    logo_lines = [
        r"  ██████╗ ██╗   ██╗ ██████╗ ██╗      █████╗ ████████╗██╗██╗     ███████╗",
        r" ██╔═══██╗██║   ██║██╔═══██╗██║     ██╔══██╗╚══██╔══╝██║██║     ██╔════╝",
        r" ██║   ██║██║   ██║██║   ██║██║     ███████║   ██║   ██║██║     █████╗  ",
        r" ██║   ██║╚██╗ ██╔╝██║   ██║██║     ██╔══██║   ██║   ██║██║     ██╔══╝  ",
        r" ╚██████╔╝ ╚████╔╝ ╚██████╔╝███████╗██║  ██║   ██║   ██║███████╗███████╗",
        r"  ╚═════╝   ╚═══╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝╚══════╝╚══════╝",
    ]
    print()
    for line in logo_lines:
        print(c(line, C.CYAN, C.BOLD))
    print()
    tagline_l = c("  Advanced Memory Forensics Suite", C.TEAL, C.BOLD)
    tagline_r = c(f"{VERSION}  ·  owlsec.org", C.GRAY)
    print(f"{tagline_l}   {tagline_r}")
    sub = c("  Linux · Windows · macOS · 55+ Plugins · Multi-Format Export", C.DGRAY)
    print(sub)
    print()
    dev_line = (
        c("  Developer : ", C.DGRAY) + c("khaled.s.haddad", C.GOLD, C.BOLD) +
        c("   |   ", C.DGRAY) +
        c("Website : ", C.DGRAY) + c("owlsec.org", C.GOLD, C.BOLD) +
        c("   |   ", C.DGRAY) +
        c("AUTHORISED FORENSIC USE ONLY", C.CRIMSON, C.BOLD)
    )
    print(dev_line)
    print(c("─" * min(w, 80), C.CYAN, C.BOLD))
    print()

