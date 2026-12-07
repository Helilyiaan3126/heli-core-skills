# HeLilyian Web Literature City · Six Everyday Agent Skills (`heli-core-skills`)

English | [简体中文](./README.md)

This repo packages **6 general-purpose Agent Skills** refined through regular studio work, stripped of machine-specific paths and private config so collaborators can link them straight into their own AI assistants.

Three handle communication and tutorials (`plain`, `plain-html`, `audio-html`), and three handle verification, scoping, and handoffs (`fact-check`, `grill-cut`, `handoff`). For the **MiniMax H3** video prompt skill (`h3`), see [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio).

---

## Keeping the First Three Distinct

| Skill | When to Use | Output | What It Avoids |
| :--- | :--- | :--- | :--- |
| [`plain`](./skills/plain/SKILL.md) | Technical explainers, engineering review updates, formal internal reports, README/profile rewrites | **Plain Markdown text only**; audience-calibrated tone, zero AI editing residue, strict factual boundaries, acronyms translated on first mention | Never emits unrequested `.html` or images; never turns uncertain claims into confirmed facts |
| [`plain-html`](./skills/plain-html/SKILL.md) | Multi-column comparisons, non-technical progress showcases, beginner guides, playbook cards, **plain-text meeting transcripts**, long PNGs, UI callouts | **Zero-dependency single-file offline HTML** (inline `<svg>` diagrams & scenario-triggered cards), **1.5x/2x long PNGs**, or annotated screenshots | Defers to `plain` when text-only is requested; defers to `audio-html` for course recordings paired with real app screenshots |
| [`audio-html`](./skills/audio-html/SKILL.md) | Course, lecture, or walkthrough recordings (or transcripts) **with real software screenshots** | **Self-contained offline interactive HTML tutorial**: one clear storyline + Base64-embedded crops + 5-part clickable hotspot inspector (`Esc` & arrow keys) | Never redraws or fakes UI screenshots; keeps one primary storyline per lesson |

---

## Routing & Skill Index

```mermaid
flowchart LR
    IN["Task or Source Material"] -->|"Plain explanation / report polish"| PL["plain<br/>(Markdown Text Only)"]
    IN -->|"Comparisons / Text Meetings / Long PNG"| PH["plain-html<br/>(Single-File HTML / PNG / Callouts)"]
    IN -->|"Course Audio + Real Software UI"| AH["audio-html<br/>(Interactive Hotspot Tutorial)"]
    IN -->|"Verify Claims / Trace Bugs / Real Cost"| FC["fact-check<br/>(Primary Evidence / 3-Tier Truth)"]
    IN -->|"Forked Requirements / Trim Scope"| GC["grill-cut<br/>(1-Round Align / Keep-Downgrade-Cut)"]
    IN -->|"Thread Switch / Peer Handoff"| HO["handoff<br/>(Objective Handoff / Cold-Start Prompt)"]
```

| Group | Skill | What It Does | Common Triggers (ZH) |
| :--- | :--- | :--- | :--- |
| Communication | [`plain`](./skills/plain/SKILL.md) | Turns technical reports, engineering updates, and public READMEs into readable prose with zero editing residue or lost figures | `说人话`, `讲清楚`, `展开讲`, `去GPT腔重写`, `去油改写`, `巡检汇报` |
| Communication | [`plain-html`](./skills/plain-html/SKILL.md) | Builds offline single-file HTML pages (meeting minutes, progress showcases, beginner guides, playbook cards), long PNGs, and callouts | `做成HTML`, `出HTML会议纪要`, `给领导做进度展示网页`, `做小白上手教程网页`, `做长图发群` |
| Communication | [`audio-html`](./skills/audio-html/SKILL.md) | Compiles class recordings and real UI screenshots into offline interactive HTML tutorials with clickable hotspots | `把录音做成教程`, `录音转写做HTML教程`, `单键热区五段式精讲教程` |
| Collaboration | [`fact-check`](./skills/fact-check/SKILL.md) | Checks source code, logs, and execution receipts directly; tags verified vs. unverified claims and lists adaptation diffs | `去查清楚`, `扒到底`, `别臆断`, `查真实接线`, `给我算真账` |
| Collaboration | [`grill-cut`](./skills/grill-cut/SKILL.md) | Checks local facts before one concise alignment round, or trims bloated designs with keep / downgrade / cut decisions | `先grillme`, `先对齐`, `只规划不动手`, `做减法`, `砍冗余` |
| Collaboration | [`handoff`](./skills/handoff/SKILL.md) | Freezes state between threads or teammates, separates verified vs. unverified work, and attaches a cold-start prompt | `写交接`, `读交接`, `写个交接给朋友`, `给我新线程启动词`, `别污染Git` |

> Compared with the archived [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills) snapshot, `heli-core-skills` carries the 6 active general-purpose skills.

---

## 3-Step Setup

All 6 skills are plain Markdown files compatible with Codex, Claude Code, Antigravity, Cursor, and other `SKILL.md` hosts.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Helilyiaan3126/heli-core-skills.git
   cd heli-core-skills
   ```
2. **Link `skills/*` into your assistant's skill directory** (linking lets future `git pull` updates apply automatically):
   - Windows (PowerShell Junction, no admin needed; swap `.agents` for `.codex` / `.claude` / `.gemini` as needed):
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
   - macOS / Linux:
     ```bash
     TARGET_ROOT="$HOME/.agents/skills"
     mkdir -p "$TARGET_ROOT"
     for d in "$(pwd)"/skills/*; do
       ln -sfn "$d" "$TARGET_ROOT/$(basename "$d")"
     done
     ```
3. **Invoke naturally**: Pass your transcript, meeting notes, or report with a prompt such as "explain this in plain style without HTML" or "compile this recording and screenshots with audio-html".

---

## Local Checks & Companion Files

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

Files: [README.md](./README.md) · [skills-manifest.json](./skills-manifest.json) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
