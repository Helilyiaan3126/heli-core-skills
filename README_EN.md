# HeLilyian3126 Core Agent Skills (`heli-core-skills`)

English | [简体中文](./README.md)

![Skills: 6](https://img.shields.io/badge/Core%20Skills-6-1f6feb)
![Language: Bilingual](https://img.shields.io/badge/Docs-Simplified%20Chinese%20%2F%20English-0969da)
![Clean-Room Verified](https://img.shields.io/badge/Hygiene-Clean--Room%20Verified-2ea043)
![License: MIT](https://img.shields.io/badge/License-MIT-6e7781)

> **Purpose**: A curated, clean-room public distribution of the **6 battle-tested general-purpose Agent Skills** built for daily studio collaboration and internal team workflows.
>
> The pack focuses on two practical halves: **communication & tutorial delivery** (`plain`, `plain-html`, `audio-html`) and **engineering collaboration guardrails** (`fact-check`, `grill-cut`, `handoff`).
>
> For the dedicated **MiniMax H3 storyboard & production prompt skill (`h3`)**, see the companion flagship studio repository [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio).

---

## Quick Navigation

- [1. Strict Boundary Across the Three Delivery Skills](#1-strict-boundary-across-the-three-delivery-skills)
- [2. Skill Routing Overview](#2-skill-routing-overview)
- [3. Complete Skill Index (6 Core Skills)](#3-complete-skill-index-6-core-skills)
- [4. Three-Step Setup for Team Members](#4-three-step-setup-for-team-members)
- [5. Repository Layout, Self-Checks & Companion Docs](#5-repository-layout-self-checks--companion-docs)

---

## 1. Strict Boundary Across the Three Delivery Skills

| Skill | Expected Input & Goal | Concrete Deliverable | Hard Guardrails |
| :--- | :--- | :--- | :--- |
| [`plain`](./skills/plain/SKILL.md) | Technical explainers, scheduled system reports, architecture trade-offs, prose de-jargonizing; text-only output requested | **Plain Markdown text only (no HTML or PNG files)**; map-first progression, acronyms translated on first mention, exact IDs and metrics preserved | Never emit unrequested `.html` or image files; avoid backtick walls and empty buzzwords |
| [`plain-html`](./skills/plain-html/SKILL.md) | Multi-column comparisons (>10 items), study guides, **plain-text meeting transcripts without software screenshot needs**, shareable long PNGs, or UI click guidance | **Zero-dependency single-file HTML**, **1.5x/2x long PNGs**, or annotated screenshots with mouse + keyboard paths | Defer to `plain` when text-only is requested; defer to `audio-html` when paired with teaching recordings + app screenshots |
| [`audio-html`](./skills/audio-html/SKILL.md) | Course/lecture/walkthrough audio (or raw transcripts) **paired with real software UI screenshots** | **Self-contained offline interactive HTML tutorial** with Base64-embedded crops, 5–9 clickable hotspots per diagram, and 5-part inspector panels | Never redraw or fabricate software UI screenshots; keep one clear primary storyline per lesson |

Across all HTML deliverables, styles, scripts, and cropped PNGs are inlined so every `.html` file opens offline anywhere, passes desktop (`1440px`) and mobile (`390px`) overflow checks, and follows chunked file writes or lightweight script assembly to prevent SSE truncation on large outputs.

---

## 2. Skill Routing Overview

```mermaid
flowchart LR
    IN["Incoming Task or Raw Material"] -->|"Plain-language explanation / report"| PL["plain<br/>(Markdown Text Only / No HTML)"]
    IN -->|"Comparisons / Text Meetings / Long PNG"| PH["plain-html<br/>(Single-File HTML / PNG / Callouts)"]
    IN -->|"Course Audio + Real Software UI"| AH["audio-html<br/>(Interactive Hotspot Tutorial)"]
    IN -->|"Verify Claims / Trace Bugs / Real Cost"| FC["fact-check<br/>(Primary Evidence / 3-Tier Truth)"]
    IN -->|"Complex Fork / Over-Engineering Audit"| GC["grill-cut<br/>(1-Round Align / Keep-Downgrade-Cut)"]
    IN -->|"Thread Switch / Peer Handoff / Hygiene"| HO["handoff<br/>(4-Part Handoff / Cold-Start Prompt)"]
```

---

## 3. Complete Skill Index (6 Core Skills)

Each skill specification lives in its own `SKILL.md` with Chinese natural-language triggers ready for direct use:

| Group | Skill | Core Capability | Typical Triggers (ZH) | Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **Communication & Tutorials** | [`plain`](./skills/plain/SKILL.md) | Translate dense technical reports and mechanisms into clear, natural Chinese prose without dumbing down | `说人话`, `讲清楚`, `展开讲`, `去GPT腔重写` | Direct answer or structured long-form Markdown |
| **Communication & Tutorials** | [`plain-html`](./skills/plain-html/SKILL.md) | Build offline single-file interactive HTML guides, plain-text meeting minutes, long group PNGs, and annotated screenshots | `做成HTML`, `出HTML会议纪要`, `做长图发群`, `截图圈出来告诉我怎么点` | Self-contained `.html` (`1440px`/`390px`), `1.5x/2x` PNGs |
| **Communication & Tutorials** | [`audio-html`](./skills/audio-html/SKILL.md) | Compile course recordings + real app screenshots into interactive single-file HTML tutorials with keyboard-navigable hotspots | `把录音做成教程`, `录音转写做HTML教程`, `单键热区五段式精讲教程` | Multi-lesson hash-routed HTML + 5-part hotspot cards |
| **Workflow Guardrails** | [`fact-check`](./skills/fact-check/SKILL.md) | Audit raw files/logs/receipts directly, tag Verified vs Source-Confirmed vs Unverified, and calculate true effective cost | `去查清楚`, `扒到底`, `查真实接线`, `给我算真账`, `有没有减配` | Primary evidence table + adaptation diff table |
| **Workflow Guardrails** | [`grill-cut`](./skills/grill-cut/SKILL.md) | Align requirements in one round after local reconnaissance, or audit bloated designs with explicit Keep / Downgrade / Cut calls | `先grillme`, `先对齐`, `只规划不动手`, `做减法`, `砍冗余` | 1-round decision brief or concrete subtraction list |
| **Workflow Guardrails** | [`handoff`](./skills/handoff/SKILL.md) | Freeze state losslessly between threads or human collaborators, split verified vs unverified work, and keep repos clean | `写交接`, `读交接`, `给我新线程启动词`, `别污染Git` | 4-part `HANDOFF.md` + copy-ready cold-start prompt |

> Compared with the archived [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills) snapshot, `heli-core-skills` holds the actively refined general-purpose skills, including the split between `plain` and `plain-html` and the upgraded `audio-html` specification.

---

## 4. Three-Step Setup for Team Members

These skills are dependency-free Markdown instruction packs compatible with Codex, Claude Code, Antigravity, Cursor, and other `SKILL.md`-aware agents.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Helilyiaan3126/heli-core-skills.git
   cd heli-core-skills
   ```
2. **Link `skills/*` into your agent host skill folder**:
   - **Windows (PowerShell Junction, no admin required)**:
     ```powershell
     $targetRoot = Join-Path $HOME ".agents\skills"
     New-Item -ItemType Directory -Force -Path $targetRoot | Out-Null
     Get-ChildItem -Directory .\skills | ForEach-Object {
         $linkPath = Join-Path $targetRoot $_.Name
         if (-not (Test-Path $linkPath)) {
             New-Item -ItemType Junction -Path $linkPath -Target $_.FullName | Out-Null
         }
     }
     ```
   - **macOS / Linux (symlink)**:
     ```bash
     TARGET_ROOT="$HOME/.agents/skills"
     mkdir -p "$TARGET_ROOT"
     for d in "$(pwd)"/skills/*; do
       ln -sfn "$d" "$TARGET_ROOT/$(basename "$d")"
     done
     ```
3. **Invoke naturally**: Ask your assistant to apply `plain`, `plain-html`, `audio-html`, `fact-check`, `grill-cut`, or `handoff` alongside your source transcript, report, or task.

---

## 5. Repository Layout, Self-Checks & Companion Docs

```text
heli-core-skills/
├── README.md                        # Primary Simplified Chinese guide
├── README_EN.md                     # Synchronized English guide (this file)
├── skills-manifest.json             # Machine-readable catalog of the 6 skills
├── skills/                          # 6 self-contained SKILL.md bundles
├── scripts/check_hygiene.py         # Zero-dependency clean-room hygiene scanner
├── tests/test_skills.py             # Stdlib unittest suite
├── .github/PULL_REQUEST_TEMPLATE.md # PR verification checklist
├── .github/ci.yml.example           # Offline GitHub Actions CI template
├── AGENTS.md                        # AI assistant contract
├── CONTRIBUTING.md                  # Branching and PR gate rules
├── CHANGELOG.md                     # Release history
└── LICENSE                          # MIT License
```

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```
