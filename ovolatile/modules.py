from __future__ import annotations

import csv
import json
import os
import shutil
from typing import List, Tuple

from .palette import C, c
from .banner import banner
from .ui import (
    _prompt,
    _prompt_bool,
    _prompt_int,
    _prompt_path,
    clear,
    divider,
    err,
    hdr2,
    nfo,
    now_str,
    ok,
    print_header,
    row,
    section,
    ts_compact,
    warn,
)
from .registry import ALL_PLUGINS, PLUGIN_DESC, PLUGIN_GROUPS, _LINUX, _MACOS, _WINDOWS
from .guidedata import ANALYSIS_GUIDE
from .config import _CFG, _HISTORY
from .command import _validate_config
from .runner import run_plugin
from .identity import DEVELOPER, VERSION, WEBSITE
from .outmgr import parse_table, prompt_output, save_result
from .page import session_page

# ════════════════════════════════════════════════════════════════
#   MODULE: RUN PLUGIN
# ════════════════════════════════════════════════════════════════

def module_run_plugin():
    clear(); banner()
    print_header("Run Plugin", "Execute any Volatility 3 plugin directly")

    cfg = _CFG
    if not _validate_config(cfg):
        return

    row("Memory",     cfg.mem_path[:60])
    row("Volatility", cfg.vol_path)
    print()

    plugin = _prompt("Plugin name  (e.g. linux.pslist.PsList)")
    if not plugin:
        err("No plugin specified."); return

    extra = _prompt("Extra arguments  (Enter = none)", "")

    print()
    divider("═", C.CYAN)
    print()

    result = run_plugin(cfg, plugin, extra, live=True)

    print()
    divider(clr=C.DGRAY)
    if result["rc"] == 0:
        ok(f"Plugin completed  ·  {result['line_count']} lines")
    else:
        warn(f"Plugin exited with code {result['rc']}")

    if result["output"]:
        prompt_output(result, cfg)

# ════════════════════════════════════════════════════════════════
#   MODULE: BROWSE PLUGINS
# ════════════════════════════════════════════════════════════════

def module_browse_plugins():
    clear(); banner()
    print_header("Browse Plugins", f"Search & pick from {len(ALL_PLUGINS)} plugins")

    cfg    = _CFG
    groups = list(PLUGIN_GROUPS.keys())

    print(c("  Groups:", C.GOLD, C.BOLD))
    for i, g in enumerate(groups):
        cnt = len(PLUGIN_GROUPS[g])
        col = {"ALL": C.WHITE, "General": C.GRAY, "Linux": C.LIME,
               "Windows": C.CYAN, "macOS": C.PURPLE}.get(g, C.WHITE)
        print(f"  {c(f'[{i+1}]', C.CYAN)}  {c(g.ljust(10), col)}  {c(f'{cnt} plugins', C.DGRAY)}")
    print()

    grp_idx = _prompt_int("Select group", 1, 1, len(groups)) - 1
    grp     = groups[grp_idx]
    plugins = list(PLUGIN_GROUPS[grp])

    q = _prompt("Search filter (Enter = show all)", "").lower()
    if q:
        plugins = [p for p in plugins if q in p.lower()]
        if not plugins:
            warn(f"No plugins match '{q}'"); return

    print()
    hdr2(f"{grp} — {len(plugins)} plugin(s)")
    divider()
    for i, p in enumerate(plugins, 1):
        desc = PLUGIN_DESC.get(p, "")
        desc_s = c(f"  {desc[:55]}", C.DGRAY) if desc else ""
        print(f"  {c(str(i).rjust(3)+'.', C.DGRAY)}  {c(p.ljust(45), C.WHITE)}{desc_s}")
    print()

    idx    = _prompt_int("Select plugin #", 1, 1, len(plugins)) - 1
    plugin = plugins[idx]
    ok(f"Selected: {c(plugin, C.CYAN)}")

    if PLUGIN_DESC.get(plugin):
        nfo(PLUGIN_DESC[plugin])

    if not _validate_config(cfg):
        return

    extra = _prompt("Extra arguments (Enter = none)", "")

    print()
    divider("═", C.CYAN)
    print()

    result = run_plugin(cfg, plugin, extra, live=True)
    print()
    divider(clr=C.DGRAY)

    if result["rc"] == 0:
        ok(f"Done  ·  {result['line_count']} lines")
    else:
        warn(f"Exit code: {result['rc']}")

    if result["output"]:
        prompt_output(result, cfg)

