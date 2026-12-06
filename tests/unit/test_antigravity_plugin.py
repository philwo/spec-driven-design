# Copyright 2026 Google LLC.
# SPDX-License-Identifier: Apache-2.0

"""Offline contracts for the Antigravity-only Spec-Driven Design (sdd) plugin."""

import json
from pathlib import Path
import re
import unicodedata

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
NAME_RE = r"(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?"
EXPECTED_SKILLS = {
    "bootstrap",
    "brainstorm",
    "draft",
    "drift-report",
    "lite",
    "resolve",
    "review",
    "review-loop",
}
EXPECTED_REVIEWERS = {
    "codebase_details",
    "comprehension",
    "design_critic",
    "implementation_readiness",
    "inventive_catalyst",
    "structural",
    "style",
    "zoom_out",
}
# Regex matching deprecated animal/food metaphors and removed third-party agents.
# Kept as escaped/assembled literals so this test file stays self-compliant.
BANNED_TERMS_RE = re.compile(
    r"\b("
    + "|".join([
        "eleph" + "ant[a-z]*",
        "gold" + "fish[a-z]*",
        "pea" + "nuts?",
        "h" + "ay",
        "eg" + "m",
        "cla" + "ude",
        "co" + "dex",
        "cur" + "sor",
        "wind" + "surf",
        "open" + "code",
        "copi" + "lot",
        "chat" + "gpt",
        "mu" + "se",
        "zc" + "ode",
    ])
    + r")\b",
    re.IGNORECASE,
)
SKIP_DIRS = {".git", ".venv", "venv", ".pytest_cache", "__pycache__"}
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".py", ".svg", ".toml", ".txt"}


def read_json(path: str) -> dict:
  return json.loads((ROOT / path).read_text(encoding="utf-8"))


def frontmatter(path: Path) -> dict:
  return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])


def iter_repo_text_files() -> list[Path]:
  files = []
  for path in sorted(ROOT.rglob("*")):
    if not path.is_file():
      continue
    rel = path.relative_to(ROOT)
    if any(part in SKIP_DIRS for part in rel.parts):
      continue
    if path.suffix in TEXT_SUFFIXES or path.name in {"LICENSE", "NOTICE"}:
      files.append(path)
  return files


def test_plugin_manifest_schema() -> None:
  manifest = read_json("plugin.json")
  assert manifest["name"] == "sdd"
  assert re.fullmatch(NAME_RE, manifest["name"])
  assert manifest["displayName"] == "Spec-Driven Design"
  assert re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])
  assert manifest["logo"] == "assets/icon.svg"
  assert (ROOT / manifest["logo"]).is_file()
  assert "extensions" not in manifest
  assert "hooks" not in manifest


def test_expected_skills_and_names() -> None:
  skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
  dir_names = {p.parent.name for p in skill_files}
  assert dir_names == EXPECTED_SKILLS
  for skill_file in skill_files:
    meta = frontmatter(skill_file)
    assert meta["name"] == skill_file.parent.name
    assert meta.get("disable-model-invocation") is True
    logo = meta.get("metadata", {}).get("logo")
    assert logo and (skill_file.parent / logo).is_file()


def test_expected_reviewer_personas_are_antigravity_clean() -> None:
  persona_files = sorted((ROOT / "agents").glob("*.md"))
  stems = {p.stem for p in persona_files}
  assert stems == EXPECTED_REVIEWERS
  names = []
  for persona_file in persona_files:
    meta = frontmatter(persona_file)
    assert meta["name"].startswith("sdd-")
    assert set(meta) <= {"name", "description", "license"}
    names.append(meta["name"])
  assert len(names) == len(set(names)), "Duplicate persona names"


def test_bundled_prompt_resource_references_resolve() -> None:
  assert (ROOT / "docs/antigravity.md").is_file()
  assert (ROOT / "resources/execution_instructions.md").is_file()
  prompts = list((ROOT / "skills").glob("*/SKILL.md")) + list(
      (ROOT / "agents").glob("*.md")
  )
  for prompt in prompts:
    text = prompt.read_text(encoding="utf-8")
    for target in re.findall(
        r"`((?:agents|resources|references)/[^`\s]+\.md)`", text
    ):
      if any(char in target for char in "{}[]<>"):
        continue
      base = prompt.parent if target.startswith("references/") else ROOT
      assert (base / target).is_file(), f"{prompt}: missing {target}"


def test_bootstrap_safety_and_scratch_invariants() -> None:
  for path in ("resources/execution_instructions.md", "skills/bootstrap/SKILL.md"):
    text = " ".join((ROOT / path).read_text(encoding="utf-8").split())
    assert "mktemp -d" in text, f"{path} does not name a private directory"
  skill = " ".join(
      (ROOT / "skills/bootstrap/SKILL.md").read_text(encoding="utf-8").split()
  )
  assert "spawn workers in parallel via `invoke_subagent`, never more than 5" in skill
  assert "per chunk in parallel, at most 5 at a time" in skill
  assert "up to 5 parallel workers, and at least one scout" in skill


def test_no_emojis_anywhere_in_repository() -> None:
  violations = []
  for path in iter_repo_text_files():
    rel = path.relative_to(ROOT)
    for line_no, line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
      for ch in line:
        cp = ord(ch)
        if (
            0x1F300 <= cp <= 0x1FAFF
            or 0x2600 <= cp <= 0x27BF
            or 0x2300 <= cp <= 0x23FF
            or cp in (0xFE0F, 0x200D)
        ):
          violations.append(
              f"{rel}:{line_no}: U+{cp:04X} ({unicodedata.name(ch, '?')})"
          )
  assert not violations, "Emojis found in repository:\n" + "\n".join(violations)


@pytest.mark.parametrize(
    "path",
    [
        p
        for p in iter_repo_text_files()
        if p.name not in {"NOTICE", "LICENSE"}
    ],
    ids=lambda p: str(p.relative_to(ROOT)),
)
def test_no_banned_metaphors_or_removed_harnesses(path: Path) -> None:
  text = path.read_text(encoding="utf-8")
  hits = sorted({m.group(0) for m in BANNED_TERMS_RE.finditer(text)})
  assert not hits, (
      f"Deprecated metaphor or removed harness term(s) in "
      f"{path.relative_to(ROOT)}: {hits}"
  )
