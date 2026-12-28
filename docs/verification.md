# Verification

Every claim in this repository was checked by running it. This file
records the result of the last full run, so the evidence can be
reproduced instead of believed.

Run everything again with:

```bash
python tools/verify.py
```

Last run: **2026-12-28 17:55 UTC**

## 1. Notebooks

```
PASS     end_to_end_colab.ipynb                                            1.4s  ok
PASS     module_1_llm_foundations/01_probability_neural_networks.ipynb     3.2s  ok
PASS     module_1_llm_foundations/01_probability_neural_networks_plain_english.ipynb    2.6s  ok
PASS     module_1_llm_foundations/02_llm_architecture_anatomy.ipynb        3.4s  ok
PASS     module_1_llm_foundations/03_transformer_attention.ipynb           2.7s  ok
PASS     module_1_llm_foundations/04_prompting_techniques.ipynb            1.4s  ok
PASS     module_1_llm_foundations/04_prompting_techniques_plain_english.ipynb    1.7s  ok
PASS     module_1_llm_foundations/universal_api_components.ipynb           0.9s  ok
PASS     module_2_embeddings_and_rag/week2_06_string_surgery_text_processing.ipynb    1.6s  ok
PASS     module_2_embeddings_and_rag/week2_06_string_surgery_text_processing_plain_english.ipynb    1.4s  ok
PASS     module_2_embeddings_and_rag/week2_07_context_window_management_plain_english.ipynb    1.4s  ok
PASS     module_2_embeddings_and_rag/week2_08_embeddings_deep_dive.ipynb    3.3s  ok
PASS     module_2_embeddings_and_rag/week2_08_embeddings_deep_dive_plain_english.ipynb    2.1s  ok
PASS     module_2_embeddings_and_rag/week2_09_rag_101_retrieval_systems.ipynb    2.6s  ok
PASS     module_2_embeddings_and_rag/week2_09_rag_101_retrieval_systems_plain_english.ipynb    1.5s  ok
PASS     module_3_agents/week3_10_tool_use_ai_agents.ipynb                 0.8s  ok
PASS     module_3_agents/week3_10_tool_use_ai_agents_plain_english.ipynb    1.0s  ok
PASS     module_3_agents/week3_11_evaluations_testing_ai_plain_english.ipynb    6.4s  ok
PASS     module_3_agents/week3_12_guardrails_safety.ipynb                  0.8s  ok
PASS     module_3_agents/week3_12_guardrails_safety_plain_english.ipynb    0.9s  ok
PASS     module_3_agents/week3_13_red_teaming_security.ipynb               0.9s  ok
PASS     module_3_agents/week3_13_red_teaming_security_plain_english.ipynb    0.9s  ok
PASS     module_4_deployment/week4_14_frontend_ui_streamlit.ipynb          1.0s  ok
PASS     module_4_deployment/week4_15_deployment_hosting.ipynb             0.9s  ok
PASS     module_4_deployment/week4_16_pitching_storytelling.ipynb          0.9s  ok
PASS     module_4_deployment/week4_17_mobile_reality_whatsapp.ipynb        0.9s  ok
```

**26 of 26 notebooks executed cleanly.**

## 2. Unit tests

```
.......................                                                  [100%]
```

## 3. Streamlit applications

Each application is started with the Streamlit test harness and
watched for an exception.

| Application | Result |
|---|---|
| `apps/calculator_app.py` | no exception |
| `apps/chat_app.py` | no exception |
| `apps/dashboard_app.py` | no exception |
| `apps/digital_twin_app.py` | no exception |
| `apps/todo_app.py` | no exception |

## 4. WhatsApp bot

The bot is driven directly, without Twilio, so the behaviour can be
checked without an account.

| Check | Result |
|---|---|
| greeting | Hello! Ask me anything about the course material. |
| grounded answer | Text processing turns messy raw text into predictable form by cleaning, normalis... |
| empty message | I did not catch that. Send me a message and I will answer it. |
| rate limit | That is a lot of messages at once. Give me a minute and try again. |
| open sessions | 1 |

## 5. Content audit

Every file in the repository is scanned for the strings the brief
rules out, for Chinese or Japanese characters, and for anything
shaped like a GitHub token.

**133 files scanned, 6 skipped as binary, 0 problems found.**

## 6. Deployment matrix

Every platform configuration is checked for presence, and the YAML,
TOML and shell files are parsed, because a configuration that does
not parse fails at the worst possible moment.

| Check | Result |
|---|---|
| missing files | ok |
| YAML | ok |
| TOML | ok |
| shell scripts | ok |
| Makefile | ok |

**32 deployment files across 8 platforms.**

## 7. Screenshots

The images in the README are captured from the running application
by `tools/capture_screenshots.py`.

| Screenshot | Size | Result |
|---|---|---|
| `docs/screenshots/calculator.png` | 19311 bytes | ok |
| `docs/screenshots/todo.png` | 19926 bytes | ok |
| `docs/screenshots/chat.png` | 29955 bytes | ok |
| `docs/screenshots/dashboard.png` | 35946 bytes | ok |
| `docs/screenshots/digital_twin.png` | 53126 bytes | ok |

## 8. Prompt library

The prompts that produced this repository are checked for the
sections they need and for placeholders that are used but never
declared, because a typo in a placeholder name fails quietly.

| Check | Result |
|---|---|
| sections | ok |
| placeholders | ok |
| index | ok |