# ════════════════════════════════════════════════════════════════
#   MODULE: BATCH RUN
# ════════════════════════════════════════════════════════════════

_QUICK_SETS = [
    ("Linux Triage",   [
        "banners.Banners", "linux.pslist.PsList", "linux.pstree.PsTree",
        "linux.bash.Bash", "linux.sockstat.Sockstat", "linux.malfind.Malfind",
    ]),
    ("Windows Triage", [
        "banners.Banners", "windows.pslist.PsList", "windows.pstree.PsTree",
        "windows.cmdline.CmdLine", "windows.netscan.NetScan",
        "windows.malfind.Malfind", "windows.hashdump.Hashdump",
    ]),
    ("macOS Triage",   [
        "banners.Banners", "mac.pslist.PsList", "mac.bash.Bash",
        "mac.netstat.Netstat", "mac.malfind.Malfind",
    ]),
    ("Linux Full Scan", _LINUX),
    ("Windows Full Scan", _WINDOWS),
    ("macOS Full Scan",  _MACOS),
    ("Custom list",    []),
]

def module_batch_run():
    clear(); banner()
    print_header("Batch Run", "Execute multiple plugins sequentially")

    cfg = _CFG
    if not _validate_config(cfg):
        return

    print(c("  Select a quick set or enter plugins manually:", C.GOLD))
    print()
    for i, (name, plist) in enumerate(_QUICK_SETS, 1):
        cnt = len(plist) if plist else "…"
        print(f"  {c(f'[{i}]', C.CYAN)}  {c(name.ljust(20), C.WHITE)}  "
              f"{c(f'{cnt} plugins', C.DGRAY)}")
    print()

    qs_idx = _prompt_int("Select", 1, 1, len(_QUICK_SETS)) - 1
    qs_name, plugins = _QUICK_SETS[qs_idx]

    if not plugins:  # Custom
        print()
        print(c("  Enter plugin names one per line. Blank line = done.", C.DGRAY))
        plugins = []
        while True:
            p = _prompt(f"Plugin {len(plugins)+1}", "").strip()
            if not p:
                break
            plugins.append(p)

    if not plugins:
        warn("No plugins selected."); return

    # Output format selection for batch
    print()
    print(c("  ─── Batch Output Settings ───────────────────────────", C.CYAN))
    print()
    print(f"  {c('[1]', C.CYAN)}  TXT  per plugin")
    print(f"  {c('[2]', C.CYAN)}  JSON per plugin")
    print(f"  {c('[3]', C.CYAN)}  CSV  per plugin")
    print(f"  {c('[4]', C.GOLD)}  ALL  formats per plugin")
    print(f"  {c('[5]', C.GRAY)}  NONE — no files saved")
    print(f"  {c('[6]', C.CYAN)}  HTML per plugin")
    print()
    fmt_raw = _prompt("Output format for batch [1-6]", "4")
    fmt_map = {"1":"txt","2":"json","3":"csv","4":"all","5":"none","6":"html"}
    batch_fmt = fmt_map.get(fmt_raw, "all")

    # Output directory
    print()
    out_dir = _prompt_path("Output directory", cfg.output_dir)
    if not out_dir:
        out_dir = cfg.output_dir
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as e:
        err(f"Cannot create directory '{out_dir}': {e}")
        return

    print()
    nfo(f"Running {c(str(len(plugins)), C.GOLD)} plugins  ·  Format: {c(batch_fmt.upper(), C.CYAN)}  ·  Dir: {c(out_dir, C.TEAL)}")
    divider("═", C.CYAN)

    all_results = []
    for i, plugin in enumerate(plugins, 1):
        print()
        print(c(f"  ══ [{i}/{len(plugins)}]  {plugin} ══", C.CYAN, C.BOLD))
        divider(clr=C.DGRAY)

        result = run_plugin(cfg, plugin, "", live=True)
        all_results.append(result)

        status = c("✔ OK", C.GREEN) if result.get("rc") == 0 else c(f"✘ RC={result.get('rc')}", C.RED)
        print()
        print(f"  {status}  ·  {c(str(result['line_count']), C.WHITE)} lines")

        # Save automatically in batch mode
        if batch_fmt != "none" and result["output"]:
            save_result(result, out_dir, f"ovolatile_{plugin.replace('.', '_')}_{ts_compact()}", batch_fmt)
        if result.get("error") == "interrupted":
            warn("Batch stopped.")
            break

    # Summary
    print()
    print(c("  ╔══════════════════════════════════════╗", C.CYAN, C.BOLD))
    print(c("  ║", C.CYAN) + c("         BATCH SUMMARY                ", C.GOLD, C.BOLD) + c("║", C.CYAN))
    print(c("  ╚══════════════════════════════════════╝", C.CYAN, C.BOLD))
    print()
    ok_count  = sum(1 for r in all_results if r.get("rc") == 0)
    err_count = len(all_results) - ok_count
    row("Plugins run",  len(all_results))
    row("Successful",   ok_count,  val_color=C.GREEN)
    row("Failed",       err_count, val_color=C.CRIMSON if err_count else C.GREEN)
    row("Total lines",  sum(r["line_count"] for r in all_results))
    row("Output dir",   out_dir)

