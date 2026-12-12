<p align="center">
  <img src="assets/hero.svg" alt="rich-charts: dull charts in, rich readable charts out" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-111111?style=flat-square&labelColor=555555"></a>
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude%20Code-skill-111111?style=flat-square&labelColor=555555">
  <img alt="Install in one line" src="https://img.shields.io/badge/install-one%20line-111111?style=flat-square&labelColor=555555">
  <a href="https://github.com/mahinabrar1998-create/rich-charts/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/mahinabrar1998-create/rich-charts?style=flat-square&color=111111&labelColor=555555"></a>
</p>

<p align="center">
  <img alt="Show it a dull chart or raw data. See real options. Pick one. It builds it." src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=22&duration=2600&pause=900&color=8A8A8A&center=true&vCenter=true&width=640&height=40&lines=Show+it+a+dull+chart%2C+or+raw+data.;See+real+options%2C+drawn+as+a+picture.;Pick+one.+It+builds+it.">
</p>

## What it does

You point Claude Code at a dull chart, or at raw data. It draws real options
and shows them as a picture. You pick one. It builds it.

Here, twelve grey bars become one flow that shows who signs up.

<p align="center">
  <img src="assets/before-after.svg" alt="Before: twelve grouped bars of visits by source and page. After: a flow diagram from source to page to result, with every number printed" width="100%">
</p>

## Install

As a plugin, inside Claude Code (version 2.1.275 or later):

```
/plugin install rich-charts --marketplace mahinabrar1998-create/rich-charts
```

Installed this way, the command is `/rich-charts:rich-charts`.

Or as a plain skill, where the command is `/rich-charts`. Use one way, not both.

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

## More than bars

It picks the chart form from the shape of your data. Four of the forms it can draw (the numbers are made-up examples):

<p align="center">
  <img src="assets/forms.svg" alt="Four complete example charts: a dotted map of customers by city, a heat map of visits by day and hour, a cohort triangle of who stays, and rows that open into sub-rows" width="100%">
</p>

| It keeps charts | How |
|---|---|
| **Readable** | a few clearly different colours, small parts folded into "Other", numbers printed on the chart |
| **Yours** | follows your own design system when you have one |
| **Honest** | rises and falls shown with a sign and an arrow, missing data shown as a gap |
| **Alive** | short motion that follows the data, off when the reader asks for less motion |

<details>
<summary><b>What is inside</b></summary>

| File | What it holds |
|---|---|
| `SKILL.md` | the steps |
| `references/form-picker.md` | which chart fits which data shape |
| `references/readability-rules.md` | limits that keep a chart readable |
| `references/motion-rules.md` | how charts should move |
| `references/chart-types.md`, `references/template-sources.md` | more chart forms and free code sources |

</details>

<details>
<summary><b>Update</b></summary>

```bash
git -C ~/.claude/skills/rich-charts pull
```

</details>

## Gallery

Forms it can draw, in the colours it uses when your product has none of its own (the numbers are made-up examples):

<p align="center">
  <img src="assets/gallery-1.png" alt="Rank lines, slope chart, unit squares, diverging bars, dot pairs and bullet bars" width="100%">
  <img src="assets/gallery-2.png" alt="Waterfall, heat table, treemap, scatter, timeline bars and dot swarm" width="100%">
  <img src="assets/gallery-3.png" alt="Calendar heat map, chord, sunburst and correlation matrix" width="100%">
  <img src="assets/gallery-4.png" alt="Banded funnel and bubble map" width="100%">
  <img src="assets/gallery-5.png" alt="Bars and line in two bands, a Venn of two groups, and a scatter with a trend line" width="100%">
</p>

## Colour-blind check

About 1 man in 12 sees red and green as near-alike. The skill runs every option's colours through a small script that tests each pair as seen with full vision and with the three common kinds of colour blindness. When your design system's own colours fail, it keeps them, tells you which pair, and adds a label, shape or dash so the chart still reads.

Run it yourself (Python 3, nothing to install):

```bash
python scripts/check_colours.py "#D62728" "#2CA02C" --card "#FFFFFF"
```

## Tests

`evals/cases.json` holds 29 short data descriptions, each with the chart form the picker should land on. See [`evals/README.md`](evals/README.md).

## Licence

MIT. See [`LICENSE`](LICENSE).
