# 版本演进记录 (`CHANGELOG.md`)

本文件按时间倒序记录 `heli-core-skills` 的版本演进与洁净室发布记录。

## [0.3.0] - 2026-12-13

### Added
- 从工作室私有总仓提拔 3 项零本机耦合的通用技能（全仓扩充至 **9 项**）：
  - **`ui-audit`（v1.0.0）**：融合 Vercel Web Interface Guidelines 硬指标体检与 Impeccable 审美批判/界面减法的前端审计技能，附 [`skills/ui-audit/THIRD_PARTY_NOTICES.md`](./skills/ui-audit/THIRD_PARTY_NOTICES.md) 标明上游开源出处。
  - **`video-creative-direction`（v1.0.0）**：短视频与宣传片创意制作标准（附 `references/novelty-prompts.md` 与 `references/review-checklist.md`）。
  - **`image-prompt-writing`（v1.0.0）**：与工具解耦的角色参考图、场景图与多视角光影提示词写作规范。
- 在 [`tests/test_skills.py`](./tests/test_skills.py) 新增 `plain` 与 `plain-html` 五条教学论共享内核防漂移校验。

### Changed
- 同步最新多文件版 **`plain`（v3.0.0）** 与 **`plain-html`（v7.0.0）**：恢复 11-25 五条原创教学论内核并拆分按需附页（`references/pedagogy-core.md`、`writing-and-rewriting.md`、`html-engineering.md`、`delivery-modes.md`），两技能逐字节共享教学论核心。
- 同步更新 [`skills-manifest.json`](./skills-manifest.json)（仓库升至 `0.3.0`）、[`README.md`](./README.md)、[`README_EN.md`](./README_EN.md) 与 [`AGENTS.md`](./AGENTS.md)。

## [0.2.0] - 2026-12-07

### Changed
- 同步本周盲评升级后的 `plain`（v2.2）与 `plain-html`（v6.1）脱敏通用版：
  - `plain`：补充工程改动向人拍板汇报的口语转译、正式内部汇报与对外 README 语域隔离、严守事实边界（去留痕绝不脑补铁证）、同义去重与保留手改原句规则，以及五项交付前自检。
  - `plain-html`：扩展面向领导/非技术伙伴的阶段进度展示、纯小白零黑话上手教程、多架构内联 `<svg>` 专刊、实战手卡反向触发交互，以及防旧表格脚本绑架与防脑补未承诺机制红线。
- 同步更新 [`skills-manifest.json`](./skills-manifest.json)（仓库升至 `0.2.0`，补充新触发词与版本字段）以及 [`README.md`](./README.md) / [`README_EN.md`](./README_EN.md)。

## [0.1.1] - 2026-12-05

### Changed
- 按 `plain` 风格重写 `README.md` 与 `README_EN.md`，精简篇幅并删去多余修饰，保留边界表、Mermaid 路由、安装命令与自检入口。
- 同步调整 [`tests/test_skills.py`](./tests/test_skills.py) 中 README 行数断言为 75–200 行。

## [0.1.0] - 2026-12-04

### 新增
- 首次公开发布工作室精选 **6 项通用核心 Agent Skills**：
  - 表达与教学交付：`plain`、`plain-html`、`audio-html`
  - 工程协作护栏：`fact-check`、`grill-cut`、`handoff`
- 补齐机器可读清单 [`skills-manifest.json`](./skills-manifest.json)、简体中文主版 [`README.md`](./README.md) 与同步英文版 [`README_EN.md`](./README_EN.md)。
- 配备零第三方依赖自检单测 [`tests/test_skills.py`](./tests/test_skills.py)、便携卫生扫描 [`scripts/check_hygiene.py`](./scripts/check_hygiene.py) 与全套中文工程治理文档。

### 安全与脱敏范围
- 全量移除本机私人上报尾注、本地路径与内部工具别名，保留完整核心工作流与中文自然语言触发词。
- 通过 `unittest`、`check_hygiene.py`、`gitleaks` 与空白目录盲拆验证。
