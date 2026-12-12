# Form picker: shape of the data -> options to render

Use after writing the job line. The new options come from "Richer"; from
raw data, or when the Before is not plain, one option is the "Plain" form. "Richer loses when" is the early
exit.

| Shape of the data | Richer forms | Plain form | Richer loses when |
|---|---|---|---|
| Stages with drop-off (all -> some -> fewer) | banded funnel (see below) | step bars with % kept | fewer than 3 stages; stages are not subsets |
| Stages that end in a split (e.g. the last stage broken into ranks) | banded funnel with a stacked last band; flow whose last column is the split | step bars plus one stacked bar for the split | the split has more than ~4 parts |
| Parts of a whole (adds up to 100%) | stacked bar or pie/donut, top parts + Other, numbers printed; a tooltip or second row for nested parts | one stacked bar + legend | n/a: these are the preferred forms. Blocks sized by share (treemap) only as a second option when there are many nested parts |
| Parts of a whole over time | stacked columns, top 3 + Other, totals on top | lines, at most 4 | more than 4 layers after folding |
| Change over time, 1-2 series | line or area with change figure; small multiples on one shared scale | line | series on different units (use the two-units row: one chart, two axes) |
| Rank changing over time | bump chart; slope chart for two dates | sorted bars for the latest date, with the change in rank beside each | more than ~10 lines |
| Many series over time (more than about 4 lines) | one bar chart of the items with each trend line in its tooltip; stacked columns top 3 + Other; time grid (rows = items, colour = value); slope chart for start vs end | top 3 lines + one "Other" line | the person needs every line visible at once (then small charts on one shared scale) |
| Activity by day and hour | grid heatmap, busiest cell marked | bars by hour | sparse data: most cells empty |
| A small count out of a total ("1 of 64") | unit dots or squares | one number with context | total above a few hundred |
| Gap between two values per item | diverging bars from a centre; dot pair joined by a line | paired bars | reader must compare sizes, not gaps |
| Value against a target or limit | bar with threshold line; bullet bar | number with "of target" | no real target exists |
| Speed or duration compared | bars that grow at their real relative speed, with limit line | bars with limit line | static medium |
| Two measures, many items | scatter with the one oddest point named; when the two move together add one straight best-fit (least-squares) trend line with its slope as one short label beside it ("+6 points per 10 hours"); the number of items goes in an axis title, and an odd item that shifts the line a lot goes in the note | bars of the average in 3 or 4 groups of equal count, with the count in each group | fewer than ~8 items |
| Two measures with different units over the same dates (e.g. revenue in $ and margin in %) | bars + line on one chart with two axes: bars on the left (primary) axis, the line on the right (secondary) axis, each axis and its vertical title coloured like its series, the two scales set so the line runs above the bar tops and does not cut through them, the figure printed on every bar and point, a key naming both, the highest or lowest point that matters to the job marked and labelled | bars for the first measure with the second printed under each bar | both measures share a unit (then one chart, one scale) |
| Overlap between 2 or 3 groups (who is in both) | Venn: circle area follows each group's total and the overlap follows its count, both circles in pale see-through tints with a darker outline so the overlap looks like the two tints mixed and never a third strong colour (run the colour check on the outlines, not the tints), the count printed in every region with a one or two word name, each group named with its total outside its circle, and no other words on the card (when the data does not say whether a total includes the overlap, say how you read it in the note) | one split bar on one scale: the first group's span and the second group's span drawn in the same two pale tints so they overlap in the middle, the count in each of the three parts, each group named with its total beside its span; no bar gets a highlight colour | 4 or more groups (then bars per combination) |
| A few places to point at (offices, markets, sources) | dotted world map, drawn to the map standard below | bars by place | the places must be compared by size: use bars |
| A count per place | bubble map (circle area = count), drawn to the map standard below; hex-bin map for thousands of points | bars by place, with drill-down | 2-3 places hold nearly everything; circles pile up in one area |
| A rate per region (%, per person) | shaded region map (choropleth), one colour light to dark, drawn to the map standard below; tile-grid map when small regions matter as much as big ones | sorted bars by region | the number is a raw count: big regions will look more important than they are |
| Sources -> stages -> outcomes (who feeds what, e.g. traffic source -> page -> sign-up) | flow diagram (sankey) with numbers on the bands; dots moving along the bands on a product screen, because the motion is the flow | stacked bar per stage | more than ~4 bands per column after folding into Other; print or slides (draw it still) |
| Links between groups, both ways | chord diagram (up to ~6 groups, the group in focus coloured and its ribbons labelled with their figures, the rest pale grey, each group named with its total outside the ring); network of nodes when the links themselves are the finding | sorted bars of the strongest pairs | the reader needs exact figures, or there are many groups |
| Categories with subcategories, one measure | bars per category that open into their sub-bars on click (see below); as second options when there are many nested parts: zoomable treemap, icicle, sunburst (2 levels, at most ~8 outer slices, each label outside its slice with a figure, the total in the centre) | bars per category, sub-parts in the tooltip | no click on the medium (draw the important row open); open rows nested past 2 levels |
| A year of daily values | calendar heatmap (weeks across, weekdays down) at the full width of its card, cells about 12 px or more (split the year into two rows of six months when the card is narrow), month names on top, a Less-More key, the busiest day marked and named | line by week | exact values matter: print the top days beside it |
| Groups followed over time (cohorts, retention) | cohort triangle: rows = start period, columns = age, colour = % kept, the % printed in each cell | one line per cohort, top 3 | fewer than ~4 cohorts |
| Items scored on several measures | heat table: a table whose cells are tinted by value, numbers kept; one tint scale per column when units differ | sorted bars of the main measure, the others printed beside each bar | the tint adds nothing the sort does not already show |
| How measures move together | correlation matrix, half the square shown, the figure in every cell, one colour for moving together and one for moving apart with a key, the strongest pair outlined | sorted bars of the strongest pairs | a lay reader, or more than ~12 measures |
| Spread of many values | dot swarm (beeswarm: each dot one item); one swarm row per group for several groups | histogram; box per group | fewer than ~20 values: list them |
| Steps that add up to a net (start, ups, downs, end) | waterfall: up and down steps in the host's rise and fall colours (green and red when it has none), each step labelled with its signed figure, totals as full bars | bars for each step with a total bar | many tiny steps: fold them into Other |
| Tasks with a start and an end | timeline bars (gantt), today marked | bars of each task's length, sorted by start | more than ~20 rows: group them |
| Bare categories, one measure | none needed | focused bars, one colour, sorted | n/a |
| One value | none | big number with change | n/a |

