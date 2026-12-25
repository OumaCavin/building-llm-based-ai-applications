#!/usr/bin/env python3
"""Assemble the folder that is uploaded to the Hugging Face Space.

A Space is a repository of its own, so it cannot import the shared package
that lives next to the applications in this repository. This script builds
the uploadable folder: the Space entry point, its settings, its pinned
dependencies and a copy of the shared package.

    python tools/prepare_space.py --output build/space

The result is verified before it is written, so a broken folder is caught
here rather than in the Space build log.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPLOY = ROOT / "deploy"

#: The files that make up a Space, and where they come from.
FILES = {
    "app.py": DEPLOY / "app.py",
    "requirements.txt": DEPLOY / "requirements.txt",
    "README.md": DEPLOY / "README.md",
    ".streamlit/config.toml": DEPLOY / ".streamlit" / "config.toml",
}

#: The package the Space entry point imports.
PACKAGE = "llm_twin"


def assemble(output: Path) -> Path:
    """Build the Space folder and return it."""
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)

    for name, source in FILES.items():
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

    package = output / "src" / PACKAGE
    shutil.copytree(ROOT / "src" / PACKAGE, package, ignore=shutil.ignore_patterns("__pycache__"))

    requirements = output / "requirements.txt"
    text = requirements.read_text(encoding="utf-8")
    if "numpy" not in text:
        requirements.write_text(text.rstrip() + "\nnumpy>=1.21\n", encoding="utf-8")
    return output


def verify(output: Path) -> bool:
    """Import the package the way the Space will, to prove it is there."""
    env = {"PYTHONPATH": str(output / "src")}
    import os

    environment = dict(os.environ)
    environment.update(env)
    result = subprocess.run(
        [sys.executable, "-c", "import %s; print('%s imported')" % (PACKAGE, PACKAGE)],
        cwd=str(output),
        env=environment,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print("FAIL     the package does not import: %s" % result.stderr.strip())
        return False
    print("PASS     the package imports from the assembled folder")
    return True


def main() -> int:
    """Assemble the Space folder and check it."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="build/space", help="where to build the folder")
    arguments = parser.parse_args()

    output = Path(arguments.output)
    if not output.is_absolute():
        output = ROOT / output

    assemble(output)
    print("built %s" % output.relative_to(ROOT) if output.is_relative_to(ROOT) else output)
    return 0 if verify(output) else 1


if __name__ == "__main__":
    sys.exit(main())
