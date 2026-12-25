#!/usr/bin/env python3
"""Run every check in this repository and write the evidence to docs/.

The checks are the ones the README promises:

* every notebook executes from top to bottom;
* the unit tests for the shared package pass;
* the Streamlit applications start without an exception;
* the WhatsApp bot answers, keeps sessions apart and rate limits;
* no file carries a blocked string, a Chinese character or a token.

Run it with:

    python tools/verify.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

#: Folders that never hold repository content.
SKIP_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".ipynb_checkpoints",
    "node_modules",
    ".mypy_cache",
    ".ruff_cache",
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


def run(command, cwd=ROOT):
    """Run a command and return its exit code and output."""
    result = subprocess.run(
        command, cwd=str(cwd), capture_output=True, text=True
    )
    return result.returncode, result.stdout + result.stderr


def check_notebooks():
    """Execute every notebook and collect the pass or fail lines."""
    code, output = run([sys.executable, "tools/execute_notebooks.py"])
    lines = [line for line in output.splitlines() if line.startswith(("PASS", "FAIL"))]
    passed = sum(1 for line in lines if line.startswith("PASS"))
    return passed, len(lines), lines, code


def check_tests():
    """Run the unit tests for the shared package."""
    code, output = run([sys.executable, "-m", "pytest", "-q"])
    tail = [line for line in output.splitlines() if line.strip()][-1]
    return code, tail


def check_apps():
    """Start every Streamlit application and look for an exception."""
    try:
        from streamlit.testing.v1 import AppTest
    except ImportError:
        return None

    results = []
    for path in sorted((ROOT / "apps").glob("*_app.py")):
        try:
            app = AppTest.from_file(str(path), default_timeout=60)
            app.run()
            problems = [str(error.value) for error in app.exception]
        except Exception as error:
            problems = [str(error)]
        results.append((path.name, problems))
    return results


def check_bot():
    """Drive the WhatsApp bot without Twilio."""
    sys.path.insert(0, str(ROOT / "apps"))
    try:
        from whatsapp_bot import LIMITER, SESSIONS, build_reply
    except Exception as error:
        return {"error": str(error)}

    sender = "+254700000001"
    results = {
        "greeting": build_reply("hello", sender),
        "answer": build_reply("What is a digital twin?", sender)[:80],
        "empty": build_reply("   ", sender),
    }
    for _ in range(12):
        LIMITER.allow("+254700000002")
    results["limited"] = build_reply("tell me about agents", "+254700000002")
    results["sessions"] = SESSIONS.count()
    return results


def check_content():
    """Scan the repository for blocked strings and tokens."""
    problems = []
    scanned = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, ValueError):
            continue
        scanned += 1
        lowered = text.lower()
        for needle in BLOCKED_STRINGS:
            if needle in lowered:
                problems.append("%s contains %r" % (path.relative_to(ROOT), needle))
        for character in set(CJK.findall(text)):
            problems.append(
                "%s contains the character %r" % (path.relative_to(ROOT), character)
            )
        if TOKEN.search(text):
            problems.append("%s contains a token" % path.relative_to(ROOT))
    return scanned, problems


def main():
    """Run every check and write docs/verification.md."""
    DOCS.mkdir(exist_ok=True)

    print("1. notebooks")
    passed, total, notebook_lines, _ = check_notebooks()
    print("   %d of %d passed" % (passed, total))

    print("2. unit tests")
    _, test_tail = check_tests()
    print("  ", test_tail)

    print("3. streamlit apps")
    apps = check_apps()
    if apps is None:
        print("   streamlit is not installed, skipped")
    else:
        for name, problems in apps:
            print("  ", name, "ok" if not problems else problems)

    print("4. whatsapp bot")
    bot = check_bot()
    for key, value in bot.items():
        print("  ", key, ":", value)

    print("5. content audit")
    scanned, problems = check_content()
    print("   %d files scanned, %d problems" % (scanned, len(problems)))

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    out = [
        "# Verification",
        "",
        "Every claim in this repository was checked by running it. This file",
        "records the result of the last full run, so the evidence can be",
        "reproduced instead of believed.",
        "",
        "Run everything again with:",
        "",
        "```bash",
        "python tools/verify.py",
        "```",
        "",
        "Last run: **%s**" % stamp,
        "",
        "## 1. Notebooks",
        "",
        "```",
    ]
    out.extend(notebook_lines)
    out.extend(
        [
            "```",
            "",
            "**%d of %d notebooks executed cleanly.**" % (passed, total),
            "",
            "## 2. Unit tests",
            "",
            "```",
            test_tail,
            "```",
            "",
            "## 3. Streamlit applications",
            "",
            "Each application is started with the Streamlit test harness and",
            "watched for an exception.",
            "",
            "| Application | Result |",
            "|---|---|",
        ]
    )
    if apps is None:
        out.append("| all | streamlit is not installed, skipped |")
    else:
        for name, problems in apps:
            out.append(
                "| `apps/%s` | %s |"
                % (name, "no exception" if not problems else ", ".join(problems))
            )
    out.extend(
        [
            "",
            "## 4. WhatsApp bot",
            "",
            "The bot is driven directly, without Twilio, so the behaviour can be",
            "checked without an account.",
            "",
            "| Check | Result |",
            "|---|---|",
            "| greeting | %s |" % bot.get("greeting", ""),
            "| grounded answer | %s... |" % bot.get("answer", ""),
            "| empty message | %s |" % bot.get("empty", ""),
            "| rate limit | %s |" % bot.get("limited", ""),
            "| open sessions | %s |" % bot.get("sessions", ""),
            "",
            "## 5. Content audit",
            "",
            "Every file in the repository is scanned for the strings the brief",
            "rules out, for Chinese or Japanese characters, and for anything",
            "shaped like a GitHub token.",
            "",
            "**%d files scanned, %d problems found.**" % (scanned, len(problems)),
            "",
        ]
    )
    for problem in problems:
        out.append("* %s" % problem)

    (DOCS / "verification.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote docs/verification.md")


if __name__ == "__main__":
    main()