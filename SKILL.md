---
name: rich-charts
description: Redraw a chart as a Before and two After options, or draw one from raw data as two options, shown as a picture. Runs only when typed as /rich-charts.
disable-model-invocation: true
license: MIT
author: Mahin Abrar
---

# Rich charts: pick the form, show real options, keep it readable

A chart is boring when its form says nothing about the data, and slow when
the form is clever but hard to read. The aim is **the richest form that
still reads in five seconds.** Everything below is guidance with its reason.
When a case is not covered, or a rule would make this chart worse, use your
judgment and say in one line what you did and why.

## 0. Settings: read them from the work

Take these from the request, the product or the file. Ask one short question
when a setting changes what you draw and cannot be found.

| Setting | Default | Where it comes from |
|---|---|---|
| Design system | the host's own | product tokens, an approved mockup, a brand file |
| Medium | product screen | screen, slide, report, chat. Slides and print have no hover, so everything must be visible |
| Motion | on, where it shows something | off for slides, print and under reduced-motion |
| Headline stating the finding | off | on when asked, or when sibling charts on the slide or report carry one |
| Meaning of colours | the host's | "good" and "bad" colours differ by product, so read them from the host |

## 1. Starting from raw data (no chart yet)

Given a data file or pasted rows: read the header, about 20 rows and the row
count, and use a script for sums, so the full file stays out of the chat.
Note each column's kind (time, category, number, stage, place) and anything
odd (blanks, mixed units, totals mixed in with rows). When the person gave
no question, name the one or two most useful questions the data can answer
and chart the first. One chart per question. There is no Before.

## 2. Name the job, then the shape

First find the chart's objective: what the reader decides or checks with
it. Read its title, the numbers beside it and the page around it (from
raw data, it is the question picked in step 1). Then
write one line: *"This chart lets the reader see ___."* Judge every option
against that objective. Then name the shape
of the data and look it up in `references/form-picker.md`. When several
rows fit, take the one that matches the job line.

When the host already draws this kind of chart (a funnel, a map, a trend),
open that chart and match its form and style, because the person has
already chosen how it should look.

When the data has no shape beyond bare categories and one measure (no time,
parts of a whole, stages, pairs of values, target or small count), one
focused bar chart is the best answer: draw it, say why, and skip the round.

## 3. Show the options

- **Before** is today's chart, redrawn as it looks now.
- **After A** and **After B** are the two new options. One is a richer form
  whenever the data has a shape; the other is a second richer form, or the
  plain form when the Before is not already plain. When only one good new
  form exists, show one After, because a weak second option wastes the
  person's time.
- From raw data there is no Before: show **Option A** and **Option B**, one of them plain
  (bars or a line), so the person can compare rich against simple. The plain
  option is still a picture: a bare table is an option only when the person
  asks for a table. Where the picker's plain form is a table, give its key
  column a small bar in each row.
- **Few words on the card.** A card carries a title, no subheading,
  axis titles and a key where the form has them, the figure on each mark (on a scatter, only the marked point) with a
  short name, and at most one marked point (the lowest, the
  highest or the odd one) of three words or fewer; a trend line's slope label does not count. No sentences, no
  findings, no worked-out percentages and no "read as" lines on the card.
  A fact that changes how the numbers are read goes in the option's note or
  the tooltip, in a few words; leave the rest out.
- **One chart per option.** When there is a breakdown or a trend per item,
  put it in the tooltip of the main chart: the total, then each part with
  its figure and change, or a small trend line. This keeps the card calm.
  On a slide or print, print the parts beside the chart instead.
  Style the tooltip from the theme it sits in: the theme's card surface,
  border and text colours (light in a light theme, dark in a dark theme),
  so it looks like part of the product. Draw the open tooltip beside the
  hovered mark and clear of printed numbers, so both stay visible.
  When the parts are subcategories the reader will want to compare, let
  the category open into its sub-rows on click (`form-picker.md`), because
  a tooltip shows one category at a time; in the picture, draw one row open.
  Use small charts side by side when the person asks to compare shapes.
