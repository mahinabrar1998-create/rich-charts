# Form picker test set

`cases.json` holds 26 short data descriptions. Each has the chart form the
picker should land on. Two cases (25 and 26) are there to check that the
plain form wins when the data has no shape.

## How to run it

1. Start a fresh Claude Code session with this skill installed.
2. Give it this, with the cases pasted in:
   "Read SKILL.md and references/form-picker.md of the rich-charts skill.
   For each case, name the one richer chart form you would pick first (or
   the plain form when the skill says plain wins). Do not draw. Reply as
   lines of `id: form`."
3. A case passes when the answer names a form in its `expect` list.

The score says how often a fresh agent lands on the row the author meant.
The author wrote both the picker and the cases, so it is a check that the
picker is clear, not proof that the forms are the best ones.

Last results are in `results.md`.
