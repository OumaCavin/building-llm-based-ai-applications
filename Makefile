# Convenience targets for the course repository.
#
#   make help     list the targets
#   make setup    install the dependencies
#   make run      serve the digital twin on port 8501
#   make test     run the unit tests
#   make verify   run every check and refresh docs/verification.md
#   make shots    refresh the screenshots in docs/screenshots
#   make docker   build the container image
#   make up       start every service with docker compose
#
# Every target is a thin wrapper around a command that also works by hand,
# so nothing here can only be done through make.

PYTHON ?= python3
PORT   ?= 8501
APP    ?= apps/digital_twin_app.py
IMAGE  ?= llm-twin

.PHONY: help setup run run-chat run-bot test verify notebooks shots space docker up down clean

help:
	@grep -E '^[a-z-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

setup: ## install the dependencies
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m pip install -r requirements-app.txt
	$(PYTHON) -m pip install -e .

run: ## serve the digital twin on port 8501
	$(PYTHON) -m streamlit run $(APP) --server.port $(PORT)

run-chat: ## serve the chat application on port 8502
	$(PYTHON) -m streamlit run apps/chat_app.py --server.port 8502

run-bot: ## serve the WhatsApp bot on port 5000
	$(PYTHON) apps/whatsapp_bot.py

test: ## run the unit tests
	$(PYTHON) -m pytest -q

verify: ## run every check and refresh docs/verification.md
	$(PYTHON) tools/verify.py

notebooks: ## execute every notebook
	$(PYTHON) tools/execute_notebooks.py

shots: ## refresh the screenshots
	$(PYTHON) tools/capture_screenshots.py

space: ## assemble the Hugging Face Space folder
	$(PYTHON) tools/prepare_space.py --output build/space

docker: ## build the container image
	docker build -t $(IMAGE) .

up: ## start every service with docker compose
	docker compose up --build

down: ## stop the services
	docker compose down

clean: ## remove the build artefacts
	rm -rf build dist .pytest_cache
	find . -name '__pycache__' -type d -prune -exec rm -rf {} +