- Use real marks, real or realistic numbers, the host's design system
  (with no host: section 5's colours on a plain white card) and
  the size of the card it will sit in (about 600 px wide when unknown),
  because people choose by seeing the real thing.
- Think through the hard cases (empty, one item, a tiny share next to a huge
  one, many categories) and fold extras into "Other" or "N more".
- **Show the options as one picture in the chat**, with a tooltip drawn open
  when it carries the breakdown. The HTML is a working file: screenshot it
  with a browser tool. When nothing here can render it, give the HTML file
  and two lines on each option, and say so.
- Name them Before, After A, After B (from raw data: Option A, Option B).
  Draw each chart the way the product
  would show it, with only its own title. **Below** each new option put a
  short note headed "Note:" with three parts and nothing else: "Best at
  ...", "Weak at ...", "Motion: ...". A fact moved off the card goes inside
  "Weak at", in a few words. What a colour or mark means goes
  inside the chart as a legend or label, because the chart must stand on
  its own and the note is only your comment.
  Give your pick (when there is a Before, it may win), and ask.

Go straight to the build when the person named the form, an approved design
fixes it, or step 2 ended at plain bars or one number. Steps 4 to 8 still
apply; when a named form breaks a limit, say so in one line and build it.
Run the round whenever the person asks for it.

## 4. Five-second check

A richer form earns its place when:

1. A new reader can say what it shows in about five seconds.
2. Key numbers are printed on or next to it, so no one has to judge areas.
3. Every series can be told apart and named.
4. It works without hover on a medium that has none.

When it misses one, fix it once. When it still misses, go with the plainer
option.

## 5. Colours tell segments apart

Where the colours come from, in this order:

1. **The design system has chart colour rules:** follow them.
2. **A design system without chart colour rules:** use its colours and pick
   the most distinct ones (for example brand colour against grey).
3. **No design system:** pick distinct colours yourself. A safe set that
   also works for colour-blind readers: blue `#0072B2`, orange `#E69F00`,
   green `#009E73`, pink `#CC79A7`, sky `#56B4E9`, red-orange `#D55E00`,
   grey `#5F5F5F` for "Other". Orange and sky are light on white,
   so give them a label or a darker outline.

Look for a design system first: a tokens or theme file, CSS variables, a
brand file, the colours of charts already on the page.

In every case, segments that mean different things should look clearly
different at a glance: a different hue, or a big light-dark gap. Check each
pair that touches, and each segment against the card. Parts inside one group
can be tints of the group's colour. A series keeps its colour on every
sibling chart, so the reader learns it once.

**Colour-blind check.** About 1 man in 12 sees red and green as near-alike.
Before showing the options, run the colours of each option through
`scripts/check_colours.py`, for example
`python scripts/check_colours.py "#D62728" "#2CA02C" --card "#FFFFFF"`. It tests every pair as seen with full vision and with the three
common kinds of colour blindness.

- **Your own colours fail:** change them until they pass.
- **The design system's colours fail:** keep them, because the design system
  wins. Say it once, inside the note's "Weak at" part, naming the pair ("green and red
  look alike to red-green colour-blind readers"), and add a second cue that
  needs no colour: a direct label, a different shape, a dash pattern or an
  icon.

## 6. Honesty

- Compare like with like: same unit, time base and scale. The one exception
  is two units on two axes, each axis coloured like its series.
- The chart and any number beside it agree.
- Show missing data as a gap or "No data", so it is not read as zero.
- Use percent for shares; with a base under 10, the count ("1 of 3") is clearer.
- On a tiny base, say "up from 3" rather than "+200%".
- Show every change with its sign and an arrow: a rise as a green up arrow
  with "+", a fall as a red down arrow with "-", no change in grey. First
  copy how the host already shows change (its arrows, colours and wording).
  When a rise is bad for the reader (cost, errors), keep the arrow's
  direction and swap the colours. The sign and arrow carry the meaning, so
  it still reads without colour.
- Give a known threshold a labelled line.
- The unit and the time window show on the chart through its own parts: the
  title, an axis title, the date labels or the figures ("$42k", "Jan"), so a
  figure is never read against the wrong base. Add a subheading only when
  one of them shows nowhere else on the card. When the data
  names no dates or no year, print what it does give, never invent one, and
  do not write that dates are missing.
- Show the whole period you have. When you show less, say why in the note.
- An average or a percent says how many it stands on ("of 240 orders"), in
  an axis title or the tooltip.
- A spike, a drop or a record may be the card's one marked point ("17%,
  lowest"); what caused it goes in the tooltip.
- Circles are sized by area, so a value twice as big covers twice the space.
- When one trend line covers several groups, check the groups one by one: if
  they move the other way, show them apart.
- For one value, print the number.

## 7. Motion shows something

Motion makes a chart feel alive when it follows the data: marks growing in
data order, a mark gliding to its new size when a filter changes, movement
along a path that means flow, a split that reveals what is inside. On a
screen, every new option has an entrance and a change motion: in the
round, one line in each option's note says what moves. Build the picked option's motion from
`references/motion-rules.md` (timings, order, easing, when to skip), and
draw motion frames or a live page when the person asks to see it, because
each extra frame is another chart to draw. The still state is complete on its own, and
under reduced-motion the chart shows its final state at once.

## 8. Trim, then build what was picked

Keep each label, gridline, border and caption only when it adds something
the mark does not already say. Let the chart fill its card. Long tables
become top ten plus "N more". The picked option is the spec: build the same
form, shades, spacing and motion.

## 9. Keep it cheap

- Do the round yourself; use a helper when the chart's code spans many files.
- Read the chart's own component and the colour token file.
- Draw the options as one plain HTML file with inline SVG or CSS.
- One render, one picture, one look. The host's default theme in the
  round; check its other theme and hover on the picked option.
- Reference files, each read only when needed, because each costs time:
  `form-picker.md` at step 2 unless the form is already fixed;
  `readability-rules.md` when an option goes past plain bars or a line;
  `motion-rules.md` when building motion for a screen;
  `chart-types.md` when the picker has no row; `template-sources.md` when
  the picked form is new to the host.
- Reply with the job line, the picture, the pick and one question.

## Code

Start from the host's chart library and its existing charts. For a form the
host has not drawn before, find its row in
`references/template-sources.md`, open its example when the web is
available (else build from the row's description), and redraw it in the
host's stack. Check
the licence before copying code, and ask before adding a library.
