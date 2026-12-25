# Google Cloud Run

Cloud Run runs the container image in the repository root. The image is
built once and then served on a public HTTPS address.

## One time setup

```bash
gcloud config set project PROJECT_ID
gcloud config set region europe-west1
gcloud artifacts repositories create apps \
    --repository-format=docker \
    --location=europe-west1 \
    --description="Course applications"
```

## Build and push the image

```bash
gcloud builds submit --config deploy/gcloud/cloudbuild.yaml \
    --substitutions=_REGION=europe-west1,PROJECT_ID=PROJECT_ID,REPOSITORY=apps
```

## Deploy

```bash
gcloud run deploy llm-twin \
    --image REGION-docker.pkg.dev/PROJECT_ID/apps/llm-twin:latest \
    --platform managed \
    --region REGION \
    --allow-unauthenticated \
    --set-env-vars APP_MODE=app,APP_PATH=apps/digital_twin_app.py
```

Or deploy the service definition in `service.yaml` directly:

```bash
gcloud run services replace deploy/gcloud/service.yaml \
    --project PROJECT_ID --region REGION
```

## Cost

Cloud Run scales to zero, so an idle application costs nothing. It bills per
request and per second of instance time, with a small free tier every month.

## Secrets

```bash
gcloud run services update llm-twin \
    --set-secrets GROQ_API_KEY=groq-key:latest
```

Without a secret the application falls back to the offline engine.
