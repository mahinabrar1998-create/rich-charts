# Richer forms and where to find working code

Checked 10 Dec 2026. Open ONE example for the form you picked, read how it
is built, and redraw it in the host's stack and colours. Do not paste code
whose licence is unclear, and do not add a library without asking.

## Richer forms worth offering

| Form | Fits | Fails when | Working example |
|---|---|---|---|
| Sankey / alluvial | flow between stages; moving dots along the bands on a product screen | many small crossing flows | react-graph-gallery.com/sankey-diagram |
| Parallel sets | 3+ category dimensions | over ~5 values per dimension | github.com/rawgraphs/rawgraphs-charts (src/alluvialdiagram) |
| Beeswarm | one measure, many points | thousands of points | nivo.rocks/swarmplot |
| Slope | two dates, many items | labels collide | vega.github.io/vega-lite/examples/line_slope.html |
| Bump | rank over time | over ~10 series | nivo.rocks/bump |
| Ridgeline | spread per group | few groups, small samples | react-graph-gallery.com/ridgeline |
| Calendar heatmap | daily values over months | exact values needed | nivo.rocks/calendar |
| Punch card | weekday x hour activity | sparse data | echarts.apache.org/examples/en/editor.html?c=scatter-punchCard |
| Streamgraph | many series, share over time | any single value matters | react-graph-gallery.com/streamchart |
| Waffle | part of whole, few parts | tiny shares, many parts | nivo.rocks/waffle |
| Unit / isotype | small counts | large numbers | vega.github.io/vega-lite/examples/isotype_bar_chart.html |
| Marimekko | two nested shares | thin unlabeled slices | nivo.rocks/marimekko |
| Bullet | actual vs target vs bands | no target | nivo.rocks/bullet |
| Connected dot | two values per item | values nearly equal | vega.github.io/vega-lite/examples/layer_ranged_dot.html |
| Lollipop | long ranked list | dense, similar values | react-graph-gallery.com/lollipop-plot |
| Diverging stacked bar | survey scales | no neutral midpoint | vega.github.io/vega-lite/examples/layer_likert.html |
| Horizon | many time series, little height | untrained reader | vega.github.io/vega-lite/examples/area_horizon.html |
| Sparkline table | many metrics, a trend each | comparing scale across rows | echarts.apache.org/examples/en/editor.html?c=matrix-sparkline |
| Tracker strip | status per period | continuous values | tremor.so/docs/visualizations/tracker |
| Bar-chart race | ranking changing through time | slide or print | echarts.apache.org/examples/en/editor.html?c=bar-race |
| Circle packing | hierarchy with sizes | precise comparison | react-graph-gallery.com/circular-packing |
| Radial tree | deep hierarchy | long labels | echarts.apache.org/examples/en/editor.html?c=tree-radial |
| Arc diagram | links along one ordered axis | dense networks | react-graph-gallery.com/arc-diagram |
| Dotted world map | a few places to point at | sizes must be compared | github.com/NTag/dotted-map |
| Bubble map / hex-bin map | count per place / thousands of points | circles pile up / few points | d3-graph-gallery.com/bubblemap.html |
| Shaded region map (choropleth) | a rate per region | raw counts | d3-graph-gallery.com/choropleth.html |
| Arc map | routes from -> to | many crossing routes | d3-graph-gallery.com/connectionmap.html |
| Chord | two-way links between up to ~8 groups | many groups | nivo.rocks/chord |
| Network | who links to whom | over ~50 nodes | d3-graph-gallery.com/network.html |
| Bars that open into sub-bars | category -> subcategory, one measure | no click; over 2 levels | table pattern: cloudscape.design/patterns/resource-management/view/table-with-expandable-rows; build the bars on TanStack Table sub-rows |
| Zoomable treemap | many nested parts | precise comparison | echarts.apache.org/examples/en/editor.html?c=treemap-drill-down |
| Icicle | 2-4 levels | very many leaves | nivo.rocks/icicle |
| Sunburst | 2-3 levels | outer ring labels get small | echarts.apache.org/examples/en/editor.html?c=sunburst-drink |
| Cohort triangle | retention by start period | few cohorts | build from a heatmap (nivo.rocks/heatmap) |
| Heat table | items x measures, numbers kept | mixed units on one tint scale | nivo.rocks/heatmap |
| Correlation matrix | measure x measure | lay readers | d3-graph-gallery.com/correlogram.html |
| Waterfall | steps to a net | many tiny steps | echarts.apache.org/examples/en/editor.html?c=bar-waterfall |
| Timeline bars (gantt) | tasks with start and end | over ~20 rows | echarts.apache.org/examples/en/editor.html?c=custom-gantt-flight |

## Code sources

| Source | Stack | Licence | Use for |
|---|---|---|---|
| shadcn charts (ui.shadcn.com/charts) | Recharts | MIT | plain forms, clean defaults |
| Tremor (tremor.so) | React + Recharts | Apache-2.0 | dashboard blocks: tracker, spark, bar list |
| visx gallery (airbnb.io/visx/gallery) | React + SVG | MIT | sankey, stream, chord, radial |
| RAWGraphs charts (github.com/rawgraphs/rawgraphs-charts) | D3 + SVG | Apache-2.0 | ~30 unusual forms, one file each |
| D3 Graph Gallery (d3-graph-gallery.com) | D3 | MIT | short snippets |
| nivo (nivo.rocks/components) | React + D3 | MIT | read the approach; it is its own library |
| Vega-Lite examples (vega.github.io/vega-lite/examples) | JSON specs | BSD-3 | the maths of rare forms |
| ECharts examples (echarts.apache.org/examples) | canvas | Apache-2.0 | ideas and motion; not for copying into SVG |
| dotted-map (github.com/NTag/dotted-map) | JS, returns SVG | MIT | dotted world map with pins |
| react-simple-maps (react-simple-maps.io) | React + d3-geo | MIT | region and bubble maps |
| d3-sankey (github.com/d3/d3-sankey) | D3 | BSD-3 | flow layout; add moving dots yourself |
| cal-heatmap (cal-heatmap.com) | JS + D3 | MIT | calendar heatmap |
| TanStack Table (tanstack.com/table) | headless, any framework | MIT | rows that open into sub-rows |
| React Graph Gallery (react-graph-gallery.com) | React + D3 | terms unclear | read and learn; do not paste |

Not sources: Flourish and Datawrapper (hosted tools, no code); Highcharts and
amCharts (likely paid; terms not checked).

## More form ideas

xeno.graphics (unusual forms) · datavizproject.com · datavizcatalogue.com ·
FT Visual Vocabulary · data-to-viz.com · chartmaker.visualisingdata.com ·
dataviz-inspiration.com (real projects).
