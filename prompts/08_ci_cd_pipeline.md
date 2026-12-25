# Prompt 08 — Build the CI/CD pipeline

**Use it when:** the deployment matrix exists and the work needs a pipeline
that keeps it honest.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{TEST_COMMAND}}` | the command that runs the tests |
| `{{NOTEBOOK_COMMAND}}` | the command that executes the notebooks |
| `{{AUDIT_COMMAND}}` | the command that scans the files |
| `{{DEPLOY_PLATFORM}}` | the platform the pipeline publishes to |
| `{{DEPLOY_COMMAND}}` | the command that publishes |

## The prompt

```text
Build the pipeline for {{PROJECT_NAME}}.

VERIFICATION JOBS, each one a separate job that fails on its own
- Tests: {{TEST_COMMAND}} must pass.
- Notebooks: {{NOTEBOOK_COMMAND}} must execute every notebook cleanly. A
  notebook that raises fails the job, even if the rest are fine.
- Audit: {{AUDIT_COMMAND}} must find nothing.
- Configuration: every deployment file must be present and must parse.

DEPLOY JOB
- Trigger it on the main branch, and let a person trigger it by hand.
- Read its credentials from the repository secrets, never from the code and
  never from a command line that ends up in a log.
- If the secrets are not set, the job says so and exits cleanly. A pipeline
  that fails for a reason the owner cannot fix trains people to ignore it.
- Publish with {{DEPLOY_COMMAND}} and report the address it published to.

RULES
- Pin the actions to a version, not to a branch.
- Set the permissions each job needs and no more.
- Cancel an in-flight run of the same branch when a new one starts.
- The pipeline must pass on a clean checkout with no manual preparation.

OUTPUT
The workflow files, then run the same commands locally and report the
result you saw.
```

## After running it

- [ ] Every job runs green on a clean checkout.
- [ ] A failing notebook fails the notebook job.
- [ ] The deploy job does nothing, cleanly, when its secrets are absent.
