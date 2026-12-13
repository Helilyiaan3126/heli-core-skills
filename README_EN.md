# HeLilyian Web Literature City · Nine Everyday Agent Skills (`heli-core-skills`)

English | [简体中文](./README.md)

This repo packages **9 general-purpose Agent Skills** refined through regular studio work, stripped of machine-specific paths and private config so collaborators can link them straight into their own AI assistants.

They are organized into three groups: communication and interactive tutorials (`plain`, `plain-html`, `audio-html`), engineering and UI guardrails (`fact-check`, `grill-cut`, `handoff`, `ui-audit`), and visual/video craft (`video-creative-direction`, `image-prompt-writing`). For the **MiniMax H3** video prompt skill (`h3`), see [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio).

---

## Keeping the First Three Distinct

`plain` and `plain-html` share the exact same five-principle pedagogy core (`references/pedagogy-core.md`) and are separated strictly by delivery format:

| Skill | When to Use | Output | What It Avoids |
| :--- | :--- | :--- | :--- |
| [`plain`](./skills/plain/SKILL.md) | Technical explainers, deep architecture breakdowns, engineering updates, long-report and README rewrites | **Plain Markdown text only**; map-first progression to full rigor, acronyms translated on first mention, zero loss of figures | Never emits unrequested `.html` or images; never mixes speculation with verified runs |
| [`plain-html`](./skills/plain-html/SKILL.md) | Multi-column comparisons, parameter guides, study handbooks, **plain-text meeting transcripts**, long PNGs, UI callouts | **Zero-dependency single-file offline HTML** (inline `<svg>`, search/filter, collapsible cards), **1.5x/2x long PNGs**, or annotated screenshots | Defers to `plain` when text-only is requested; defers to `audio-html` for course recordings paired with real app screenshots |
| [`audio-html`](./skills/audio-html/SKILL.md) | Course, lecture, or walkthrough recordings (or transcripts) **with real software screenshots** | **Self-contained offline interactive HTML tutorial**: one clear storyline + Base64-embedded crops + 5-part clickable hotspot inspector (`Esc` & arrow keys) | Never redraws or fakes UI screenshots; keeps one primary storyline per lesson |

---

## Routing & Skill Index

```mermaid
flowchart LR
    IN["Task or Source Material"] -->|"Plain explanation / report polish"| PL["plain<br/>(5-Principle Pedagogy / Text)"]
    IN -->|"Comparisons / Text Meetings / Long PNG"| PH["plain-html<br/>(Single-File HTML / PNG / Callouts)"]
    IN -->|"Course Audio + Real Software UI"| AH["audio-html<br/>(Interactive Hotspot Tutorial)"]
    IN -->|"Verify Claims / Trace Bugs / Real Cost"| FC["fact-check<br/>(Primary Evidence / 3-Tier Truth)"]
    IN -->|"Forked Requirements / Trim Scope"| GC["grill-cut<br/>(1-Round Align / Keep-Downgrade-Cut)"]
    IN -->|"Thread Switch / Peer Handoff"| HO["handoff<br/>(Objective Handoff / Cold-Start Prompt)"]
    IN -->|"Frontend Audit / Cut AI Slop / Simplify"| UI["ui-audit<br/>(Hard Guidelines + Craft Critique)"]
    IN -->|"Short Video / Promo / Rough-Cut Rework"| VC["video-creative-direction<br/>(Hook / AV Structure / Proof Clip)"]
    IN -->|"Character Sheet / Scene Lighting Prompt"| IP["image-prompt-writing<br/>(Identity vs Medium / Camera Light)"]
```

| Group | Skill | What It Does | Common Triggers (ZH) |
| :--- | :--- | :--- | :--- |
| Communication | [`plain`](./skills/plain/SKILL.md) | Five-principle pedagogy for clear, high-density prose explanations and long-report rewriting (with modular reference sheets) | `说人话`, `讲清楚`, `展开讲`, `去GPT腔重写`, `长报告可读化` |
| Communication | [`plain-html`](./skills/plain-html/SKILL.md) | Same five-principle pedagogy packaged into offline single-file HTML pages, text meeting minutes, long PNGs, and UI callouts | `做成HTML`, `出HTML会议纪要`, `做长图发群`, `做离线复习手册网页`, `截图圈出来告诉我怎么点` |
| Communication | [`audio-html`](./skills/audio-html/SKILL.md) | Compiles class recordings and real UI screenshots into offline interactive HTML tutorials with clickable hotspots | `把录音做成教程`, `录音转写做HTML教程`, `单键热区五段式精讲教程` |
| Engineering & UI | [`fact-check`](./skills/fact-check/SKILL.md) | Checks source code, logs, and execution receipts directly; tags verified vs. unverified claims and lists adaptation diffs | `去查清楚`, `扒到底`, `别臆断`, `查真实接线`, `给我算真账` |
| Engineering & UI | [`grill-cut`](./skills/grill-cut/SKILL.md) | Checks local facts before one concise alignment round, or trims bloated designs with keep / downgrade / cut decisions | `先grillme`, `先对齐`, `只规划不动手`, `做减法`, `砍冗余` |
| Engineering & UI | [`handoff`](./skills/handoff/SKILL.md) | Freezes state between threads or teammates, separates verified vs. unverified work, and attaches a cold-start prompt | `写交接`, `读交接`, `写个交接给朋友`, `给我新线程启动词`, `别污染Git` |
| Engineering & UI | [`ui-audit`](./skills/ui-audit/SKILL.md) | Dual-track frontend UI review combining Vercel Web Interface Guidelines with Impeccable visual critique and simplification | `审一下UI`, `做个UI体检`, `前端审美审计`, `去去AI味`, `做界面减法` |
| Visual & Video | [`video-creative-direction`](./skills/video-creative-direction/SKILL.md) | Establishes viewing reason and audiovisual structure before production, validates a decisive clip, and separates creative vs. technical review | `短视频创意策划`, `做条宣传片方案`, `对标改版视频`, `粗剪返工重构`, `设计视听结构` |
| Visual & Video | [`image-prompt-writing`](./skills/image-prompt-writing/SKILL.md) | Tool-agnostic image prompting that separates subject identity from medium texture and describes space and light photographically | `写生图提示词`, `写角色参考图提示词`, `保脸多视角改图`, `写场景光影提示词` |

> Compared with the archived [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills) snapshot, `heli-core-skills` carries the 9 active general-purpose skills. Third-party attributions for `ui-audit` are documented in [`skills/ui-audit/THIRD_PARTY_NOTICES.md`](./skills/ui-audit/THIRD_PARTY_NOTICES.md).

---

## 3-Step Setup

All 9 skills are plain Markdown files compatible with Codex, Claude Code, Antigravity, Cursor, and other `SKILL.md` hosts.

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
3. **Invoke naturally**: Pass your report, frontend page, transcript, or creative brief with a prompt such as "explain this in plain style without HTML" or "run ui-audit on this workbench".

---

## Local Checks & Companion Files

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

Files: [README.md](./README.md) · [skills-manifest.json](./skills-manifest.json) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
