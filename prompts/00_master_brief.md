# Prompt 00 — The master brief

**Use it when:** you are starting a project of this shape and nothing exists
yet. This prompt turns a topic into a project with a definition of done.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{PROJECT_NAME}}` | the title of the course or product |
| `{{SOURCE_LOCATION}}` | where the raw material lives: a gist list, a folder, a course page |
| `{{MODULE_COUNT}}` | how many modules the work is split into |
| `{{TARGET_AUDIENCE}}` | who the notebooks are written for |
| `{{RUNTIME}}` | the language and version, for example Python 3.11 |
| `{{CLOUD_PLATFORMS}}` | the hosting platforms that need a configuration file |
| `{{FORBIDDEN_STRINGS}}` | the strings that must not appear in any file |
| `{{AUTHOR_NAME}}` / `{{AUTHOR_EMAIL}}` | the identity every file and commit carries |

## The prompt

```text
You are building a complete, self-contained repository for {{PROJECT_NAME}}.

CONTEXT
{{SOURCE_LOCATION}} holds the raw material: {{MODULE_COUNT}} modules of
lessons, each with exercises. The audience is {{TARGET_AUDIENCE}}. Everything
runs on {{RUNTIME}} with no paid API key, no account and no GPU.

WHAT "DONE" MEANS
1. Every exercise in every notebook has a worked answer inside the notebook
   itself, and every cell has been executed.
2. The notebooks are committed with their outputs, so a reader can see what
   each exercise produced without running anything.
3. A shared package holds the building blocks every notebook uses, and a
   test suite covers it.
4. The final module produces working applications, and the notebook cells
   write the application files, so re-running the notebooks regenerates them.
5. The work is deployable locally and on {{CLOUD_PLATFORMS}}, from one
   container image and one documented environment contract.
6. One command runs every check and writes the evidence to a file that is
   committed with the code.
7. No file contains {{FORBIDDEN_STRINGS}} or non-English characters, and
   no file contains a credential of any kind.

WORKING RULES
- Evidence over assertion. Never state that something works unless you ran
  it in this session and saw the output.
- If a source file has a defect, fix the defect and say so. Do not work
  around it silently.
- Prefer the smallest design that satisfies the lesson.
- Keep one source of truth. When two artefacts would hold the same code,
  generate the second from the first.
- Never write a claim into a document that the verification run does not
  support.

BEFORE YOU WRITE ANY FILE, REPLY WITH
1. The module map: module, lesson, exercise, and the artefact that answers it.
2. The acceptance criteria, as a checklist someone else could check.
3. The execution plan: what you will build, in what order, and how you will
   verify each step.
4. The risks: what could go wrong and how you will detect it.
```

## After running it

- [ ] The plan names a verification step for every deliverable.
- [ ] Every acceptance criterion is checkable by someone else, not by you.
- [ ] The module map covers every exercise in the source, with nothing dropped.
