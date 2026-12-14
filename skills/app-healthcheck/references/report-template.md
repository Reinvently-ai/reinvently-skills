# Application health check — [application and date]

Replace brackets with evidence. Use Unknown for unavailable values and give the reason. Use zero only when established. Keep headings and metric names stable across runs.

**Scope** [repository, revision, dirty state, mode, components, exclusions, previous report date and revision]

## Executive summary

[Lead with the highest impact, confidence in critical tests, first action and any reliable trend.]

| Category | Status | Key finding and evidence ID |
|---|---|---|
| Test coverage | | |
| Test quality | | |
| Access-control testing | | |
| Maintainability | | |
| Dependencies | | |
| CI/CD | | |
| Well-Architected | | |

## Well-Architected review

[State workload, environment, framework and critical paths traced. Include one row per applicable pillar per workload. Distinguish declared settings from observed operation. For focused reviews outside architecture, mark this section out of scope.]

| Workload and pillar | Status | Evidence and finding IDs | Unknowns and next verification |
|---|---|---|---|

## Measured results

| Run ID and component | Suite | Passed | Failed | Skipped | Excluded | Other outcomes |
|---|---|---|---|---|---|---|

| Run ID and source scope | Lines or statements | Branches | Functions | Zero-hit files | Critical functions with no hits |
|---|---|---|---|---|---|

[Give counts and rates with units. List affected paths and symbols. For each run ID give date, revision, directory, exact sanitised command, versions, filters, exit status and artefact or relevant output. Include blocked checks and existing reports with provenance.]

## Observed findings

[Summarise local versus CI selection and critical behaviours reviewed, including positive evidence.]

| Behaviour and source | Test and level | Outcome asserted | Real decision exercised? | CI selection |
|---|---|---|---|---|

### [Stable ID] — [short description]

- **Priority and category** [P0–P3, category]
- **Observation** [what was established, with any inference labelled]
- **Evidence** [repository-relative path:line or range, relevant test/config lines, run ID and search scope]
- **Impact** [who or what is affected and how]
- **Recommendation** [specific change and how to verify it]
- **Effort and confidence** [small/medium/large, high/medium/low with reason]

Repeat per finding in priority order. Preserve IDs for the same component and behaviour across runs.

## Prioritised improvement plan

Group by finding ID. Include a verifiable completion condition and any dependencies. Use “None identified” for empty groups.

1. **Immediate priorities** [contain P0 and urgent P1 risks]
2. **Next sprint** [remaining P1 and highest-value P2]
3. **Longer-term improvements** [structural work and remaining backlog]
4. **Quick wins** [cross-reference small actions without lowering urgency]

## Historical comparison

| Component and metric | Previous | Current | Change | Basis |
|---|---|---|---|---|

Use the requested baseline or latest earlier matching report. Compare like suites, metric definitions, instrumentation, selectors, exclusions and rating rules. Show denominator changes. Subtract previous from current using percentage points for rates and signed differences for counts. Mark missing or incompatible pairs Unknown with a reason. Compare open, new and resolved IDs separately. Unreviewed items remain unverified. Without a baseline state that this run establishes one.

## External skills

[Record catalogue availability and any useful candidates. Include pinned link, added check, approval decision, steps actually used and related evidence IDs. Include pending approval questions with scope and risks. Identify changes in method that affect comparisons.]

## Limits and next checks

[List components surveyed versus deeply reviewed, missing tools, stale evidence, uncertainties and the smallest next check for each material unknown.]
