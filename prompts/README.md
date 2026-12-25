# Prompts

A prompt library that produced this repository, written to be reused. Each
file is one prompt: when to use it, the placeholders to fill in, the prompt
itself, and the checks to run afterwards.

Start with [`../docs/prompt_playbook.md`](../docs/prompt_playbook.md) for the
order, the gates between stages and the notes on why each prompt is shaped
the way it is.

| Prompt | Use it for |
|---|---|
| [`00_master_brief.md`](00_master_brief.md) | turning a topic into a project with a definition of done |
| [`01_scaffold_repository.md`](01_scaffold_repository.md) | the repository, the identity, the conventions, the layout |
| [`02_intake_and_organise_sources.md`](02_intake_and_organise_sources.md) | bringing the raw material in, in course order, with a defect sweep |
| [`03_shared_package.md`](03_shared_package.md) | the package every notebook builds on, and its tests |
| [`04_complete_exercises.md`](04_complete_exercises.md) | answering every exercise, one notebook at a time, with the output checked |
| [`05_triage_defects.md`](05_triage_defects.md) | fixing the defects the source carried, at the source |
| [`06_build_the_applications.md`](06_build_the_applications.md) | the applications the last module produces, written by the notebook cells |
| [`07_deployment_matrix.md`](07_deployment_matrix.md) | the local options and the cloud platforms, from one image and one contract |
| [`08_ci_cd_pipeline.md`](08_ci_cd_pipeline.md) | the verification jobs and the deploy job |
| [`09_documentation_set.md`](09_documentation_set.md) | the README, the guides, the course map, the gallery |
| [`10_verification_loop.md`](10_verification_loop.md) | the one command that proves everything, and the evidence it writes |
| [`11_commit_and_push.md`](11_commit_push.md) | conventional commits, the identity, the credential hygiene, the read back |
| [`12_release_and_report.md`](12_release_and_report.md) | closing out, reconciling the task list, writing the handover |
| [`13_prompt_adaptor.md`](13_prompt_adaptor.md) | retargeting the whole library onto a different project |

## The shortest path

For a project of the same shape, three prompts carry most of the weight:

1. **00**, to agree what done means before anything is written.
2. **04**, once per notebook, which is where the actual work happens.
3. **10**, before every commit, which is what keeps the claims honest.

Everything else is the scaffolding that makes those three hold together.

## The rules that apply to every prompt

- Evidence over assertion. Nothing is claimed that was not executed.
- The output contract comes first: say what "done" means before the work.
- Smallest design that satisfies the lesson.
- One source of truth; generate the second copy, do not maintain it.
- Fix a defect at the source, and add the test that stops it coming back.
- Never write a credential into a file, a log or a commit.
