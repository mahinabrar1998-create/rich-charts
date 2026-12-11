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
  <img alt="Before. After A. After B. You pick." src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=22&duration=2600&pause=900&color=8A8A8A&center=true&vCenter=true&width=640&height=40&lines=Show+it+a+dull+chart.;Get+a+Before+and+two+After+options.;Pick+one.+It+builds+it.">
</p>

## What it does

You point Claude Code at a dull chart, or at raw data. It shows you a **Before**
and two **After** options as a picture. You pick one. It builds it.

Here, twelve grey bars become one flow that shows who signs up.

<p align="center">
  <img src="assets/before-after.svg" alt="Before: twelve grouped bars of visits by source and page. After: a flow diagram from source to page to result, with every number printed" width="100%">
</p>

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

## More than bars

It picks the chart form from the shape of your data. Four of the forms it can draw (the numbers are made-up examples):

<p align="center">
  <img src="assets/forms.svg" alt="Four complete example charts: a dotted map of customers by city, a heat map of visits by day and hour, a cohort triangle of who stays, and rows that open into sub-rows" width="100%">
</p>

| It keeps charts | How |
|---|---|
| **Readable** | about four colours at most, small parts folded into "Other", numbers printed on the chart |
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

## Thanks

Badges by [Shields.io](https://github.com/badges/shields). Typing line by
[readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg).
Map dots by [dotted-map](https://github.com/NTag/dotted-map).
The pictures are plain SVG files in `assets/`.

## Licence

MIT. See [`LICENSE`](LICENSE).
