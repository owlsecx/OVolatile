from __future__ import annotations

import sys
from pathlib import Path

from .palette import C, c
from .registry import ALL_PLUGINS, PLUGIN_GROUPS
from .guidedata import ANALYSIS_GUIDE
from .config import OVolatileConfig
from .colorizer import _colorize_line
from .command import _validate_config, build_command

# ════════════════════════════════════════════════════════════════
#   ENTRY POINT
# ════════════════════════════════════════════════════════════════


def run_self_test() -> int:
    """Offline Volatility-wrapper self-test. No memory dump / no vol binary required.
    Distinct from OMem (live Linux RAM forensics)."""
    import tempfile, shutil as _sh
    sandbox = Path(tempfile.mkdtemp(prefix="ovolatile_selftest_", dir="/tmp"))
    passed = failed = 0
    def check(name, cond):
        nonlocal passed, failed
        mark = c("[ OK ]", C.GREEN) if cond else c("[FAIL]", C.RED)
        print(f"  {mark} {name}")
        if cond: passed += 1
        else:    failed += 1
    print(c("  OVolatile Self-Test  (offline / sandboxed)", C.CYAN + C.BOLD))
    print(c("  Scope: Volatility 3 plugin orchestration — NOT OMem live RAM capture", C.DGRAY))
    try:
        check("plugin registry populated", len(ALL_PLUGINS) >= 40)
        check("Windows group present", "windows.pslist.PsList" in ALL_PLUGINS or any("pslist" in p.lower() for p in ALL_PLUGINS))
        check("Linux group present", any("linux" in p.lower() for p in ALL_PLUGINS))
        check("PLUGIN_GROUPS has triage keys", "WINDOWS_TRIAGE" in PLUGIN_GROUPS or "Windows" in str(PLUGIN_GROUPS) or len(PLUGIN_GROUPS) >= 3)

        cfg = OVolatileConfig()
        cfg.vol_path = str(sandbox / "fake_vol.py")
        cfg.mem_path = str(sandbox / "fake.mem")
        (sandbox / "fake_vol.py").write_text("#!/usr/bin/env python3\nprint('fake')\n", encoding="utf-8")
        (sandbox / "fake.mem").write_bytes(b"\x00" * 64)
        cmd = build_command(cfg, "windows.pslist.PsList")
        check("build_command includes -f mem path", cfg.mem_path in cmd and "windows.pslist.PsList" in cmd)
        check("validate_config accepts fake paths", _validate_config(cfg, check_mem=True) is True)

        # colorizer smoke
        colored = _colorize_line("PID\tPPID\tName")
        check("header line colorizer returns str", isinstance(colored, str) and len(colored) > 0)
        check("ANALYSIS_GUIDE has OS keys", len(ANALYSIS_GUIDE) >= 2)

        out = sandbox / "plugins.txt"
        out.write_text("\n".join(ALL_PLUGINS[:10]), encoding="utf-8")
        check("sandbox plugin list written", out.is_file())
    except Exception as e:
        print(c(f"  [FAIL] crashed: {e}", C.CRIMSON))
        failed += 1
    finally:
        try: _sh.rmtree(sandbox, ignore_errors=True)
        except Exception: pass
    if failed == 0:
        print(c(f"  [✔] ALL {passed} CHECKS PASSED — Volatility wrapper healthy.", C.LIME))
        return 0
    print(c(f"  [✘] {failed} FAILED, {passed} passed.", C.CRIMSON))
    return 1


def _signal_handler(sig, frame):
    print(c("\n\n  ⚠  Signal received — owlsec.org  🦉\n", C.ORANGE))
    sys.exit(0)

