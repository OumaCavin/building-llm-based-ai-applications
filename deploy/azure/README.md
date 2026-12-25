# Azure

Azure Container Apps runs the container image on a serverless scale-to-zero
runtime, with a public address in the form
`https://<app-name>.<region>.azurecontainerapps.io`.

## One time setup

```bash
pip install azure-cli azure-dev
azd auth login
az login
```

## Build and push the image

```bash
az acr create --resource-group llm-twin-rg --name llmtwin --sku Basic
az login --expose-true --name llmtwin
docker build -t llmtwin.azurecr.io/llm-twin:latest .
docker push llmtwin.azurecr.io/llm-twin:latest
```

## Create the infrastructure and deploy

```bash
cd deploy/azure
azd up
```

`azd up` reads `azure.yaml`, creates the resource group, the container app
environment and the container app from `main.bicep`, then builds and deploys
the image.

## Secrets

```bash
az containerapp secret set --name llm-twin \
    --secrets groq-api-key="$GROQ_API_KEY"
```

The application falls back to the offline engine when no secret is set, so
the deployment works either way.

## Cost

Container Apps bills per request and scales to zero between them, with a
small free grant every month.
