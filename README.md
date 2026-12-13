# 何丽连网络文学城 · 9 个常用 Agent Skills (`heli-core-skills`)

[English](./README_EN.md) | **简体中文**

本仓收录工作室平时用得最多、反复改过的 **9 个通用 Agent Skills（智能体技能规范）**，去掉本机耦合和私有配置后放在这里，方便团队伙伴直接装到自己的 AI 助手里。

分成三组：第一组管把复杂内容讲清楚、做成单文件网页或实操互动教程（`plain`、`plain-html`、`audio-html`）；第二组管平时干活时的查证、对齐、交接和前端 UI 体检（`fact-check`、`grill-cut`、`handoff`、`ui-audit`）；第三组管短视频创意策划和通用静态生图提示词写作（`video-creative-direction`、`image-prompt-writing`）。如果你要找 **MiniMax H3（视频生成模型）** 的分镜提示词技能 `h3`，它已经随 [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio) 一起分发。

---

## 前面三个怎么区分，不混用

日常最容易用混的是「讲清楚」和「出网页教程」，这三个技能按交付形态划清了边界，`plain` 与 `plain-html` 逐字共享同一套五条原创教学论附页（`references/pedagogy-core.md`）：

| 技能 | 什么时候用 | 产出什么 | 明确不做 |
| :--- | :--- | :--- | :--- |
| [`plain`](./skills/plain/SKILL.md) | 概念解释、深度机制拆解、巡检与工程改动汇报、长篇报告与对外 README 去油重写 | **纯文字 Markdown**；五条教学论先立地图再推硬核终局，英文缩写首现即译，只增不减保真 | 不擅自生成 `.html` 或图片；不把未实测推演混报为已证实 |
| [`plain-html`](./skills/plain-html/SKILL.md) | 多维对照、参数百科、复习手册、**不带软件截图的纯文本会议转写**、群发长图、截图圈注 | **零外部依赖单文件离线 HTML**（含内联 `<svg>` 与折叠筛选）、**1.5x/2x 群发长图 PNG**，或带鼠标与快捷键的圈注截图 | 只要求纯文字时退回 `plain`；带软件教学录音和实机截图的交给 `audio-html` |
| [`audio-html`](./skills/audio-html/SKILL.md) | 课程、讲座或软件实操讲解录音（或转写稿），**附带真机软件截图** | **单文件离线互动 HTML 教程**：单一知识主线 + Base64 内嵌裁剪子图 + 单键热区五段式精讲（支持左右键翻页与 `Esc` 关闭） | 不重绘或伪造软件前端界面；不把几条互不相关的线硬塞进一节课 |

---

## 选型路由与 9 项技能速查

```mermaid
flowchart LR
    IN["手头任务或原始素材"] -->|"纯文字讲清楚 / 长报告润色"| PL["plain<br/>(五条教学论 / 纯文字)"]
    IN -->|"多维对比 / 纯文本会议 / 群发长图"| PH["plain-html<br/>(单文件离线 HTML / 长图 / 圈注)"]
    IN -->|"实操课录音 + 软件真机截图"| AH["audio-html<br/>(单键热区五段式互动教程)"]
    IN -->|"核实真伪 / 排障溯源 / 算实际成本"| FC["fact-check<br/>(一手证据 / 三层真值标定)"]
    IN -->|"需求有岔路 / 给方案做减法"| GC["grill-cut<br/>(1 轮对齐 / 保留降级砍掉)"]
    IN -->|"切新线程 / 转交队友 / 理目录"| HO["handoff<br/>(客观交接单 / 冷启动提示词)"]
    IN -->|"前端体检 / 界面去 AI 味 / 减法"| UI["ui-audit<br/>(硬指标体检 + 审美精修)"]
    IN -->|"短视频创意 / 宣传片 / 粗剪返工"| VC["video-creative-direction<br/>(观看理由 / 视听结构 / 样段验证)"]
    IN -->|"角色参考图 / 场景光影生图提示词"| IP["image-prompt-writing<br/>(身份与材质分离 / 摄影语言)"]
```

