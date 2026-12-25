# Prompt 12 — Release and write the report

**Use it when:** everything is pushed and the work has to be handed over.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{REPO_URL}}` | the address of the repository |
| `{{REPORT_PATH}}` | where the final answer is written |

## The prompt

```text
Close out {{PROJECT_NAME}} and write the handover.

BEFORE THE REPORT
- Run the verification command one last time, on the pushed state.
- Read the remote back: the commit list, the tree, the default branch, the
  licence and the visibility.
- Reconcile the task list with what actually happened. Every item is
  complete, pending or cancelled. Nothing is left in progress that is
  finished, and nothing is marked complete that is not.
- List what was not verified, and why: anything that needed an account, a
  credential, a network or a tool that is not installed here.

THE REPORT
- Open with the outcome: where the work lives and what it contains.
- Give the state of the repository: public or private, the branch, the
  licence, the commit count, and the identity every commit carries.
- Give the coverage: what each module contributed, as a table.
- Give the design decisions and the reason for each.
- Give the corrections: the defects in the source material, what was wrong,
  and what was done about it.
- Give the evidence: what ran, what passed, and where the numbers came
  from.
- Give the caveats honestly. A report that claims a container image was
  built when it was not is worse than no report.
- Give the references: the repository, the guides, the evidence.

RULES
- Every number in the report is read from a run, not from memory.
- Write the report to {{REPORT_PATH}}, then read it back in full and check
  it against what actually happened.
- Where the report and the evidence disagree, the evidence is right.
```

## After running it

- [ ] The report agrees with the verification run, line by line.
- [ ] Every unverified claim is named as unverified.
- [ ] The task list matches the real state.
