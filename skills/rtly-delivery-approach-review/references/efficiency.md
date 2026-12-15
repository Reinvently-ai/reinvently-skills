# Does specification or batching save effort?

Test whether a shared planning and review cycle catches common edge cases and reduces repeated setup. Check whether larger reviews, waiting for a batch or repairing a shared error outweigh any savings. Report observed associations and plausible alternative explanations.

## Define comparable work

Before a trial, agree the scope, outcome IDs, acceptance standard, observation window and comparison groups. One independently acceptable user outcome is one unit, regardless of tests, commits or retries. For historical reviews recover these units from contemporaneous records. Flag reconstructed scope and avoid splitting successful work into extra units.

Group comparable work by size, risk and area. Within each group assign each outcome to one approach using direct evidence.

| Prior concrete acceptance criteria | Separate implementation and review | Planned batch |
|---|---|---|
| Confirmed absent | A · baseline | B · batching alone |
| Confirmed spec-driven | C · spec alone | D · spec and batching |

Use the [delivery evidence findings](history.md#issue-and-specification-review). Keep likely and prior-only cases out of the primary A–D comparison. With independent evidence of delivery mode, show a separate sensitivity analysis including likely cases. A batch needs at least two related outcomes deliberately planned for one implementation and review cycle. Record cycle ID and planned size. Bulk merges alone prove nothing about planning. Include concrete examples agreed in chat. Missing documents cannot establish absence. Record unknown spec or delivery mode separately, including their outcomes and effort. Distinguish deliberate absence of prior criteria from unknown timing. Neither implies poor engineering.

## Collect two linked records

1. **Outcome** — ID, group, approach, cycle, request date, dated criteria, first implementation, first review result, acceptance date, status at follow-up, correction dates and evidence, serious regressions, delivery target and linked sources.
2. **Effort** — cycle, outcome where attributable, activity, active person-minutes, source, prompt turns and model charges where available. Record currency and labour rates if known. Count a shared task once per contributor across the cycle. Deduplicate overlapping time logs and sessions. Do not multiply a shared cost by outcome count.

Use time records for human effort and linked agent sessions for prompt turns and charges. Count simultaneous work by different people separately. Report outcomes with time records, linked sessions, complete costs and known follow-up over planned outcomes per approach. Distinguish recorded zeros from missing data. Never use commit dates, message counts, session duration or gaps as recorded effort. The separate Git session estimate below models a team-wide scenario only. With transcripts alone report prompt counts and leave time savings unknown.

Assign each active minute once. Keep separate totals for planning and setup, writing or reviewing acceptance examples, initial implementation prompts, corrective prompts for missed requirements, prompts requesting new scope, other implementation, review, verification and repairs. Twenty minutes drafting criteria in chat belong entirely to specification. Split mixed activities only with evidence. Separate unattended agent runtime. If the total is reliable but the split is unknown, rate total effort and leave affected activity comparisons unknown.

## Git session estimate

Run the bundled Python 3 helper locally from the project checkout. Substitute the skill directory and the resolved exclusive start and inclusive end revisions. For calendar reviews pass the same UTC boundaries using --since YYYY-MM-DD and --until YYYY-MM-DD (exclusive end). Use a single tip instead of a range when filtering its entire history by date.

    python3 /path/to/rtly-delivery-approach-review/scripts/estimate_hours.py START..END

Use all reachable non-merge commits in scope, including merged branch work. Group by mailmap-normalised author email, then sort by author time. Exclude known automated authors. Add project-specific bot identities with repeated --exclude-author arguments locally. Retain humans who credit an AI co-author. Report missing identities, shallow history, shared accounts or rewritten dates when relevant.

For each author, start a session at the first commit and after each gap strictly greater than the threshold. Sum the elapsed span of each session plus one allowance for work before its first commit. A singleton contributes only its allowance. Divide pooled seconds by 3,600. Apply identical settings across periods and disclose truncated sessions at boundaries.

Label the result **Estimated team person-hours from Git (low confidence)**. Show all four gap/allowance scenarios in minutes (30/15, 60/30 central, 120/30, 120/60). The spread shows sensitivity to assumptions. Actual hours may lie outside it. Gaps may include waiting, unrelated work and unattended AI execution. Git misses planning, reviews and work without commits. If no eligible commits remain, report unknown.

Keep estimates separate from recorded totals. Never add them to partial logs, divide them across features, infer repair or AI runtime, or use them for the labour index, cost, ROI or exported person_minutes. Report AI runtime separately only from linked execution telemetry.

## Total team hours per feature

Link the records above to each feature ID, including work before the first commit. Use the same follow-up as the rework review (default 14 days after integration). Include earlier work across period boundaries and report later repairs separately. For unfinished features show hours to date and the cutoff. If the labour index uses an acceptance-based window, recalculate for that window and label both dates.

**Total person-hours** = (direct active team minutes + documented share of shared team minutes) / 60. Include planning, specification, prompting, implementation, unsuccessful attempts, review, testing and corrections. Sum across contributors before rounding. Exclude waiting and unattended runtime. Two reviewers working together for 30 minutes contribute one person-hour.

- Show corrective prompting, fixes, repeat review and retesting attributable to corrections as a subset of the total. If only the total is known, leave the correction split unknown.
- Use recorded allocations for shared setup, review and repairs. If no split is documented, show the shared hours once at batch level and each affected feature's known direct hours as a lower bound. Never assign the batch average as an observed feature total.
- Label partial records “at least X h” and state what is missing. With no recorded effort report “Unknown”. Use zero only when confirmed. Compare totals only across features with complete, comparable coverage.
- Reconcile feature hours plus unallocated effort to the deduplicated team time for the same scope and window. Report discrepancies before comparing approaches.

## Rate each approach within each comparable group

Use a common cutoff and follow-up horizon, default 14 days from first acceptance. Substitute the agreed horizon throughout. Verify the records cover the full window before treating silence as no known regression. Give each approach equivalent time to deliver and observe outcomes. Flag unfinished work, late acceptance and incomplete observation. Treat comparisons with immature cohorts as provisional. Do not count them as stable or declare a winner while follow-up could change it.

- S = independently accepted outcomes still accepted without a known unresolved regression at day 14. Count a corrected outcome once. Include repairs through the common horizon. Distinguish outcomes with unknown follow-up from confirmed failures.
- M = total active team minutes for the cohort, including setup, all activities above, failed attempts, abandoned work and unfinished work through the cutoff. Pool totals before division. Do not average individual rates or exclude unsuccessful effort.
- Rate = S / (M / 60). Index = 100 × approach rate / A rate. Require complete effort for the compared cohorts, positive recorded hours and a positive baseline rate. If hours are missing leave affected rates and indices unrated. For a zero or absent baseline give available raw rates only. With S = 0 and positive hours the rate is zero. Show total effort and mark measures per stable outcome undefined.
- For equal output, percentage hours saved = 100 × (1 − comparison hours / baseline hours). An index of 125 corresponds to 25% higher throughput and 20% fewer hours for equal output.

| Approach and size | Planned / accepted / stable | Failed / abandoned / unfinished / follow-up unknown | Independent cycles and batches | Total hours | Stable per hour | Index |
|---|---|---|---|---|---|---|

| Approach | Median request to acceptance | Corrected within horizon / fully followed accepted | Serious regressions | Missed targets / known targets | AI spend / accepted | Total cost / accepted |
|---|---|---|---|---|---|---|

Use elapsed calendar time including queues for lead time. State how many have both dates. Report serious regressions even if fixed. Use all cohort model charges and labour cost (each contributor's hours × applicable rate), including unsuccessful work. Divide by accepted outcomes, clearly distinguishing this denominator from stable outcomes. Mark missing inputs or zero denominators explicitly. Discuss trade-offs when faster delivery brings serious defects, higher costs or missed targets.

## Always compare specification, prompting and rework

Show pooled minutes per stable outcome side by side. Total prompt minutes sum initial implementation, corrective and new-scope prompts only. Exclude specification work even in chat. For turns show raw counts with session coverage. Report missing values explicitly.

| Measure | A | B | C | D |
|---|---|---|---|---|
| Specification minutes / S | | | | |
| Total prompt minutes / S | | | | |
| Corrective prompt minutes / S (included above) | | | | |
| Initial / corrective / new-scope turns | | | | |
| Other minutes / S by activity | | | | |
| Total minutes / S | | | | |
| First review accepted without correction / known first reviews | | | | |
| Prior criteria / all planned, with unknowns shown | | | | |
| Net minutes saved per stable outcome against A | | | | |

For each supported comparison, subtract the second approach's total minutes per stable outcome from the first's. Positive means saved. Compare A→C and B→D at matched batch sizes to isolate the observed spec difference. Compare C→D for batching with a spec, A→B for batching without one, and A→D for the combination. Compare D against **both** B and C before crediting the combination. Compare the A→C and B→D savings to see whether spec benefit changes with batching. If only two approaches exist, limit conclusions to that pair.

State separately whether prompting time fell, whether that saving covered additional specification time, and whether savings survived review, verification and repairs. Include lead time, defects and AI spend alongside the conclusion. A decline in minutes does not establish a decline in turns.

For a synthetic example, compare two levels of drafting effort. Minutes alone do not establish whether a concrete spec existed before coding. Moving from 5 spec + 40 prompting + 55 other minutes per stable outcome to 20 + 15 + 70 saves 25 prompting minutes. That covers the extra 15 spec minutes with 10 left. Total effort rises from 100 to 105, a net loss of five minutes.

## Prospective experiment

Rotate comparable groups of planned features across the four approaches, randomly assigning groups where practical. Preserve normal review and quality checks. Agree the acceptance standard for measuring outcomes without giving the no-prior-spec groups a new up-front specification. Retain planned assignments and disclose departures. Record both linked records above, including wait time separately from effort.

Collect several independent cycles per approach and several batches per batched approach. Show variation by cycle and repeat the comparison leaving out one batch at a time. Remove its outcomes and effort together and recompute pooled rates and indices. If a single batch determines the winner, report an inconclusive result. Revisit after the last cohort's follow-up closes.
