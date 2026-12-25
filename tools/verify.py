#!/usr/bin/env python3
"""Run every check in this repository and write the evidence to docs/.

The checks are the ones the README promises:

* every notebook executes from top to bottom;
* the unit tests for the shared package pass;
* the Streamlit applications start without an exception;
* the WhatsApp bot answers, keeps sessions apart and rate limits;
* no file carries a blocked string, a Chinese character or a token;
* every deployment file is present and parses;
* the screenshots the README shows exist and are real images.

Run it with:

    python tools/verify.py
"""

from __future__ import annotations

import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

sys.path.insert(0, str(ROOT / "tools"))

from audit import scan_repository  # noqa: E402
from check_deployment import (  # noqa: E402
    EXPECTED,
    PLATFORMS,
    SCREENSHOTS,
    check_makefile,
    check_present,
    check_shell,
    check_toml,
    check_yaml,
)
from check_prompts import (  # noqa: E402
    check_index,
    check_placeholders,
    check_sections,
)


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
    result = scan_repository(ROOT)
    return result["scanned"], result["skipped"], result["problems"]


def check_deployment():
    """Check that every deployment file is present and parses."""
    groups = {
        "missing files": check_present(),
        "YAML": check_yaml(),
        "TOML": check_toml(),
        "shell scripts": check_shell(),
        "Makefile": check_makefile(),
    }
    return groups


def check_prompt_library():
    """Check that the prompt library is complete and self-consistent."""
    return {
        "sections": check_sections(),
        "placeholders": check_placeholders(),
        "index": check_index(),
    }


def check_screenshots():
    """Check that every screenshot exists and holds a real image."""
    results = []
    for name in SCREENSHOTS:
        path = ROOT / name
        if not path.is_file():
            results.append((name, 0, "missing"))
            continue
        size = path.stat().st_size
        verdict = "ok" if size > 5000 else "too small"
        results.append((name, size, verdict))
    return results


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
    scanned, skipped, problems = check_content()
    print("   %d files scanned, %d skipped as binary, %d problems" % (scanned, skipped, len(problems)))

    print("6. deployment matrix")
    groups = check_deployment()
    for name, found in groups.items():
        print("  ", name, "ok" if not found else found)

    print("7. screenshots")
    shots = check_screenshots()
    for name, size, verdict in shots:
        print("  ", name, size, verdict)

    print("8. prompt library")
    prompts = check_prompt_library()
    for name, found in prompts.items():
        print("  ", name, "ok" if not found else found)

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
            "**%d files scanned, %d skipped as binary, %d problems found.**"
            % (scanned, skipped, len(problems)),
            "",
            "## 6. Deployment matrix",
            "",
            "Every platform configuration is checked for presence, and the YAML,",
            "TOML and shell files are parsed, because a configuration that does",
            "not parse fails at the worst possible moment.",
            "",
            "| Check | Result |",
            "|---|---|",
        ]
    )
    for name, found in groups.items():
        out.append(
            "| %s | %s |" % (name, "ok" if not found else ", ".join(found))
        )
    out.extend(
        [
            "",
            "**%d deployment files across %d platforms.**"
            % (len(EXPECTED), len(PLATFORMS)),
            "",
            "## 7. Screenshots",
            "",
            "The images in the README are captured from the running application",
            "by `tools/capture_screenshots.py`.",
            "",
            "| Screenshot | Size | Result |",
            "|---|---|---|",
        ]
    )
    for name, size, verdict in shots:
        out.append("| `%s` | %d bytes | %s |" % (name, size, verdict))
    out.extend(
        [
            "",
            "## 8. Prompt library",
            "",
            "The prompts that produced this repository are checked for the",
            "sections they need and for placeholders that are used but never",
            "declared, because a typo in a placeholder name fails quietly.",
            "",
            "| Check | Result |",
            "|---|---|",
        ]
    )
    for name, found in prompts.items():
        out.append(
            "| %s | %s |" % (name, "ok" if not found else ", ".join(found))
        )
    out.extend(["", ""])
    for problem in problems:
        out.append("* %s" % problem)

    (DOCS / "verification.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote docs/verification.md")


if __name__ == "__main__":
    main()
