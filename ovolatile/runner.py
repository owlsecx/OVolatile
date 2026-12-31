from __future__ import annotations

import shlex
import subprocess
import tempfile
from typing import Dict, List

from .palette import C, c
from .ui import divider, err, nfo, now_str, warn
from .config import OVolatileConfig, _HISTORY
from .colorizer import _colorize_line
from .command import build_command, clean_env
from .identity import VERSION

# ════════════════════════════════════════════════════════════════
#   CORE PLUGIN RUNNER
# ════════════════════════════════════════════════════════════════

def _last_words(text: str) -> str:
    """The lines of an error message that say something, without progress."""
    lines = [s.strip() for s in text.replace("\r", "\n").splitlines()]
    lines = [s for s in lines if s and not s.startswith(("Progress:", "Volatility 3 Framework", "usage:", "File \"", "Traceback"))]
    return " · ".join(lines[-4:])[:600]

def run_plugin(
    cfg: OVolatileConfig,
    plugin: str,
    extra_args: str = "",
    live: bool = True,
    label: str = "",
) -> Dict:
    cmd      = build_command(cfg, plugin, extra_args)
    lines:   List[str] = []
    started  = now_str()
    error_msg = ""
    rc        = None
    proc      = None
    messages  = tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace")   # what the engine says, apart from the results

    if live:
        nfo(f"Command : {c(shlex.join(cmd), C.DGRAY)}")
        divider()
        print()

    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=messages,
            text=True,
            errors="replace",
            bufsize=1,
            env=clean_env(),
        )
        line_count = 0
        for raw_line in proc.stdout:
            lines.append(raw_line)
            line_count += 1
            if live:
                if line_count <= cfg.max_lines:
                    print(_colorize_line(raw_line.rstrip()))
                elif line_count == cfg.max_lines + 1:
                    warn(f"Live output capped at {cfg.max_lines} lines. Full output saved to file.")
        proc.wait()
        rc = proc.returncode
        messages.seek(0)
        error_msg = _last_words(messages.read()) if rc else ""
        if error_msg:
            err(error_msg)

    except FileNotFoundError:
        error_msg = f"Binary not found: '{cfg.vol_path}'"
        err(error_msg)
        nfo("Install Volatility 3:  pip install volatility3")
    except KeyboardInterrupt:
        if proc:
            proc.terminate()
            try:
                proc.wait(5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
        warn("Analysis interrupted by user (Ctrl+C).")
        error_msg = "interrupted"
    except Exception as e:
        error_msg = str(e)
        err(f"Execution error: {e}")

    messages.close()

    result = {
        "tool":        "OVolatile",
        "version":     VERSION,
        "developer":   "khaled.s.haddad",
        "website":     "owlsec.org",
        "started_at":  started,
        "completed":   now_str(),
        "plugin":      plugin,
        "memory":      cfg.mem_path,
        "vol_path":    cfg.vol_path,
        "command":     shlex.join(cmd),
        "extra_args":  extra_args,
        "rc":          rc,
        "error":       error_msg or None,
        "line_count":  len(lines),
        "output":      "".join(lines),
    }

    _HISTORY.append({
        "ts":        started,
        "plugin":    plugin,
        "memory":    cfg.mem_path,
        "command":   shlex.join(cmd),
        "lines":     len(lines),
        "rc":        rc,
        "error":     error_msg or None,
        "output":    result["output"],
    })

    return result

