#!/usr/bin/env python3
"""Execute every notebook in this repository and report the result.

The script runs each notebook in its own directory with a fresh kernel, so a
failure in one notebook cannot leak state into the next. It is the check
that backs the claims in docs/verification.md.

Usage
-----
    python tools/execute_notebooks.py
    python tools/execute_notebooks.py --write output/executed
    python tools/execute_notebooks.py --only module_1_llm_foundations
"""

from __future__ import annotations

import argparse
import os
import sys
import time
import traceback
from pathlib import Path
from typing import List, Sequence, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS_ROOT = REPO_ROOT / "notebooks"
SRC_ROOT = REPO_ROOT / "src"


def discover(notebooks_root: Path, only: str = "") -> List[Path]:
    """Find every notebook, sorted for a stable run order."""
    pattern = "**/*.ipynb"
    found = sorted(notebooks_root.glob(pattern))
    if only:
        found = [path for path in found if only in str(path)]
    return found


def run_notebook(path: Path, timeout: int, write_dir: Path = None) -> Tuple[bool, str, float]:
    """Execute one notebook and return (ok, message, seconds)."""
    import nbformat
    from nbclient import NotebookClient

    started = time.time()
    try:
        notebook = nbformat.read(str(path), as_version=4)
    except Exception as error:  # pragma: no cover - unreadable file
        return False, "could not read notebook: %s" % error, time.time() - started

    # The shared package must be importable from inside the kernel.
    os.environ["PYTHONPATH"] = str(SRC_ROOT) + os.pathsep + os.environ.get(
        "PYTHONPATH", ""
    )

    client = NotebookClient(
        notebook,
        timeout=timeout,
        kernel_name="python3",
        resources={"metadata": {"path": str(path.parent)}},
        allow_errors=True,
    )
    try:
        client.execute()
    except Exception as error:
        return (
            False,
            "execution error: %s: %s" % (type(error).__name__, error),
            time.time() - started,
        )

    failed = []
    for index, cell in enumerate(notebook.cells):
        if cell.get("cell_type") != "code":
            continue
        for output in cell.get("outputs", []):
            if output.get("output_type") == "error":
                failed.append((index, output.get("ename"), output.get("evalue")))

    if failed:
        index, ename, evalue = failed[0]
        message = "cell %d raised %s: %s" % (index, ename, evalue)
        if write_dir:
            write_executed(path, notebook, write_dir)
        return False, message, time.time() - started

    if write_dir:
        write_executed(path, notebook, write_dir)
    return True, "ok", time.time() - started


def write_executed(path: Path, notebook, target: Path) -> None:
    """Save the executed copy.

    When target is a directory the folder structure is kept, otherwise the
    notebook is written to that exact file, which is how the in-place mode
    works.
    """
    import nbformat

    if target.is_dir() or not target.suffix:
        destination = target / path.relative_to(NOTEBOOKS_ROOT)
        destination.parent.mkdir(parents=True, exist_ok=True)
    else:
        destination = target
    nbformat.write(notebook, str(destination))


def main(argv: Sequence[str] = ()) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notebooks-dir", default=str(NOTEBOOKS_ROOT))
    parser.add_argument("--only", default="", help="only run notebooks whose path matches")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--write", default="", help="folder to save executed notebooks into")
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="save the executed notebook back over the original file",
    )
    args = parser.parse_args(argv)

    notebooks_root = Path(args.notebooks_dir).resolve()
    write_dir = Path(args.write).resolve() if args.write else None

    paths = discover(notebooks_root, args.only)
    if not paths:
        print("No notebooks found under %s" % notebooks_root)
        return 1

    results = []
    for path in paths:
        relative = path.relative_to(notebooks_root)
        target = path if args.in_place else write_dir
        ok, message, seconds = run_notebook(path, args.timeout, target if target else None)
        results.append((relative, ok, message, seconds))
        print("%-8s %-62s %6.1fs  %s" % ("PASS" if ok else "FAIL", relative, seconds, message))

    passed = sum(1 for _, ok, _, _ in results if ok)
    print()
    print("%d of %d notebooks executed cleanly." % (passed, len(results)))

    if write_dir:
        print("Executed copies written to %s" % write_dir)

    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
