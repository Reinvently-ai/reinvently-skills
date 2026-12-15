# Reconstruct delivery history

## Fix the boundaries

- Identify the integration branch and release sequence from local refs and release records. Record the review cutoff, ref names, full hashes, dates, earliest available history and gaps. Check `git rev-parse --is-shallow-repository` and resolve each boundary with `git rev-parse --verify 'REF^{commit}'` using the actual ref. Flag shallow clones, rewritten history, imports, squash merges, missing tickets and uncertain ordering.
- Prefer adjacent releases on the same integration line. For releases B and C find their predecessor A and compare A..B with B..C (exclusive start, inclusive end). Otherwise use equal non-overlapping windows with similar work and an explicit timezone. If the predecessor is unavailable, disclose partial coverage. Avoid comparing a complete release with an incomplete one as a trend.
- Check ancestry. For divergent tips find `git merge-base --all LEFT RIGHT` and show BASE..LEFT and BASE..RIGHT separately. Disclose multiple or missing bases. Branch differences alone cannot establish change over time. Check the target for equivalent adopted content and evidence of actual use. Instructions on an unmerged branch establish a proposal only.
- Default to first-parent integration commits for the daily table. Inspect merged histories and original PR revisions separately for sequencing. Use committer dates in UTC unless another convention is requested. Explain author, commit, merge, release and acceptance dates when they differ. Prefer ancestry and dated revisions over ambiguous timestamps.

## Reconcile before interpreting

For each release range run the equivalent of these commands with resolved hashes.

```sh
TZ=UTC git log --first-parent --date=format-local:%Y-%m-%d --format='%H %cd' A..B
git rev-list --first-parent --count A..B
```

For calendar windows filter the full dated history by the same start-inclusive, end-exclusive boundaries. Independently filter the timestamped hashes from `git rev-list --first-parent --timestamp TIP` using epoch boundaries. Avoid early termination on out-of-order dates.

Group the first list by day, including zero days within the window, and check the first and last dates. Reconcile the sum and unique hashes against the independent count and inspect missing or repeated dates. Restore omitted days, including any dropped first week, before making claims. Disclose any unresolved discrepancy and withhold affected comparisons. Keep these counts independent of features and corrections.

## Choose changes before judging them

Build an inventory with stable ID, integration date, type (feature, incident, maintenance), area, size, risk, related refs and inclusion decision. Split unrelated work even within one merge. Group implementation, follow-ups, fixes and merges for the same change once. Assign it to first integration of the implementation, even if defective, on the target and link later repairs back to it. Track stages that cross windows. Keep integration, release and acceptance dates distinct.

Review all eligible changes when practical. Otherwise publish the dated inventory by type and period, exclusions with reasons and reviewed/eligible counts and percentages. Set the same sample cap per type per period before reading results. Sort by date then ID. For n eligible and k = min(cap, n), take zero-based positions floor((i + 0.5) × n / k) for i from 0 through k − 1. Skip empty strata. Compare like types, risk, area and size. Keep unknowns in the sample.

## Issue and specification review

Use authorised read-only sources within the [local evidence boundary](evidence.md). Do not require agent sessions. For each feature look for both source types.

- GitHub issues and PRs. Follow closing references, linked work items, branch numbers and review discussions. Search open and closed items by feature terms, including issues created before the reporting period. Check the actual body revision, dated comments, acceptance examples and checklist history. If an edited body lacks earlier revisions, date only the content you can establish. An issue creation date alone cannot date its current requirements. Report unavailable, incomplete or empty search results separately.
- Repository history. Search historic trees and file contents for specifications, requirements, stories, design decisions, API contracts and acceptance tests. Include renamed or deleted files and versions preceding the reporting window. Check the version reachable before the first implementation, including earlier work on topic branches. Separate broad architecture guidance, technical constraints, release notes and retrospective documentation from functional specifications.

Record the expected observable result, earliest substantiated revision, first implementation and evidence linking them. Compare each criterion with actual code, tests or review decisions. Keep the timing table below independent of the delivery assessment. A schema constraint alone is a technical check. Count it as functional intent only when an associated requirement explains the expected behaviour.

