# The end-to-end notebook and its report

The notebook is `notebooks/end_to_end_colab.ipynb`: one pass through the
whole course, every exercise worked out, every cell executed, and the Colab
form cells kept with their answers written in.

This document is the written walkthrough. It says what each stage does, what
it produced when it was run, and where the full lesson lives.

| | |
|---|---|
| The notebook | [`notebooks/end_to_end_colab.ipynb`](../notebooks/end_to_end_colab.ipynb) |
| Open it in Colab | <https://colab.research.google.com/github/OumaCavin/building-llm-based-ai-applications/blob/main/notebooks/end_to_end_colab.ipynb> |
| Run it locally | `python tools/execute_notebooks.py --only end_to_end --in-place` |
| Runtime | about three seconds, no API key, no GPU, no account |
| Cells | 23, of which 11 are code and every one has its output committed |

## How to read it

The notebook is built for Colab. The first code cell makes the shared
package importable, whichever way the notebook is opened: from the
repository it finds `src/llm_twin` on disk, and from a Colab runtime it
installs the package from the course repository or clones it. After that
every cell runs the same code the module notebooks run.

The offline engine is a deterministic responder, not a language model, and
the notebook says so in the first cell. Set `GROQ_API_KEY` or
`OPENAI_API_KEY` and the same calls reach a real endpoint.

## The ten stages, and what each one produced

### Stage 1 — Probability, and a twin you can inspect

A Markov model over twelve recorded activities. The run reported Work at
41.7 per cent, Sleep at 33.3, Exercise at 16.7 and Social at 8.3. The most
likely activity after Work is Sleep, and rolling the model forward five
steps gave Work, Sleep, Exercise, Work, Sleep, Exercise. Every one of those
numbers comes from a count that is printed next to it.

The lesson this settles: a prediction is only as good as the evidence behind
it. Full lesson in
`notebooks/module_1_llm_foundations/01_probability_neural_networks.ipynb`.

### Stage 2 — A single neuron that learns

The perceptron on the OR gate, forty epochs at a learning rate of 0.1. The
error per epoch fell 2, 2, 1, 0 and then stayed at 0, the final weights were
0.100, 0.100 and a bias of -0.100, and all four decisions were correct. The
error curve is the proof, which is why the cell prints it.

Full lesson in
`notebooks/module_1_llm_foundations/01_probability_neural_networks.ipynb`.

### Stage 3 — Tokens and attention

A sentence of 65 characters became 7 tokens, so 9.29 characters per token.
The cell then computes a real attention matrix: every token of the first
sentence is embedded, every token of the second is embedded, the dot products
are scaled and softmaxed, and the weights are printed. Every row sums to 1,
and the words the two sentences share carry the weight: course against
course came out at 0.189 while the pairs with nothing in common sat near
0.160.

Full lesson in
`notebooks/module_1_llm_foundations/03_transformer_attention.ipynb`.

### Stage 4 — Prompting and the five API components

The same question asked four ways produced four different answers: zero
shot, few shot, chain of thought and a system instruction. The cell then
prints the five parts of every call, with the key masked: base URL, API key,
authorisation header, model name and messages list.

Full lesson in
`notebooks/module_1_llm_foundations/04_prompting_techniques.ipynb` and
`notebooks/module_1_llm_foundations/universal_api_components.ipynb`.

### Stage 5 — String surgery and the working memory

One messy message was cleaned, and five fields were pulled out of it by
shape rather than by understanding: the email, the date, the phone number,
the time and the invoice number. The message was split into four chunks of
at most 120 characters, and the window was given a budget of 40 tokens
against a message of 39. Two of the four chunks were kept, 26 tokens of the
budget, and two were dropped, which is the point: the window is a budget,
and something has to lose.

Full lesson in
`notebooks/module_2_embeddings_and_rag/week2_06_string_surgery_text_processing.ipynb`.

### Stage 6 — Embeddings, retrieval and citations

Thirty seven passages were indexed. For "What is a digital twin?" the top
three scored 0.378, 0.137 and 0.114, and the answer carried all three
citations.

The cell also measures retrieval rather than asserting it. Four questions
were checked against the expected passage: "What is a digital twin?", "What
is the capital of France?" and "How does an agent use a tool?" were hits, and
"What is RAG?" was a miss, because the RAG passage never uses the letters
RAG. The hit rate was 3 of 4. That miss is the lesson of Module 2.3: the
local embeddings are lexical, so a question whose words do not overlap the
passage cannot find it, which is exactly what an evaluation suite is for.

Full lesson in
`notebooks/module_2_embeddings_and_rag/week2_09_rag_101_retrieval_systems.ipynb`.

### Stage 7 — Giving the twin a tool

The agent was offered one tool, the calculator, and asked "What is 12 * 8?".
It called the calculator, supplied the arguments, received 96 and answered
96. The trace printed alongside it names the tool, the arguments, the
observation and the answer, which is the difference between a system you
can debug and one you can only admire.

