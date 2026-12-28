# Deployment

This repository holds two sets of deployment options: everything needed to
run the applications on your own machine, and everything needed to put them
on a hosting platform. Both sets cover the same five applications and the
same WhatsApp bot, and both are checked by `python tools/check_deployment.py`.

## The two sets at a glance

### Local

| Option | Command | Where it lands | What it needs |
|---|---|---|---|
| Python environment | `./scripts/setup.sh` then `./scripts/run_local.sh` | <http://localhost:8501> | Python 3.11 |
| One container | `docker build -t llm-twin .` then `docker run -p 8501:8501 llm-twin` | <http://localhost:8501> | Docker |
| Every application at once | `docker compose up --build` | ports 8501, 8502 and 5000 | Docker |
| The bot with a tunnel | `./scripts/run_bot.sh` and `ngrok http 5000` | the address ngrok prints | Python, ngrok, a Twilio number |

### Cloud

| Platform | Configuration | Deploy with | Cost |
|---|---|---|---|
| [Hugging Face Spaces](#hugging-face-spaces) | `deploy/`, `tools/prepare_space.py` | the CI workflow | free |
| [Streamlit Community Cloud](#streamlit-community-cloud) | the repository as it stands | the dashboard | free |
| [Render](#render) | `render.yaml` | connect the repository | free tier |
| [Railway](#railway) | `railway.toml`, `Procfile` | `railway up` | trial credit |
| [Fly.io](#flyio) | `fly.toml` | `fly deploy` | monthly allowance |
| [Google Cloud Run](#google-cloud-run) | `deploy/gcloud/` | `gcloud run deploy` | free tier, then per request |
| [AWS](#aws) | `deploy/aws/copilot/` | `copilot svc deploy` | pay per use |
| [Azure](#azure) | `deploy/azure/` | `azd up` | free grant, then per request |

## The contract every platform shares

One container image serves every platform. The image decides what to run
from three environment variables, and `scripts/entrypoint.sh` is the start
command on every platform that runs containers.

| Variable | Default | Meaning |
|---|---|---|
| `APP_MODE` | `app` | `app` serves the Streamlit application, `bot` serves the WhatsApp webhook |
| `APP_PATH` | `apps/digital_twin_app.py` | the application to serve |
| `PORT` | `8501` | the port to listen on |

| Variable | Meaning |
|---|---|
| `GROQ_API_KEY` | use the live Groq model instead of the offline engine |
| `OPENAI_API_KEY` | use the live OpenAI compatible endpoint instead of the offline engine |
| `TWILIO_ACCOUNT_SID` | the Twilio account that owns the WhatsApp number |
| `TWILIO_AUTH_TOKEN` | the token used to sign Twilio requests |

No API key is required to deploy anything. Without one the applications fall
back to the deterministic offline engine, so a deployment always comes up and
always answers.

## Local

### 1. A Python environment

```bash
./scripts/setup.sh
./scripts/run_local.sh
```

The second command serves `apps/digital_twin_app.py` on port 8501. Another
application is one argument away:

```bash
./scripts/run_local.sh apps/chat_app.py 8502
```

Without the helper scripts the same thing is:

```bash
python -m pip install -r requirements-app.txt
python -m pip install -e .
python -m streamlit run apps/digital_twin_app.py --server.port 8501
```

### 2. One container

```bash
docker build -t llm-twin .
docker run -p 8501:8501 llm-twin
```

Another application is an environment variable:

```bash
docker run -p 8502:8501 -e APP_PATH=apps/chat_app.py llm-twin
```

### 3. Every application at once

```bash
docker compose up --build
```

| Service | Address |
|---|---|
| `digital-twin` | <http://localhost:8501> |
| `chat` | <http://localhost:8502> |
| `bot` | <http://localhost:5000> |

### 4. The WhatsApp bot and a tunnel

Twilio has to reach the webhook, and a laptop is not reachable from the
internet, so a tunnel is needed:

```bash
./scripts/run_bot.sh
ngrok http 5000
```

Set the webhook address in the Twilio console to the address ngrok prints,
with `/webhook` at the end. The health check is at `/health`.

## Cloud

### Hugging Face Spaces

The Space is built from the `deploy/` folder. A Space is a repository of its
own, so it cannot import the shared package that sits next to the
applications here. `tools/prepare_space.py` assembles the uploadable folder
and checks that the package imports from it:

```bash
python tools/prepare_space.py --output build/space
python tools/publish_space.py --space YOUR-NAME/YOUR-SPACE --folder build/space
```

The publishing step reads the token from `HF_TOKEN`, never from the command
line, so it cannot end up in a log or in the repository.

The CI workflow does both steps for you on every push to `main`. See
[the pipeline](#the-pipeline) below.

### Streamlit Community Cloud

The course's own deployments are live:

| Application | Address |
|---|---|
| Digital twin | <https://llm-based-ai-application.streamlit.app/> |
| Calculator | <https://llm-based-ai-calculator.streamlit.app/> |
| Dashboard | <https://llm-based-ai-dashboard.streamlit.app/> |
| Chat | <https://llm-based-ai-chat.streamlit.app/> |

The repository is deployable as it stands, because Streamlit Community
Cloud builds from the repository itself. Point it at
`apps/digital_twin_app.py` and deploy. The full walkthrough is in
[`deploy/streamlit_cloud/README.md`](../deploy/streamlit_cloud/README.md).

### Render

`render.yaml` is a blueprint with two services, the digital twin and the
WhatsApp bot, both built from the same image. Connect the repository in the
Render dashboard and Render creates both services from the file.

```bash
render blueprint launch  # from the Render CLI, if it is installed
```

Secrets are marked `sync: false`, which means Render asks for them the
first time rather than reading them from the repository.

### Railway

`railway.toml` builds with Nixpacks and starts the container entry point.

```bash
railway init
railway up
```

The build command installs `requirements-app.txt` rather than the notebook
requirements, because a deployed application needs neither Jupyter nor the
plotting libraries.

### Fly.io

```bash
fly launch --copy-config
fly deploy
```

The machine stops when nobody uses it and starts again on the next request,
so an idle application costs nothing.

### Google Cloud Run

```bash
gcloud builds submit --config deploy/gcloud/cloudbuild.yaml \
    --substitutions=_REGION=europe-west1,PROJECT_ID=PROJECT_ID,REPOSITORY=apps
gcloud run deploy llm-twin \
    --image REGION-docker.pkg.dev/PROJECT_ID/apps/llm-twin:latest \
    --platform managed --region REGION --allow-unauthenticated \
    --set-env-vars APP_MODE=app,APP_PATH=apps/digital_twin_app.py
```

Cloud Run scales to zero between requests. The details are in
[`deploy/gcloud/README.md`](../deploy/gcloud/README.md).

### AWS

The AWS Copilot CLI turns the repository into an ECS Fargate service behind
an Application Load Balancer.

```bash
copilot app init
copilot svc init --name digital-twin --svc-type "Load Balanced Web Service"
copilot svc deploy
```

Copy `deploy/aws/copilot/app.yml` and `deploy/aws/copilot/service.yml` over
the files Copilot creates. The details are in
[`deploy/aws/README.md`](../deploy/aws/README.md).

### Azure

Azure Container Apps runs the image on a scale to zero runtime.

```bash
az acr create --resource-group llm-twin-rg --name llmtwin --sku Basic
az login --expose-true --name llmtwin
docker build -t llmtwin.azurecr.io/llm-twin:latest .
docker push llmtwin.azurecr.io/llm-twin:latest

cd deploy/azure && azd up
```

The details are in [`deploy/azure/README.md`](../deploy/azure/README.md).

## The pipeline

Two workflows live in `.github/workflows/`.

### `ci.yml`

| Job | What it does |
|---|---|
| `unit-tests` | installs the dependencies and runs the unit tests |
| `notebooks` | executes all 25 notebooks and fails if any of them raises |
| `audit` | scans every file for the blocked strings, for Chinese characters and for anything shaped like a token |
| `deployment` | checks that every deployment file is present and that the YAML, TOML and shell files parse |

The workflow runs on every push to `main` and on every pull request.

### `deploy-hf-space.yml`

This workflow assembles the Space folder and publishes it. It needs two
repository secrets, and it does nothing at all without them:

| Secret | Value |
|---|---|
| `HF_TOKEN` | a Hugging Face write token |
| `HF_SPACE_ID` | the Space, as `OWNER/NAME` |

Add them under **Settings, Secrets and variables, Actions**. Until they
exist the workflow reports that there is nothing to publish and exits
cleanly, so the pipeline never fails for a reason the owner cannot fix.

## Adding another platform

1. Write the configuration file: a Docker build, a manifest, a blueprint or
   an infrastructure file.
2. Point it at the same contract: `APP_MODE`, `APP_PATH` and `PORT`.
3. Add the file to `EXPECTED` in `tools/check_deployment.py`, so the CI
   job checks that it is present and that it parses.
4. Add a row to the table at the top of this page and a section below.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'llm_twin'` on a Space | the shared package was not uploaded | run `python tools/prepare_space.py`, then publish the folder it builds |
| The application comes up but every answer is the same | no API key is set | set `GROQ_API_KEY` or `OPENAI_API_KEY` as a secret on the platform |
| The port is already in use | another process holds it | pass a different port, for example `./scripts/run_local.sh apps/chat_app.py 8502` |
| The bot answers locally but Twilio never receives the reply | no public address | run a tunnel and set the webhook address in the Twilio console |
| `docker compose up` fails on the health check | the image is still building | raise the start period in the compose file, or run `docker compose up` again |
