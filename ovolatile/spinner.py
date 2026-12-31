from __future__ import annotations

import threading
import time

from .palette import C, c

# ════════════════════════════════════════════════════════════════
#   SPINNER
# ════════════════════════════════════════════════════════════════

class Spinner:
    FRAMES = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]

    def __init__(self, label: str = "Processing"):
        self.label   = label
        self._stop   = threading.Event()
        self._thread = threading.Thread(target=self._spin, daemon=True)

    def _spin(self):
        idx = 0
        while not self._stop.is_set():
            fr = self.FRAMES[idx % len(self.FRAMES)]
            print(c(f"\r  {fr}  {self.label} …", C.CYAN), end="", flush=True)
            idx += 1
            time.sleep(0.08)

    def start(self):
        self._thread.start()

    def stop(self, clear_line: bool = True):
        self._stop.set()
        self._thread.join()
        if clear_line:
            print("\r" + " " * 60 + "\r", end="", flush=True)

