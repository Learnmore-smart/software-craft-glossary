#!/usr/bin/env python3
"""Validate the Software Craft Glossary repository structure."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "terms/README.md",
    "references/seed-12-words.md",
    "references/term-template.md",
    "references/sources-and-influences.md",
    "assets/hero.svg",
    "assets/devin-logo.png",
]
REQUIRED_FIELDS = [
    "**Meaning.**",
    "**Use.**",
    "**Ask.**",
    "**Moves.**",
    "**Verify.**",
    "**Adjacent.**",
]
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
IMG_SRC_RE = re.compile(r"<img\s+[^>]*src=[\"']([^\"']+)[\"']", re.IGNORECASE)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def error(errors: list[str], message: str) -> None:
    errors.append(message)


def validate_skill(errors: list[str]) -> None:
    skill = ROOT / "SKILL.md"
    if not skill.is_file():
        return
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        error(errors, "SKILL.md must start with YAML frontmatter")
        return
    end = text.find("\n---", 4)
    if end == -1:
        error(errors, "SKILL.md frontmatter is not closed")
        return
    frontmatter = text[4:end]
    for key in ("name:", "description:"):
        if key not in frontmatter:
            error(errors, f"SKILL.md frontmatter is missing {key}")
    if "name: software-craft-glossary" not in frontmatter:
        error(errors, "SKILL.md skill name must be software-craft-glossary")


def validate_terms(errors: list[str]) -> tuple[int, int]:
    term_root = ROOT / "terms"
    files = sorted(
        p for p in term_root.rglob("*.md") if p.is_file() and p.name != "README.md"
    )
    if not files:
        error(errors, "No glossary term files found")
        return 0, 0

    total = 0
    seen: dict[str, str] = {}
    for path in files:
        text = path.read_text(encoding="utf-8")
        headings = list(re.finditer(r"(?m)^###\s+(.+?)\s*$", text))
        if not headings:
            error(errors, f"{rel(path)} contains no term entries")
            continue

        for index, match in enumerate(headings):
            total += 1
            name = match.group(1).strip()
            key = name.casefold()
            if key in seen:
                error(errors, f"Duplicate term {name!r} in {rel(path)} and {seen[key]}")
            else:
                seen[key] = rel(path)

            end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
            body = text[match.end() : end]
            for field in REQUIRED_FIELDS:
                if field not in body:
                    error(errors, f"{rel(path)} :: {name} is missing {field}")
    return total, len(files)


def validate_markdown_links(errors: list[str]) -> int:
    checked = 0
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts or ".ai" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            checked += 1
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                error(errors, f"{rel(path)} links outside repository: {target}")
                continue
            if not resolved.exists():
                error(errors, f"{rel(path)} has broken local link: {target}")
    return checked


def validate_readme_assets(errors: list[str]) -> int:
    readme = ROOT / "README.md"
    if not readme.is_file():
        return 0
    checked = 0
    text = readme.read_text(encoding="utf-8")
    for src in IMG_SRC_RE.findall(text):
        if src.startswith(("http://", "https://")):
            continue
        checked += 1
        if not (ROOT / src).is_file():
            error(errors, f"README.md references missing asset: {src}")
    return checked


def main() -> int:
    errors: list[str] = []

    for required in REQUIRED_FILES:
        if not (ROOT / required).exists():
            error(errors, f"Missing required file: {required}")

    validate_skill(errors)
    term_count, file_count = validate_terms(errors)
    link_count = validate_markdown_links(errors)
    asset_count = validate_readme_assets(errors)

    print(f"term files: {file_count}")
    print(f"terms: {term_count}")
    print(f"local markdown links checked: {link_count}")
    print(f"local README assets checked: {asset_count}")

    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for item in errors:
            print(f"- {item}", file=sys.stderr)
        return 1

    print("validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
