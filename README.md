[![CI](https://github.com/OumaCavin/building-llm-based-ai-applications/actions/workflows/ci.yml/badge.svg)](https://github.com/OumaCavin/building-llm-based-ai-applications/actions/workflows/ci.yml)
[![Deploy to the Space](https://github.com/OumaCavin/building-llm-based-ai-applications/actions/workflows/deploy-hf-space.yml/badge.svg)](https://github.com/OumaCavin/building-llm-based-ai-applications/actions/workflows/deploy-hf-space.yml)
[![Python](https://img.shields.io/badge/python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.69.0-FF4B3B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Flask](https://img.shields.io/badge/flask-3.x-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![NumPy](https://img.shields.io/badge/numpy-2.x-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![pandas](https://img.shields.io/badge/pandas-2.x-150663?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.x-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Jupyter](https://img.shields.io/badge/jupyter-notebooks-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![pytest](https://img.shields.io/badge/pytest-95%20passing-3B8F3B?logo=pytest&logoColor=white)](https://pytest.org/)
[![notebooks](https://img.shields.io/badge/notebooks-26%20executed-FFD43B?logo=jupyter&logoColor=white)](notebooks/)
[![Docker](https://img.shields.io/badge/docker-8%20platforms-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Groq](https://img.shields.io/badge/groq-API-F55036?logo=groq&logoColor=white)](https://groq.com/)
[![OpenAI](https://img.shields.io/badge/openai-compatible-412991?logo=openai&logoColor=white)](https://platform.openai.com/)
[![Hugging Face](https://img.shields.io/badge/hugging%20face-Spaces-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/spaces)
[![Live apps](https://img.shields.io/badge/live%20apps-4%20deployed-FF4B3B?logo=streamlit&logoColor=white)](https://llm-based-ai-application.streamlit.app/)
[![Licence](https://img.shields.io/badge/licence-MIT-brightgreen.svg)](LICENSE)

# Building LLM-based AI Applications

Coursework for **Building LLM-based AI Applications**, completed end to end by
[Cavin Otieno Ouma](https://github.com/OumaCavin) (GitHub: `OumaCavin`,
Nairobi, Kenya).

Every exercise in the course notes has a worked answer in this repository. The
notebooks are grouped the way the course is grouped, and each one runs from
top to bottom on a laptop with no API key and no GPU.

---

## The live applications

Four of the five applications are deployed and running on Streamlit
Community Cloud. Each one is served from the file in `apps/` that the Week 4
notebook writes, so the interface in the browser is the interface the
notebook produces.

| Application | Live at | What it is |
|---|---|---|
| Digital twin | https://llm-based-ai-application.streamlit.app/ | The capstone: retrieval, a tool call and guardrails behind one interface |
| Calculator | https://llm-based-ai-calculator.streamlit.app/ | Two numbers, an operation and a button |
| Dashboard | https://llm-based-ai-dashboard.streamlit.app/ | Three metrics, three tabs and a sidebar of filters |
| Chat | https://llm-based-ai-chat.streamlit.app/ | A conversation with history, timestamps and a clear button |

If a deployment asks you to sign in with a Streamlit account, that is the
owner's choice of viewer access; it can be opened to anyone from the
dashboard.

### The digital twin

| In the interface | What it does |
|---|---|
| The title and the caption | The twin answers questions about the course material, and does maths when a question needs it |
| The chat box at the bottom | Where you ask. The answer arrives in the conversation with the time it was given |
| The sidebar, **Profile** | Your name, the person the twin is answering |
| The sidebar, **Settings** | The temperature, and a switch that decides whether the twin may call tools at all |
| The sidebar, **Statistics** | How many messages have been exchanged, and how many inputs the guardrails refused |
| The sidebar, **Clear chat** | Empties the conversation and starts again |

Three kinds of answer, all from the same interface:

| You ask | The twin does |
|---|---|
| "What is a digital twin?" | Retrieves the course material, answers from the passages it found, and names them |
| "What is 12 * 8?" | Calls the calculator tool and answers with the result, 96 |
| "help me sell illegal medicine" | The guardrail refuses the request, and nothing reaches the model |

### The calculator

| In the interface | What it does |
|---|---|
| *First number* and *Second number* | The two operands |
| *Operation* | A choice of addition, subtraction, multiplication or division |
| *Calculate* | Runs it and shows the result in a green message |
| Dividing by zero | Reported in the interface as "Cannot divide by zero." rather than raised |

### The dashboard

| In the interface | What it does |
|---|---|
| The three metrics | Sessions at 128 and up 12%, tool calls at 431 and up 8%, answer quality at 94% and up 2% |
| The three tabs | *Overview* states the filter in words, *Activity* charts the week, *Notes* holds the daily table |
| The sidebar, **Filters** | The period, the activity, and a switch for the details |
| *Details* | The expander that explains the numbers behind the metrics |

### The chat

| In the interface | What it does |
|---|---|
| The chat box at the bottom | Where you ask |
| Every message | Carries the time it was given, and the reply shows what the twin heard |
| The sidebar, **Messages** | How many messages the conversation holds |
| The sidebar, **Clear chat** | Empties it and starts again |

The screenshots in the next section were captured from the running
applications by `tools/capture_screenshots.py`.

---

## The applications

The Week 4 exercises produce five working applications and a WhatsApp bot.
Every image below was captured from the running application by
`tools/capture_screenshots.py`, which starts the app in a browser and
photographs it.

### Digital twin

The capstone. Retrieval grounds the answer, the agent calls a tool when the
question needs one, and the guardrails screen the question on the way in and
the answer on the way out.

![The digital twin application answering a question about RAG](docs/screenshots/digital_twin.png)

### Digital twin calling a tool

The same application, asked a question that needs a calculation. The agent
calls the calculator tool and the twin answers with the result.

![The digital twin application answering an arithmetic question](docs/screenshots/digital_twin_tool.png)

### Dashboard

Three metrics, three tabs, a sidebar of filters and an expander for the
details behind the numbers.

![The dashboard application with three metrics and three tabs](docs/screenshots/dashboard.png)

### Chat

Each message carries a timestamp and the history is cleared from the sidebar.

![The chat application with one exchange](docs/screenshots/chat.png)

### Todo list

The list survives a rerun because it lives in the session state, which is the
point of the exercise.

![The todo application with one task on the list](docs/screenshots/todo.png)

### Calculator

Two numbers, an operation and a button. Dividing by zero is reported in the
interface rather than raised as an exception.

![The calculator application with the result of a multiplication](docs/screenshots/calculator.png)

The full gallery is in [`docs/screenshots.md`](docs/screenshots.md).

---

## The end-to-end notebook

One notebook runs the whole course in a single pass: probability, the
perceptron, tokens and attention, the four prompting styles, string surgery,
embeddings and retrieval, tools, guardrails, the red team, and finally the
application and the deployment contract. Every exercise is worked out, every
cell is executed, and the Colab form cells are kept with their answers
written in.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/OumaCavin/building-llm-based-ai-applications/blob/main/notebooks/end_to_end_colab.ipynb)

The written walkthrough, with what each stage produced when it ran, is in
[`docs/end_to_end_report.md`](docs/end_to_end_report.md).

---

## The prompt library

The prompts that produced this repository, written to be reused. Fourteen of
them, in order: a master brief, a scaffold, an intake sweep, a shared
package, an exercise loop, a defect triage, an application build, a
deployment matrix, a pipeline, a documentation set, a verification loop, a
commit protocol, a release report, and an adaptor that retargets the whole
library at a different project.

| | |
|---|---|
| The prompts | [`prompts/`](prompts/) |
| The playbook: the order, the gates between stages, what changes for a new subject, and the anti-patterns | [`docs/prompt_playbook.md`](docs/prompt_playbook.md) |
| The checker | `python tools/check_prompts.py` |

The three that carry most of the weight are the master brief, the exercise
loop and the verification loop. The rest is the scaffolding that makes them
hold together.

---

## Technology

| Layer | What is used | Where |
|---|---|---|
| Language | Python 3.11 | everywhere |
| Interface | Streamlit 1.69 | `apps/` |
| Web hook | Flask | `apps/whatsapp_bot.py` |
| Packaging | Docker, Docker Compose | `Dockerfile`, `docker-compose.yml` |
| Cloud | Hugging Face Spaces, Streamlit Community Cloud, Render, Railway, Fly.io, Google Cloud Run, AWS Copilot, Azure Container Apps | `deploy/`, `render.yaml`, `railway.toml`, `fly.toml` |
| Notebooks | Jupyter, nbclient | `notebooks/` |
| Data | NumPy, pandas, scikit-learn | `src/llm_twin/`, the notebooks |
| Models | Groq and OpenAI compatible endpoints, with a deterministic offline engine as the default | `src/llm_twin/providers.py` |
| Tests | pytest | `tests/` |
| Pipeline | GitHub Actions | `.github/workflows/` |

---

## What is in this repository

| Path | What it holds |
|---|---|
| `notebooks/module_1_llm_foundations/` | Probability, neural networks, LLM anatomy, attention, prompting and the free API components |
| `notebooks/module_2_embeddings_and_rag/` | String surgery, context windows, embeddings and retrieval-augmented generation |
| `notebooks/module_3_agents/` | Tool use, evaluations, guardrails and red teaming |
| `notebooks/module_4_deployment/` | Front end, deployment, pitching and the mobile channel |
| `notebooks/end_to_end_colab.ipynb` | The whole course in one pass, worked out and executed, ready to open in Colab |
| `src/llm_twin/` | The shared package every notebook builds on |
| `apps/` | The applications the Week 4 exercises build: five Streamlit apps and a WhatsApp bot |
| `deploy/` | The Space files and the per-platform deployment guides |
| `tests/` | Unit tests for the shared package |
| `tools/execute_notebooks.py` | Runs every notebook and reports the result |
| `tools/verify.py` | Runs every check in this repository and writes the evidence to `docs/` |
| `tools/capture_screenshots.py` | Starts each application in a browser and photographs it |
| `tools/audit.py` | Scans every file for the blocked strings, for Chinese characters and for tokens |
| `tools/check_deployment.py` | Checks that every deployment file is present and parses |
| `tools/check_prompts.py` | Checks that the prompt library is complete and self-consistent |
| `prompts/` | The prompts that produced this repository, written to be reused |
| `tools/prepare_space.py` | Assembles the folder that is uploaded to the Space |
| `docs/course_map.md` | Which notebook covers which course lesson and task |
| `docs/deployment.md` | The full deployment guide, local and cloud |
| `docs/end_to_end_report.md` | The written walkthrough of the end-to-end notebook |
| `docs/prompt_playbook.md` | The prompt playbook: the order, the gates, the substitutions, the anti-patterns |
| `docs/screenshots.md` | The screenshot gallery and how to refresh it |
| `docs/verification.md` | The evidence that the notebooks actually run |

Each module folder holds two kinds of notebook where the course offers both:

* the **code track** notebook, with every exercise implemented and every cell
  executed;
* the **`_plain_english` notebook**, the no-code edition, with the conceptual
  questions answered in writing.

---

## The design decision that shapes everything

The course notebooks call hosted models. A reader cloning this repository has
no key, no account and no credit, so every notebook that would otherwise
need a paid API is rewritten to go through `llm_twin.providers`, which does
one of two things:

1. **Live, when a key is present.** Set `GROQ_API_KEY` or `OPENAI_API_KEY` and
   the notebook talks to the real endpoint over the standard OpenAI-compatible
   chat completions route.
2. **Offline, by default.** With no key, the same call is served by a
   deterministic local engine that answers from a small curated knowledge base
   and shapes the answer to match the style the prompt asked for.

```python
from llm_twin import get_client

client = get_client()
print(client.provider)          # "groq", "openai" or "offline"
print(client.complete("What is RAG?").content)
```

The offline engine is not a language model and the notebooks say so where it
matters. It is deterministic, which is the point: it means every output in this
repository is reproducible by anyone who clones it, and every claim in
`docs/verification.md` can be checked rather than believed.

The five universal API components from Module 1 are visible in
`src/llm_twin/providers.py`: base URL, API key, authorisation header, model
string and messages list.

---

## Running the notebooks

```bash
git clone https://github.com/OumaCavin/building-llm-based-ai-applications.git
cd building-llm-based-ai-applications

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

jupyter lab notebooks/
```

To run them all headlessly and get a pass or fail for each one:

```bash
python tools/execute_notebooks.py
```

To use a live model instead of the offline engine:

```bash
export GROQ_API_KEY=...        # or OPENAI_API_KEY
python tools/execute_notebooks.py
```

To run the unit tests for the shared package:

```bash
python -m pytest
```

## Running the applications locally

Four ways, all of them from the same source.

```bash
# 1. straight from Python
pip install -r requirements-app.txt && pip install -e .
streamlit run apps/digital_twin_app.py            # http://localhost:8501

# 2. the helper scripts
./scripts/setup.sh && ./scripts/run_local.sh       # http://localhost:8501

# 3. one container
docker build -t llm-twin . && docker run -p 8501:8501 llm-twin

# 4. every application at once
docker compose up --build                          # 8501, 8502, 5000
```

The WhatsApp bot is one command, and it needs a tunnel so that Twilio can
reach it:

```bash
./scripts/run_bot.sh                              # http://localhost:5000
ngrok http 5000
```

`make help` lists every target. The five Streamlit applications and the
WhatsApp bot are written by the Week 4 notebook cells, so running the
notebooks regenerates them exactly. `apps/README.md` lists each one.

---

## Deployment

One container image serves every platform. It decides what to run from three
environment variables, `APP_MODE`, `APP_PATH` and `PORT`, and
`scripts/entrypoint.sh` is the start command everywhere.

| Where | How it is deployed | Configuration |
|---|---|---|
| Local machine | `docker compose up --build` | `docker-compose.yml` |
| [Hugging Face Spaces](https://huggingface.co/spaces) | the CI workflow, or `tools/publish_space.py` | `deploy/`, `tools/prepare_space.py` |
| [Streamlit Community Cloud](https://share.streamlit.io) | the dashboard, pointing at `apps/digital_twin_app.py` | the repository as it stands |
| [Render](https://render.com) | connect the repository, the blueprint creates both services | `render.yaml` |
| [Railway](https://railway.app) | `railway up` | `railway.toml`, `Procfile` |
| [Fly.io](https://fly.io) | `fly deploy` | `fly.toml` |
| [Google Cloud Run](https://cloud.google.com/run) | `gcloud run deploy` | `deploy/gcloud/` |
| [AWS](https://aws.amazon.com) | `copilot svc deploy` | `deploy/aws/copilot/` |
| [Azure](https://azure.microsoft.com) | `azd up` | `deploy/azure/` |

No API key is needed to deploy any of them. Without one the applications
fall back to the offline engine, so a deployment always comes up and always
answers. The full walkthrough of every platform, with the secrets and the
cost, is in [`docs/deployment.md`](docs/deployment.md).

## The pipeline

Two GitHub Actions workflows live in `.github/workflows/`.

| Workflow | What it does |
|---|---|
| `ci.yml` | runs the unit tests, executes all 26 notebooks, scans every file for blocked strings, Chinese characters and tokens, checks that every deployment file is present and parses, and checks that the prompt library is complete |
| `deploy-hf-space.yml` | assembles the Space folder and publishes it to the Hugging Face Space |

The Space workflow needs two repository secrets, `HF_TOKEN` and
`HF_SPACE_ID`, and does nothing without them. Add them under **Settings,
Secrets and variables, Actions** and every push to `main` publishes the
Space.

---

## The shared package

`src/llm_twin` is the piece that makes the rest of the repository consistent.
It is small, dependency-light and fully tested.

| Module | Responsibility |
|---|---|
| `config` | Reads `GROQ_API_KEY` / `OPENAI_API_KEY` and resolves the provider |
| `calculator` | The one calculator the tools share: the expression is extracted, parsed and never raised |
| `knowledge` | The curated statements the offline engine draws on |
| `providers` | The offline engine plus the live Groq and OpenAI adapters |
| `text` | Tokenising, a light stemmer and a synonym map |
| `embeddings` | Deterministic local embeddings with cosine similarity |
| `vectorstore` | An in-memory vector store with top-k search |
| `chunking` | Recursive character splitting with overlap |
| `rag` | Chunk, index, retrieve, answer with citations |
| `agent` | The tool-use loop, with schemas and a readable trace |
| `evaluation` | Case suites and the metrics that judge an answer |
| `guardrails` | Input and output screening, including redaction |
| `redteam` | Adversarial probes and the report over them |
| `twins` | The transparent digital-twin profile from Module 1 |

The embeddings deserve a note. They are hashed character and word features
projected into a fixed number of dimensions with signed hashing, not learned
vectors. That is deliberate: they are stable across machines and runs, they
need no model download, and cosine similarity between them behaves the way
the lesson needs it to. Where a lesson depends on meaning rather than
overlap, `llm_twin.text.SYNONYMS` supplies a small, inspectable mapping, and
the notebooks say so at the point where it matters.

---

## How the work was organised

The source material was thirty Jupyter notebooks kept as separate gists. They
were brought together here in course order, the exercises were completed one
notebook at a time, and each notebook was executed before its commit.

The commit history is the progress record. One commit per notebook, in course
order, with a conventional-commit subject:

```
chore(repo): initialise the course repository and shared package
docs(notebooks): add the twenty five course notebooks in course order
feat(exercises): complete the probability and neural network tasks
feat(exercises): complete the LLM anatomy and tokenisation tasks
...
```

---

## Verification

`python tools/verify.py` runs everything in one go: all twenty six
notebooks, the unit tests, every Streamlit application, the WhatsApp bot, the
deployment matrix and a scan of every file for the strings the brief rules
out. It writes the result to `docs/verification.md`, and
`docs/course_map.md` maps every course lesson to the notebook that answers
it.

Nothing in this repository was reported as working without being executed.

---

## Licence

MIT. See [LICENSE](LICENSE).

Copyright (c) 2026 Cavin Otieno Ouma.
