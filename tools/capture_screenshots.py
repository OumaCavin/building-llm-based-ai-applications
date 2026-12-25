#!/usr/bin/env python3
"""Capture screenshots of the running applications.

Each application is started on a free port, driven with a real browser and
photographed, so the images in the README show the application as a reader
would actually see it rather than a drawing of it.

    python tools/capture_screenshots.py

The images are written to docs/screenshots/ and committed to the repository.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "docs" / "screenshots"
APPS = ROOT / "apps"

VIEWPORT = {"width": 1440, "height": 900}


def free_port() -> int:
    """Return a port number that nothing is using right now."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def wait_for_port(port: int, timeout: float = 120.0) -> bool:
    """Wait until the application is accepting connections."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=1):
                return True
        except OSError:
            time.sleep(0.5)
    return False


def start_app(script: Path, port: int) -> subprocess.Popen:
    """Start one Streamlit application in the background."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
    env["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(script),
        "--server.port",
        str(port),
        "--server.address",
        "127.0.0.1",
        "--server.headless",
        "true",
        "--browser.gatherUsageStats",
        "false",
        "--server.fileWatcherType",
        "none",
    ]
    return subprocess.Popen(
        command,
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def settle(page, extra: float = 1.5) -> None:
    """Wait until Streamlit has finished running the script."""
    try:
        page.wait_for_selector(
            '[data-testid="stStatusWidget"]', state="hidden", timeout=30000
        )
    except Exception:
        pass
    page.wait_for_timeout(int(extra * 1000))


def shoot_calculator(page) -> None:
    """Enter two numbers, pick an operation and press Calculate."""
    first = page.get_by_role("spinbutton", name="First number")
    second = page.get_by_role("spinbutton", name="Second number")
    first.fill("12")
    first.press("Enter")
    settle(page)
    second.fill("8")
    second.press("Enter")
    settle(page)
    try:
        page.get_by_role("combobox", name="Operation").click()
        page.get_by_role("option", name="*").click()
        settle(page)
    except Exception:
        print("    note: kept the default operation")
    page.get_by_role("button", name="Calculate").click()
    settle(page, 2.0)


def fill_input(page, label: str, value: str) -> None:
    """Type into a Streamlit text input.

    Streamlit renders the label of a text input as an accessible name and
    leaves the placeholder empty, so both are tried.
    """
    try:
        box = page.get_by_label(label)
    except Exception:
        box = page.get_by_placeholder(label)
    box.fill(value)
    box.press("Enter")


def shoot_todo(page) -> None:
    """Add a task so the list is not empty."""
    fill_input(page, "What needs doing?", "Finish the Week 4 deployment exercise")
    settle(page)
    page.get_by_role("button", name="Add").click()
    settle(page, 2.0)


def shoot_chat(page) -> None:
    """Send one message so the conversation is visible."""
    box = page.get_by_placeholder("Type your message...")
    box.fill("What is retrieval augmented generation?")
    box.press("Enter")
    settle(page, 3.0)


def shoot_dashboard(page) -> None:
    """The dashboard is complete as it loads."""
    settle(page, 2.0)


def shoot_digital_twin(page) -> None:
    """Ask a grounded question."""
    box = page.get_by_placeholder("Type your message...")
    box.fill("What is RAG?")
    box.press("Enter")
    settle(page, 4.0)


def shoot_digital_twin_tool(page) -> None:
    """Ask something that makes the agent call a tool."""
    box = page.get_by_placeholder("Type your message...")
    box.fill("What is 12 * 8?")
    box.press("Enter")
    settle(page, 4.0)


SHOTS_PLAN = [
    ("calculator.png", "calculator_app.py", shoot_calculator),
    ("todo.png", "todo_app.py", shoot_todo),
    ("chat.png", "chat_app.py", shoot_chat),
    ("dashboard.png", "dashboard_app.py", shoot_dashboard),
    ("digital_twin.png", "digital_twin_app.py", shoot_digital_twin),
    ("digital_twin_tool.png", "digital_twin_app.py", shoot_digital_twin_tool),
]


def main() -> int:
    """Capture every screenshot and report what was written."""
    from playwright.sync_api import sync_playwright

    SHOTS.mkdir(parents=True, exist_ok=True)
    failures = []
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    plan = [item for item in SHOTS_PLAN if only in item[0]]

    with sync_playwright() as driver:
        browser = driver.chromium.launch(args=["--no-sandbox"])
        for name, app_name, scenario in plan:
            script = APPS / app_name
            port = free_port()
            process = start_app(script, port)
            try:
                if not wait_for_port(port):
                    failures.append(name)
                    print("FAIL     %s: the application did not start" % name)
                    continue
                page = browser.new_page(viewport=VIEWPORT)
                page.goto("http://127.0.0.1:%d" % port, timeout=60000)
                page.wait_for_selector('[data-testid="stAppViewContainer"]', timeout=60000)
                settle(page, 2.0)
                scenario(page)
                target = SHOTS / name
                page.screenshot(path=str(target))
                print("PASS     %s (%d bytes)" % (name, target.stat().st_size))
                page.close()
            except Exception as error:
                failures.append(name)
                print("FAIL     %s: %s" % (name, error))
            finally:
                process.terminate()
                try:
                    process.wait(timeout=15)
                except Exception:
                    process.kill()

        browser.close()

    if failures:
        print("%d screenshot(s) failed: %s" % (len(failures), ", ".join(failures)))
        return 1
    print("%d screenshots written to %s" % (len(plan), SHOTS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
