# 何丽连网络文学城 · 6 个常用 Agent Skills (`heli-core-skills`)

[English](./README_EN.md) | **简体中文**

本仓收录工作室平时用得最多、反复改过的 **6 个通用 Agent Skills（智能体技能规范）**，去掉本机耦合和私有配置后放在这里，方便团队伙伴直接装到自己的 AI 助手里。

分成两组：前面三个管把内容讲清楚、做成网页或互动教程（`plain`、`plain-html`、`audio-html`），后面三个管平时干活时的查证、对齐和交接（`fact-check`、`grill-cut`、`handoff`）。如果你要找 **MiniMax H3（视频生成模型）** 的分镜提示词技能 `h3`，它已经随 [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio) 一起分发。

---

## 前面三个怎么区分，不混用

日常最容易用混的是「讲清楚」和「出网页教程」，这三个技能按交付形态划清了边界：

| 技能 | 什么时候用 | 产出什么 | 明确不做 |
| :--- | :--- | :--- | :--- |
| [`plain`](./skills/plain/SKILL.md) | 概念解释、巡检与工程改动拍板汇报、正式内部汇报、对外主页/README 去油重写 | **纯文字 Markdown**；按受众定语域、清零加工留痕、严守事实边界，英文缩写首现即译，保留真实数据与编号 | 不擅自生成 `.html` 或图片；不把存疑信息脑补成已证实，不泄内部画像细词 |
| [`plain-html`](./skills/plain-html/SKILL.md) | 多维对照、非技术进度展示、小白上手教程、实战手卡、**不带软件截图的纯文本会议转写**、群发长图、截图圈注 | **零外部依赖单文件离线 HTML**（含内联 `<svg>` 与反向触发手卡）、**1.5x/2x 群发长图 PNG**，或带鼠标与快捷键的圈注截图 | 只要求纯文字时退回 `plain`；带软件教学录音和实机截图的交给 `audio-html` |
| [`audio-html`](./skills/audio-html/SKILL.md) | 课程、讲座或软件实操讲解录音（或转写稿），**附带真机软件截图** | **单文件离线互动 HTML 教程**：单一知识主线 + Base64 内嵌裁剪子图 + 单键热区五段式精讲（支持左右键翻页与 `Esc` 关闭） | 不重绘或伪造软件前端界面；不把几条互不相关的线硬塞进一节课 |

---

## 选型路由与 6 项技能速查

```mermaid
flowchart LR
    IN["手头任务或原始素材"] -->|"纯文字讲清楚 / 长报告润色"| PL["plain<br/>(纯文字 Markdown)"]
    IN -->|"多维对比 / 纯文本会议 / 群发长图"| PH["plain-html<br/>(单文件离线 HTML / 长图 / 圈注)"]
    IN -->|"实操课录音 + 软件真机截图"| AH["audio-html<br/>(单键热区五段式互动教程)"]
    IN -->|"核实真伪 / 排障溯源 / 算实际成本"| FC["fact-check<br/>(一手证据 / 三层真值标定)"]
    IN -->|"需求有岔路 / 给方案做减法"| GC["grill-cut<br/>(1 轮对齐 / 保留降级砍掉)"]
    IN -->|"切新线程 / 转交队友 / 理目录"| HO["handoff<br/>(客观交接单 / 冷启动提示词)"]
```

| 分组 | 技能 | 用来做什么 | 常用中文触发词 |
| :--- | :--- | :--- | :--- |
| 表达与教程 | [`plain`](./skills/plain/SKILL.md) | 把技术报告、工程改动汇报、内部材料和对外 README 写成平实自然段，清零加工留痕且不丢数字编号 | `说人话`、`讲清楚`、`展开讲`、`去GPT腔重写`、`去油改写`、`巡检汇报` |
| 表达与教程 | [`plain-html`](./skills/plain-html/SKILL.md) | 生成离线单文件交互 HTML（会议纪要、进度展示、小白教程、实战手卡）、群发长图和截图实机圈注 | `做成HTML`、`出HTML会议纪要`、`给领导做进度展示网页`、`做小白上手教程网页`、`做长图发群` |
| 表达与教程 | [`audio-html`](./skills/audio-html/SKILL.md) | 把课堂实操录音和真机界面截图编成带单键热区五段式精讲的离线 HTML 教程 | `把录音做成教程`、`录音转写做HTML教程`、`单键热区五段式精讲教程` |
| 协作辅助 | [`fact-check`](./skills/fact-check/SKILL.md) | 只查一手源码、日志和运行回执，标清已实测/文档确认/未核实，按真实有效产出算账 | `去查清楚`、`扒到底`、`别臆断`、`查真实接线`、`给我算真账` |
| 协作辅助 | [`grill-cut`](./skills/grill-cut/SKILL.md) | 开工前先自查本地信息再一轮对齐分歧；或对臃肿流程逐项给出保留、降级、砍掉建议 | `先grillme`、`先对齐`、`只规划不动手`、`做减法`、`砍冗余` |
| 协作辅助 | [`handoff`](./skills/handoff/SKILL.md) | 冻结现场切新线程或把项目转给队友，切分已验证与未验证项并附冷启动提示词 | `写交接`、`读交接`、`写个交接给朋友`、`给我新线程启动词`、`别污染Git` |

> 与已归档仓库 [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills) 的关系：旧仓冻结了早期 5 个公开技能的历史版本；本仓收录的是当前实际在用的 6 个通用技能。

---

## 3 步装进自己的 AI 助手

这 6 个技能都是纯 Markdown 文件，支持 Codex、Claude Code、Antigravity、Cursor 等识别 `SKILL.md` 的助手。

1. **拉取仓库**：
   ```bash
   git clone https://github.com/Helilyiaan3126/heli-core-skills.git
   cd heli-core-skills
   ```
2. **挂进技能目录**（挂目录联接或软链后，以后 `git pull` 就能自动更新）：
   - Windows（PowerShell，目录联接不需要管理员权限；按自己用的客户端把 `.agents` 换成 `.codex` / `.claude` / `.gemini`）：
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
   - macOS / Linux：
     ```bash
     TARGET_ROOT="$HOME/.agents/skills"
     mkdir -p "$TARGET_ROOT"
     for d in "$(pwd)"/skills/*; do
       ln -sfn "$d" "$TARGET_ROOT/$(basename "$d")"
     done
     ```
3. **直接按中文口语用**：把录音稿、会议转写或技术文档扔给助手，补一句“用 `plain` 说人话讲清楚，不出网页”或“按 `audio-html` 编成离线教程”即可。

---

## 本地自检与配套文件

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

配套文件：[README_EN.md](./README_EN.md) · [skills-manifest.json](./skills-manifest.json) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
