from __future__ import annotations

import os
import shlex
import shutil
import sys
from typing import Dict, List

from .ui import err, nfo
from .config import OVolatileConfig

# ════════════════════════════════════════════════════════════════
#   COMMAND BUILDER & VALIDATOR
# ════════════════════════════════════════════════════════════════

def build_command(cfg: OVolatileConfig, plugin: str, extra_args: str = "") -> List[str]:
    vol = cfg.vol_path.strip()
    mem = cfg.mem_path.strip()
    if not os.path.isfile(vol):
        vol = shutil.which(vol) or vol          # also a vol.py that is on the PATH
    cmd = (["python3", vol] if vol.endswith(".py") else [vol])
    cmd += ["-q", "-f", mem, plugin]            # -q: no progress lines between the results
    if extra_args.strip():
        try:
            cmd += shlex.split(extra_args.strip())
        except ValueError:
            cmd += extra_args.strip().split()
    return cmd

def clean_env() -> Dict[str, str]:
    """The packaged program changes the library path; Volatility needs the old one."""
    env = dict(os.environ)
    if getattr(sys, "frozen", False):
        for name in [n for n in env if n.startswith("_PYI") or n == "_MEIPASS2"]:
            del env[name]
        for name in ("LD_LIBRARY_PATH", "LIBPATH"):
            old = env.pop(name + "_ORIG", None)
            env.pop(name, None)
            if old:
                env[name] = old
    return env

def _validate_config(cfg: OVolatileConfig, check_mem: bool = True) -> bool:
    vol = cfg.vol_path.strip()
    if not vol:
        err("Volatility path not set.  Go to Settings [7].")
        return False
    if not vol.endswith(".py"):
        if not shutil.which(vol) and not os.path.isfile(vol):
            err(f"Volatility binary not found: '{vol}'")
            nfo("Set the correct path in Settings [7]  (e.g. /opt/volatility3/vol.py)")
            return False
    else:
        if not os.path.isfile(vol) and not shutil.which(vol):
            err(f"vol.py not found: '{vol}'")
            return False

    if check_mem:
        mem = cfg.mem_path.strip()
        if not mem:
            err("Memory dump path not set.  Go to Settings [7].")
            return False
        if not os.path.isfile(mem):
            err(f"Memory dump not found: '{mem}'")
            return False
    return True

