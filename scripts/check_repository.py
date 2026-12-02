#!/usr/bin/env python3
"""Validate the Scilab exercise inventory and local Markdown links.

This check does not execute Scilab programs or validate numerical results.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")


def collect_errors(root: Path) -> list[str]:
    """Return repository hygiene errors without changing repository files."""
    errors: list[str] = []
    readme = root / "README.md"

    if not readme.is_file():
        errors.append("README.md is missing")
    else:
        try:
            if not readme.read_text(encoding="utf-8").strip():
                errors.append("README.md is empty")
        except UnicodeDecodeError:
            errors.append("README.md is not valid UTF-8")

    programs = sorted(root.rglob("*.sci"))
    if not programs:
        errors.append("No .sci source files were found")

    for program in programs:
        try:
            if not program.read_text(encoding="utf-8").strip():
                errors.append(f"{program.relative_to(root)} is empty")
        except UnicodeDecodeError:
            errors.append(f"{program.relative_to(root)} is not valid UTF-8")

    for markdown in sorted(root.rglob("*.md")):
        try:
            content = markdown.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{markdown.relative_to(root)} is not valid UTF-8")
            continue

        for match in MARKDOWN_LINK.finditer(content):
            destination = match.group(1).strip().split(maxsplit=1)[0]
            if destination.startswith("<") and destination.endswith(">"):
                destination = destination[1:-1]

            parsed = urlsplit(destination)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue

            target = (markdown.parent / unquote(parsed.path)).resolve()
            if not target.exists():
                errors.append(
                    f"{markdown.relative_to(root)}: missing local target "
                    f"{parsed.path}"
                )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = collect_errors(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    program_count = sum(1 for _ in root.rglob("*.sci"))
    markdown_count = sum(1 for _ in root.rglob("*.md"))
    print(
        "Repository checks passed: "
        f"{program_count} Scilab source files and "
        f"{markdown_count} Markdown files inspected. "
        "Scilab execution is not part of this check."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
