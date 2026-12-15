# Application health check — [application and date]

Replace brackets with evidence. Use Unknown for unavailable values and give the reason. Use zero only when established. Keep headings and metric names stable across runs.

## What matters most

[In two or three sentences, name what works, the most important risk to people using the app and the first action to take. Say what you could not check. If there is a comparable earlier report, explain the most important change.]

| What we checked | Status | What we found |
|---|---|---|
| 1. Data protection and privacy | | |
| 2. Data residency | | |
| 3. Clinical safety and classification | | |
| 4. AI governance | | |
| 5. Cyber security | | |
| 6. Infrastructure, ownership and IP | | |
| 7. Deployment | | |
| 8. Records integrity | | |
| 9. Resilience and continuity | | |
| 10. Technology leadership | | |

[Give one short, concrete finding in each row. Explain any Unknown in that row. Use plain Red, Amber, Green or Unknown in the status column. Explain that red means serious risk, amber needs attention, green has supporting evidence and unknown means there is too little evidence to judge.]

## Improvement plan

[Put the most important action first. Say who benefits and how the team will know it worked. Use everyday language. Include the finding ID at the end so readers can look up the evidence. Omit empty groups.]

- **Do first** [urgent work]
- **Do next** [important improvements to plan soon]
- **Plan ahead** [larger changes]
- **Quick wins** [small actions that help, without lowering their urgency]

## Review by area

Use the ten headings below in order. Under **each** heading include the following five bullets. Give one plain-English conclusion first. Keep the same action numbers across areas. If an area does not apply, explain why. If evidence is missing, state what to request next.

- **What we know and what we couldn’t check** [evidence, limits and effect on people]
- **How the evidence lines up** [finding IDs and sources: repository, test run, Azure portal or records supplied; say whether each supports, partly supports or is missing for this area]
- **Actions and priorities** [action IDs, priorities and next steps]
- **Who is responsible** [accountable role and delivery support, or unconfirmed]
- **How we’ll know it’s done** [specific test, decision or record required]
- **What remains open** [additional proposals, dependencies or exclusions]

### 1. Data protection and privacy

### 2. Data residency

### 3. Clinical safety and classification

### 4. AI governance

### 5. Cyber security

### 6. Infrastructure, ownership and IP

### 7. Deployment

### 8. Records integrity

### 9. Resilience and continuity

### 10. Technology leadership

## How the evidence maps to the ten areas

Show which sources support each area. Use Yes, Partial, No or Not applicable in the source columns and give finding IDs. Say what evidence would move each area forward.

| Area | Repository and tests | Azure portal | Records or people | Missing evidence |
|---|---|---|---|---|

## Supporting evidence

Keep the following technical tables and findings as supporting detail. Reference the relevant area numbers on each finding, with one primary area. Omit empty tables.

## What changed since the last review?

[Describe what improved, what got worse and what remains uncertain. For a first review, say what the team can compare next time.]

| Component and metric | Previous | Current | Change | Basis |
|---|---|---|---|---|

Use the requested baseline or latest earlier matching report. Compare like suites, metric definitions, instrumentation, selectors, exclusions and rating rules. Show denominator changes. Subtract previous from current using percentage points for rates and signed differences for counts. Mark missing or incompatible pairs Unknown with a reason. Compare open, new and resolved IDs separately. Unreviewed items remain unverified. Without a baseline state that this run establishes one.

## What the tests showed

[Start with the tasks a user performs. Explain which mistakes the tests would catch and which checks are missing. Distinguish checks available on a developer’s machine from those that run automatically before release.]

| Task | What the test checks | What happened | Runs automatically? |
|---|---|---|---|

## Code coverage risk

[Explain where untested code puts users at risk, starting with the most important tasks. Separate measured reach from inferred reach and name what could not be measured. Rank by what the code does for users, not by percentage alone.]

| Component and what it does for users | Measured reach | Code the tests never reach | Risk if it fails | Areas affected | Finding IDs |
|---|---|---|---|---|---|

## How the engineering evidence maps to the ten areas

Cover coverage, test quality, access-control tests, maintainability, dependencies and CI/CD. Use High, Medium or Low confidence and give the reason.

| Check | Result | Areas it informs | Finding IDs | Confidence and limits |
|---|---|---|---|---|

## How the app runs and recovers

[Explain how the team would notice a problem, protect information, restore service, keep the app responsive and control costs and resource use. Give one row per applicable Well-Architected pillar per workload. Use everyday labels and state what the settings promise versus what actually happened. Mark this section out of scope for unrelated focused reviews. In the evidence column say whether each point comes from repository files, the Azure portal inspection or a document supplied, and whether it was observed, declared or inferred. Say plainly if the portal could not be opened, and why.]

| Area | Status | What we know | Evidence and source | Ten areas it informs | What to check next |
|---|---|---|---|---|---|

## Findings and evidence

### [Stable ID] — [short description]

- **Priority and area** [P0–P3, main area and any related areas]
- **Observation** [what was established, with any inference labelled]
- **Evidence** [repository-relative path:line or range, relevant test/config lines, run ID and search scope, or sanitised Azure portal view, resource type and inspection date]
- **Impact** [who or what is affected and how]
- **Recommendation** [specific change and how to verify it]
- **Effort and confidence** [small/medium/large, high/medium/low with reason]

Repeat per finding in priority order. Preserve IDs for the same component and behaviour across runs.

## Technical details

**Review scope** [repository, revision, local changes, date, mode, components, exclusions, previous report date and revision, architecture framework and environment; for an approved Azure portal inspection, record the sanitised scope, views checked, date and access limitations]

| Run ID and component | Suite | Passed | Failed | Skipped | Excluded | Other outcomes |
|---|---|---|---|---|---|---|

| Run ID and source scope | Lines or statements | Branches | Functions | Files the tests never reached | Key functions the tests never reached |
|---|---|---|---|---|---|

[Give counts and rates with units. List affected paths and symbols. For each run ID give date, revision, directory, exact sanitised command, versions, filters, exit status and artefact or relevant output. Include blocked checks and existing reports with provenance.]

| Behaviour and source | Test and level | Outcome asserted | Real decision exercised? | CI selection |
|---|---|---|---|---|

## Optional checks

[Record catalogue availability and any useful candidates. Include pinned link, added check, approval decision, steps actually used and related evidence IDs. Include pending approval questions with scope and risks. Identify changes in method that affect comparisons.]

## What we couldn’t check

[List components surveyed versus deeply reviewed, missing tools, stale evidence, uncertainties and the smallest next check for each material unknown.]
