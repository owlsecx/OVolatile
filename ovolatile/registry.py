from __future__ import annotations

from typing import Dict, List

# ════════════════════════════════════════════════════════════════
#   PLUGIN REGISTRY
# ════════════════════════════════════════════════════════════════

_GENERAL = [
    "banners.Banners",
    "isfinfo.IsfInfo",
    "layerwriter.LayerWriter",
]

_LINUX = [
    "linux.bash.Bash",
    "linux.check_afinfo.Check_afinfo",
    "linux.check_creds.Check_creds",
    "linux.check_idt.Check_idt",
    "linux.check_modules.Check_modules",
    "linux.elfs.Elfs",
    "linux.envars.Envars",
    "linux.ip.Addr",
    "linux.kmsg.Kmsg",
    "linux.lsof.Lsof",
    "linux.malfind.Malfind",
    "linux.mountinfo.MountInfo",
    "linux.sockscan.Sockscan",
    "linux.psscan.PsScan",
    "linux.pslist.PsList",
    "linux.pstree.PsTree",
    "linux.sockstat.Sockstat",
    "linux.tty_check.tty_check",
]

_WINDOWS = [
    "windows.callbacks.Callbacks",
    "windows.cmdline.CmdLine",
    "windows.dlllist.DllList",
    "windows.driverscan.DriverScan",
    "windows.dumpfiles.DumpFiles",
    "windows.envars.Envars",
    "windows.filescan.FileScan",
    "windows.handles.Handles",
    "windows.hashdump.Hashdump",
    "windows.lsadump.Lsadump",
    "windows.malfind.Malfind",
    "windows.memmap.Memmap",
    "windows.modules.Modules",
    "windows.netscan.NetScan",
    "windows.netstat.NetStat",
    "windows.privileges.Privs",
    "windows.psscan.PsScan",
    "windows.pslist.PsList",
    "windows.pstree.PsTree",
    "windows.registry.hivelist.HiveList",
    "windows.registry.printkey.PrintKey",
    "windows.ssdt.SSDT",
    "windows.svcscan.SvcScan",
    "windows.registry.userassist.UserAssist",
]

_MACOS = [
    "mac.bash.Bash",
    "mac.check_syscall.Check_syscall",
    "mac.check_trap_table.Check_trap_table",
    "mac.ifconfig.Ifconfig",
    "mac.lsof.Lsof",
    "mac.malfind.Malfind",
    "mac.mount.Mount",
    "mac.netstat.Netstat",
    "mac.pslist.PsList",
    "mac.pstree.PsTree",
]

ALL_PLUGINS = _GENERAL + _LINUX + _WINDOWS + _MACOS

PLUGIN_GROUPS: Dict[str, List[str]] = {
    "ALL":     ALL_PLUGINS,
    "General": _GENERAL,
    "Linux":   _LINUX,
    "Windows": _WINDOWS,
    "macOS":   _MACOS,
}

# Plugin descriptions for [8] Plugin Info
PLUGIN_DESC: Dict[str, str] = {
    "banners.Banners":                    "Print OS banners found in the memory image.",
    "isfinfo.IsfInfo":                    "List ISF files & their contents.",
    "layerwriter.LayerWriter":            "Write memory layers to disk for further analysis.",
    "linux.bash.Bash":                    "Recover bash command history from process memory.",
    "linux.check_afinfo.Check_afinfo":    "Verify netfilter hooks and afinfo structures for rootkit tampering.",
    "linux.check_creds.Check_creds":      "Detect processes sharing credential structures (privilege escalation indicator).",
    "linux.check_idt.Check_idt":          "Compare IDT entries against expected kernel values — detects hooking.",
    "linux.check_modules.Check_modules":  "Detect hidden or unlinked kernel modules (rootkit detection).",
    "linux.elfs.Elfs":                    "List ELF binaries loaded into process memory.",
    "linux.envars.Envars":                "Display environment variables for each process.",
    "linux.ip.Addr":                      "Gather interface & IP configuration from memory.",
    "linux.kmsg.Kmsg":                    "Read kernel log buffer (dmesg) from memory.",
    "linux.lsof.Lsof":                    "List open file descriptors per process.",
    "linux.malfind.Malfind":              "Find injected code and suspicious memory regions.",
    "linux.mountinfo.MountInfo":          "Enumerate mounted filesystems.",
    "linux.sockscan.Sockscan":            "Scan memory for sockets, closed ones as well.",
    "linux.psscan.PsScan":                "Scan memory for TASK_STRUCT structures (finds hidden procs).",
    "linux.pslist.PsList":                "List running processes from the task list.",
    "linux.pstree.PsTree":                "Display process tree showing parent/child relationships.",
    "linux.sockstat.Sockstat":            "List socket statistics and owners.",
    "linux.tty_check.tty_check":          "Check TTY structures for hooking.",
    "windows.callbacks.Callbacks":        "List kernel notification callbacks (rootkit indicator).",
    "windows.cmdline.CmdLine":            "Display command line arguments for each process.",
    "windows.dlllist.DllList":            "List loaded DLLs for each process.",
    "windows.driverscan.DriverScan":      "Scan for DRIVER_OBJECT structures in memory.",
    "windows.dumpfiles.DumpFiles":        "Extract cached file contents from memory.",
    "windows.envars.Envars":              "Display environment variables per process.",
    "windows.filescan.FileScan":          "Scan for FILE_OBJECT structures.",
    "windows.handles.Handles":            "List open handles per process.",
    "windows.hashdump.Hashdump":          "Extract NTLM password hashes from SAM/LSA.",
    "windows.lsadump.Lsadump":            "Extract LSA secrets from registry in memory.",
    "windows.malfind.Malfind":            "Detect code injection, hollowing, and suspicious VAD entries.",
    "windows.memmap.Memmap":              "Print memory map for a given process.",
    "windows.modules.Modules":            "List loaded kernel modules.",
    "windows.netscan.NetScan":            "Scan for network connections and sockets.",
    "windows.netstat.NetStat":            "List active TCP/UDP connections.",
    "windows.privileges.Privs":           "List process token privileges.",
    "windows.psscan.PsScan":              "Scan for EPROCESS structures (finds hidden processes).",
    "windows.pslist.PsList":              "List processes from the active list.",
    "windows.pstree.PsTree":              "Display process tree.",
    "windows.registry.hivelist.HiveList": "List registry hive locations in memory.",
    "windows.registry.printkey.PrintKey": "Print a specific registry key and its values.",
    "windows.ssdt.SSDT":                  "Detect SSDT hooks (kernel-mode rootkits).",
    "windows.svcscan.SvcScan":            "Scan for Windows service records.",
    "windows.registry.userassist.UserAssist":      "Extract UserAssist registry artefacts (execution history).",
    "mac.bash.Bash":                      "Recover bash history from macOS process memory.",
    "mac.check_syscall.Check_syscall":    "Verify system call table integrity.",
    "mac.check_trap_table.Check_trap_table": "Check Mach trap table for hooks.",
    "mac.ifconfig.Ifconfig":              "Extract network interface configuration.",
    "mac.lsof.Lsof":                      "List open files per process.",
    "mac.malfind.Malfind":                "Detect injected code in macOS processes.",
    "mac.mount.Mount":                    "List mounted volumes.",
    "mac.netstat.Netstat":                "List network connections.",
    "mac.pslist.PsList":                  "List running processes.",
    "mac.pstree.PsTree":                  "Display process tree.",
}

