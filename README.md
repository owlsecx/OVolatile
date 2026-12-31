<h1 align="center">🦉 OVolatile</h1>

<p align="center"><b>Volatility 3 Memory-Forensics Suite</b><br/>
Interactive plugin runner · Batch mode · Analysis guides · JSON/TXT/CSV export</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OForensics-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Engine-Volatility%203-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OVolatile/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED FORENSIC USE ONLY** — Analyse only memory images you are authorised to examine.

---

> ⚠️ **AUTHORISED USE ONLY** — Use only on systems and data you own or have
> explicit written permission to assess. Unauthorised use is illegal.

## 📌 Overview

> 🔓 **OVolatile is fully open source.** The complete source code is published in
> this repository under the GNU GPL-3.0. Nothing is hidden: read it, build it, audit it.

OVolatile is an interactive terminal front-end for
[Volatility 3](https://github.com/volatilityfoundation/volatility3), the memory
forensics framework. It wraps the `vol` engine with a menu-driven workflow:
pick from a categorised registry of 55+ plugins, run them against a memory dump
with live colour-coded output, chain several plugins in a batch, follow built-in
analysis guides for Linux/Windows/macOS, keep a history of runs and export a
full session as JSON, TXT or CSV. OVolatile orchestrates Volatility 3; it does
not capture memory itself.

---

## 💭 Why I built this

Volatility 3 is powerful but I kept retyping long `vol -f dump …` commands and
losing track of which plugins I had already run on an image. I wanted a single
front-end that remembers the dump path, lists the plugins by platform, streams
their output readably and lets me export the whole session at the end. That is
OVolatile.

— Khaled.s.Haddad

---

## ✨ Features

- **Interactive TUI** over Volatility 3 with a live status bar (engine, dump, history)
- **Plugin registry** of 55+ plugins grouped by platform (general, Linux, Windows, macOS)
- **Run any plugin** with colour-coded, streamed output and smart output management
- **Batch mode** — run a sequence or a quick-set of plugins in one go
- **Analysis guides** — recommended triage workflows per operating system
- **Plugin info** — description and arguments for any plugin
- **Session history** of past runs, with export
- **Reports** — every run and the whole session as TXT, JSON, CSV or a self-contained HTML page
- **Plugin search** across the registry
- **Settings** — memory-dump path, `vol` path, output format and behaviour
- Offline self-test that checks the orchestration layer with no dump and no `vol`

---

## ⚙️ Requirements

- **Linux**
- [Volatility 3](https://github.com/volatilityfoundation/volatility3) installed
  and on your `PATH` (or point OVolatile at it in Settings) — OVolatile drives
  the `vol` engine
- Prebuilt binary: nothing else needed
- From source: Python 3.8+ (standard library only)

---

## 📥 Install / Download

**Prebuilt Linux x86-64 binary** — download `OVolatile` from the
[v2.0.0 release](https://github.com/owlsecx/OVolatile/releases/tag/v2.0.0):

```bash
chmod +x OVolatile
./OVolatile --help
```

**From source:**

```bash
git clone https://github.com/owlsecx/OVolatile.git
cd OVolatile
pip install .          # installs the `OVolatile` command
# or run it without installing:
python3 -m ovolatile
```

---

## 🚀 Usage

OVolatile is menu-driven — launch it and work from the menu:

```
[1]  Run Plugin        Execute any Volatility 3 plugin
[2]  Browse Plugins    Search & pick from the categorised registry
[3]  Batch Run         Run multiple plugins in sequence
[4]  History           View past runs & export
[5]  Export Session    Save a complete session report
[6]  Analysis Guide    Recommended workflows (Linux/Windows/macOS)
[7]  Settings          Paths, output format, behaviour
[8]  Plugin Info       Description & args for any plugin
[H]  Help              Full help, tips, output formats
[0]  Exit
```

Command-line flags:

```bash
OVolatile                      # interactive menu
OVolatile --settings dump.mem  # preset the memory dump path, then menu
OVolatile --self-test          # offline self-test (no dump, no vol)
OVolatile --version
OVolatile --help
```

---

## 🗂️ Project layout

```
ovolatile/
  cli.py          entry point & CLI flags
  menu.py         main menu
  modules.py      menu actions (run, browse, batch, history, export, guide, info, settings)
  runner.py       core Volatility plugin runner
  command.py      command builder & validator
  outmgr.py       interactive output manager
  page.py         HTML reports
  htmlkit.py      their look
  identity.py     version and author
  interrupt.py    Ctrl+C
  colorizer.py    output line colouriser
  registry.py     plugin registry
  guidedata.py    analysis-guide data
  config.py       configuration
  banner.py       banner
  helptext.py     help system
  ui.py           terminal UI primitives
  spinner.py      spinner
  progress.py     progress bar
  palette.py      terminal colours
  selftest.py     offline self-test
```

---

## 🔍 Transparency

OVolatile is fully open source: the complete code is in this repository, so you
can read exactly what it does. **No telemetry, no analytics, no licence
check-in.** OVolatile only runs the Volatility 3 commands you ask it to. Verify
it yourself:

```bash
./OVolatile --self-test        # offline orchestration self-test
```

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OVolatile/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
