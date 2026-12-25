# The prompt playbook

This is the layer under the repository. The prompts in
[`../prompts/`](../prompts/) produced this project — every notebook, the
shared package, the applications, the deployment matrix, the pipeline and
the documentation — and they are written to be reused for the next project
of the same shape.

Read this page first: it gives the order, the gates between stages, the
substitutions for a new subject, and the notes on why each prompt is
shaped the way it is.

## The chain

Fourteen prompts, run in order. Each one has an input, an output and a
gate: the gate is what must be true before the next prompt is worth
sending.

| # | Prompt | It needs | It produces | The gate |
|---|---|---|---|---|
| 00 | [Master brief](../prompts/00_master_brief.md) | the topic and the source | the plan, the module map, the acceptance criteria | every deliverable has a way to be checked |
| 01 | [Scaffold](../prompts/01_scaffold_repository.md) | the plan | the repository, the identity, the layout | a clean clone passes a first test run |
| 02 | [Intake](../prompts/02_intake_and_organise_sources.md) | the source location | the notebooks in course order, the manifest, the defect list | every source item is placed or excluded with a reason |
| 03 | [Shared package](../prompts/03_shared_package.md) | the manifest | the package and its tests | the package imports with no optional dependency, and the tests pass |
| 04 | [Exercises](../prompts/04_complete_exercises.md) | one notebook at a time | the worked answers and the executed outputs | the notebook runs top to bottom and every checklist line has an output |
| 05 | [Defects](../prompts/05_triage_defects.md) | the defect list | fixes at the source, with regression tests | the affected notebooks were re-run and committed |
| 06 | [Applications](../prompts/06_build_the_applications.md) | the last module's exercises | the applications, written by notebook cells, with screenshots | each one starts and answers a real interaction |
| 07 | [Deployment](../prompts/07_deployment_matrix.md) | the applications | the local options, the platform files, the guides | every platform file exists and parses |
| 08 | [Pipeline](../prompts/08_ci_cd_pipeline.md) | the checks and the deploy target | the workflows | every job passes on a clean checkout |
| 09 | [Documentation](../prompts/09_documentation_set.md) | everything that exists | the README, the guides, the course map, the gallery | every link resolves and every number matches the evidence |
| 10 | [Verification](../prompts/10_verification_loop.md) | the whole repository | the one command, and the evidence file | the command exits non-zero when a check fails |
| 11 | [Commit and push](../prompts/11_commit_and_push.md) | verified work | conventional commits, pushed and read back | the remote holds every commit, confirmed by reading it |
| 12 | [Release](../prompts/12_release_and_report.md) | a pushed repository | the handover, with the caveats | the report agrees with the evidence line by line |
| 13 | [Adaptor](../prompts/13_prompt_adaptor.md) | a new project | this library, retargeted | the new map covers every lesson of the new source |

Prompts 04, 10 and 11 are the ones that run repeatedly. 04 runs once per
notebook; 10 runs before every commit; 11 runs once per coherent change.

## The anatomy of a prompt in this library

Every prompt in the library has the same six parts, in the same order. That
is deliberate: a prompt is a specification, and a specification with a
consistent shape is easier to review, adapt and trust.

1. **The role and the situation.** Who is answering and what they are
   looking at. The placeholders sit here, so the reader can fill them in
   before sending.
2. **The definition of done.** The most important part, and it comes before
   the work rather than after it. It is written as checkable clauses:
   "every cell has been executed", "one command runs every check and writes
   the evidence", "no file contains a credential".
3. **The working rules.** The behaviours that produced the quality:
   evidence over assertion, fix the defect rather than work around it,
   one source of truth, the smallest design that satisfies the lesson.
4. **The method.** The loop, not just the goal. "Read the notebook end to
   end before changing anything", "run it, read every output, compare it
   with what the cell claims, fix the code and re-run".
5. **The output contract.** What the answer looks like: a table, a
   manifest, a checklist, a report. A prompt that does not say what shape
   the answer takes gets prose when it needed a list.
6. **The checks.** What to verify afterwards, written as a checklist. This
   is the part that keeps the prompt honest when it is used without
   supervision.

## The rules that carry the most weight

**Evidence over assertion.** Every claim in this repository is backed by an
executed run. The rule is stricter than "be accurate": a claim that has not
been executed in the current session is not to be written at all, even if
it is probably true. It is why the verification run writes a file, why that
file is committed, and why the reports quote it.

**One source of truth.** The applications are written by notebook cells, so
re-running a notebook regenerates them; the deployment folder for the Space
is assembled by a script; the platform configurations are generated from
one entry point. A second copy of the same code is a promise that one day
stops being kept.

**Fix the defect at the source.** The source material for this course
carried real defects: a file that did not parse, patterns that matched the
wrong thing, an extraction that grabbed the space before the digits, a
payload lowercased before it was decoded, an import that happened before the
check for the key it imports. Each was fixed where the code is generated
from, and each got a regression test. Working around a defect inside an
exercise answer hides it from the next reader.

