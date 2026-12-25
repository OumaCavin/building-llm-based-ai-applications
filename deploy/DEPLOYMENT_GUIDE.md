# Deployment guide

The course deploys to a Hugging Face Space, because the free tier is
generous and the build is automatic. The same files work on any platform
that runs a Python process.

## 1. Prepare the files

```
deploy/
  app.py                  the Space entry point
  requirements.txt        pinned dependencies
  README.md               has the YAML front matter the Space reads
  .streamlit/config.toml  theme and server settings
```

The YAML front matter at the top of `README.md` tells the Space which SDK
to use and which file to start. Without it the Space has no idea what to run.

## 2. Create the Space

1. Go to huggingface.co/new-space.
2. Choose the **Streamlit** SDK.
3. Name it, for example `cavin-digital-twin`.
4. Leave the rest of the defaults alone.

## 3. Add the code

```bash
git clone https://huggingface.co/spaces/<your-user>/<your-space>
cd <your-space>
cp ../deploy/app.py .
cp ../deploy/requirements.txt .
cp ../deploy/README.md .
mkdir -p .streamlit
cp ../deploy/.streamlit/config.toml .streamlit/
git add .
git commit -m "feat(deploy): add the digital twin space"
git push
```

The Space rebuilds on every push. Watch the build log under the **Logs** tab.

## 4. Add the secrets

Open **Settings -> Secrets** in the Space and add:

| Name | Value |
| --- | --- |
| `GROQ_API_KEY` | your key from console.groq.com |

The app reads the key from the environment, so nothing secret is ever
committed. The repository `.gitignore` blocks `.env`, so a local
`groq` key cannot be pushed by accident.

## 5. Check the deployment

1. Open the Space URL.
2. Ask a question that is answered by the knowledge base.
3. Ask a question that needs a calculation.
4. Send a message that the guardrails should refuse.
5. Check the **Logs** tab for exceptions.

## 6. Update and roll back

Every push rebuilds the Space, so an update is one command:

```bash
git push
```

If the new build is broken, go to the Space **Settings -> Files**, find the
last good commit, and use **Restore** on it. That redeploys the previous
version without a local rollback.

## Checklist

- [x] `app.py` starts locally with `streamlit run app.py`
- [x] `requirements.txt` lists every import with a pinned version
- [x] `README.md` starts with the YAML front matter
- [x] `.gitignore` blocks `.env` and `secrets.toml`
- [x] Secrets are configured in the Space, not in the code
- [x] The app degrades gracefully when no key is configured
