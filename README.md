# 何丽连网路文学城 · 精选核心技能包 (`heli-core-skills`)

[English](./README_EN.md) | **简体中文**

![Skills: 6](https://img.shields.io/badge/Core%20Skills-6-1f6feb)
![Language: 简体中文 / English](https://img.shields.io/badge/Docs-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%20%2F%20English-0969da)
![Clean-Room Verified](https://img.shields.io/badge/Hygiene-Clean--Room%20Verified-2ea043)
![License: MIT](https://img.shields.io/badge/License-MIT-6e7781)

> **本仓定位**：面向工作室内部伙伴与协作者，精选最常打磨、实战里最能打的 **6 个通用 Agent Skills（智能体技能规范）**，统一做完脱敏清洗后公开分发。
>
> 收录两套核心能力：第一套是工作室王牌内容表达三件套（`plain`、`plain-html`、`audio-html`），分别对应纯文字说人话、单文件离线交互网页/长图、真机截图录音互动教程；第二套是日常协作三条硬护栏（`fact-check`、`grill-cut`、`handoff`），用来查证算真账、开工前砍冗余、跨线程无损交接。
>
> 如果你要找的是 **MiniMax H3（视频生成模型）实拍提示词总技能 `h3`**，它随工作室王牌工作台 [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio) 一并维护和分发。

---

## 快速导航

- [一、内容表达三件套：严格分工，不串台](#一内容表达三件套严格分工不串台)
- [二、六项核心技能选型路由图](#二六项核心技能选型路由图)
- [三、六项核心技能速查表](#三六项核心技能速查表)
- [四、内部成员 3 步装进自己的 AI 助手](#四内部成员-3-步装进自己的-ai-助手)
- [五、工程目录、本地自检与配套文档](#五工程目录本地自检与配套文档)

---

## 一、内容表达三件套：严格分工，不串台

日常最容易用串的就是「讲清楚一件事」和「做成网页教程」。这三项技能把边界切得非常死，避免 AI 随便脑补或画蛇添足：

| 技能 | 适用输入与核心诉求 | 明确交付物 | 严禁越界边界 |
| :--- | :--- | :--- | :--- |
| [`plain`](./skills/plain/SKILL.md) | 概念讲解、系统巡检报告、长文去机械腔润色、多方案权衡；只需要好好说人话 | **纯文字 Markdown（绝不擅自出网页或图片）**；先搭地图再推进到硬核机理，英文缩写首现即译，保留真实数据与 ID | 严禁擅自生成 `.html` 或长图；严禁塞满反引号碎句墙与空话套话 |
| [`plain-html`](./skills/plain-html/SKILL.md) | 超多维度对照、复习手册、**无软件截图需求的纯文本会议/访谈记录**、要发微信群的长图、或拿截图问某个按钮怎么点 | **零外部依赖单文件 HTML**、**1.5x/2x 群发长图 PNG**，或直接在原截图上圈画编号并配鼠标与快捷键双路径 | 只要需求只求纯文字、不要求网页或图，一律退回 `plain`；带软件教学录音的课交给 `audio-html` |
| [`audio-html`](./skills/audio-html/SKILL.md) | 课程、讲座或实操讲解录音（或逐字转写稿），**且附带真实软件界面截图** | **单文件离线互动 HTML 教程**：知识主线重组 + 真实裁剪子图 + 单键热区点击展开五段式精讲（支持键盘左右翻页与 `Esc` 退出） | 严禁自己重绘或假造软件前端图；严禁把多个互不相干的主线硬塞进同一节课 |

三条日常硬规则也放在一起说明：写进网页或长图里的中文段落必须能让人顺口读下去，不能自造晦涩黑话；单文件 HTML 必须内联全部样式、脚本与 Base64 图像资源，脱离原目录、断网也能直接双击打开；超过 ~250 行的长 HTML 严格遵循分段落盘或轻脚本拼装规矩，防止流式输出半路截断。

---

## 二、六项核心技能选型路由图

```mermaid
flowchart LR
    IN["拿到手头的原始任务或素材"] -->|"纯文字讲透 / 报告润色"| PL["plain<br/>(纯文字 Markdown / 不出网页)"]
    IN -->|"多维对照 / 纯文本会议 / 群发长图"| PH["plain-html<br/>(单文件离线 HTML / 长图 / 圈注)"]
    IN -->|"教学录音 + 软件真机截图"| AH["audio-html<br/>(单键热区五段式精讲教程)"]
    IN -->|"核实真伪 / 排障溯源 / 算真账"| FC["fact-check<br/>(一手证据 / 三层真值标定)"]
    IN -->|"开工有岔路 / 方案太臃肿"| GC["grill-cut<br/>(1 轮拍板 / 保留降级砍掉)"]
    IN -->|"切新线程 / 转交伙伴 / 理目录"| HO["handoff<br/>(四件套交接单 / 启动词)"]
```

---

## 三、六项核心技能速查表

点击技能名称可直接查看完整 `SKILL.md` 规范正文：

| 分组 | 技能名称 | 擅长解决什么问题 | 常用中文自然语言触发词 | 关键产出或交付形态 |
| :--- | :--- | :--- | :--- | :--- |
| **表达与教学** | [`plain`](./skills/plain/SKILL.md) | 把高信息密度技术报告、架构机制和长文讲透但不降智，彻底去掉 AI 机械腔 | `说人话`、`讲清楚`、`展开讲`、`大白话解释`、`去GPT腔重写`、`巡检汇报` | 极简直答或书刊式连贯自然段 Markdown |
| **表达与教学** | [`plain-html`](./skills/plain-html/SKILL.md) | 无外链单文件交互 HTML、纯文本会议纪要页、群发长图和截图实机圈注 | `做成HTML`、`出HTML会议纪要`、`做长图发群`、`做离线复习手册网页`、`截图圈出来告诉我怎么点` | 离线单文件 `.html`（验 `1440px`/`390px`）、`1.5x/2x` 长图或圈注图 |
| **表达与教学** | [`audio-html`](./skills/audio-html/SKILL.md) | 实操教学录音（或转写稿）搭配真机界面截图，编译成带热区精讲的离线课程网页 | `把录音做成教程`、`录音转写做HTML教程`、`整理课程录音`、`单键热区五段式精讲教程` | 多课 Hash 路由单文件 HTML + 5–9 个单键热区五段式卡片 |
| **协作护栏** | [`fact-check`](./skills/fact-check/SKILL.md) | 拒绝猜数字和二手转述，只查一手源码/回执，区分已实测与未核实并按真产出算账 | `去查清楚`、`扒到底`、`别臆断`、`查真实接线`、`横向比一下`、`给我算真账`、`有没有减配` | 一手证据表 + 三层真值标定 + 《原版 vs 适配差异表》 |
| **协作护栏** | [`grill-cut`](./skills/grill-cut/SKILL.md) | 复杂活开工前先自查对齐一轮拍板；对冗余流程或过度设计按保留、降级、砍掉瘦身 | `先grillme`、`先对齐`、`先复述一下`、`只规划不动手`、`对抗审查一下`、`做减法`、`砍冗余` | 1 轮极简决策问答，或逐项明确的精简裁决清单 |
| **协作护栏** | [`handoff`](./skills/handoff/SKILL.md) | 任意时刻冻结现场切新线程不丢上下文，或者打包项目给人类伙伴接手 | `写交接`、`读交接`、`停先交接`、`写个交接给朋友`、`给我新线程启动词`、`别污染Git` | 客观四件套 `HANDOFF.md` + 即拷即用冷启动 Prompt |

> 本仓与已归档的历史仓库 [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills) 的区别：`aigc-director-skills` 冻结了早期 5 项旧版快照；本仓收录的 6 项均为当前持续打磨的最新通用技能，其中 `plain`、`plain-html` 与 `audio-html` 在分工边界、防长流断线写盘和大白话文风上均已完成重制升级。

---

## 四、内部成员 3 步装进自己的 AI 助手

这 6 个技能都是纯 Markdown 规范文件，不依赖特定编程语言或第三方插件，支持 Codex、Claude Code、Antigravity、Cursor 等支持 `SKILL.md` 的助手。

### 第一步：拉取仓库到本地

```bash
git clone https://github.com/Helilyiaan3126/heli-core-skills.git
cd heli-core-skills
```

### 第二步：挂进你常用的 AI 助手技能目录

Windows（PowerShell，推荐用目录联接 `Junction` 免管理员权限，后续 `git pull` 自动同步）：

```powershell
# 示例：挂到用户目录下的 .agents\skills（按你使用的客户端替换为 .codex / .claude / .gemini）
$targetRoot = Join-Path $HOME ".agents\skills"
New-Item -ItemType Directory -Force -Path $targetRoot | Out-Null

Get-ChildItem -Directory .\skills | ForEach-Object {
    $linkPath = Join-Path $targetRoot $_.Name
    if (-not (Test-Path $linkPath)) {
        New-Item -ItemType Junction -Path $linkPath -Target $_.FullName | Out-Null
    }
}
```

macOS / Linux（软链接）：

```bash
TARGET_ROOT="$HOME/.agents/skills"
mkdir -p "$TARGET_ROOT"
for d in "$(pwd)"/skills/*; do
  ln -sfn "$d" "$TARGET_ROOT/$(basename "$d")"
done
```

### 第三步：直接用中文触发词开口使唤

装好后不用背英文名，直接把原始录音稿、需求文档或长报告扔给助手，带上口头指令即可，例如：
- 「用 `plain` 风格把这份巡检报告大白话讲清楚，不要出网页。」
- 「把这份会议纯文本转写用 `plain-html` 做成可筛选的离线 HTML 纪要。」
- 「这是昨晚的软件实操录音和真机截图，按 `audio-html` 做成单键热区互动教程。」
- 「开工前先用 `grill-cut` 对齐一轮边界，别抢跑写代码。」

---

## 五、工程目录、本地自检与配套文档

```text
heli-core-skills/
├── README.md                        # 本仓简体中文主说明书
├── README_EN.md                     # 同步英文说明书
├── skills-manifest.json             # 6 项核心技能的机器可读清单
├── skills/
│   ├── plain/SKILL.md               # 纯文字说人话与长报告可读化
│   ├── plain-html/SKILL.md          # 零外链单文件交互 HTML / 会议纪要 / 长图 / 圈注
│   ├── audio-html/SKILL.md          # 录音 + 软件真机截图单键热区五段式互动教程
│   ├── fact-check/SKILL.md          # 全量实证查证与真实口径算账
│   ├── grill-cut/SKILL.md           # 战前极简对齐与反过度工程对抗审查
│   └── handoff/SKILL.md             # 跨线程无损交接与工作区秩序
├── scripts/
│   └── check_hygiene.py             # 零第三方依赖仓库卫生与敏感信息扫描脚本
├── tests/
│   └── test_skills.py               # 标准库 unittest：清单核对、Mermaid、链接与脱敏门禁
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md     # 中文 PR 自检清单
│   └── ci.yml.example               # GitHub Actions 离线 CI 模板
├── AGENTS.md                        # AI 编程助手协作契约
├── CONTRIBUTING.md                  # 协作分支与提 PR 门禁指引
├── CHANGELOG.md                     # 版本变更记录
├── LICENSE                          # MIT License
└── .gitignore                       # 屏蔽本地环境与大文件
```

### 本地四重自检命令

```bash
# 1. 运行标准库单测（校验 frontmatter、清单一致性、双语 README 链接、Mermaid 与脱敏规则）
python -m unittest discover -s tests -v

# 2. 运行便携零依赖仓库卫生扫描（期望 0 issues）
python scripts/check_hygiene.py --root .

# 3. 可选：使用 gitleaks 扫描全仓密钥残留（期望 no leaks found）
gitleaks detect --no-git --source . --redact
```

| 配套文档 | 用途说明 |
| :--- | :--- |
| [README_EN.md](./README_EN.md) | 同步英文说明书 |
| [skills-manifest.json](./skills-manifest.json) | 6 项核心技能结构化清单 |
| [AGENTS.md](./AGENTS.md) | AI 助手目录归属、脱敏边界与提测规范 |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | 分支规范与启用 `.github/ci.yml.example` 指引 |
| [CHANGELOG.md](./CHANGELOG.md) | 版本演进记录 |
| [LICENSE](./LICENSE) | MIT 开源许可协议 |
