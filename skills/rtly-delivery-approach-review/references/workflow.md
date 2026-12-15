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
| Time to integrate | Median elapsed time from the earliest attributable implementation commit to integration on the target for changes integrated in the period. Use committer timestamps and consistent boundaries. Exclude hidden starts and rewritten or reversed times. For a single event use zero elapsed time only when independent evidence confirms the start coincided with integration. Otherwise mark it unknown. Report eligible / total. This measures visible elapsed time only. |
| Correction exposure | Among reviewed changes with a full 14 days of observable target history after integration, count those with at least one confirmed corrective change within that interval, once each. Show numerator, denominator, ambiguous cases and immature changes. Follow corrections across period boundaries. Distinguish new scope and deduplicate backports as in the history guide. This Git measure is separate from post-acceptance corrections. |
| Verification | Show matching checks present and confirmed passes separately over reviewed changes. Compare only like evidence sources. Zero recorded passes with missing results means verification is unknown. Report failures separately. Use this to challenge a speed improvement that could mask reduced assurance. |
| Release flow | Where reliable, compare release intervals and median elapsed time from integration to first containing release. Report unreleased work separately. Check ancestry and release records before assigning a release. |

If follow-up is incomplete, report the newest period's throughput and integration time separately and mark stability provisional. If ambiguity could reverse the comparison, show the range with ambiguous cases included and excluded. Preserve a true zero. Use Unknown for missing evidence.

## Measure implementation and follow-up

Group features by first integration of the implementation, even if defective. Follow each on the target branch for a fixed window (default 14 days after integration), even across reporting boundaries. Use the same window in every period and update the report headings if it changes. Keep incomplete follow-up and ambiguous corrections out of affected denominators and show their counts. Report Unknown for an empty denominator. Assess specification timing independently of follow-up.

### Rework ratio and code churn

Use original implementation lines as a Git proxy for the amount of code affected. Keep the same file and whitespace rules across periods. For each feature identify the production lines added or replaced by its initial implementation, using the feature diff against its pre-change base. Count the new side of a replacement. Exclude generated and vendored files, lockfiles, tests, documentation and formatting-only changes. Report which features have traceable lines.

Trace those lines through successive target-branch diffs, including intermediate edits later reverted. Use zero-context hunks and rename detection, for example `git diff -U0 -M PARENT COMMIT -- PATH`, and check moved blocks manually. Track original line identities through replacements. Exclude pure moves. A final snapshot or raw deletion total cannot identify which original lines changed.

- **Rework ratio** = distinct original lines rewritten or removed to correct confirmed deviations from agreed behaviour / original implementation lines tracked.
- **Code churn** = distinct original lines rewritten or removed for any substantive reason / the same original lines. Include changed requirements and refactoring here even when neither is corrective.

Pool counts before division. Count a line at most once per metric even if corrected repeatedly. On identical coverage rework cannot exceed churn. A fix adding only a missing guard can increase correction counts without touching an original line. Report it explicitly. If lineage or attribution is unreliable, mark the affected ratio Unknown or report a clearly bounded subset with its coverage. Neither ratio measures person-hours.

### Feature outcomes

- **First-pass success** = eligible features with no confirmed corrective follow-up / all eligible features. Require full observable follow-up and resolved classification. This complements correction exposure for the same features. Report recorded first-review acceptance separately when available.
- **Iteration count** = one initial implementation cycle plus distinct confirmed correction cycles per feature. Group commits addressing one feedback item in one attempt. Count a renewed attempt after a failed check or a separate corrective round again. Exclude scope additions, merges and duplicate backports. Show the median and range across eligible features, including those with just one cycle.
- **Time to stability** = elapsed calendar time from the first attributable implementation to the last confirmed correction integrated within the window. Report the median and range for corrected features with known starts. Show features with no correction separately as “no correction observed”, outside the median. Hidden starts, unresolved defects or uncertain ordering leave stability unknown. State that later defects can still emerge.
- **Specification timing** = count and share of reviewed features with concrete prior requirements. Show together, later and unknown alongside prior using the same denominator and historical revisions from the history guide. Compare follow-up by timing category where work is comparable. Avoid claiming causation.

## Primary assessment — repeated work per feature

