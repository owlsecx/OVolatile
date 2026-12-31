from __future__ import annotations

from .identity import VERSION
import textwrap

from .palette import C, c, strip_ansi, term_width

# ════════════════════════════════════════════════════════════════
#   HELP SYSTEM  (rich, multi-section)
# ════════════════════════════════════════════════════════════════

def show_help():
    w   = min(term_width(), 82)
    box = w - 4

    def _top():
        print(c("╔" + "═" * box + "╗", C.CYAN, C.BOLD))

    def _bot():
        print(c("╚" + "═" * box + "╝", C.CYAN, C.BOLD))

    def _mid():
        print(c("╠" + "═" * box + "╣", C.CYAN))

    def _sep():
        print(c("║", C.CYAN) + c("  " + "─" * (box - 2), C.DGRAY) + c("║", C.CYAN))

    def _row(left="", right="", lw=35):
        raw_l = strip_ansi(left)
        raw_r = strip_ansi(right)
        gap   = max(0, lw - len(raw_l))
        content = "  " + left + " " * gap + right
        raw_content = "  " + raw_l + " " * gap + raw_r
        pad = box - len(raw_content)
        print(c("║", C.CYAN) + content + " " * max(0, pad) + c("║", C.CYAN))

    def _title(text, clr=C.GOLD, C2=C.BOLD):
        inner = "  ◈ " + text
        raw   = strip_ansi(inner)
        pad   = box - len(raw)
        print(c("║", C.CYAN) + c(inner, clr, C2) + " " * max(0, pad) + c("║", C.CYAN))

    def _blank():
        print(c("║", C.CYAN) + " " * box + c("║", C.CYAN))

    def _text(text, indent=4, color1=C.DGRAY):
        # word-wrap
        avail = box - indent - 2
        wrapped = textwrap.wrap(strip_ansi(text), avail)
        for line in wrapped:
            inner = " " * indent + line
            pad   = box - len(inner)
            print(c("║", C.CYAN) + c(" " * indent, "") + c(line, color1) +
                  " " * max(0, pad) + c("║", C.CYAN))

    def _kv(key, val, kclr=C.CYAN, vclr=C.WHITE, indent=4):
        ks  = strip_ansi(key)
        vs  = strip_ansi(val)
        kp  = 24
        gap = max(0, kp - len(ks))
        raw   = " " * indent + ks + " " * gap + vs
        pad   = box - len(raw)
        print(c("║", C.CYAN) + " " * indent + c(key, kclr) +
              " " * gap + c(val, vclr) +
              " " * max(0, pad) + c("║", C.CYAN))

    # ─── render ───────────────────────────────────────────────
    print()
    _top()
    # Header
    hdr = f"  OVolatile {VERSION}  ─  Memory Forensics Help"
    pad = box - len(hdr)
    print(c("║", C.CYAN) + c(hdr, C.GOLD, C.BOLD) + " " * max(0, pad) + c("║", C.CYAN))
    _mid()
    _blank()

    # OVERVIEW
    _title("OVERVIEW", C.TEAL)
    _blank()
    _text("OVolatile is a professional Volatility 3 wrapper built for "
          "Debian-based forensics systems. It provides a rich interactive "
          "TUI for memory dump analysis, plugin execution, and multi-format "
          "report generation.", indent=4, color1=C.WHITE)
    _blank()
    _sep()

    # MAIN MENU OPTIONS
    _blank()
    _title("MAIN MENU OPTIONS", C.GOLD)
    _blank()
    opts = [
        ("[1]", "Run Plugin",       "Execute any Volatility 3 plugin directly"),
        ("[2]", "Browse Plugins",   "Search & pick from 55+ categorised plugins"),
        ("[3]", "Batch Run",        "Run multiple plugins in sequence"),
        ("[4]", "History",          "View & export previous run commands"),
        ("[5]", "Export Session",   "Save full session report to file"),
        ("[6]", "Analysis Guide",   "Recommended workflows per OS"),
        ("[7]", "Settings",         "Configure paths, output, and behaviour"),
        ("[8]", "Plugin Info",      "Show description & args for any plugin"),
        ("[H]", "Help",             "This screen"),
        ("[0]", "Exit",             "Quit OVolatile"),
    ]
    for num, name, desc in opts:
        _kv(c(num, C.CYAN, C.BOLD) + "  " + c(name, C.WHITE, C.BOLD),
            c(desc, C.GRAY), kclr="", vclr="", indent=4)
    _blank()
    _sep()

    # COMMAND LINE
    _blank()
    _title("COMMAND LINE", C.GOLD)
    _blank()
    for flag, desc in (("--settings DUMP", "Start with this memory dump"), ("--self-test", "Offline check, no dump, no vol"),
                       ("--version", "Show the version"), ("--help", "This screen")):
        _kv(c(flag, C.CYAN), c(desc, C.GRAY), kclr="", vclr="", indent=4)
    _blank()
    _sep()

    # OUTPUT MANAGEMENT
    _blank()
    _title("OUTPUT MANAGEMENT  ─  You Choose Where Results Go", C.GOLD)
    _blank()
    _text("OVolatile never silently saves files. After each plugin run, "
          "you are presented with an output menu to choose exactly what "
          "to save and where.", indent=4, color1=C.WHITE)
    _blank()
    fmts = [
        ("TXT  ", "Plain-text report with header metadata"),
        ("JSON ", "Structured machine-readable report"),
        ("CSV  ", "Tabular data (ideal for spreadsheet analysis)"),
        ("HTML ", "One self-contained page with a filter"),
        ("ALL  ", "Save every format"),
        ("NONE ", "Discard output (no file written)"),
    ]
    for fmt, desc in fmts:
        _kv(c(fmt, C.TEAL, C.BOLD), c(desc, C.GRAY), indent=6)
    _blank()
    _text("Output directory is configurable per-session in Settings [7]. "
          "Default is ./ovolatile_results/", indent=4, color1=C.DGRAY)
    _blank()
    _sep()

    # PLUGIN GROUPS
    _blank()
    _title("PLUGIN GROUPS", C.GOLD)
    _blank()
    groups = [
        ("General ",  "3 plugins",  "banners · isfinfo · layerwriter"),
        ("Linux   ", "18 plugins",  "pslist · malfind · bash · sockstat · elfs …"),
        ("Windows ", "24 plugins",  "pslist · malfind · hashdump · ssdt · dlllist …"),
        ("macOS   ", "10 plugins",  "pslist · bash · netstat · check_syscall …"),
    ]
    for grp, cnt, ex in groups:
        _kv(c(grp, C.CYAN, C.BOLD) + c(cnt, C.DGRAY),
            c(ex, C.GRAY), indent=4)
    _blank()
    _sep()

    # BATCH QUICK SETS
    _blank()
    _title("BATCH QUICK SETS", C.GOLD)
    _blank()
    qs = [
        ("Linux Triage  ", "6 plugins",  "banners · pslist · pstree · bash · sockstat · malfind"),
        ("Windows Triage", "7 plugins",  "banners · pslist · pstree · cmdline · netscan · malfind · hashdump"),
        ("macOS Triage  ", "5 plugins",  "banners · pslist · bash · netstat · malfind"),
        ("Full Scan     ", "all plugins","All plugins in selected OS group"),
    ]
    for name, cnt, ex in qs:
        _kv(c(name, C.ORANGE, C.BOLD) + "  " + c(cnt, C.DGRAY),
            c(ex, C.GRAY), indent=4)
    _blank()
    _sep()

    # ANALYSIS TIPS
    _blank()
    _title("ANALYSIS TIPS", C.GOLD)
    _blank()
    tips = [
        "Run banners.Banners first to confirm OS and kernel version.",
        "Use pstree before malfind to understand normal process hierarchy.",
        "malfind + check_modules together reveal most rootkit activity.",
        "For Windows credential hunting: hashdump → lsadump → printkey.",
        "linux.check_idt anomalies often indicate kernel-level hooking.",
        "Use Batch Quick Sets for fast triage on unknown memory images.",
        "Export JSON and pipe to jq for powerful post-processing.",
    ]
    for i, tip in enumerate(tips, 1):
        _kv(c(f"  {i:02d}.", C.GOLD), c(tip, C.GRAY), indent=2)
    _blank()
    _sep()

    # REQUIREMENTS
    _blank()
    _title("REQUIREMENTS", C.GOLD)
    _blank()
    reqs = [
        ("Python",      "3.8+"),
        ("Volatility 3","pip install volatility3  OR  git clone"),
        ("Platform",    "Debian Linux (Ubuntu, Kali, Parrot, etc.)"),
        ("Memory dump", ".raw .vmem .mem .dmp or any supported format"),
    ]
    for k, v in reqs:
        _kv(c(k, C.CYAN), c(v, C.WHITE), indent=4)
    _blank()

    # Footer
    _mid()
    footer = f"  owlsec.org  ·  khaled.s.haddad  ·  OVolatile {VERSION}  ·  2026"
    pad    = box - len(footer)
    print(c("║", C.CYAN) + c(footer, C.DGRAY) +
          " " * max(0, pad) + c("║", C.CYAN))
    _bot()
    print()

