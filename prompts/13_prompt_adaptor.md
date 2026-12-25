# Prompt 13 — Adapt this library to a new project

**Use it when:** you are starting a project of the same shape but a different
subject, and you want this prompt library retargeted rather than written
from scratch.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{NEW_PROJECT}}` | the new course or product |
| `{{NEW_SOURCE}}` | where its raw material lives |
| `{{NEW_MODULES}}` | how it is split |
| `{{NEW_STACK}}` | the technologies it uses |
| `{{NEW_PLATFORMS}}` | the hosting platforms it targets |

## The prompt

```text
You are retargeting a proven prompt library onto a new project.

THE LIBRARY
A set of prompts that produced a complete repository of the shape
"{{NEW_PROJECT}}": notebooks with every exercise worked out and executed, a
shared package, applications, a deployment matrix, a pipeline, a
documentation set, and a verification run whose evidence is committed.

YOUR JOB
Rewrite the library for {{NEW_PROJECT}}, keeping the shape and changing the
substance.

STEP 1 — THE MAP
Write the new module map: module, lesson, exercise, and the artefact that
answers it. Take it from {{NEW_SOURCE}}.

STEP 2 — THE SUBSTITUTIONS
For each prompt, list what changes and what does not.

WHAT CHANGES, EVERY TIME
- The subject matter, the lesson names and the exercise list.
- The vocabulary of the shared package: the domain objects, the curated
  facts the offline engine draws on, the tool names.
- The application set: what the final module builds.
- The model providers, if the new project uses different ones.

WHAT DOES NOT CHANGE
- The evidence discipline: nothing is claimed that was not executed.
- The offline engine as the default, so the project runs without a key.
- One source of truth: generated artefacts are generated, not copied.
- The verification run, and the evidence file committed with the code.
- The audit of every file for forbidden strings, characters and credentials.
- The conventional commit format, one commit per coherent change.
- The deployment contract: one image, one entry point, one set of
  environment variables.

STEP 3 — THE REWRITES
Rewrite each prompt in the library for {{NEW_PROJECT}}, keeping its
structure: the role, the context, the definition of done, the working
rules, and the output contract. Do not drop a section because it felt
redundant: each one exists because it prevented a real failure.

STEP 4 — THE CHECK
State what would have to be true for {{NEW_PROJECT}} to be finished, and
how each clause is checked. If a clause cannot be checked, rewrite it until
it can.
```

## After running it

- [ ] The new map covers every lesson in the new source.
- [ ] Each rewritten prompt still has an output contract and a check.
- [ ] The "does not change" list is what the library is actually for.