# ════════════════════════════════════════════════════════════════
#   MODULE: HISTORY
# ════════════════════════════════════════════════════════════════

def module_history():
    clear(); banner()
    print_header("Command History", f"{len(_HISTORY)} entries in this session")

    if not _HISTORY:
        warn("No history yet — run a plugin first.")
        return

    for i, h in enumerate(reversed(_HISTORY), 1):
        rc_c   = C.GREEN if h.get("rc") == 0 else C.CRIMSON
        err_s  = c(f"  ⚠  {h['error'][:65]}", C.RED) if h.get("error") else ""
        print(c(f"  [{i:03d}]", C.DGRAY) + "  " + c(h["ts"], C.GRAY))
        print(f"       {c('Plugin', C.CYAN)}   {c(h['plugin'], C.WHITE)}")
        print(f"       {c('Memory', C.CYAN)}   {c(h['memory'][:60], C.DGRAY)}")
        print(f"       {c('Command', C.CYAN)}  {c(h['command'][:65], C.DGRAY)}")
        print(f"       {c('Lines', C.CYAN)}   {c(str(h.get('lines','?')), C.WHITE)}"
              f"   {c('RC', C.DGRAY)} {c(str(h.get('rc','?')), rc_c)}")
        if err_s:
            print(f"       {err_s}")
        print()

    print()
    print(f"  {c('[1]', C.CYAN)}  Export history as JSON")
    print(f"  {c('[2]', C.CYAN)}  Export history as TXT")
    print(f"  {c('[3]', C.GRAY)}  Back")
    print()
    choice = _prompt("Select", "3")

    if choice in ("1", "2"):
        history = [{k: v for k, v in h.items() if k != "output"} for h in _HISTORY]
        ext  = "json" if choice == "1" else "txt"
        path = os.path.join(_CFG.output_dir, f"ovolatile_history_{ts_compact()}.{ext}")
        try:
            os.makedirs(_CFG.output_dir, exist_ok=True)
            if ext == "json":
                with open(path, "w", encoding="utf-8") as f:
                    json.dump({"tool": "OVolatile", "version": VERSION,
                               "exported": now_str(), "history": history},
                              f, indent=2, ensure_ascii=False)
            else:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(f"OVolatile {VERSION} — Session History — {now_str()}\n")
                    f.write("=" * 70 + "\n\n")
                    for h in _HISTORY:
                        f.write(f"[{h['ts']}]  {h['plugin']}\n")
                        f.write(f"  Memory  : {h['memory']}\n")
                        f.write(f"  Command : {h['command']}\n")
                        f.write(f"  Lines   : {h.get('lines','?')}   RC: {h.get('rc','?')}\n")
                        if h.get("error"):
                            f.write(f"  Error   : {h['error']}\n")
                        f.write("\n")
            ok(f"History saved: {c(path, C.TEAL)}")
        except Exception as e:
            err(f"Export failed: {e}")

# ════════════════════════════════════════════════════════════════
#   MODULE: EXPORT SESSION
# ════════════════════════════════════════════════════════════════

