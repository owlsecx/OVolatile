from __future__ import annotations

import shutil
from typing import Dict, List

# ════════════════════════════════════════════════════════════════
#   CONFIGURATION
# ════════════════════════════════════════════════════════════════

class OVolatileConfig:
    def __init__(self):
        self.vol_path:     str  = self._detect_vol()
        self.mem_path:     str  = ""
        self.output_dir:   str  = "ovolatile_results"
        self.max_lines:    int  = 10000
        self.auto_save:    bool = False   # if True, skip output prompt

    @staticmethod
    def _detect_vol() -> str:
        for name in ("vol", "vol3", "vol.py", "volatility3", "volatility"):
            if shutil.which(name):
                return name
        return "vol"

_CFG     = OVolatileConfig()
_HISTORY: List[Dict] = []

