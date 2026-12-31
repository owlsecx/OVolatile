from __future__ import annotations

import argparse
import os
import sys

from .palette import c, C
from .banner import banner
from .helptext import show_help
from .config import _CFG
from .identity import DEVELOPER, VERSION, WEBSITE
from .interrupt import single_interrupt
from .menu import main_menu
from .selftest import run_self_test


def main():
    ap = argparse.ArgumentParser(prog="OVolatile", add_help=False)
    ap.add_argument("-h", "--help", action="store_true")
    ap.add_argument("-v", "--version", action="store_true")
    ap.add_argument("-T", "-t", "--self-test", action="store_true")
    ap.add_argument("-s", "--settings", metavar="DUMP")
    args = ap.parse_args()

    if args.help:
        banner()
        show_help()
        sys.exit(0)
    if args.version:
        print(c(f"OVolatile {VERSION}  ─  {WEBSITE}  ─  {DEVELOPER}", C.CYAN))
        sys.exit(0)
    if args.self_test:
        banner()
        sys.exit(run_self_test())
    if args.settings:
        if not os.path.isfile(args.settings):
            print(c(f"  ✘  Memory dump not found: {args.settings}", C.CRIMSON), file=sys.stderr)
            sys.exit(1)
        _CFG.mem_path = args.settings

    single_interrupt()
    try:
        main_menu()
    except KeyboardInterrupt:
        print(c("\n\n  ✔  Terminated — owlsec.org  🦉\n", C.GOLD))
        sys.exit(130)
    except EOFError:
        print(c("\n\n  ✔  Goodbye — owlsec.org  🦉\n", C.GREEN))
        sys.exit(0)
