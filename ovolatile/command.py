from __future__ import annotations

import os
import shlex
import shutil
from typing import List

from .ui import err, nfo
from .config import OVolatileConfig

# ════════════════════════════════════════════════════════════════
#   COMMAND BUILDER & VALIDATOR
# ════════════════════════════════════════════════════════════════

def build_command(cfg: OVolatileConfig, plugin: str, extra_args: str = "") -> List[str]:
    vol = cfg.vol_path.strip()
    mem = cfg.mem_path.strip()
    cmd = (["python3", vol] if vol.endswith(".py") else [vol])
    cmd += ["-f", mem, plugin]
    if extra_args.strip():
        try:
            cmd += shlex.split(extra_args.strip())
        except ValueError:
            cmd += extra_args.strip().split()
    return cmd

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
        if not os.path.isfile(vol):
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

