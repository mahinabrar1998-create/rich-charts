# Readability rules: "when this, do that"

Each rule says what to do and why. The numbers are common limits from public
style guides (UK Government Analysis Function, Urban Institute, Datawrapper,
data-to-viz, IBM Carbon, WCAG) and from the skill's author. They are guides:
a host design system with its own numbers comes first, and a chart that
reads well past a number is fine. Say so in one line.

## When there are many things to show

| When | Do this | Why |
|---|---|---|
| More than about 4 colours are needed | keep the top few and fold the rest into "Other" | past 4-7 colours, readers stop matching colour to name |
| A stacked bar has more than about 4 layers | top 3 + "Other"; the full list goes in the tooltip | thin layers cannot be compared or labelled |
| A pie or donut has more than about 5 slices | fold into "Other", or move to a stacked bar | small slices look alike |
| A cluster has more than about 4 bars | try another form (dot pairs for 2 values per item) | the eye loses which bar belongs to which group |
| There are more than about 4 trend lines | show one bar chart of the items (latest value or total), and put each item's trend line in its tooltip. Other good forms: stacked columns when the lines add up to a total; a time grid (rows = items, colour = value); a start-vs-end slope chart | every item stays readable and its trend is one hover away |
| Things add up to 100% | prefer a stacked bar or a pie, with the part limits above; blocks or a waffle make a good second option | these are the forms most readers already know for shares |
| A list is long | top ten plus "N more" | the reader wants the leaders first |

## Colour
- Plain bars read best in one colour.
- Keep the same thing in the same colour on every chart.
- Use different hues for different kinds, and light-to-dark shades for
  amounts, so the colour means what the reader expects.
- Pair colour with a label, so the chart still works without colour.

## Axes
- Start bars and filled areas at zero, because their length is the value.
- A line chart may crop its axis; mark the break.
- Give each measure its own chart; share one chart for two scales when asked.
- Draw flat (2D).
- Up to about 10 gridlines; label round steps.
- Side-by-side charts share one scale so they can be compared.
- Keep time steps even, and leave a gap where data is missing.

## Labels
- Label lines and slices directly; use a legend when labels will not fit.
- Keep text reading left to right; with long labels, turn the bars sideways.
- Sort bars by size, or keep the natural order (time, stages) when one exists.
- Round numbers: 23%, not 23.46%.
- One or two fonts; smallest text about 12 px.

## Easy to see
- Marks against the background: contrast about 3 to 1.
- Text: contrast about 4.5 to 1.