| 分组 | 技能 | 用来做什么 | 常用中文触发词 |
| :--- | :--- | :--- | :--- |
| 表达与教学 | [`plain`](./skills/plain/SKILL.md) | 以五条原创教学论做纯文字深度讲解与长文去 GPT 腔重写（配按需查阅附页） | `说人话`、`讲清楚`、`展开讲`、`去GPT腔重写`、`长报告可读化` |
| 表达与教学 | [`plain-html`](./skills/plain-html/SKILL.md) | 与 `plain` 同源教学论封装离线单文件 HTML、纯文本会议纪要、群发长图与截图圈注 | `做成HTML`、`出HTML会议纪要`、`做长图发群`、`做离线复习手册网页`、`截图圈出来告诉我怎么点` |
| 表达与教学 | [`audio-html`](./skills/audio-html/SKILL.md) | 把课堂实操录音和真机界面截图编成带单键热区五段式精讲的离线 HTML 教程 | `把录音做成教程`、`录音转写做HTML教程`、`单键热区五段式精讲教程` |
| 工程与界面 | [`fact-check`](./skills/fact-check/SKILL.md) | 只查一手源码、日志和运行回执，标清已实测/文档确认/未核实，按真实有效产出算账 | `去查清楚`、`扒到底`、`别臆断`、`查真实接线`、`给我算真账` |
| 工程与界面 | [`grill-cut`](./skills/grill-cut/SKILL.md) | 开工前先自查本地信息再一轮对齐分歧；或对臃肿流程逐项给出保留、降级、砍掉建议 | `先grillme`、`先对齐`、`只规划不动手`、`做减法`、`砍冗余` |
| 工程与界面 | [`handoff`](./skills/handoff/SKILL.md) | 冻结现场切新线程或把项目转给队友，切分已验证与未验证项并附冷启动提示词 | `写交接`、`读交接`、`写个交接给朋友`、`给我新线程启动词`、`别污染Git` |
| 工程与界面 | [`ui-audit`](./skills/ui-audit/SKILL.md) | 结合 Vercel 硬指标规范与 Impeccable 审美准则做前端五维体检、去 AI 味与界面减法 | `审一下UI`、`做个UI体检`、`前端审美审计`、`去去AI味`、`做界面减法` |
| 视觉与视频 | [`video-creative-direction`](./skills/video-creative-direction/SKILL.md) | 先立内容主张与观看理由，再设计视听结构、做决定性样段验证并分开验收创意与工程 | `短视频创意策划`、`做条宣传片方案`、`对标改版视频`、`粗剪返工重构`、`设计视听结构` |
| 视觉与视频 | [`image-prompt-writing`](./skills/image-prompt-writing/SKILL.md) | 把人物身份特征与媒介材质拆开写，用空间、机位与光线语言写静态生图与多视角提示词 | `写生图提示词`、`写角色参考图提示词`、`保脸多视角改图`、`写场景光影提示词` |

> 与已归档仓库 [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills) 的关系：旧仓冻结了早期 5 个公开技能的历史版本；本仓收录的是当前实际在用的 9 个通用核心技能。`ui-audit` 的上游开源参考出处见 [`skills/ui-audit/THIRD_PARTY_NOTICES.md`](./skills/ui-audit/THIRD_PARTY_NOTICES.md)。

---

## 3 步装进自己的 AI 助手

这 9 个技能都是纯 Markdown 文件，支持 Codex、Claude Code、Antigravity、Cursor 等识别 `SKILL.md` 的助手。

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
3. **直接按中文口语用**：把文档、截图、前端页面或素材扔给助手，补一句“用 `plain` 说人话讲清楚，不出网页”或“用 `ui-audit` 给这个工作台做个界面体检”即可。

---

## 本地自检与配套文件

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

配套文件：[README_EN.md](./README_EN.md) · [skills-manifest.json](./skills-manifest.json) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
