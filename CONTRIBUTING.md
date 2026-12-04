# 贡献与维护指南 (`CONTRIBUTING.md`)

欢迎工作室内部伙伴或协作者共同打磨这 6 项通用 Agent Skills。

---

## 一、分支命名与提交规范

- **分支命名**：`feat/<short-name>`、`fix/<short-name>`、`docs/<short-name>`
- **提交信息（Conventional Commits）**：例如 `docs: clarify plain vs plain-html boundaries`、`feat(audio-html): tighten hotspot validation`

---

## 二、提 PR 前必跑门禁

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

复核要点：
1. 若增减技能或触发词，须同步更新 `skills-manifest.json`、`README.md` 与 `README_EN.md`。
2. 确保不引入本机绝对路径、私有技能上报命令、真实账号信息或私有仓库名。
3. 所有含括号 `()`、斜杠 `/` 或 `<br/>` 的 Mermaid 节点标签均已用英文双引号包裹。

---

## 三、启用 GitHub Actions 云端 CI

当具备 `workflow` 权限时，将模板复制到工作流目录即可启用：

```bash
mkdir -p .github/workflows
cp .github/ci.yml.example .github/workflows/ci.yml
```
