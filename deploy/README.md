---
title: Digital Twin
emoji: 🏃
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.69.0
app_file: app.py
pinned: false
---

# Digital Twin

A digital twin that answers questions about the course material, calls
tools when a question needs a calculation, and refuses unsafe input.

## What it does

* **Retrieval** grounds every answer in the course knowledge base.
* **Tools** let the twin do arithmetic instead of guessing.
* **Guardrails** screen the message in and the answer out.

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Secrets

The app reads `GROQ_API_KEY` from the environment. Add it under
**Settings -> Secrets** in the Space, or export it in your shell.

Without a key the app still runs: it falls back to the deterministic offline
engine that ships with the repository, so the interface can always be
demonstrated.

## Files

| File | Purpose |
| --- | --- |
| `app.py` | The Space entry point |
| `requirements.txt` | Pinned dependencies |
| `.streamlit/config.toml` | Theme and server settings |
