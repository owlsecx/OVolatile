from __future__ import annotations

import os
import shutil
import sys
import time

from .palette import C, c, term_width
from .banner import banner
from .helptext import show_help
from .ui import clear, err, now_str, pause
from .registry import ALL_PLUGINS
from .config import _CFG, _HISTORY
from .modules import (
    module_batch_run,
    module_browse_plugins,
    module_export,
    module_guide,
    module_history,
    module_plugin_info,
    module_run_plugin,
    module_settings,
)

#   MAIN MENU
# ════════════════════════════════════════════════════════════════

def main_menu():
    while True:
        clear()
        banner()

        cfg    = _CFG
        w      = min(term_width(), 80)
        now    = now_str()

        # Status bar
        vol_ok = bool(cfg.vol_path and
                      (shutil.which(cfg.vol_path) or os.path.isfile(cfg.vol_path)))
        mem_ok = bool(cfg.mem_path and os.path.isfile(cfg.mem_path))

        vol_s = c(cfg.vol_path or "not set", C.GREEN if vol_ok else C.CRIMSON)
        mem_s = c(os.path.basename(cfg.mem_path) if cfg.mem_path else "not set",
                  C.GREEN if mem_ok else C.CRIMSON)
        hist_s = c(str(len(_HISTORY)), C.GOLD)

        print(f"  {c('◈ vol3:', C.DGRAY)} {vol_s}   "
              f"{c('◈ dump:', C.DGRAY)} {mem_s}   "
              f"{c('◈ history:', C.DGRAY)} {hist_s}   "
              f"{c(now, C.DGRAY)}")
        print()

        # Menu items
        items = [
            ("1", "Run Plugin      ", "Execute any Volatility 3 plugin",            C.GREEN),
            ("2", "Browse Plugins  ", f"Search & pick from {len(ALL_PLUGINS)} categorised plugins", C.CYAN),
            ("3", "Batch Run       ", "Run multiple plugins in sequence",            C.YELLOW),
            ("4", "History         ", f"View {len(_HISTORY)} past runs & export",   C.MAGENTA),
            ("5", "Export Session  ", "Save complete session report",                C.ORANGE),
            ("6", "Analysis Guide  ", "Recommended workflows (Linux/Win/macOS)",    C.BLUE),
            ("7", "Settings        ", "Paths, output format, behaviour",             C.GRAY),
            ("8", "Plugin Info     ", "Description & args for any plugin",           C.TEAL),
        ]

        for num, name, desc, clr in items:
            print(f"  {c(f'[{num}]', clr, C.BOLD)}  {c(name, C.WHITE)}  {c('─ ' + desc, C.DGRAY)}")

        print()
        print(f"  {c('[H]', C.GOLD, C.BOLD)}  {c('Help            ', C.WHITE)}  "
              f"{c('─ Full help, tips, output formats', C.DGRAY)}")
        print(f"  {c('[0]', C.CRIMSON, C.BOLD)}  {c('Exit', C.WHITE)}")
        print()
        print(c("─" * (w - 2), C.CYAN))

        choice = ""
        try:
            choice = input(c("\n  [»] ", C.GOLD) + c("Select option: ", C.WHITE)).strip().upper()
        except EOFError:
            print(c("\n  ✔  Goodbye — owlsec.org  🦉\n", C.GREEN))
            sys.exit(0)
        except KeyboardInterrupt:
            pass

        dispatch = {
            "0": lambda: (print(c("\n  ✔  Goodbye — owlsec.org  🦉\n", C.GREEN)), sys.exit(0)),
            "H": lambda: (clear(), banner(), show_help(), pause()),
            "1": lambda: (module_run_plugin(),    pause()),
            "2": lambda: (module_browse_plugins(),pause()),
            "3": lambda: (module_batch_run(),     pause()),
            "4": lambda: (module_history(),       pause()),
            "5": lambda: (module_export(),        pause()),
            "6": lambda: (module_guide(),         pause()),
            "7": lambda: (module_settings(),      pause()),
            "8": lambda: (module_plugin_info(),   pause()),
        }

        action = dispatch.get(choice)
        if action:
            action()
        else:
            err("Invalid option — enter a number [0-8] or H for help.")
            time.sleep(1)

