## 变更摘要

- [ ] 更新 `skills/<name>/SKILL.md` 正文规范
- [ ] 同步 `skills-manifest.json`
- [ ] 同步 `README.md` 与 `README_EN.md`
- [ ] 更新 `tests/test_skills.py`

---

## 提 PR 前必过自检清单

- [ ] 已运行 `python -m unittest discover -s tests -v` 且全部通过
- [ ] 已运行 `python scripts/check_hygiene.py --root .` 且返回 `0 issues`
- [ ] 已运行 `gitleaks detect --no-git --source . --redact` 且返回 `no leaks found`
- [ ] 已确认零本机路径、零私有仓库名、零私人统计指令残留
- [ ] 已确认未创建 `.github/workflows/`
