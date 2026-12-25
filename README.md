# Building LLM-based AI Applications

Coursework for **Building LLM-based AI Applications**, completed end to end by
[Cavin Otieno Ouma](https://github.com/OumaCavin) (GitHub: `OumaCavin`,
Nairobi, Kenya).

Every exercise in the course notes has a worked answer in this repository. The
notebooks are grouped the way the course is grouped, and each one runs from
top to bottom on a laptop with no API key and no GPU.

---

## What is in this repository

| Path | What it holds |
|---|---|
| `notebooks/module_1_llm_foundations/` | Probability, neural networks, LLM anatomy, attention, prompting and the free API components |
| `notebooks/module_2_embeddings_and_rag/` | String surgery, context windows, embeddings and retrieval-augmented generation |
| `notebooks/module_3_agents/` | Tool use, evaluations, guardrails and red teaming |
| `notebooks/module_4_deployment/` | Front end, deployment, pitching and the mobile channel |
| `src/llm_twin/` | The shared package every notebook builds on |
| `apps/` | The applications the Week 4 exercises build: five Streamlit apps and a WhatsApp bot |
| `deploy/` | The files a Hugging Face Space needs, plus the deployment guides |
| `tests/` | Unit tests for the shared package |
| `tools/execute_notebooks.py` | Runs every notebook and reports the result |
| `tools/verify.py` | Runs every check in this repository and writes the evidence to `docs/` |
| `docs/course_map.md` | Which notebook covers which course lesson and task |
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

## Running the applications

```bash
pip install streamlit
streamlit run apps/digital_twin_app.py
```

The five Streamlit applications and the WhatsApp bot are written by the
Week 4 notebook cells, so running the notebooks regenerates them exactly.
`apps/README.md` lists each one and how to start it.

The deployment files for a Hugging Face Space are in `deploy/`, with the
step-by-step walkthrough in `deploy/DEPLOYMENT_GUIDE.md` and the WhatsApp
notes in `deploy/WHATSAPP_DEPLOYMENT.md`.

---

## The shared package

`src/llm_twin` is the piece that makes the rest of the repository consistent.
It is small, dependency-light and fully tested.

| Module | Responsibility |
|---|---|
| `config` | Reads `GROQ_API_KEY` / `OPENAI_API_KEY` and resolves the provider |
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

`python tools/verify.py` runs everything in one go: all twenty five
notebooks, the unit tests, every Streamlit application, the WhatsApp bot and
a scan of every file for the strings the brief rules out. It writes the
result to `docs/verification.md`, and `docs/course_map.md` maps every course
lesson to the notebook that answers it.

Nothing in this repository was reported as working without being executed.

---

## Licence

MIT. See [LICENSE](LICENSE).

Copyright (c) 2026 Cavin Otieno Ouma.