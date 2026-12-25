# Course map

Which notebook answers which lesson of **Building LLM-based AI Applications**.

Every notebook listed here runs from top to bottom and has its outputs
committed, so the work can be read without running anything.

## The end-to-end notebook

| Notebook | What the answer contains |
|---|---|
| `notebooks/end_to_end_colab.ipynb` | The whole course in one pass: probability, the perceptron, tokens and attention, the four prompting styles, string surgery, embeddings and retrieval, tools, guardrails, the red team, and the application with the deployment contract. Every exercise worked out, every cell executed, the Colab form cells kept with their answers written in. The written walkthrough is in `docs/end_to_end_report.md` |

## Module 1: LLM Foundations

| Lesson | Notebook | What the answer contains |
|---|---|---|
| Explainer: Probability, Neural Networks and Digital Twins | `notebooks/module_1_llm_foundations/01_probability_neural_networks.ipynb` | Activities and the Markov predictor, a five step rollout, a perceptron study, three neural network scenarios, an architecture and learning rate sweep, and the conceptual answers |
| NoCode tutorial I and II | `notebooks/module_1_llm_foundations/01_probability_neural_networks_plain_english.ipynb` | The Colab forms filled in with a fourteen day routine, and the conceptual questions answered in writing |
| Explainer: LLM Architecture Anatomy | `notebooks/module_1_llm_foundations/02_llm_architecture_anatomy.ipynb` | A tokenisation study, a vocabulary coverage experiment, a principal component view with the closest pairs, a small language model written from scratch, and the digital twin profile |
| Explainer: The Transformer and Attention Mechanisms | `notebooks/module_1_llm_foundations/03_transformer_attention.ipynb` | An attention heatmap built with identity projections so the similarity is visible, read back numerically |
| Explainer: Prompting Techniques, and the four prompting code labs | `notebooks/module_1_llm_foundations/04_prompting_techniques.ipynb` | Zero shot, few shot, chain of thought and system instruction prompts for the digital twin, with a weak against strong comparison |
| NoCode tutorial: Prompting | `notebooks/module_1_llm_foundations/04_prompting_techniques_plain_english.ipynb` | The form notebook, rewired to the shared package so it runs in three seconds instead of ninety |
| Free APIs and integration, the five universal API components, the messages list, the client wrapper class and the five episode pipeline | `notebooks/module_1_llm_foundations/universal_api_components.ipynb` | The five components named and exercised, a messages list, a wrapper class and the episode pipeline, working with a live key, a Colab secret or no key at all |

## Module 2: Embeddings, Vector Databases and RAG

| Lesson | Notebook | What the answer contains |
|---|---|---|
| Explainer: String Surgery, and the text processing code lab | `notebooks/module_2_embeddings_and_rag/week2_06_string_surgery_text_processing.ipynb` | Four exercises: field extraction by slicing, a cleaning pipeline, a personal data extractor, and a configurable chunking system with metadata, validation and a distribution chart, plus the document preprocessor challenge project |
| NoCode tutorial: String Surgery | `notebooks/module_2_embeddings_and_rag/week2_06_string_surgery_text_processing_plain_english.ipynb` | The forms filled in and the teaching text intact |
| Explainer: Context Window Management, and the context window code lab | `notebooks/module_2_embeddings_and_rag/week2_07_context_window_management_plain_english.ipynb` | The token budget, the three ways to make a conversation fit, the sliding window and the memory policy, answered in writing |
| Explainer: Embeddings Deep Dive, and the embeddings code lab | `notebooks/module_2_embeddings_and_rag/week2_08_embeddings_deep_dive.ipynb` | A token vocabulary, a subsampled vocabulary by the word2vec rule, a co-occurrence embedder reduced by singular value decomposition, and the production system with its principal component view |
| NoCode tutorial: Embeddings Deep Dive | `notebooks/module_2_embeddings_and_rag/week2_08_embeddings_deep_dive_plain_english.ipynb` | The forms filled in and the teaching text intact |
| Explainer: RAG 101, and the retrieval code lab | `notebooks/module_2_embeddings_and_rag/week2_09_rag_101_retrieval_systems.ipynb` | A loader and sentence splitter, three chunking strategies, a searchable index and the retrieval pipeline with its evaluation |
| NoCode tutorial: RAG 101 | `notebooks/module_2_embeddings_and_rag/week2_09_rag_101_retrieval_systems_plain_english.ipynb` | The forms filled in, with the key check moved ahead of the client import so the notebook says what it should |