Use one independently acceptable feature as the unit. For each corrective round cite the original behaviour, evidence it was wrong, what changed and the revision that addressed it. A correction restores an established expectation. Count a retry of an already implemented rule after a failed test or review. Exclude the first implementation of planned work, exploration, cleanup and changes in requirements. Keep suspected corrections separate. Observed repetition alone cannot establish that it was avoidable.

1. **Before integration** trace implementation attempts and review feedback in preserved branch commits, PR revisions and test results. Use the same correction-cycle grouping rule as for follow-up. A squash with no earlier revisions hides this stage.
2. **After integration** count corrective rounds through the fixed follow-up window. Assign a round to the stage where the corrective attempt first appeared. Deduplicate merges, backports and attempts spanning both stages. Keep the six supporting measures anchored at integration so their time series remain comparable.
3. **Per feature** show the two counts and their sum only when both stages are observable. Report known counts as lower bounds when evidence is partial. One change fixing three features counts once for each affected feature and once as a shared event. Flag it so the feature counts are never presented as independent repair efforts.
4. **Per comparable group** divide the sum of feature correction cycles by eligible features, including zeros. Show the distribution (zero, one, two or more), share affected, range and examples of costly repeats. Compare full delivery where possible. If earlier work is hidden, compare post-integration corrections for both groups and limit the verdict to that stage. Never turn missing history into zero or infer hours from cycle counts.

## Does specification-first batching reduce repeated work?

Use the A–D groups defined in [efficiency.md](efficiency.md#define-comparable-work) without requiring time records. For C and D require confirmed spec-driven implementation under the [issue and specification review](history.md#issue-and-specification-review). For D require evidence that both concrete criteria and a deliberate shared delivery plan preceded implementation. Use dated revisions or supplied records that explicitly establish the order. Check that each feature had a relevant example before implementation. A common release, a large PR or simultaneous documentation cannot establish either condition. Report mixed batches and missing planning evidence separately.

- Match by area, scope, risk, period and visibility of revisions. Use the same follow-up window and feature definitions. Check differences in testing, review intensity, merge strategy and team composition. More recorded review fixes can reflect better detection.
- Compare D with C (what batching adds to prior specs), B (what prior specs add to similarly sized batches) and A (combined approach versus neither). For each available pair report comparator cycles per feature minus D cycles per feature. Positive means fewer cycles in D. Show percentage reduction only for a positive comparator. Compare A→C with B→D to see whether the observed spec benefit changes with batching.
- Show batch sizes and variation across independent delivery cycles. Remove one batch at a time, dropping all its features and corrections together, and recalculate. If one batch drives the result, follow-up differs materially or a workflow change hides earlier work, call the result inconclusive. Avoid treating multiple features from one batch as independent replications.
- State **less**, **similar**, **more**, **mixed** or **inconclusive** rework for each supported comparison. Limit conclusions to observed pairs. Credit the combination over either practice alone only if both comparisons support it across independent batches. Check whether a shared misunderstanding spread to several features or whether corrections simply moved earlier. Give evidence for a plausible mechanism and avoid causal claims.

## Rate the rework trend

Use the first period as Baseline. Compare each subsequent period with its predecessor and the latest with the earliest. Fewer confirmed correction cycles per comparable feature indicates Improving, more indicates Declining and unchanged indicates Stable. State any agreed tolerances. Use Mixed for opposing trends across comparable groups or a drop in rounds accompanied by materially broader repairs or worse stability. Use Inconclusive if visibility, mix or one exceptional feature could explain the difference. Describe throughput and quality trade-offs separately. Faster integration alone cannot improve the rework rating.

Use high confidence for repeated consistent comparisons with good coverage, medium for one well-supported comparison and low for sparse or conflicting evidence. Distinguish a single period change from a sustained trend. Avoid aggregate scores and individual rankings.

## Find improvements

Rank repeated friction by affected changes / reviewed changes, consequences and strength of evidence. Separate observed facts from possible explanations. Use linked examples to propose a small intervention at the responsible stage. For example, repeated corrections to the same boundary rule might justify one regression example before merge. A long integration-to-release interval with quick merges calls for examining release cadence first. If a stage is invisible, propose the smallest way to record it. Avoid claiming time savings from Git alone.
