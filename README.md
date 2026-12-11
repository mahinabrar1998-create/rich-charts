# rich-charts

A Claude Code skill that redraws a dull chart, or draws one from raw data,
as a **Before** and two **After** options, shown as a picture. You pick one,
then it builds it.

It follows your own design system when you have one, keeps charts readable
(few colours, small parts folded into "Other", details in tooltips), and adds
motion that follows the data.

## Install

Mac or Linux:

```bash
git clone https://github.com/mahinabrar1998-create/rich-charts ~/.claude/skills/rich-charts
```

Windows (PowerShell):

```powershell
git clone https://github.com/mahinabrar1998-create/rich-charts "$HOME\.claude\skills\rich-charts"
```

For one project only, clone into `.claude/skills/rich-charts` inside that project.

## Use

Start a new Claude Code session and type:

```
/rich-charts redraw the sales chart
/rich-charts draw a chart from data/visits.csv
```

It runs only when you type the command.

## Update

```bash
git -C ~/.claude/skills/rich-charts pull
```

## What is inside

| File | What it holds |
|---|---|
| `SKILL.md` | the steps |
| `references/form-picker.md` | which chart fits which data shape |
| `references/readability-rules.md` | limits that keep a chart readable |
| `references/motion-rules.md` | how charts should move |
| `references/chart-types.md`, `references/template-sources.md` | more chart forms and free code sources |

## Licence

MIT. See `LICENSE`.
