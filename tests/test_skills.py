from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from agent_files.repo import find_repo_root

SKILLS = find_repo_root() / "skills"
PROJECT_SKILLS = find_repo_root() / ".agents" / "skills"
SKILL_DIRS = sorted(
    p
    for root in (SKILLS, PROJECT_SKILLS)
    if root.is_dir()
    for p in root.iterdir()
    if p.is_dir() and not p.name.startswith("_")
)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)")
MACHINE_PATH_RE = re.compile(
    r"(?:/Users/|/home/|/private/(?:var|tmp)/|/(?:tmp|var)/|"
    r"~/(?:\.codex|\.claude|\.cursor|\.agents|\.config)|"
    r"(?<![A-Za-z])[A-Za-z]:[\\/]|\\\\)"
)
IMPLICIT_INVOCATION = {
    "coordinate-initiative": True,
    "review-panel": True,
    "shopping": True,
}
PHRASE_GATED_SKILLS = (
    "coordinate-initiative",
    "shopping",
)


def frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    assert lines and lines[0].strip() == "---", "missing opening frontmatter delimiter"
    end = lines.index("---", 1)
    values: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        assert key.strip() not in values, f"duplicate frontmatter key: {key}"
        assert not value.startswith((">", "|")), f"multiline frontmatter is not supported: {key}"
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[key.strip()] = value
    return values


def skill_files(skill: Path) -> list[Path]:
    return [
        p for p in skill.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix not in {".pyc", ".pyo"}
    ]


@pytest.mark.parametrize("skill", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_frontmatter(skill: Path) -> None:
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    assert len(text.splitlines()) < 500
    meta = frontmatter(text)
    assert NAME_RE.fullmatch(meta.get("name", ""))
    assert meta["name"] == skill.name
    assert 0 < len(meta.get("description", "").strip()) <= 1024


@pytest.mark.parametrize("skill", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_is_portable_across_machines(skill: Path) -> None:
    for path in skill_files(skill):
        contents = path.read_text(encoding="utf-8")
        assert not MACHINE_PATH_RE.search(contents), f"{path} contains a machine-specific absolute path"
        for match in LINK_RE.finditer(contents):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            assert not target.startswith(("/", "~")), f"{path} links outside the skill: {target}"
            resolved = (path.parent / target.split("#", 1)[0].split("?", 1)[0]).resolve()
            assert resolved.is_relative_to(skill.parent.resolve()), f"{path} links outside its skills root: {target}"
            assert resolved.exists(), f"{path} links to missing path: {target}"


def test_all_global_skills_have_explicit_policy_entries() -> None:
    actual = {p.name for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith("_")}
    assert actual == set(IMPLICIT_INVOCATION)


@pytest.mark.parametrize("name,allowed", sorted(IMPLICIT_INVOCATION.items()))
def test_codex_invocation_policy(name: str, allowed: bool) -> None:
    text = (SKILLS / name / "agents" / "openai.yaml").read_text(encoding="utf-8")
    match = re.search(r"allow_implicit_invocation:\s*(true|false)\s*$", text, re.MULTILINE)
    assert match is not None and (match.group(1) == "true") == allowed
    meta = frontmatter((SKILLS / name / "SKILL.md").read_text(encoding="utf-8"))
    if allowed:
        assert meta.get("disable-model-invocation", "false") == "false"
    else:
        assert meta.get("disable-model-invocation") == "true"


@pytest.mark.parametrize("name", PHRASE_GATED_SKILLS)
def test_phrase_gated_skills_use_implicit_activation_phrases(name: str) -> None:
    meta = frontmatter((SKILLS / name / "SKILL.md").read_text(encoding="utf-8"))
    assert "disable-model-invocation" not in meta
    description = meta["description"]
    assert description.startswith("Invoke this skill when the user asks to ")
    assert "Invoke manually" not in description
    assert "Use only when explicitly requested" not in description


def test_review_panel_profiles_identify_models_unambiguously() -> None:
    seen: set[str] = set()
    for profile in (SKILLS / "review-panel" / "members").glob("*.md"):
        meta = frontmatter(profile.read_text(encoding="utf-8"))
        assert meta.get("family", "").strip(), profile
        models = json.loads(meta["models"])
        assert isinstance(models, list) and models, profile
        for model in models:
            assert isinstance(model, str) and model and model == model.strip(), profile
            assert model not in seen, f"ambiguous profile for {model}"
            seen.add(model)