Assign one delivery evidence finding per feature.

| Finding | Minimum evidence |
|---|---|
| Confirmed spec-driven | Prior concrete functional criteria and direct evidence they directed implementation, such as a dated work instruction referencing the criteria followed by a matching change, or a documented implementation decision applying those criteria. |
| Likely spec-driven | Prior criteria with distinctive matching behaviour and a corroborating link such as a linked PR with corresponding acceptance tests. Direct evidence of direction is missing. |
| Prior criteria only | Relevant prior functional expectations exist but their use is unclear. |
| Confirmed no prior criteria | A contemporaneous record explicitly establishes that implementation began without agreed criteria. |
| Unresolved | Timing or relevance is uncertain, only technical constraints exist, or evidence appears alongside or after code. |

Show confirmed / all reviewed and separately (confirmed + likely) / all reviewed. Count each feature once across overlapping sources. Never infer a project-wide method from file presence, generic issue links or one example. A later spec can guide a subsequent stage without changing the original classification. Assess shared planning independently, even when a single issue lists several features.

## Build a trace for each change

Use `git show HASH:path`, parent diffs and path history alongside available issue edits, PR revisions, designs, review notes, agent sessions and CI logs. Record dates and immutable links or hash, path and line range. Paraphrase the concrete input, expected outcome and matching implementation. Date a requirement from the first revision containing that behaviour. Ticket creation, broad titles and today's text alone cannot backdate it.

Choose one timing category for the change's original defining behaviour. Identify that behaviour from the user-facing acceptance decision before judging timing. A supporting migration belongs to the same change unless independently acceptable. Record distinct later stages separately without inflating the denominator.

| Timing | Evidence required |
|---|---|
| Prior | A concrete example, requirement or failing acceptance test demonstrably predates matching implementation. Distinguish documented expectation from evidence of team agreement. |
| Together | First visible expectation and code share a commit or revision. Internal order remains open. |
| Later | First visible requirement follows code. Cite both revisions and allow for earlier private planning. |
| Unknown | Evidence is missing, contradictory, too broad or impossible to order. State which earlier version or record would clarify it. |

If a migration predates the spec, date that step separately from subsequent implementation guided by the spec. When a prototype or feedback shapes requirements, cite the evidence for exploration and date the later agreement and implementation. Both stages can occur within one feature. If mixed evidence cannot support a single timing classification, use Unknown and explain.

For verification match each expected behaviour to an assertion, review decision or manual check. Record check present, result, date and tested revision separately. Count verified only for a recorded pass or explicit confirmation covering the defining behaviour on the relevant revision. Generic acceptance alone cannot establish that all criteria were checked. If only one of two required bounds was tested, credit that example and mark the change partially verified. A test file, green unrelated job or merge alone cannot establish a pass. Preserve failures and later reruns.

## Confirm corrections

Treat likely fixes, reversions and repeated edits as leads. Compare actual code and test hunks against agreed behaviour and acceptance evidence. Check cherry-picks and backports even when release notes change. Compare patches restricted to relevant paths and confirm semantic equivalence before counting one correction across branches. Separate new scope, incident response and corrections to existing requirements.

For the Git workflow rating anchor follow-up at integration. When acceptance records exist, separately measure corrections after acceptance. For each anchor with complete follow-up (default 14 days), give confirmed distinct correction events / eligible changes and the share of changes with any correction. Establish coverage through the end of the window from the dated record export, source coverage or explicit confirmation. Silence after the last commit alone cannot establish follow-up. List unresolved classifications, missing dates and incomplete follow-up separately. Without an eligible denominator show confirmed events only. Commit gaps, counts and correction cycles cannot measure labour.

## Challenge the comparison

Repeat the comparison using only source types available in both periods and comparable work. Show how the conclusion changes. If earlier tickets are inaccessible, a higher share of prior examples in later tickets may reflect visibility. Look for earlier well-specified work and later exploration that challenge the verdict.
