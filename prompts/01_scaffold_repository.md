# Prompt 01 — Scaffold the repository

**Use it when:** after the master brief is agreed and before any lesson work
starts.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{REPO_SLUG}}` | the repository name, lower case with dashes |
| `{{AUTHOR_NAME}}` / `{{AUTHOR_EMAIL}}` | the git identity for every commit |
| `{{LICENSE}}` | the licence, for example MIT |
| `{{PACKAGE_NAME}}` | the name of the shared package |
| `{{FORBIDDEN_STRINGS}}` | the strings that must not appear in any file |

## The prompt

```text
Create the repository for {{PROJECT_NAME}} and make it ready to receive the
lesson work.

REPOSITORY
- Name it {{REPO_SLUG}}, make it public, and set the default branch to main.
- Set the git identity globally and locally: user.name {{AUTHOR_NAME}} and
  user.email {{AUTHOR_EMAIL}}. Both, so the identity cannot drift between
  commits.
- Licence it under {{LICENSE}} with the copyright in the author's name.

LAYOUT
- {{PACKAGE_NAME}}/  the shared package, with an installable pyproject and
  a test suite beside it
- notebooks/  one folder per module, one notebook per lesson, and the
  plain-English editions where the course offers them
- apps/  the applications the final module builds
- deploy/  the deployment files and the per-platform guides
- docs/  the course map, the deployment guide, the screenshot gallery and
  the verification report
- tools/  the scripts that execute the notebooks and run the checks

RULES
- Conventional commits only: <type>(<scope>): <description>.
- Every commit is authored by {{AUTHOR_NAME}} <{{AUTHOR_EMAIL}}>.
- .gitignore blocks .env, keys, caches and build output, so a credential
  cannot be committed by accident.
- The README is written last. Leave a stub now; a README that describes
  files that do not exist yet is a lie.
- No file contains {{FORBIDDEN_STRINGS}} or non-English characters.

BEFORE YOU WRITE ANY FILE, REPLY WITH
The file tree you intend to create, one line per file with its purpose, and
the one command that proves the repository is healthy.
```

## After running it

- [ ] The repository exists, is public, and has the right default branch.
- [ ] `git config user.name` and `user.email` return the author identity.
- [ ] A clone of the empty scaffold passes a first test run.
