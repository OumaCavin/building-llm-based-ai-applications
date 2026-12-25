# Prompt 02 — Intake and organise the source material

**Use it when:** the raw material exists somewhere, and the lessons have to be
brought into the repository before any exercise can be answered.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{SOURCE_LOCATION}}` | where the raw material lives |
| `{{MODULE_COUNT}}` | how many modules the course is split into |
| `{{RAW_DIR}}` | where the untouched copies are kept |

## The prompt

```text
Bring the source material for {{PROJECT_NAME}} into the repository, in course
order, without changing what it says.

STEPS
1. Fetch every item in {{SOURCE_LOCATION}} into {{RAW_DIR}}, keeping the
   untouched copy. Never edit the raw copy.
2. Read each file and record, in a manifest: its title, its module, its
   lesson, and the exercises it contains.
3. Detect duplicates: the same content published twice under different
   names. Keep one copy, record which one you kept and why.
4. Place the notebooks into notebooks/<module>/ in course order, with a
   readable filename that carries the module and the lesson number.
5. For every notebook, list its exercises as a checklist, one line each,
   with the kind of exercise: code to write, a question to answer in
   writing, a file to produce, or a question to answer with the tool.

DEFECT SWEEP
While reading, record every defect you find in the source: a file that
does not parse, a regular expression that matches the wrong thing, a
contradiction between a cell and its own text, a documented behaviour the
code does not have. Do not fix them yet. Produce a list.

OUTPUT
- The manifest: module, lesson, notebook path, exercise checklist.
- The duplicate list, with the decision for each.
- The defect list, each with the file, the cell, what is wrong, and what the
  text says should happen.

Do not write an exercise answer yet. This step is about knowing exactly
what has to be answered.
```

## After running it

- [ ] Every source item is accounted for: placed, or listed as excluded with a reason.
- [ ] The exercise checklists total what the manifest claims.
- [ ] Each defect has a location, not just a description.
