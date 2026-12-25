# Streamlit Community Cloud

The repository is deployable as it stands. Streamlit Community Cloud builds
the application from the repository itself, so there is no image to push and
no configuration file to write.

## Deploy

1. Open <https://share.streamlit.io> and sign in with GitHub.
2. Choose **New app** and point it at `OumaCavin/building-llm-based-ai-applications`.
3. Set the main file path to `apps/digital_twin_app.py`. Any other
   application in `apps/` works as well.
4. Choose a Python version of 3.11 or newer and deploy.

The application comes up on an address of the form
`https://<name>-<hash>.streamlit.app`.

## Settings that matter

| Setting | Value | Why |
|---|---|---|
| Main file path | `apps/digital_twin_app.py` | The entry point of the interface |
| Python version | 3.11 | Matches the notebooks and the container image |
| `GROQ_API_KEY` | a secret, optional | Switches the twin from the offline engine to the live model |

Secrets are set under **Settings -> Secrets**. Without a key the application
still runs: it falls back to the deterministic offline engine, so the
interface can always be demonstrated.

## What the platform does with the repository

| Path | Use |
|---|---|
| `requirements.txt` | The notebook and test dependencies. Streamlit Cloud installs this file |
| `requirements-app.txt` | The smaller runtime list, used by the container image |
| `pyproject.toml` | The shared package, installed with `pip install .` |
| `.streamlit/config.toml` | Theme and server settings |
| `src/llm_twin` | The shared package the application imports |

## Deploying more than one application

Every application in `apps/` can have its own Streamlit Cloud deployment.
Give each one a different main file path and a different name, for example
`apps/chat_app.py` as **digital-twin-chat**.