## Categories that open into subcategories

- When a row has children, put one small arrow left of its label and turn
  it on open, because one toggle per row is what readers expect.
- When a row opens, indent the children under it and keep the parent's
  bar and total in place, because the parent is what its parts are read
  against.
- Draw the child bars on the parent's scale, as tints of its colour, so
  parts stay comparable and clearly belong to it.
- Animate the opening as a drill-down (`motion-rules.md`): the rows below
  move down, then the child bars grow, so the eye follows one step at a
  time.
- When a parent has many children, show the first few and an "N more"
  row; past about two levels, open a detail view, because deep nesting
  is hard to read.
- Sort each level inside its parent, so opening a row does not reshuffle
  the list.
- Keyboard: Right opens, Left closes. On slides or print, draw the
  important row already open, because rows that open must also work
  without a mouse.

The question-to-family method comes from the FT Visual Vocabulary and
data-to-viz.com. When a shape is not in this table, read `chart-types.md`.

## Funnels are stacked bands

With no host funnel to match, draw the funnel as centred bands stacked top
to bottom, one per stage. Each band narrows from its own stage's width to
the next stage's width. Ease the widths (square root) so a small step still
shows as a shape; this is honest because every count is printed. Beside
each band print the stage name, the count in large type, a chip with the
% that went on, and the number that stopped. Under the funnel print one
overall figure (for example "3.1% of visits became customers"). Shade the
bands in steps of one colour. Keep ribbon flows for the sources -> stages
-> outcomes shape, because on a simple funnel the last ribbons get too thin
to read.

## Maps use real land shapes

When a form needs a map, build the land from real map data (the `dotted-map`
package, or Natural Earth shapes through `react-simple-maps`; see
`template-sources.md`) and place each point from its latitude and longitude,
because land drawn by hand comes out as blobs and the reader stops trusting
the chart. When map data is not already in the host and cannot be loaded,
draw the plain form (bars by place), say why, and ask
before adding a map package, because a wrong map is worse than no map.

## One look for every map

Every map, dotted or not, is drawn the same way, so the places stand out
and the land stays in the background:

- **Quiet land.** A dotted map draws land as small dots on a straight
  square grid, in a soft tint that still shows clearly on the card. A region map draws flat pale
  shapes. No borders, frame, grid lines or sea colour.
- **Solid circles.** Each place is one filled circle in the strongest
  colour, its area following the count. No see-through fill, no ring, no
  centre dot. Draw the biggest first and give each a thin edge in the card
  colour, so circles that touch stay apart.
- **The number goes inside.** Print the figure in the circle when it fits,
  with the place name in bold beside it. When the circle is too small,
  print name and figure together beside it.
- **Name only the top few.** About three to five places get words. The
  rest are plain small dots, never smaller than can be seen. The full list
  goes in a tooltip or a table under the map.
- **No size key.** The printed figures do that job.
- **Full width.** The map spans the card from edge to edge.

A shaded region map keeps the quiet land, the one colour, the top regions
named with their figures, and adds only a short Low-High key.
