# Prompt 03 — Design the shared package

**Use it when:** the source is organised and the exercises are known. The
package is what stops every notebook from reinventing the same machinery.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{PACKAGE_NAME}}` | the name of the shared package |
| `{{RUNTIME}}` | the language and version |
| `{{MODEL_PROVIDERS}}` | the hosted model providers to support |

## The prompt

```text
Design and build the shared package for {{PROJECT_NAME}}.

WHY
Every notebook has to use the same machinery, or the course teaches two
different systems. The package is small, depends on as little as possible,
and is covered by tests.

REQUIREMENTS
- One interface for the hosted model, with two implementations:
  - a live adapter for each provider in {{MODEL_PROVIDERS}}, used when the
    matching environment variable is present;
  - a deterministic offline engine used when there is no key, so a reader
    with no account can run every notebook from top to bottom.
- The offline engine must say what it is. It is a deterministic responder
  over a curated knowledge base, not a language model. Say that in the
  package, in the README and in every notebook where it matters.
- The engine is deterministic on purpose: it is what makes every committed
  output reproducible by anyone who clones the repository.
- The modules the later lessons need: text handling, embeddings, a vector
  store, chunking, retrieval, a tool registry and an agent loop,
  evaluation, guardrails and an adversarial probe.
- Everything the tools need to be safe: a tool argument comes from a
  model, so it is untrusted input. A tool must never raise into the agent
  loop, and it must never evaluate code.
- A test suite that covers the package, not the notebooks.

DESIGN RULES
- One source of truth. If two artefacts need the same code, the second is
  generated from the first.
- Small public surface, clear names, docstrings that say why rather than
  what.
- No dependency that is not justified by a lesson.

OUTPUT
- The module list with one line each on what it owns.
- The public API.
- The test list, with what each test protects.
Then build it, run the tests, and report the result you actually saw.
```

## After running it

- [ ] The package imports with no optional dependency installed.
- [ ] The tests pass and the count matches the promised list.
- [ ] With no key set, the offline path is taken and the notebook still answers.
