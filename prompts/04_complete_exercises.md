# Prompt 04 — Complete the exercises, one notebook at a time

**Use it when:** the package is built and the manifest is final. This is the
workhorse prompt: it answers every exercise and proves it.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{NOTEBOOK_PATH}}` | the notebook to work on |
| `{{EXERCISE_CHECKLIST}}` | the exercises that notebook contains |
| `{{PACKAGE_NAME}}` | the shared package the notebook should use |

## The prompt

```text
Complete every exercise in {{NOTEBOOK_PATH}}.

METHOD, PER NOTEBOOK, NOT PER CELL
1. Read the notebook end to end before changing anything. Note the lesson,
   the vocabulary it uses, and the shape every answer is expected to have.
2. For each exercise on the checklist, write the answer inside the notebook,
   in the cell that asks for it. Do not create a side file and link to it.
3. Write the answer against the lesson's own data. If the exercise shows a
   routine of activities, a log of messages or a table of documents, use
   that data, not a fresh example you invented.
4. Execute the notebook, all of it, from top to bottom, with a fresh
   kernel.
5. Read every output. Compare it with what the cell claims. Where they
   disagree, the claim is wrong: fix the code and re-run until the output
   supports the text.
6. Where the exercise asks a conceptual question, answer it in writing in a
   markdown cell, in the learner's language, with the reason rather than
   the slogan.
7. Commit the notebook with its executed outputs.

RULES
- Use {{PACKAGE_NAME}} for anything the lesson has already built. Do not
  re-implement a piece the package provides, and do not add a second copy
  of something that already exists.
- Never assert a result you did not see in an output. If you cannot run
  it, say that you cannot run it.
- If a cell raises, fix the cell. Do not silence the error and move on.
- Keep the original teaching text. Fix what is wrong; do not rewrite the
  lesson to suit the answer.
- Do not leave a placeholder, a comment saying what to do, or an empty
  cell where an answer belongs.
- Every exercise ends in something a reader can check: a number, a table, a
  printed answer, a passing test.

AFTER EACH NOTEBOOK, REPORT
- The exercises completed, one line each, with the output that shows it.
- Any exercise you could not complete, and why.
- Any defect you found in the source, what you changed and why.
```

## After running it

- [ ] The notebook runs top to bottom with no errors and no empty answers.
- [ ] Every checklist line has an output that proves it.
- [ ] The notebook is committed with its outputs, and the commit is one
      logical change.

## The loop

Run this prompt once per notebook, then execute and commit the notebook
before moving to the next. A run that answers twenty notebooks at once
loses the point where an answer went wrong.
