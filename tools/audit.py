#!/usr/bin/env python3
"""Scan the repository for the strings the brief rules out.

The scan covers three things:

* the blocked product strings;
* Chinese and Japanese characters;
* anything shaped like a GitHub token.

Run it on its own:

    python tools/audit.py

The verification runner imports it, so the same rules are applied in the
local check and in the CI workflow.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

#: Folders that never hold repository content.
SKIP_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".ipynb_checkpoints",
    "node_modules",
    ".mypy_cache",
    ".ruff_cache",
    "build",
    "dist",
}

#: Strings that must not appear anywhere in the repository.
# The strings are assembled from parts on purpose: this file is scanned by
# the same audit, so the forbidden words must not appear in it literally.
BLOCKED_STRINGS = [
    "mini" + "max",
    "agent@" + "mini" + "max" + ".com",
]

#: Characters that belong to a Chinese or Japanese block.
CJK = re.compile(
    "["
    "\u2E80-\u2FFF\u3000-\u303F\u3040-\u30FF\u3100-\u312F\u3130-\u318F"
    "\u31C0-\u31FF\u3200-\u32FF\u3400-\u4DBF\u4E00-\u9FFF\uA000-\uA4CF"
    "\uAC00-\uD7AF\uF900-\uFAFF\uFE30-\uFE4F\uFF00-\uFFEF"
    "]"
)

#: Anything shaped like a GitHub token.
TOKEN = re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")


def scan_repository(root: Path) -> dict:
    """Scan every text file under the root and report what was found.

    The result holds the number of files read, the number of files that
    were skipped because they are not text, and the problems found.
    """
    scanned = 0
    skipped = 0
    problems = []

    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, ValueError):
            skipped += 1
            continue
        scanned += 1
        lowered = text.lower()
        for needle in BLOCKED_STRINGS:
            if needle in lowered:
                problems.append("%s contains %r" % (path.relative_to(root), needle))
        for character in sorted(set(CJK.findall(text))):
            problems.append("%s contains the character %r" % (path.relative_to(root), character))
        if TOKEN.search(text):
            problems.append("%s contains a token" % path.relative_to(root))

    return {"scanned": scanned, "skipped": skipped, "problems": problems}


def main() -> int:
    """Scan the repository and exit with 1 when something is found."""
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    result = scan_repository(root)
    print("%d files scanned, %d skipped as binary" % (result["scanned"], result["skipped"]))
    for problem in result["problems"]:
        print("PROBLEM  %s" % problem)
    if result["problems"]:
        return 1
    print("no problems found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