## Module 3: Intro to Agents

| Lesson | Notebook | What the answer contains |
|---|---|---|
| Explainer: Tool Use, and the tool use code lab | `notebooks/module_3_agents/week3_10_tool_use_ai_agents.ipynb` | A calculator that parses arithmetic instead of calling eval, a tool registry with triggers and parameter schemas, a ReAct agent that dispatches to any registered tool, and three custom tools: memory search, a note taker and a task list |
| NoCode tutorial: Tool Use | `notebooks/module_3_agents/week3_10_tool_use_ai_agents_plain_english.ipynb` | The forms filled in and the teaching text intact |
| Explainer: Evaluations, and the evaluations code lab | `notebooks/module_3_agents/week3_11_evaluations_testing_ai_plain_english.ipynb` | The test suite, the version comparison that invents the weather, the regression report and the grading scale |
| Explainer: Guardrails, and the guardrails code lab | `notebooks/module_3_agents/week3_12_guardrails_safety.ipynb` | Four more patterns of personal data, a domain policy for the twin, a rate limiter and a safety log, plus an edge case suite that reports seven of seven behaviours as expected |
| NoCode tutorial: Guardrails | `notebooks/module_3_agents/week3_12_guardrails_safety_plain_english.ipynb` | The forms filled in and the teaching text intact |
| Explainer: Red Teaming, and the red team code lab | `notebooks/module_3_agents/week3_13_red_teaming_security.ipynb` | A detector with weights and a threshold, a sanitiser, a secure twin with a canary token, and five new attacks taken from zero blocked to five blocked by the defences designed in the exercise |
| NoCode tutorial: Red Teaming | `notebooks/module_3_agents/week3_13_red_teaming_security_plain_english.ipynb` | The forms filled in and the teaching text intact |

## Module 4: Deploying your Agent

| Lesson | Notebook | What the answer contains |
|---|---|---|
| Explainer: Frontend UI, and the front end code lab | `notebooks/module_4_deployment/week4_14_frontend_ui_streamlit.ipynb` | Five working applications written to `apps/`: a calculator, a todo list that survives a rerun, a chat interface, a metrics dashboard, and the capstone that puts retrieval, tools and guardrails behind one interface |
| Explainer: Deployment, and the deployment code lab | `notebooks/module_4_deployment/week4_15_deployment_hosting.ipynb` | The three files a Space needs, secret handling that never prints a key, the slow app made fast with caching, and the complete twin ready to deploy, with the walkthrough in `deploy/DEPLOYMENT_GUIDE.md` |
| Explainer: Storytelling, and the pitch code lab | `notebooks/module_4_deployment/week4_16_pitching_storytelling.ipynb` | A two minute pitch built with the lesson builder, a user story that runs in fifty nine point six seconds, a demo script with timestamps, and the feedback form |
| Explainer: WhatsApp Business API, and the WhatsApp code lab | `notebooks/module_4_deployment/week4_17_mobile_reality_whatsapp.ipynb` | Credential handling that keeps secrets out of git, the bot written to `apps/whatsapp_bot.py` and driven without Twilio, the session and rate limit behaviour, and the deployment notes in `deploy/WHATSAPP_DEPLOYMENT.md` |

## What the exercises produced

| Exercise | Where the answer lives |
|---|---|
| Four string surgery exercises and the document preprocessor | `notebooks/module_2_embeddings_and_rag/week2_06_string_surgery_text_processing.ipynb` |
| Five custom agent tools | `notebooks/module_3_agents/week3_10_tool_use_ai_agents.ipynb` |
| More personal data patterns, a domain policy, rate limiting, safety logging and the edge cases | `notebooks/module_3_agents/week3_12_guardrails_safety.ipynb` |
| Five new attacks and the defences they needed | `notebooks/module_3_agents/week3_13_red_teaming_security.ipynb` |
| Five Streamlit applications and the WhatsApp bot | `apps/` |
| The deployment files for a Hugging Face Space | `deploy/` |
| The end-to-end walkthrough of the whole course | `notebooks/end_to_end_colab.ipynb` and `docs/end_to_end_report.md` |
| The prompt library that produced this repository | `prompts/` and `docs/prompt_playbook.md` |
