# Workflow and ratings from Git

## Reconstruct the actual path

Use the project's own history as the baseline. Honour requested dates. Otherwise prefer three or more adjacent comparable releases where available, or three equal windows (default four weeks each) ending at a reliable cutoff. Use two periods for a shorter history. With only one, give a baseline and improvements without claiming a trend. Show recent incomplete work separately. For correction comparisons allow the same follow-up after each window, even when that means ending the last mature window earlier.

1. Inspect first-parent history for integration events, tags, direct changes, merges, reverts and release cadence. For a merge M inspect `git log M^1..M^2` and `git diff M^1 M` to distinguish branch work from the integrated result. Inspect additional parents separately. A single-parent commit alone cannot distinguish a squash from direct development.
2. Trace representative features, maintenance and incidents through the stages visible in this project. Look for proposal or issue, first implementation, tests, review, integration, release and follow-up. Compare routine work with exceptions such as hotfixes. Count how many reviewed changes followed each path. Check whether changes to CI, branching or release practices coincide with changes in results.
3. For each change record its ID, type, area, approximate scope, first visible implementation hash and date, integration hash and date, matching checks, first containing release if established, later repairs and unknowns. Keep acceptance and deployment separate. A release tag alone cannot establish production rollout.
4. Inspect outliers and repeated paths in diffs. For example, check whether a long release interval reflects a scheduled release train, whether repeated file edits correct an agreed rule, or whether parallel branches repeatedly resolve the same conflict. Do not label elapsed gaps as review delays without review timestamps. Include evidence that contradicts the suspected cause.
5. Check whether throughput growth is concentrated on a release day, reflects more days with integrations, or coincides with a change in project scope or team capacity. Compare weekday and weekend patterns when relevant. A day with commits does not establish a day of labour.

## Measure every period

Use the same integration line, units, coverage and grouping rules throughout. Show each metric by comparable work type and report counts including unknowns. Compare medians alongside the spread and slowest examples when useful.

| Signal | Calculation and interpretation |
|---|---|
| Throughput | Count independently reviewable changes first integrated in the period, divided by elapsed calendar days × 7. Use the full grouped inventory, even if detailed tracing is sampled. If enumeration is incomplete, leave throughput unknown. Never substitute commits, lines or PR counts. |
| Time to integrate | Median elapsed time from the earliest attributable implementation commit to integration on the target for changes integrated in the period. Use committer timestamps and consistent boundaries. Exclude hidden starts, rewritten or reversed times and single events with no separate start. Report eligible / total. This measures visible elapsed time only. |
| Correction exposure | Among reviewed changes with a full 14 days of observable target history after integration, count those with at least one confirmed corrective change within that interval, once each. Show numerator, denominator, ambiguous cases and immature changes. Follow corrections across period boundaries. Distinguish new scope and deduplicate backports as in the history guide. This Git measure is separate from post-acceptance corrections. |
| Verification | Show matching checks present and confirmed passes separately over reviewed changes. Compare only like evidence sources. Zero recorded passes with missing results means verification is unknown. Report failures separately. Use this to challenge a speed improvement that could mask reduced assurance. |
| Release flow | Where reliable, compare release intervals and median elapsed time from integration to first containing release. Report unreleased work separately. Check ancestry and release records before assigning a release. |

If follow-up is incomplete, report the newest period's throughput and integration time separately and mark stability provisional. If ambiguity could reverse the comparison, show the range with ambiguous cases included and excluded. Preserve a true zero. Use Unknown for missing evidence.

## Rate the direction of workflow efficiency

Give the first period **Baseline**. For each later period compare like work with its predecessor, then check the earliest against the latest. Report changes per week, elapsed time deltas and percentage-point changes in correction share. Higher throughput, shorter integration time and fewer corrected changes are favourable. Use any agreed materiality thresholds consistently. Otherwise show exact differences and check whether one change or outlier drives them.

- **Improving** — throughput rises or integration time falls without deterioration in the other measured signal or correction exposure. Fewer corrections with steady measured flow also qualifies.
- **Declining** — the reverse pattern, with at least one worsening signal and no offsetting improvement.
- **Mixed** — signals trade off, comparable work types move in opposite directions, or faster flow coincides with evidenced deterioration in verification or release outcomes. Say what was gained and lost.
- **Stable** — comparable flow and correction measures are unchanged within the stated tolerances.
- **Inconclusive** — no comparable throughput or integration metric, no usable correction comparison, or differences in source access, changed merge strategy, work mix or one exceptional change could explain the apparent direction. Still rate individual observable signals and identify the missing evidence.

Apply the evidence limits first. One comparable flow measure plus correction exposure can support a qualified rating when the other flow measure is hidden. Never treat unobserved corrections as zero. Use high confidence for repeated consistent comparisons with good coverage, medium for one well-supported comparison and low for sparse or conflicting evidence. Distinguish a single period change from a sustained trend. Avoid aggregate scores, universal benchmarks and individual rankings.

## Find improvements

Rank repeated friction by affected changes / reviewed changes, consequences and strength of evidence. Separate observed facts from possible explanations. Use linked examples to propose a small intervention at the responsible stage. For example, repeated corrections to the same boundary rule might justify one regression example before merge. A long integration-to-release interval with quick merges calls for examining release cadence first. If a stage is invisible, propose the smallest way to record it. Avoid claiming time savings from Git alone.
