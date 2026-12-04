# 版本演进记录 (`CHANGELOG.md`)

本文件按时间倒序记录 `heli-core-skills` 的版本演进与洁净室发布记录。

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
