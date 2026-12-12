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
| Things add up to 100% | prefer a stacked bar or a pie, with the part limits above; blocks or a waffle make a good second option | these are the forms most readers already know for shares |

## Colour
- Plain bars read best in one colour.
- Use different hues for different kinds, and light-to-dark shades for
  amounts, so the colour means what the reader expects.
- Pair colour with a label, so the chart still works without colour.
- Amounts with a real middle (zero, a target, an average) get a two-ended
  scale: one colour each side, pale at the middle. Other amounts get one
  colour from light to dark, because a rainbow has no order.
- Use calm colours for large fills and keep the strongest colour for the one
  thing to notice. Charts sit on a white or near-white card, or the host's
  dark one.

## Axes
- Start bars and filled areas at zero, because their length is the value.
- A line chart may crop its axis; mark the break.
- Two measures with different units over the same dates share one chart with
  two axes: the first measure on the left (primary) axis, the second on the
  right (secondary) axis. Colour each axis and its title like its series and
  print the figure on every mark, because where the two scales cross means
  nothing. Measures that share a unit share one axis.
- Write an axis title vertically at the far edge of its side, centred on the
  axis: the left title at the very left of the chart, reading bottom to top;
  the right title at the very right, reading top to bottom. Never a small flat label above the axis.
- Draw flat (2D).
- Up to about 10 gridlines; label round steps.
- Side-by-side charts share one scale so they can be compared.
- Keep time steps even. Tick on round dates (month starts), and print the
  year when the data spans more than one.

## Labels
- Label lines and slices directly; use a legend when labels will not fit.
- Keep text reading left to right; with long labels, turn the bars sideways.
- Sort bars by size, or keep the natural order (time, stages) when one exists.
- Round numbers: 23%, not 23.46%.
- One or two fonts; smallest text about 12 px.

## Easy to see
- Marks against the background: contrast about 3 to 1.
- Text: contrast about 4.5 to 1.
- Crowded dots: make them see-through and draw small ones on top of big
  ones, so none is hidden.
