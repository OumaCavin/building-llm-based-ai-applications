#!/usr/bin/env python3
"""Publish the assembled folder to a Hugging Face Space.

    python tools/publish_space.py --space USERNAME/SPACE-NAME --folder build/space

The token is read from the HF_TOKEN environment variable so that it never
appears in a command line, in a log or in the repository.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Upload the folder to the Space."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--space", required=True, help="the Space, as OWNER/NAME")
    parser.add_argument("--folder", default="build/space", help="the folder to upload")
    arguments = parser.parse_args()

    token = os.environ.get("HF_TOKEN", "").strip()
    if not token:
        print("HF_TOKEN is not set, so there is nothing to publish.")
        return 0

    folder = Path(arguments.folder)
    if not folder.is_absolute():
        folder = ROOT / folder
    if not folder.is_dir():
        print("The folder %s does not exist. Run tools/prepare_space.py first." % folder)
        return 1

    try:
        from huggingface_hub import HfApi
    except ImportError:
        print("huggingface_hub is not installed. Run: pip install huggingface_hub")
        return 1

    api = HfApi(token=token)
    api.create_repo(
        repo_id=arguments.space,
        repo_type="space",
        space_sdk="streamlit",
        exist_ok=True,
    )
    api.upload_folder(
        repo_id=arguments.space,
        repo_type="space",
        folder_path=str(folder),
        ignore_patterns=["__pycache__/*", "*.pyc"],
    )
    print("Published %s to %s" % (folder.name, arguments.space))
    print("The Space rebuilds itself. Watch the build at https://huggingface.co/spaces/%s" % arguments.space)
    return 0


if __name__ == "__main__":
    sys.exit(main())