def module_export():
    clear(); banner()
    print_header("Export Session", "Save full session report")

    if not _HISTORY:
        warn("No history to export."); return

    print(f"  {c('[1]', C.CYAN)}  JSON — every run with its rows")
    print(f"  {c('[2]', C.CYAN)}  TXT  — every run with its output")
    print(f"  {c('[3]', C.GOLD)}  ALL")
    print(f"  {c('[4]', C.GRAY)}  Cancel")
    print(f"  {c('[5]', C.CYAN)}  CSV  — list of the runs")
    print(f"  {c('[6]', C.CYAN)}  HTML — one self-contained page")
    print()
    wanted = {"1": ["json"], "2": ["txt"], "3": ["json", "txt", "csv", "html"], "5": ["csv"], "6": ["html"]}.get(_prompt("Select", "1"))
    if not wanted:
        return

    out_dir = _prompt_path("Output directory", _CFG.output_dir)
    base    = os.path.join(out_dir, f"ovolatile_session_{ts_compact()}")
    tables  = [parse_table(h["output"]) for h in _HISTORY]
    try:
        os.makedirs(out_dir, exist_ok=True)
        for ext in wanted:
            with open(f"{base}.{ext}", "w", encoding="utf-8", errors="replace", newline="") as f:
                if ext == "json":
                    json.dump({
                        "tool": "OVolatile", "version": VERSION, "developer": DEVELOPER, "website": WEBSITE,
                        "exported": now_str(), "memory": _CFG.mem_path, "vol_path": _CFG.vol_path,
                        "history": [{**{k: v for k, v in h.items() if k != "output"}, "columns": t[0], "rows": t[1]}
                                    for h, t in zip(_HISTORY, tables)],
                    }, f, indent=2, ensure_ascii=False)
                elif ext == "csv":
                    w = csv.writer(f)
                    w.writerow(["started", "plugin", "exit", "rows", "memory", "command", "error"])
                    for h, t in zip(_HISTORY, tables):
                        w.writerow([h["ts"], h["plugin"], h["rc"], len(t[1]), h["memory"], h["command"], h["error"] or ""])
                elif ext == "html":
                    f.write(session_page(_CFG.mem_path, _HISTORY, tables))
                else:
                    f.write(f"OVolatile {VERSION} — Session Export — {now_str()}\n" + "=" * 70 + "\n")
                    f.write(f"Memory    : {_CFG.mem_path}\nVolatility: {_CFG.vol_path}\nPlugins   : {len(_HISTORY)}\n")
                    for h in _HISTORY:
                        f.write(f"\n{'─' * 70}\n[{h['ts']}]  {h['plugin']}  RC={h['rc']}\n{h['command']}\n")
                        f.write((f"Error: {h['error']}\n" if h["error"] else "") + "\n" + h["output"])
                    f.write("\nowlsec.org  ·  khaled.s.haddad  ·  2026\n")
            ok(f"{ext.upper()} → {c(f'{base}.{ext}', C.TEAL)}")
    except OSError as e:
        err(f"Export failed: {e}")

# ════════════════════════════════════════════════════════════════
#   MODULE: ANALYSIS GUIDE
# ════════════════════════════════════════════════════════════════

def module_guide():
    clear(); banner()
    print_header("Analysis Guide", "Recommended plugin workflows per OS")

    oses = list(ANALYSIS_GUIDE.keys())
    for i, o in enumerate(oses):
        print(f"  {c(f'[{i+1}]', C.CYAN)}  {c(o, C.WHITE)}")
    print(f"  {c(f'[{len(oses)+1}]', C.GOLD)}  All OS guides")
    print()
    choice = _prompt("Select", str(len(oses)+1))

    def _print_guide(os_name: str, flow: List[Tuple[str, str]]):
        print()
        print(c(f"  ══ {os_name} Forensics Workflow ══", C.GOLD, C.BOLD))
        divider()
        for step, (plugin, desc) in enumerate(flow, 1):
            print(f"  {c(str(step).rjust(2)+'.', C.DGRAY)}  "
                  f"{c(plugin.ljust(48), C.CYAN)}"
                  f"{c(desc, C.GRAY)}")
        print()

    try:
        idx = int(choice) - 1
        if idx == len(oses):
            for os_name, flow in ANALYSIS_GUIDE.items():
                _print_guide(os_name, flow)
        else:
            _print_guide(oses[idx], ANALYSIS_GUIDE[oses[idx]])
    except (ValueError, IndexError):
        for os_name, flow in ANALYSIS_GUIDE.items():
            _print_guide(os_name, flow)

    print()
    nfo("Tip: Run banners.Banners first to confirm OS and kernel.")
    nfo("Tip: pstree before malfind — understand normal before hunting anomalies.")
    nfo("Tip: Use Batch Mode to run an entire workflow automatically.")

