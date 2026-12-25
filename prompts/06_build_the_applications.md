# Prompt 06 — Build the applications the last module produces

**Use it when:** the exercises are complete and the course ends with something
a person can actually use.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{APP_LIST}}` | the applications the final module builds |
| `{{APP_FRAMEWORK}}` | the interface framework, for example a dashboard framework |
| `{{NOTEBOOK_PATH}}` | the notebook whose cells write the application files |

## The prompt

```text
Build the applications for {{PROJECT_NAME}}: {{APP_LIST}}.

THE RULE THAT MATTERS MOST
The applications are written by the notebook cells, not by hand beside them.
A cell writes the file, so re-running the notebook regenerates it byte for
byte. A file that exists only in the repository is a second source of truth
and will drift.

FOR EACH APPLICATION
- Write it in the notebook cell that the exercise asks for, then run the
  notebook so the file exists, then confirm the file on disk matches.
- Use the shared package for everything the lessons already built.
- Give it the behaviour the exercise asks for, including the parts that are
  easy to skip: state that survives a rerun, empty states, error states,
  division by zero, a disabled button, a missing key.
- Handle the missing credential. Without a key the application still starts
  and still answers, on the deterministic offline engine.
- Keep the interface plain and legible. The reader is following the lesson,
  not admiring a design.

CHECKING
- Start each application with the framework's own test harness and watch for
  an exception. An application that starts but does nothing is not finished.
- Exercise it in a real browser, not only in the test harness: fill a field,
  press the button, and read what comes back.
- Photograph the working application and save the image into the repository,
  so the documentation can show the real thing.
- Write the tool arguments as untrusted input, and refuse anything that is
  not arithmetic.

OUTPUT
- The list of applications, each with the notebook cell that writes it, the
  check that proves it runs, and the screenshot that proves it works.
```

## After running it

- [ ] Every application file is produced by a notebook cell.
- [ ] Each one starts without an exception and answers a real interaction.
- [ ] Each one has a screenshot taken from the running application.