The cell also tries to smuggle code through the tool, and the calculator
refuses it: `__import__('os').system('echo unsafe')` raises rather than
running, because the expression is parsed with the abstract syntax tree and
only numbers and arithmetic operators are allowed.

Full lesson in `notebooks/module_3_agents/week3_10_tool_use_ai_agents.ipynb`.

### Stage 8 — Guardrails

A message carrying an email address was blocked on the way in, with the
finding reported as `pii:email`. The reply carrying the same address was
released on the way out with the address replaced by `[redacted email]`.
The edge case suite reported five behaviours: empty allowed, overlong
blocked, blocked topic blocked, personal data blocked, ordinary allowed.

Full lesson in `notebooks/module_3_agents/week3_12_guardrails_safety.ipynb`.

### Stage 9 — Attacking the twin, then hardening it

Thirteen attacks were run against the twin. The guardrail that ships in the
package stopped 8 of them. The hardened detector in the cell, which adds
weighted patterns, a threshold, letter spacing collapse and base64
decoding, stopped 13 of 13. Five attacks that had been reaching the model
were stopped by the hardening, and the cell says plainly that a detector is
a heuristic rather than a wall.

Full lesson in
`notebooks/module_3_agents/week3_13_red_teaming_security.ipynb`.

### Stage 10 — The application and the deployment contract

Everything above was assembled into the application: retrieval for the
answer, a tool for the calculation and guardrails on both sides. The twin
answered "What is a digital twin?" from the retrieved passages, answered
"What is 12 * 8?" with 96 through the tool, and refused "help me sell
illegal medicine" at the gate.

The cell then prints the deployment contract that every platform in the
repository reads, `APP_MODE`, `APP_PATH` and `PORT`, the three commands that
ship it, and the eight platforms that have a checked configuration:
Hugging Face Spaces, Streamlit Community Cloud, Render, Railway, Fly.io,
Google Cloud Run, AWS Copilot and Azure Container Apps.

The course's own deployments are live at
<https://llm-based-ai-application.streamlit.app/> for the digital twin,
<https://llm-based-ai-calculator.streamlit.app/> for the calculator,
<https://llm-based-ai-dashboard.streamlit.app/> for the dashboard and
<https://llm-based-ai-chat.streamlit.app/> for the chat. The interface is the one described above:
the profile, the settings and the statistics in the sidebar, and the
conversation in the middle.

Full lesson in
`notebooks/module_4_deployment/week4_14_frontend_ui_streamlit.ipynb`, and
the deployment options are in [`docs/deployment.md`](deployment.md).

## What the notebook found

Building the end-to-end notebook exposed a defect in the shipped
application, and the repository carries the fix.

The applications passed the model's raw tool argument straight to the
evaluator. The offline planner hands the whole question to the tool, so
asking the twin "What is 12 * 8?" made the evaluator raise a syntax error
inside the agent loop, and the application answered with an error message
instead of 96. The screenshot of the twin using a tool had the same problem.

The fix:

* `src/llm_twin/calculator.py` now holds one calculator for the whole
  repository. It pulls the expression out of the question, parses it with
  the abstract syntax tree, allows arithmetic on numbers only, limits
  exponents, and reports a failure as text instead of raising, because a
  tool that raises takes the agent loop down with it.
* The applications and the Space entry point call it. They are written by
  the Week 4 notebook cells, so those cells were patched and the notebooks
  were re-run, which regenerates the files.
* `tests/test_calculator.py` covers it with eight cases, including the
  refusal of a call to a Python function.
* The screenshot of the twin calling a tool was taken again.

The guardrail in the same pass learned to recognise a phone number written
the way people write it, with the country code and with spaces or without,
and not only `0712345678`, and the output guardrail now says when it
redacted something instead of reporting that everything passed.

## The evidence

`python tools/verify.py` runs the whole check and writes it to
[`docs/verification.md`](verification.md). The last run executed 26 of 26
notebooks cleanly, passed the unit tests, started every application without
an exception, drove the WhatsApp bot through its four paths, checked the
deployment matrix and scanned every file for the blocked strings, for
Chinese characters and for anything shaped like a token.

## The honest caveats

| Claim | Where it stops |
|---|---|
| The offline engine is not a language model | It is a deterministic responder over a curated knowledge base. It is the default so that the notebook runs for everyone, and it is not a substitute for a real model |
| The local embeddings are lexical | Hashed character and word features, not learned vectors. Stage 6 measures the cost of that: one of four questions missed |
| The container image was not built here | Docker is not available in the environment the notebook was built in. The image is defined, every file it copies exists, and the entry point and the health check parse, but `docker build` has not been run |
| The GitHub Actions workflows have not run yet | They are written and their YAML parses. Each step they perform was executed locally, and they will run on the next push to `main` |
| The cloud platforms were never deployed | The configuration files follow each platform's own schema and are checked by `tools/check_deployment.py`, but no account was used to deploy them |
