from __future__ import annotations

import subprocess
from typing import Dict, List

from .palette import C, c
from .ui import divider, err, nfo, now_str, warn
from .config import OVolatileConfig, _HISTORY
from .colorizer import _colorize_line
from .command import build_command

# ════════════════════════════════════════════════════════════════
#   CORE PLUGIN RUNNER
# ════════════════════════════════════════════════════════════════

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

    if live:
        nfo(f"Command : {c(' '.join(cmd), C.DGRAY)}")
        divider()
        print()

    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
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

    except FileNotFoundError:
        error_msg = f"Binary not found: '{cfg.vol_path}'"
        err(error_msg)
        nfo("Install Volatility 3:  pip install volatility3")
    except KeyboardInterrupt:
        if proc:
            proc.terminate()
            proc.wait()
        warn("Analysis interrupted by user (Ctrl+C).")
        error_msg = "interrupted"
    except Exception as e:
        error_msg = str(e)
        err(f"Execution error: {e}")

    result = {
        "tool":        "OVolatile",
        "version":     "v1.0.1",
        "developer":   "khaled.s.haddad",
        "website":     "owlsec.org",
        "started_at":  started,
        "completed":   now_str(),
        "plugin":      plugin,
        "memory":      cfg.mem_path,
        "vol_path":    cfg.vol_path,
        "command":     " ".join(cmd),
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
        "command":   " ".join(cmd),
        "lines":     len(lines),
        "rc":        rc,
        "error":     error_msg or None,
    })

    return result

