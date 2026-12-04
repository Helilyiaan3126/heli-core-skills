#!/usr/bin/env python3
"""Zero-dependency verification suite for heli-core-skills."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_SKILLS = (
    "plain",
    "plain-html",
    "audio-html",
    "fact-check",
    "grill-cut",
    "handoff",
)

MERMAID_BLOCK_RX = re.compile(r"```mermaid\s*\r?\n(.*?)\r?\n```", re.DOTALL)
FENCED_BLOCK_RX = re.compile(r"```.*?```", re.DOTALL)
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
                if any(ch in label for ch in ("(", ")", "/", "<br")):
                    violations.append((lineno, raw_line))
    return violations


class CoreSkillsRepoTests(unittest.TestCase):
    def test_six_skills_exist_with_valid_frontmatter(self) -> None:
        skills_dir = ROOT / "skills"
        disk_dirs = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
        self.assertEqual(disk_dirs, sorted(EXPECTED_SKILLS))

        for name in EXPECTED_SKILLS:
            skill_md = skills_dir / name / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"Missing {skill_md}")
            meta = _parse_frontmatter(skill_md)
            self.assertEqual(meta.get("name"), name)
            self.assertTrue(meta.get("description"), f"{name} missing description")

    def test_manifest_matches_disk_skills(self) -> None:
        manifest_path = ROOT / "skills-manifest.json"
        self.assertTrue(manifest_path.is_file())
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        entries = data.get("skills", [])
        self.assertEqual([e["name"] for e in entries], list(EXPECTED_SKILLS))
        for entry in entries:
            target = ROOT / entry["path"]
            self.assertTrue(target.is_file(), f"Manifest path missing: {entry['path']}")
            self.assertTrue(entry.get("triggers"), f"{entry['name']} missing triggers")

    def test_bilingual_readmes_cover_all_skills_and_no_buzzwords(self) -> None:
        zh = (ROOT / "README.md").read_text(encoding="utf-8")
        en = (ROOT / "README_EN.md").read_text(encoding="utf-8")
        self.assertIn("[English](./README_EN.md) | **简体中文**", zh)
        self.assertIn("English | [简体中文](./README.md)", en)
        self.assertGreaterEqual(len(zh.splitlines()), 140)
        self.assertLessEqual(len(zh.splitlines()), 240)

        for name in EXPECTED_SKILLS:
            rel = f"./skills/{name}/SKILL.md"
            self.assertIn(rel, zh, f"README.md missing link to {rel}")
            self.assertIn(rel, en, f"README_EN.md missing link to {rel}")

        for word in BANNED_AI_BUZZWORDS:
            self.assertNotIn(word, zh, f"Banned buzzword in README.md: {word}")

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
            without_code = FENCED_BLOCK_RX.sub("", raw)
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


if __name__ == "__main__":
    unittest.main()