**A tool that raises takes the agent loop down.** This one was learned the
hard way. The applications passed a model's raw argument to the evaluator,
so a perfectly ordinary question made the tool raise and the application
answered with an error. The rule is now in the package, in the prompts, and
in the tests: a tool reports failure as text.

**No credential in a file, a log or a commit.** The token used to publish
lives outside the repository, in the remote URL, and every command output
that could contain it is redacted before it is shown.

## What changes when the subject changes

For a new project of the same shape, the substance changes and the
machinery does not. Prompt 13 walks through the retargeting; this is the
short version.

| Changes | Stays |
|---|---|
| the lesson names, the exercise list, the module map | the evidence discipline |
| the domain objects, the curated facts, the tool names | the offline engine as the default, so the project runs without a key |
| the application set the final module builds | one source of truth; generated artefacts are generated |
| the model providers, if the new project uses different ones | the verification run, and the evidence committed with the code |
| the platform list, if the new project targets different ones | the audit of every file for forbidden strings, characters and credentials |
| the colours and the copy | the conventional commit format, one commit per coherent change |
| | the deployment contract: one image, one entry point, one set of environment variables |

## The anti-patterns, and what each one costs

| Anti-pattern | What it costs | The rule that replaces it |
|---|---|---|
| Answering twenty notebooks in one pass | You cannot find the point where an answer went wrong | One notebook per run, then execute and commit it |
| Asserting a result you did not see | The documentation drifts from the code | Run it, read the output, compare it with the claim |
| Silently working around a broken source | The next reader inherits the bug | Fix it at the source, and add the test |
| Editing a generated file by hand | It is overwritten at the next run | Fix the cell that writes it |
| Writing a README before the files exist | The README describes a fiction | The README is written last |
| Claiming a container was built when it was not | The report is worth less than no report | Name every unverified claim |
| Copying the deployment files by hand into a platform | The platform drifts from the repository | Assemble the folder with a script |
| One commit for everything | The history stops being a record | One commit per coherent change |
| A pipeline that fails for a reason the owner cannot fix | People learn to ignore the pipeline | The deploy job exits cleanly when its secrets are absent |
| Editing the evidence file by hand | The proof is no longer proof | Regenerate it from a run |

## The shortest useful version

For a project of the same shape, with an afternoon and a day:

1. **00**, to agree what done means. Thirty minutes.
2. **02**, to bring the source in and find out what has to be answered.
3. **03**, to build the package, because it is what stops the notebooks from
   reinventing the same machinery.
4. **04**, once per notebook. This is the work, and it is most of the time.
5. **06**, **07**, **08**, **09**, **10**, **11**, **12**, in that order, once
   each.

The three that matter most are 00, 04 and 10. The rest is the scaffolding
that makes them hold together.

## A worked set of values

For the project this library was written against:

| Placeholder | Value |
|---|---|
| `{{PROJECT_NAME}}` | Building LLM-based AI Applications |
| `{{REPO_SLUG}}` | building-llm-based-ai-applications |
| `{{SOURCE_LOCATION}}` | the author's gist collection, thirty notebooks |
| `{{MODULE_COUNT}}` | four modules, twenty five notebooks |
| `{{TARGET_AUDIENCE}}` | a learner with no API key, no account and no GPU |
| `{{RUNTIME}}` | Python 3.11 |
| `{{CLOUD_PLATFORMS}}` | Hugging Face Spaces, Streamlit Community Cloud, Render, Railway, Fly.io, Google Cloud Run, AWS Copilot, Azure Container Apps |
| `{{PACKAGE_NAME}}` | llm_twin |
| `{{APP_FRAMEWORK}}` | Streamlit, with a Flask webhook for the messaging channel |
| `{{AUTHOR_NAME}}` / `{{AUTHOR_EMAIL}}` | the author of the course |
| `{{FORBIDDEN_STRINGS}}` | the strings the brief rules out, kept out of this file as well |

## Using one prompt on its own

A stage does not have to run in order. The two prompts worth sending on
their own:

**04**, to answer the exercises in a single notebook you already have.
This is the prompt to reach for when the lesson work is the only thing left.

**10**, to check work that someone else wrote, or that you wrote in a
different session. It does not care how the repository got its shape.

## A note on the limits

These prompts are shaped by one repository. They encode what worked here
and what failed here, and they are specific about it: the evidence
discipline, the generated artefacts, the offline engine, the audit. A
different kind of project — a library, a service with a database, a
frontend-only product — would want a different chain, and prompt 13 is
where that rewrite starts.

A prompt is not a substitute for judgement. The gates are the part to keep:
each one is a question you can answer with a command, and a stage that
fails its gate should not be sent forward.
