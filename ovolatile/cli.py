from __future__ import annotations

import os
import sys
import signal

from .palette import c, C
from .banner import banner
from .helptext import show_help
from .config import _CFG
from .menu import main_menu
from .selftest import run_self_test, _signal_handler


def main():
    signal.signal(signal.SIGINT,  _signal_handler)
    signal.signal(signal.SIGTERM, _signal_handler)

    # Parse basic CLI args
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ("--self-test", "-t") or sys.argv[1] in ("--self-test", "-T"):
            banner(); sys.exit(run_self_test())
        if arg in ("-h", "--help", "help"):
            banner()
            show_help()
            sys.exit(0)
        elif arg in ("-v", "--version", "version"):
            print(c("OVolatile v1.0.1  ─  owlsec.org  ─  khaled.s.haddad", C.CYAN))
            sys.exit(0)
        elif arg in ("-s", "--settings"):
            # Quick: set memory path from CLI
            if len(sys.argv) > 2 and os.path.isfile(sys.argv[2]):
                _CFG.mem_path = sys.argv[2]
                print(c(f"  Memory dump set: {sys.argv[2]}", C.GREEN))

    try:
        main_menu()
    except KeyboardInterrupt:
        print(c("\n\n  ✔  Terminated — owlsec.org  🦉\n", C.GOLD))
    except SystemExit:
        pass
    except Exception as e:
        print(c(f"\n  ✘  Fatal error: {e}", C.CRIMSON))
        import traceback
        traceback.print_exc()
        sys.exit(1)
