# Motion rules: when this, do that

Motion earns its place when it helps the reader follow the data. Numbers
are guides from public design guides (Carbon, Nielsen Norman Group, D3,
WCAG, Heer and Robertson, holtzy/dataviz-skills). Rows marked "pick" have
no source; use judgment. The host's own motion tokens come first.

| When | Do | Because |
|---|---|---|
| Marks first appear | Grow or draw them in 200-400 ms, ease-out (fast start, soft stop), e.g. `cubic-bezier(0,0,0.38,0.9)` | Longer feels like waiting |
| Many marks appear | Stagger 10-20 ms per mark, in data order (time: left to right; ranked: biggest first); whole entrance within about 500 ms | The eye is led through the data; the cap stops the wait |
| Inside one chart | Axes and grid first, then marks, then labels and totals (pick) | Frame before content |
| A number sits beside the chart | Count it up in the same window as the marks (pick) | One rhythm |
| A page has several charts | Text and tables settle first, charts last | Stable things first |
| A filter or sort changes the data | Keep each mark tied to its item and glide it to its new size or place, 200-400 ms, `cubic-bezier(0.2,0,0.38,0.9)` | The reader follows the same item and need not re-read labels |
| Marks leave | Fade or shrink out a little faster than marks enter (about 200-250 ms) | Leaving needs less attention |
| The new data is unrelated (other measure, other set) | Cross-fade or cut | A glide would suggest a link that is not there |
| The chart form changes, or a drill-down | Stage it: move positions and axes first, then change shape; up to about 1 s for a one-off story moment, within 500 ms for daily use | Staged steps are easier to follow than everything at once |
| Hover | Colour change and tooltip fade in 80-150 ms; dim the other series over the same time; the tooltip follows the pointer with no lag | Feedback should feel instant |
| The motion is the data (flow along a path) | It can keep going, slowly; if it runs past 5 s give a pause control | WCAG 2.2.2 |
| Reduced-motion is on, print, or a repeat view of the same chart | Show the final state at once | WCAG 2.3.3; motion adds nothing there |
| More than a few hundred marks | Animate the group as one (fade or wipe), or draw on canvas | Per-mark motion slows down |
| Any motion | Move with transform and opacity; the still state is complete on its own | Smooth, and the chart works without motion |

Experts differ on the ceiling (500 ms for tools, about 1 s for story
charts) and on fixed timings versus springs. Follow the host.

## Showing motion in the option picture

A picture is still, so when the person asks to see the motion, show the
picked option's entrance as three small frames (start, middle, end) with one line saying what moves and how long.
