from __future__ import annotations

from typing import Dict, List, Tuple

# ════════════════════════════════════════════════════════════════
#   ANALYSIS GUIDE DATA
# ════════════════════════════════════════════════════════════════

ANALYSIS_GUIDE: Dict[str, List[Tuple[str, str]]] = {
    "Linux": [
        ("banners.Banners",           "Confirm kernel version & distro"),
        ("linux.pslist.PsList",       "Enumerate all running processes"),
        ("linux.pstree.PsTree",       "Visualise process hierarchy"),
        ("linux.psscan.PsScan",       "Scan for hidden processes"),
        ("linux.bash.Bash",           "Recover bash command history"),
        ("linux.sockstat.Sockstat",   "Active network connections"),
        ("linux.sockscan.Sockscan",   "Sockets found by scanning"),
        ("linux.lsof.Lsof",          "Open file descriptors"),
        ("linux.malfind.Malfind",     "Injected / suspicious code"),
        ("linux.check_modules.Check_modules",       "Kernel module tampering"),
        ("linux.check_idt.Check_idt", "IDT hook detection"),
        ("linux.check_creds.Check_creds",         "Privilege escalation indicators"),
        ("linux.envars.Envars",       "Environment variables"),
        ("linux.elfs.Elfs",          "ELF binaries in memory"),
        ("linux.kmsg.Kmsg",          "Kernel log buffer"),
    ],
    "Windows": [
        ("banners.Banners",                    "Identify Windows version"),
        ("windows.pslist.PsList",              "Active process list"),
        ("windows.pstree.PsTree",              "Process hierarchy"),
        ("windows.psscan.PsScan",              "Hidden process scan"),
        ("windows.cmdline.CmdLine",            "Command line per process"),
        ("windows.netscan.NetScan",            "Network connections"),
        ("windows.malfind.Malfind",            "Code injection detection"),
        ("windows.dlllist.DllList",            "Loaded DLLs"),
        ("windows.handles.Handles",            "Open handles"),
        ("windows.svcscan.SvcScan",            "Windows services"),
        ("windows.modules.Modules",            "Kernel modules"),
        ("windows.driverscan.DriverScan",      "Kernel drivers"),
        ("windows.ssdt.SSDT",                  "SSDT hook detection"),
        ("windows.callbacks.Callbacks",        "Kernel callback routines"),
        ("windows.hashdump.Hashdump",          "NTLM password hashes"),
        ("windows.lsadump.Lsadump",           "LSA secrets"),
        ("windows.registry.hivelist.HiveList", "Registry hive locations"),
        ("windows.filescan.FileScan",          "File objects in memory"),
        ("windows.registry.userassist.UserAssist",      "Execution artefacts"),
    ],
    "macOS": [
        ("banners.Banners",                    "macOS version info"),
        ("mac.pslist.PsList",                  "Running processes"),
        ("mac.pstree.PsTree",                  "Process tree"),
        ("mac.bash.Bash",                      "Bash history from RAM"),
        ("mac.netstat.Netstat",                "Network connections"),
        ("mac.lsof.Lsof",                     "Open files"),
        ("mac.malfind.Malfind",               "Injected code"),
        ("mac.check_syscall.Check_syscall",    "System call table integrity"),
        ("mac.check_trap_table.Check_trap_table", "Trap table anomalies"),
    ],
}