# ════════════════════════════════════════════════════════════════
#   MODULE: PLUGIN INFO
# ════════════════════════════════════════════════════════════════

def module_plugin_info():
    clear(); banner()
    print_header("Plugin Info", "Details and description for any plugin")

    q = _prompt("Plugin name or search term")
    if not q:
        return

    matches = [p for p in ALL_PLUGINS if q.lower() in p.lower()]
    if not matches:
        warn(f"No plugins match '{q}'"); return

    for p in matches:
        desc = PLUGIN_DESC.get(p, c("No description available.", C.DGRAY))
        print()
        print(f"  {c(p, C.CYAN, C.BOLD)}")
        print(f"  {c(desc, C.WHITE)}")

    print()
    nfo("Use plugin names exactly as shown when running them.")

# ════════════════════════════════════════════════════════════════
#   MODULE: SETTINGS
# ════════════════════════════════════════════════════════════════

def module_settings():
    clear(); banner()
    print_header("Settings", "Configure OVolatile behaviour")

    cfg      = _CFG
    detected = cfg._detect_vol()

    # ─── Status display ───────────────────────────────────────
    section("Volatility 3")
    vol_ok = bool(cfg.vol_path and
                  (shutil.which(cfg.vol_path) or os.path.isfile(cfg.vol_path)))
    row("Binary path", cfg.vol_path, val_color=C.GREEN if vol_ok else C.RED)
    row("Auto-detect", detected or c("(not found in PATH)", C.RED))

    section("Memory Dump")
    mem_ok = bool(cfg.mem_path and os.path.isfile(cfg.mem_path))
    row("File path",   cfg.mem_path or c("(not set)", C.RED),
        val_color=C.GREEN if mem_ok else C.RED)
    if mem_ok:
        size = os.path.getsize(cfg.mem_path)
        row("File size",  f"{size / (1024**3):.2f} GB  ({size:,} bytes)", val_color=C.GRAY)

    section("Output")
    row("Output dir",   cfg.output_dir)
    row("Max live lines", cfg.max_lines)

    section("Behaviour")
    row("Auto-save",    "ON" if cfg.auto_save else "OFF",
        val_color=C.GREEN if cfg.auto_save else C.GRAY)

    print()
    if not _prompt_bool("Edit settings?"):
        return

    # ─── Edit ─────────────────────────────────────────────────
    section("Volatility 3")

    use_detected = False
    if detected and detected != cfg.vol_path:
        use_detected = _prompt_bool(f"Use auto-detected: '{detected}'?", True)
    if use_detected:
        cfg.vol_path = detected
    else:
        new_vol = _prompt_path("Volatility binary path", cfg.vol_path)
        if new_vol:
            cfg.vol_path = new_vol

    section("Memory Dump")
    while True:
        new_mem = _prompt_path("Memory dump file path (full path)", cfg.mem_path)
        if not new_mem:
            break
        if os.path.isfile(new_mem):
            cfg.mem_path = new_mem
            ok(f"Memory dump set: {new_mem}")
            break
        else:
            err(f"File not found: {new_mem}")
            if not _prompt_bool("Try again?", True):
                break

    section("Output")
    cfg.output_dir = _prompt_path("Output directory", cfg.output_dir) or cfg.output_dir
    cfg.max_lines  = _prompt_int("Max live output lines (100–100000)", cfg.max_lines, 100, 100000)

    section("Behaviour")
    cfg.auto_save = _prompt_bool("Auto-save results without prompting (all formats)?", cfg.auto_save)

    print()
    ok("Settings updated.")
    divider()

    # Validate new config
    _validate_config(cfg)

# ════════════════════════════════════════════════════════════════
