#!/usr/bin/env python3
"""Check that the deployment matrix is complete and that every file parses.

A deployment configuration that no longer parses is a deployment that fails
at the worst moment, so the check runs in CI as well as in the verification
run.

    python tools/check_deployment.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

#: Every deployment artefact, with the platform it belongs to.
EXPECTED = {
    "Dockerfile": "Docker",
    ".dockerignore": "Docker",
    "docker-compose.yml": "Docker Compose",
    "Makefile": "Make",
    "Procfile": "Procfile",
    "requirements-app.txt": "Runtime dependencies",
    "scripts/entrypoint.sh": "Entrypoint",
    "scripts/healthcheck.py": "Health check",
    "scripts/setup.sh": "Local setup",
    "scripts/run_local.sh": "Local run",
    "scripts/run_bot.sh": "Local run",
    "render.yaml": "Render",
    "railway.toml": "Railway",
    "fly.toml": "Fly.io",
    "deploy/app.py": "Hugging Face Spaces",
    "deploy/requirements.txt": "Hugging Face Spaces",
    "deploy/README.md": "Hugging Face Spaces",
    "deploy/gcloud/cloudbuild.yaml": "Google Cloud Run",
    "deploy/gcloud/service.yaml": "Google Cloud Run",
    "deploy/gcloud/README.md": "Google Cloud Run",
    "deploy/aws/copilot/app.yml": "AWS Copilot",
    "deploy/aws/copilot/service.yml": "AWS Copilot",
    "deploy/aws/README.md": "AWS Copilot",
    "deploy/azure/main.bicep": "Azure Container Apps",
    "deploy/azure/azure.yaml": "Azure Container Apps",
    "deploy/azure/README.md": "Azure Container Apps",
    "deploy/streamlit_cloud/README.md": "Streamlit Community Cloud",
    ".streamlit/config.toml": "Streamlit Community Cloud",
    ".github/workflows/ci.yml": "GitHub Actions",
    ".github/workflows/deploy-hf-space.yml": "GitHub Actions",
    "docs/deployment.md": "Documentation",
    "docs/screenshots.md": "Documentation",
}

#: The eight hosting platforms, and the files that configure each of them.
PLATFORMS = {
    "Hugging Face Spaces": [
        "deploy/app.py",
        "deploy/requirements.txt",
        "deploy/README.md",
    ],
    "Streamlit Community Cloud": [
        "deploy/streamlit_cloud/README.md",
        ".streamlit/config.toml",
    ],
    "Render": ["render.yaml"],
    "Railway": ["railway.toml", "Procfile"],
    "Fly.io": ["fly.toml"],
    "Google Cloud Run": [
        "deploy/gcloud/cloudbuild.yaml",
        "deploy/gcloud/service.yaml",
    ],
    "AWS": [
        "deploy/aws/copilot/app.yml",
        "deploy/aws/copilot/service.yml",
    ],
    "Azure": [
        "deploy/azure/main.bicep",
        "deploy/azure/azure.yaml",
    ],
}

#: The screenshots that have to exist for the README to be complete.
SCREENSHOTS = [
    "docs/screenshots/calculator.png",
    "docs/screenshots/todo.png",
    "docs/screenshots/chat.png",
    "docs/screenshots/dashboard.png",
    "docs/screenshots/digital_twin.png",
]


def check_present() -> list:
    """Report every expected file that is missing."""
    missing = []
    for name in sorted(EXPECTED):
        if not (ROOT / name).is_file():
            missing.append(name)
    for platform, names in sorted(PLATFORMS.items()):
        for name in names:
            if not (ROOT / name).is_file():
                missing.append("%s (%s)" % (name, platform))
    for name in SCREENSHOTS:
        if not (ROOT / name).is_file():
            missing.append(name)
    return missing


def check_yaml() -> list:
    """Parse every YAML file in the repository."""
    problems = []
    try:
        import yaml
    except ImportError:
        return ["PyYAML is not installed, so the YAML files were not parsed"]
    for path in sorted(ROOT.rglob("*.y*ml")):
        if any(part in {".git", "build", "node_modules"} for part in path.parts):
            continue
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as error:
            problems.append("%s does not parse: %s" % (path.relative_to(ROOT), error))
    return problems


def check_toml() -> list:
    """Parse every TOML file in the repository."""
    problems = []
    try:
        import tomllib
    except ImportError:
        return ["This Python has no tomllib, so the TOML files were not parsed"]
    for path in sorted(ROOT.rglob("*.toml")):
        if any(part in {".git", "build", "node_modules"} for part in path.parts):
            continue
        try:
            tomllib.loads(path.read_text(encoding="utf-8"))
        except Exception as error:
            problems.append("%s does not parse: %s" % (path.relative_to(ROOT), error))
    return problems


def check_shell() -> list:
    """Ask the shell to parse every shell script."""
    problems = []
    for path in sorted((ROOT / "scripts").glob("*.sh")):
        result = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
        if result.returncode != 0:
            problems.append("%s does not parse: %s" % (path.relative_to(ROOT), result.stderr.strip()))
    return problems


def check_makefile() -> list:
    """A Makefile without real tabs cannot work."""
    problems = []
    path = ROOT / "Makefile"
    if not path.is_file():
        return ["Makefile is missing"]
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.startswith("    ") and not line.lstrip().startswith("#"):
            problems.append("Makefile line %d is indented with spaces" % number)
    return problems


def main() -> int:
    """Run every check and report the result."""
    groups = {
        "missing files": check_present(),
        "YAML": check_yaml(),
        "TOML": check_toml(),
        "shell scripts": check_shell(),
        "Makefile": check_makefile(),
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
    print("%d platforms configured, %d deployment files checked"
          % (len(PLATFORMS), len(EXPECTED)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
