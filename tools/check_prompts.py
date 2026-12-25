#!/usr/bin/env python3
"""Check that the prompt library is complete and self-consistent.

A prompt library fails in a quiet way: a typo in a placeholder name sends
the model a prompt that silently keeps its default, and a prompt that lost
its output contract comes back as prose when a list was needed.

This check finds the placeholders that are used but never declared, the
prompts that are missing a section, and the files the index has forgotten.

    python tools/check_prompts.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts"
INDEX = PROMPTS / "README.md"

#: A placeholder looks like {{NAME}}.
PLACEHOLDER = re.compile(r"\{\{([A-Z_][A-Z0-9_]*)\}\}")

#: The sections every prompt file must have.
REQUIRED_SECTIONS = ("## The prompt", "## After running it")


def prompt_files() -> list:
    """Every prompt file, excluding the index."""
    return sorted(path for path in PROMPTS.glob("*.md") if path != INDEX)


def declared_placeholders() -> set:
    """Every placeholder named in a placeholder table anywhere in the library."""
    declared = set()
    for path in prompt_files() + [INDEX]:
        text = path.read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.strip().startswith("|") and PLACEHOLDER.search(line):
                declared.update(PLACEHOLDER.findall(line))
    return declared


def check_sections() -> list:
    """Report the prompt files that are missing a section."""
    problems = []
    for path in prompt_files():
        text = path.read_text(encoding="utf-8")
        for section in REQUIRED_SECTIONS:
            if section not in text:
                problems.append("%s has no %s section" % (path.name, section))
        if "```text" not in text:
            problems.append("%s has no prompt block" % path.name)
        if "## Placeholders" not in text:
            problems.append("%s has no placeholders section" % path.name)
    return problems


def check_placeholders() -> list:
    """Report a placeholder that is used but never declared."""
    declared = declared_placeholders()
    problems = []
    for path in prompt_files():
        text = path.read_text(encoding="utf-8")
        used = set(PLACEHOLDER.findall(text))
        for name in sorted(used - declared):
            problems.append("%s uses the undeclared placeholder {{%s}}" % (path.name, name))
    return problems


def check_index() -> list:
    """Report a prompt file the index does not mention."""
    problems = []
    if not INDEX.is_file():
        return ["prompts/README.md is missing"]
    text = INDEX.read_text(encoding="utf-8")
    for path in prompt_files():
        if path.name not in text:
            problems.append("prompts/README.md does not list %s" % path.name)
    return problems


def main() -> int:
    """Run every check and report the result."""
    groups = {
        "sections": check_sections(),
        "placeholders": check_placeholders(),
        "index": check_index(),
    }
    problems = 0
    for name, found in groups.items():
        if found:
            problems += len(found)
            print("FAIL     %s" % name)
            for item in found:
                print("         %s" % item)
        else:
            print("PASS     %s" % name)
    print("%d prompt files checked" % len(prompt_files()))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
