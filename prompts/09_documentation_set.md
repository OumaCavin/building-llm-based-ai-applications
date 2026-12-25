# Prompt 09 — Write the documentation set

**Use it when:** the work is done and the reader needs to find their way
around it.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{REPO_URL}}` | the address of the repository |
| `{{STACK}}` | the technologies used, one per line |
| `{{SCREENSHOT_DIR}}` | where the screenshots live |

## The prompt

```text
Write the documentation for {{PROJECT_NAME}}.

README
- Open with the title, the author, and what the reader gets.
- Put the technology banners at the very top, above the title: the stack,
  the licence, the pipeline status, the counts. They are the first thing a
  reader sees and they are the fastest summary of the project.
- Show the working applications with their real screenshots, with a line of
  explanation under each one. A screenshot of the running application beats
  a description of it.
- Keep a table of what is in the repository, one row per path, with the
  purpose in plain words.
- Show the design decision that shapes the project, and why it was made.
- Give the commands: run the notebooks, run the applications, deploy them,
  verify the whole thing.
- Link to the guides rather than repeating them.

GUIDES
- A deployment guide: the local options and the cloud options, with the
  secrets, the cost and the rollback for each.
- A course map: which lesson is answered by which notebook, and what the
  answer contains. Every lesson in the source appears.
- A screenshot gallery: each image, what it shows, and the command that
  refreshes it.
- The verification report is written by the verifier, not by hand.

RULES
- Every claim in a document must be supported by the verification run. If
  the run does not prove it, do not write it.
- A relative link must resolve. Check every one.
- No document describes a file that does not exist.
- Write for the person who is reading at two in the morning, alone.

OUTPUT
The file list with one line each on what it holds, then write them.
```

## After running it

- [ ] Every link resolves, checked by a script, not by eye.
- [ ] Every path named in the README exists.
- [ ] Every number in a document matches the verification report.
