#!/usr/bin/env python3
"""Validate the portable shape and internal links of every skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / ".agents" / "skills"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_KEY = re.compile(r"^([A-Za-z0-9_-]+):")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ALLOWED_FRONTMATTER_KEYS = {"name", "description", "disable-model-invocation"}
SKILL_RESOURCE_PREFIXES = ("agents/", "assets/", "references/", "scripts/")


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"

    if not skill_file.is_file():
        return [f"{skill_dir.relative_to(ROOT)}: missing SKILL.md"]

    try:
        text = skill_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{skill_file.relative_to(ROOT)}: not valid UTF-8"]

    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return [f"{skill_file.relative_to(ROOT)}: missing opening frontmatter delimiter"]

    try:
        frontmatter_end = lines.index("---", 1)
    except ValueError:
        return [f"{skill_file.relative_to(ROOT)}: missing closing frontmatter delimiter"]

    frontmatter: dict[str, str] = {}
    for line in lines[1:frontmatter_end]:
        match = FRONTMATTER_KEY.match(line)
        if match:
            key = match.group(1)
            frontmatter[key] = line.split(":", 1)[1].strip()

    unsupported = sorted(set(frontmatter) - ALLOWED_FRONTMATTER_KEYS)
    if unsupported:
        errors.append(
            f"{skill_file.relative_to(ROOT)}: unsupported frontmatter keys "
            + ", ".join(unsupported)
        )

    name = unquote(frontmatter.get("name", ""))
    description = unquote(frontmatter.get("description", ""))

    if not name:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing name")
    elif not SLUG.fullmatch(name):
        errors.append(f"{skill_file.relative_to(ROOT)}: invalid skill name {name!r}")
    elif name != skill_dir.name:
        errors.append(
            f"{skill_file.relative_to(ROOT)}: name {name!r} does not match directory"
        )

    if not description:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing description")

    if not any(line.strip() for line in lines[frontmatter_end + 1 :]):
        errors.append(f"{skill_file.relative_to(ROOT)}: empty skill body")

    if len(lines) > 500:
        errors.append(
            f"{skill_file.relative_to(ROOT)}: {len(lines)} lines exceeds the 500-line limit"
        )

    interface_file = skill_dir / "agents" / "openai.yaml"
    if not interface_file.is_file():
        errors.append(f"{skill_dir.relative_to(ROOT)}: missing agents/openai.yaml")
    else:
        interface_text = interface_file.read_text(encoding="utf-8")
        if f"${name}" not in interface_text:
            errors.append(
                f"{interface_file.relative_to(ROOT)}: default prompt must mention ${name}"
            )

    for linked_target in MARKDOWN_LINK.findall(text):
        target = linked_target.split("#", 1)[0].strip()
        if (
            not target
            or "://" in target
            or target.startswith("#")
            or target.startswith("mailto:")
        ):
            continue
        normalized_target = target.removeprefix("./")
        if not normalized_target.startswith(SKILL_RESOURCE_PREFIXES):
            # Skills often contain example links to files they will create in the
            # user's project. Validate only resources owned by the skill itself.
            continue
        resolved = (skill_dir / target).resolve()
        try:
            resolved.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: link escapes skill directory: {target}"
            )
            continue
        if not resolved.exists():
            errors.append(
                f"{skill_file.relative_to(ROOT)}: broken local link: {target}"
            )

    return errors


def main() -> int:
    if not SKILLS_ROOT.is_dir():
        print(f"Missing skills directory: {SKILLS_ROOT}", file=sys.stderr)
        return 1

    skill_dirs = sorted(path for path in SKILLS_ROOT.iterdir() if path.is_dir())
    errors = [
        error
        for skill_dir in skill_dirs
        for error in validate_skill(skill_dir)
    ]

    if errors:
        print("Skill validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_dirs)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
