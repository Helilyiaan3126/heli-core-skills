#!/usr/bin/env python3
"""Zero-dependency verification suite for heli-core-skills."""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent


def _load_check_hygiene():
    script_path = ROOT / "scripts" / "check_hygiene.py"
    spec = importlib.util.spec_from_file_location("check_hygiene", script_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check_hygiene = _load_check_hygiene()

EXPECTED_SKILLS = (
    "plain",
    "plain-html",
    "audio-html",
    "fact-check",
    "grill-cut",
    "handoff",
    "ui-audit",
    "video-creative-direction",
    "image-prompt-writing",
)

SHARED_PEDAGOGY_BEGIN = "<!-- BEGIN SHARED-PEDAGOGY-CORE -->"
SHARED_PEDAGOGY_END = "<!-- END SHARED-PEDAGOGY-CORE -->"
REQUIRED_PEDAGOGY_ANCHORS = (
    "地图先行与渐进披露",
    "坚持高难度终局",
    "术语控节奏",
    "英文与缩写必译",
    "同源建模与凝练收束",
)

MERMAID_BLOCK_RX = re.compile(r"```mermaid\s*\r?\n(.*?)\r?\n```", re.DOTALL)
FENCED_BLOCK_RX = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RX = re.compile(r"`[^`\r\n]+`")
MD_LINK_RX = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
QUOTED_MERMAID_LABEL_RX = re.compile(
    r'\[\s*"[^"]*"\s*\]|\(\s*"[^"]*"\s*\)|\{\s*"[^"]*"\s*\}'
)
UNQUOTED_MERMAID_BRACKET_RX = re.compile(r"\[([^\]]+)\]")
UNQUOTED_MERMAID_BRACE_RX = re.compile(r"\{([^\}]+)\}")
UNQUOTED_MERMAID_PAREN_RX = re.compile(r"\b[A-Za-z_][A-Za-z0-9_-]*\(([^)]+)\)")

FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("win_user_path", re.compile(r"(?i)[A-Za-z]:\x5cUsers\x5c[^\x5c\s\"'`]+")),
    ("hardcoded_drive_path", re.compile(r"(?i)[EF]:\x5c")),
    ("local_hostname", re.compile(r"DESKTOP-[A-Z0-9]+")),
    ("private_nmem_outcome", re.compile(r"(?i)\bnmem\s+skills\s+outcome\b|report_skill_outcome")),
    ("private_browser_tool", re.compile(r"\bego-browser\b")),
    ("private_research_route", re.compile(r"\bresearch-route\b")),
    ("token_github_classic", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("token_github_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
)

BANNED_AI_BUZZWORDS = (
    "赋能",
    "抓手",
    "闭环",
    "矩阵",
    "生态",
    "全栈一站式",
    "无缝丝滑",
    "极致优雅",
    "全面打通",
)


def _iter_markdown_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md")
        if ".git" not in p.relative_to(ROOT).parts
    )


def _parse_frontmatter(skill_md: Path) -> dict[str, str]:
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise AssertionError(f"{skill_md} missing YAML frontmatter start")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise AssertionError(f"{skill_md} missing YAML frontmatter end")
    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def _find_unquoted_mermaid_labels(block: str) -> list[tuple[int, str]]:
    violations: list[tuple[int, str]] = []
    for lineno, raw_line in enumerate(block.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("%%"):
            continue
        stripped = QUOTED_MERMAID_LABEL_RX.sub("[]", line)
        for rx in (
            UNQUOTED_MERMAID_BRACKET_RX,
            UNQUOTED_MERMAID_BRACE_RX,
            UNQUOTED_MERMAID_PAREN_RX,
        ):
            for m in rx.finditer(stripped):
                label = m.group(1)
                if any(ch in label for ch in ("(", ")", "[", "]", "/", "<br")):
                    violations.append((lineno, raw_line))
    return violations


class CoreSkillsRepoTests(unittest.TestCase):
    def test_expected_skills_exist_with_valid_frontmatter(self) -> None:
        skills_dir = ROOT / "skills"
        disk_dirs = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
        self.assertEqual(disk_dirs, sorted(EXPECTED_SKILLS))

        for name in EXPECTED_SKILLS:
            skill_md = skills_dir / name / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"Missing {skill_md}")
            meta = _parse_frontmatter(skill_md)
            self.assertEqual(meta.get("name"), name)
            self.assertTrue(meta.get("description"), f"{name} missing description")

    def test_plain_and_plain_html_pedagogy_core_in_sync(self) -> None:
        plain_skill = (ROOT / "skills" / "plain" / "SKILL.md").read_text(encoding="utf-8")
        html_skill = (ROOT / "skills" / "plain-html" / "SKILL.md").read_text(encoding="utf-8")
        plain_ref = (ROOT / "skills" / "plain" / "references" / "pedagogy-core.md").read_text(encoding="utf-8")
        html_ref = (ROOT / "skills" / "plain-html" / "references" / "pedagogy-core.md").read_text(encoding="utf-8")

        self.assertEqual(
            plain_ref.replace("\r\n", "\n"),
            html_ref.replace("\r\n", "\n"),
            "plain and plain-html references/pedagogy-core.md must stay byte-identical",
        )

        def _extract_block(text: str) -> str:
            norm = text.replace("\r\n", "\n")
            s = norm.find(SHARED_PEDAGOGY_BEGIN)
            e = norm.find(SHARED_PEDAGOGY_END)
            self.assertNotEqual(s, -1, "Missing SHARED-PEDAGOGY-CORE start marker")
            self.assertNotEqual(e, -1, "Missing SHARED-PEDAGOGY-CORE end marker")
            self.assertGreater(e, s)
            return norm[s + len(SHARED_PEDAGOGY_BEGIN) : e].strip()

        plain_block = _extract_block(plain_skill)
        html_block = _extract_block(html_skill)
        self.assertEqual(plain_block, html_block, "SHARED-PEDAGOGY-CORE blocks must stay identical")
        self.assertGreaterEqual(len(plain_block), 600)
        for anchor in REQUIRED_PEDAGOGY_ANCHORS:
            self.assertIn(anchor, plain_block)
            self.assertIn(anchor, plain_ref)

    def test_manifest_matches_disk_skills(self) -> None:
        manifest_path = ROOT / "skills-manifest.json"
        self.assertTrue(manifest_path.is_file())
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        repo_version = data.get("version")
        self.assertTrue(repo_version, "skills-manifest.json missing version")
        self.assertIn(f"## [{repo_version}]", changelog, f"CHANGELOG.md missing version {repo_version}")

        entries = data.get("skills", [])
        self.assertEqual([e["name"] for e in entries], list(EXPECTED_SKILLS))
        for entry in entries:
            target = ROOT / entry["path"]
            self.assertTrue(target.is_file(), f"Manifest path missing: {entry['path']}")
            self.assertTrue(entry.get("version"), f"{entry['name']} missing version")
            self.assertTrue(entry.get("summary"), f"{entry['name']} missing summary")
            self.assertTrue(entry.get("triggers"), f"{entry['name']} missing triggers")

            meta = _parse_frontmatter(target)
            desc = meta.get("description", "")
            self.assertIn("自然语言触发：", desc, f"{entry['name']} SKILL.md missing trigger list")
            trigger_clause = desc.split("自然语言触发：", 1)[1].split("。", 1)[0]
            fm_triggers = [item.strip() for item in trigger_clause.split("、") if item.strip()]
            self.assertEqual(
                fm_triggers,
                entry["triggers"],
                f"Trigger mismatch between {entry['path']} and skills-manifest.json",
            )

    def test_bilingual_readmes_cover_all_skills_and_no_buzzwords(self) -> None:
        zh = (ROOT / "README.md").read_text(encoding="utf-8")
        en = (ROOT / "README_EN.md").read_text(encoding="utf-8")
        self.assertIn("[English](./README_EN.md) | **简体中文**", zh)
        self.assertIn("English | [简体中文](./README.md)", en)
        self.assertGreaterEqual(len(zh.splitlines()), 75)
        self.assertLessEqual(len(zh.splitlines()), 200)

        for name in EXPECTED_SKILLS:
            rel = f"./skills/{name}/SKILL.md"
            self.assertIn(rel, zh, f"README.md missing link to {rel}")
            self.assertIn(rel, en, f"README_EN.md missing link to {rel}")

        text_targets = [*_iter_markdown_files(), ROOT / "skills-manifest.json"]
        for path in text_targets:
            rel = path.relative_to(ROOT).as_posix()
            is_plain_skill = rel.startswith("skills/plain/")
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                if is_plain_skill and ("严禁" in line or "清零" in line):
                    continue
                for word in BANNED_AI_BUZZWORDS:
                    self.assertNotIn(word, line, f"Banned buzzword in {rel}:{lineno}: {word}")

    def test_mermaid_labels_quoted_and_relative_links_valid(self) -> None:
        root_resolved = ROOT.resolve()
        for md_file in _iter_markdown_files():
            raw = md_file.read_text(encoding="utf-8")
            for idx, block in enumerate(MERMAID_BLOCK_RX.findall(raw), start=1):
                violations = _find_unquoted_mermaid_labels(block)
                self.assertFalse(
                    violations,
                    f"Unquoted Mermaid label in {md_file.relative_to(ROOT)} #{idx}: {violations}",
                )
            without_code = INLINE_CODE_RX.sub("", FENCED_BLOCK_RX.sub("", raw))
            for match in MD_LINK_RX.finditer(without_code):
                target = match.group(1).strip().split()[0].strip("<>")
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                rel_part = target.split("#", 1)[0]
                if not rel_part:
                    continue
                resolved = (md_file.parent / rel_part).resolve()
                self.assertTrue(resolved.exists(), f"Broken link '{target}' in {md_file.relative_to(ROOT)}")
                self.assertTrue(resolved.is_relative_to(root_resolved))

    def test_clean_room_sanitization_and_no_live_workflows(self) -> None:
        self.assertFalse((ROOT / ".github" / "workflows").exists())
        for p in sorted(ROOT.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT)
            if ".git" in rel.parts or "__pycache__" in rel.parts:
                continue
            if rel in {Path("scripts/check_hygiene.py"), Path("tests/test_skills.py")}:
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            for lineno, line in enumerate(text.splitlines(), start=1):
                for rule_name, rx in FORBIDDEN_PATTERNS:
                    self.assertIsNone(rx.search(line), f"{rule_name} in {rel}:{lineno}")

    def test_check_hygiene_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_hygiene.py"), "--root", str(ROOT)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("0 issues", proc.stdout)

    def test_mermaid_validator_catches_unquoted_brackets_and_parens(self) -> None:
        self.assertTrue(_find_unquoted_mermaid_labels("A[plain (x)]"))
        self.assertTrue(_find_unquoted_mermaid_labels("A[plain [x]]"))
        self.assertTrue(_find_unquoted_mermaid_labels("A[a/b]"))
        self.assertTrue(_find_unquoted_mermaid_labels("A[line1<br/>line2]"))
        self.assertFalse(_find_unquoted_mermaid_labels('A["plain (x) [y] a/b<br/>line2"]'))


class CheckHygieneTests(unittest.TestCase):
    def test_detects_modern_tokens_paths_and_secret_assignments(self) -> None:
        ghp_tok = "ghp_" + "a1b2c3d4e5" * 2
        gho_tok = "gho_" + "z9y8x7w6v5" * 2
        proj_tok = "sk-" + "proj-" + "AbCdEf1234567890_xyz"
        ant_tok = "sk-" + "ant-" + "api03_" + "AbCdEf1234567890"
        aws_tok = "AKIA" + "1234567890ABCDEF"
        win_path = "C:" + chr(92) + "Users" + chr(92) + "demo_user" + chr(92) + "notes.md"
        drive_path = "E:" + chr(92) + "private" + chr(92) + "draft.md"
        hardcoded_line = f"{'api'}_key = \"{'live_secret_value_999'}\""
        placeholder_line = f"{'api'}_key = \"{'placeholder'}\""

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sample = root / "sample.md"
            sample.write_text(
                "\n".join([
                    ghp_tok,
                    gho_tok,
                    proj_tok,
                    ant_tok,
                    aws_tok,
                    win_path,
                    drive_path,
                    hardcoded_line,
                    placeholder_line,
                ]),
                encoding="utf-8",
            )
            findings = check_hygiene.scan_files(root, [sample])
            joined = "\n".join(findings)
            for rule_name in (
                "token_github_classic",
                "token_github_oauth",
                "token_openai_like",
                "token_anthropic",
                "token_aws_access_key",
                "win_user_path",
                "hardcoded_drive_path",
                "hardcoded_secret_assignment",
            ):
                self.assertIn(rule_name, joined, f"Expected {rule_name} in {findings}")
            self.assertEqual(len(findings), 8, f"Placeholder line should not trigger: {findings}")
            for forbidden_echo in (ghp_tok, proj_tok, ant_tok, aws_tok, "live_secret_value_999"):
                self.assertNotIn(forbidden_echo, joined)

    def test_forbidden_filenames_and_oversized_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (".env", ".env.local", "cert.p12", "auth_cookie.txt"):
                (root / name).write_text("x", encoding="utf-8")
            (root / ".env.example").write_text(f"{'api'}_key = \"{'<your-api-key>'}\"\n", encoding="utf-8")
            big = root / "big.txt"
            big.write_text("0123456789" * 8, encoding="utf-8")

            with mock.patch.object(check_hygiene, "MAX_FILE_BYTES", 64):
                findings = check_hygiene.scan_files(root, check_hygiene.iter_repo_files(root))

            joined = "\n".join(findings)
            self.assertIn(".env:0: forbidden_env_file", joined)
            self.assertIn(".env.local:0: forbidden_env_file", joined)
            self.assertIn("cert.p12:0: forbidden_filename(*.p12)", joined)
            self.assertIn("auth_cookie.txt:0: forbidden_filename(*cookie*)", joined)
            self.assertIn("big.txt:0: file_too_large(", joined)
            self.assertNotIn(".env.example", joined)

    def test_staged_mode_and_non_git_error_handling(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            non_git = Path(tmp)
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "check_hygiene.py"), "--root", str(non_git), "--staged"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("[check_hygiene] ERROR:", proc.stderr)
            self.assertNotIn("Traceback", proc.stderr)

            subprocess.run(["git", "-C", str(non_git), "init", "-q"], check=True)
            clean_file = non_git / "clean.md"
            clean_file.write_text("# Clean\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(non_git), "add", "clean.md"], check=True)
            clean_proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "check_hygiene.py"), "--root", str(non_git), "--staged"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(clean_proc.returncode, 0, clean_proc.stdout + clean_proc.stderr)

            dirty_tok = "sk-" + "proj-" + "TestSecretValue_12345678"
            dirty_file = non_git / "dirty.txt"
            dirty_file.write_text(dirty_tok + "\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(non_git), "add", "dirty.txt"], check=True)
            dirty_proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "check_hygiene.py"), "--root", str(non_git), "--staged"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(dirty_proc.returncode, 1)
            self.assertIn("dirty.txt:1: token_openai_like", dirty_proc.stderr)
            self.assertNotIn(dirty_tok, dirty_proc.stderr)


if __name__ == "__main__":
    unittest.main()
