# AGENTS.md — AI 编程助手协作契约 (`heli-core-skills`)

本文档面向在本仓库工作的 AI 编程助手与维护者，定义目录分工、脱敏边界与提交前必跑验证门禁。

---

## 一、仓库定位与目录分工

`heli-core-skills` 是「何丽连网络文学城」工作室对外公开且面向内部伙伴的 **9 项通用核心 Agent Skills 分发仓（PUBLIC）**。

| 路径 | 职责说明 |
| :--- | :--- |
| `skills/<name>/SKILL.md` | 9 项核心技能规范正文（`plain`、`plain-html`、`audio-html`、`fact-check`、`grill-cut`、`handoff`、`ui-audit`、`video-creative-direction`、`image-prompt-writing`） |
| `skills-manifest.json` | 与 `skills/` 目录一一对应的机器可读清单 |
| `README.md` / `README_EN.md` | 中英文双语使用说明与边界对照（保持链接与数量同步） |
| `tests/test_skills.py` | 零第三方依赖标准库 `unittest`，校验 frontmatter、清单一致、链接可达、Mermaid 引号与脱敏红线 |
| `scripts/check_hygiene.py` | 便携零依赖仓库卫生扫描脚本 |
| `.github/ci.yml.example` | GitHub Actions CI 模板（严禁在缺少 `workflow` scope 时移入 `.github/workflows/`） |

---

## 二、绝对禁止事项（红线）

1. **严禁混入私有业务或本机耦合**：不得写入本机绝对盘符路径、用户名、主机名、内网地址、API Key、私人工作流数据库命令（如私有技能上报语句）或任何私有仓库名称。
2. **严禁直接创建 `.github/workflows/`**：CI 模板统一维护在 `.github/ci.yml.example`。
3. **Mermaid 语法铁律**：所有包含 `()`、`[]`、`/` 或 `<br/>` 的 Mermaid 节点标签，必须用英文双引号 `""` 包住。
4. **文风铁律**：禁止堆砌空洞 AI 套话与装饰性表情符号。

---

## 三、修改后的必跑验证命令

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

提交后补跑一次历史扫描：`gitleaks detect --source . --redact`。
提交身份保持 GitHub noreply 邮箱（`HeLilyian3126 <234020538+Helilyiaan3126@users.noreply.github.com>`），默认分支为 `main`。
