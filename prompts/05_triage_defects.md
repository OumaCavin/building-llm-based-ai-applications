# Prompt 05 — Triage the defects the source carried

**Use it when:** the exercises are done and the defects found during the work
need to be fixed at the source rather than worked around.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{DEFECT_LIST}}` | the defects collected during intake and during the exercise work |

## The prompt

```text
Fix the defects that the source material for {{PROJECT_NAME}} carried.

FOR EACH DEFECT
- Find the root cause. A defect in a lesson is usually in the code the
  lesson hands over, and the fix belongs there, not in the exercise answer.
- Fix it in the place that is the source of truth. If a notebook cell
  writes an application file, the fix goes in the cell, and re-running the
  notebook regenerates the fixed file. If the file is checked in as well,
  regenerate it rather than editing it by hand.
- Say what the defect was, why it was wrong, and what the fix is.
- Add a test when the defect could come back. A test that fails before the
  fix and passes after it is the proof.

COMMON SHAPES
- A file that does not parse: usually a nested quoting problem in the
  lesson. Fix the quoting.
- A pattern that matches the wrong thing: a character class that allows a
  literal separator, an alternation that tries the shorter match first, a
  lookbehind that is missing so a match inside a longer string survives.
- An extraction that grabs the space before the digits instead of the
  digits.
- A payload that is lowercased before it is decoded.
- An import that happens before the check for the thing it imports, so a
  reader without a key is told the library could not be installed rather
  than where to get a key.
- An unsafe evaluation of a value that could come from a model.

OUTPUT
- A table: defect, location, cause, fix, regression test.
- Then re-run everything that could be affected, and report what you saw.
```

## After running it

- [ ] Every defect has a fix at the source of truth, not a workaround.
- [ ] Every fix that could regress has a test.
- [ ] The affected notebooks and applications were re-run, and the outputs
      committed.
