# Container image for the course applications.
#
# The same image runs on every platform that accepts a Docker image:
# Hugging Face Spaces, Google Cloud Run, Render, Fly.io, AWS Copilot and
# Azure Container Apps. The application, the mode and the port all come from
# the environment, so one image serves all of them.
#
#   docker build -t llm-twin .
#   docker run -p 8501:8501 llm-twin
#   docker run -p 8502:8502 -e APP_PATH=apps/chat_app.py llm-twin
#
# The repository is built in this order on purpose: the dependency layer is
# cached, so a change to the application code does not reinstall anything.

FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app/src \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

WORKDIR /app

COPY requirements-app.txt ./
RUN pip install --no-cache-dir -r requirements-app.txt

COPY pyproject.toml ./
COPY src/ ./src/
COPY apps/ ./apps/
COPY scripts/ ./scripts/
COPY .streamlit/ ./.streamlit/

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=25s --retries=3 \
    CMD ["python", "scripts/healthcheck.py"]

CMD ["bash", "scripts/entrypoint.sh"]
