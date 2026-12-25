# Prompt 11 — Commit and push

**Use it when:** a piece of work is finished and verified.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{AUTHOR_NAME}}` / `{{AUTHOR_EMAIL}}` | the git identity |
| `{{REMOTE_URL}}` | the remote, with the credential held outside the repository |

## The prompt

```text
Commit the work and push it.

COMMITS
- One commit per coherent change. A commit that carries a notebook, its
  outputs, the code it generated and the guide that documents it is a good
  commit. A commit that carries four unrelated things is not.
- Conventional format: <type>(<scope>): <description>. The scope names
  the area: the exercises, the deployment, the pipeline, the documentation.
- The description says what changed, not that something changed.
- Every commit is authored by {{AUTHOR_NAME}} <{{AUTHOR_EMAIL}}>. Set it on
  the command as well as in the configuration, so a commit cannot pick up
  the machine's default identity.
- Never amend a commit that has been pushed. Add a new one.

PUSHING
- Set the remote to {{REMOTE_URL}}.
- The credential lives in the remote URL or in the environment. It is never
  written into a file, never printed, and never committed.
- Redact the credential from every command output before you show it.

RULES
- Run the verification command first. If it fails, do not commit.
- Commit the outputs of the notebooks you re-ran. An unexecuted notebook
  is a promise, not a result.
- Do not commit a file the verification run cannot account for.

AFTER PUSHING
- Read the remote back: the commit count, the tree, the default branch, the
  licence, and the public or private flag.
- Report what you read back, not what you expected.
```

## After running it

- [ ] Every commit has the right author and a conventional subject.
- [ ] The remote holds every commit, read back and confirmed.
- [ ] No credential appears in any output.
