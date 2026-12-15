# Assessment criteria

## Test coverage

Start with the commands developers and CI actually use. Resolve wrappers, working directories, package filters and runner configuration. Record runtime and tool versions, selectors, coverage scope, exclusions, exit status and report location. Separate new runs from dated artefacts. Label partial runs, retries, flaky outcomes and collection errors.

- **Python**. Check pyproject.toml, pytest.ini, tox, nox and coverage configuration. For pytest, compare `python -m pytest --collect-only -q` with CI selectors. With pytest-cov available, an example run is `python -m pytest --cov=PACKAGE --cov-branch --cov-report=term-missing --cov-report=json` in the disposable copy. Substitute the actual source package and preserve project settings. Use covered and total statements and branches separately. A blended Cover column is unsuitable as a line rate. For unittest use the project's discovery roots and existing coverage wrapper.
- **JavaScript and TypeScript**. Inspect package.json scripts, workspaces, package manager and Jest, Vitest or node:test configuration. Follow the project's non-watch command. Examples with installed runners include `npm test -- --listTests` for Jest file discovery, `npm test -- --coverage --runInBand` for Jest and `vitest run --coverage` with an installed provider. For node:test preserve configured file patterns. Where supported, use `node --test --experimental-test-coverage --test-reporter=lcov` to inspect exact counts and named function hits. Check source maps, include globs and whether unloaded files count.
- **Other stacks**. Apply the same process to the native runner and reports. Keep independent suites separate. Deduplicate shared code and repeated matrix runs before combining counts. Never average percentages.

Inventory source files against the instrumentation scope. Report lines or statements, branches and functions separately with numerators and denominators where available. List zero-hit files and critical functions with direct counter evidence or wholly unexecuted executable bodies. Distinguish exclusions, empty files, absent instrumentation and files missing from a report from measured zero. Label reach inferred from body lines separately from measured function counters. A function definition executing at import proves little about its body.

Compare test files on disk, local discovery and the union of CI selections across triggers, matrices, shards and reusable jobs. Trace skips, ignored directories, markers, focused tests and path filters. Name omitted tests and the rule responsible. Distinguish scheduled-only from never selected. Claim CI execution only with run evidence. If a workflow is opaque, qualify the gap. Count passed, failed, skipped, excluded or deselected, errors and expected failures separately using runner semantics. Keep file counts separate from case counts.

## Test quality

For each sampled behaviour record its contract, real code exercised, dependencies replaced, level (unit, integration or end-to-end) and observable outcome. Check normal, boundary, invalid input, failure and recovery cases where relevant. Look for stale tests after a change and gaps between layers.

Ask which assertion would fail if the decision reversed, a write vanished or the wrong value returned. Distinguish reasoning from demonstrated failure in existing regression or mutation results. Flag assertions that only repeat a stub, accept any error, miss an awaited result or check success without checking state. Assess what mocks hide. Replacing the price calculation in its own test removes assurance even if the handler runs. Stubbing a remote payment provider can still exercise real pricing. Check other suites before declaring a gap.

For each gap specify setup, action, expected result and forbidden side effect at the cheapest level that exercises the real decision. Cite implementation and nearest test, plus search scope and terms for negative evidence. Say “not found in sampled tests” when discovery is incomplete.

## Access-control and data-protection testing

Map relevant operations to actors, resources and expected outcomes from documented rules and existing tests. Check each applicable boundary separately.

- Authentication covers anonymous, expired and valid sessions. Authorisation covers permitted and denied roles, including privileged administration.
- Compare own and other users' records, tenants and sites. Check list, detail, write, bulk and export operations where present.
- Look for assertions on the correct denial or error, unchanged state, absence of sensitive fields in responses and logs, and safe handling of permission lookup failures.
- Trace whether fixtures bypass middleware or replace the permission helper. Report allow, deny and isolation evidence independently. Mark inapplicable boundaries with a reason.

## Maintainability

Read existing lint, type, complexity, duplication and static analysis reports. Run safe check-only equivalents where available. Compare large files and complex functions with project conventions and peers. Prioritise repeated decisions that have diverged, coupling across components, inconsistent patterns, swallowed errors, unhelpful logging and debt in frequently changed code. Cite a concrete change cost or failure mode. Size alone is a lead.

## Dependencies

Compare declared ranges, resolved versions, runtime pins, framework versions and lockfiles per workspace. Check that CI uses the matching package manager and frozen installs where appropriate. Use dated local audit, update and support lifecycle evidence. Distinguish newer releases, end of support and existing security advisories. State affected scope and freshness. Without reliable evidence leave currency, support or advisory status unknown.

## CI/CD and engineering practices

Trace a change from trigger to build, test and deployment. Check which failures block progress, coverage thresholds and exclusions, lint and static gates, reproducible toolchains and artefacts, environment approvals and rollback guidance. Compare onboarding instructions with actual setup and test commands. Distinguish visible workflow configuration from observed runs and external branch or environment settings.

## Well-Architected review

Identify workload boundaries, hosting model and environments from architecture decisions, deployment manifests, infrastructure as code, runtime settings and runbooks. A client library alone does not establish the hosting provider. For each critical workflow trace entry point, compute, data stores, queues and external dependencies. Follow failure and recovery paths as well as normal operation.

Use the [AWS six pillars](https://docs.aws.amazon.com/wellarchitected/latest/sustainability-pillar/sustainability-pillar.html) for AWS and the [Azure five pillars](https://learn.microsoft.com/en-us/azure/well-architected/pillars) for Azure. For other or unclear hosting use all six as a provider-neutral checklist. Assess mixed environments separately. These links are background reading. The checks work offline.

| Pillar | What to check in available evidence |
|---|---|
| Operational excellence | Trace a failed request to logs, metrics, alerts, ownership and a recovery runbook. Check release and rollback verification. |
| Security | Review documented trust boundaries, workload identities, permission scope, secret references, data protection and audit evidence. Keep access-control test findings linked separately. |
| Reliability | Compare timeouts, retry limits, idempotency, failure isolation and restore evidence against availability and recovery objectives. Check whether a repeated operation can duplicate a write. |
| Performance efficiency | Compare query plans, pagination, queue limits, concurrency settings and load test results with demand and latency targets. |
| Cost optimisation | Check scaling limits, retention policies, idle resources, budgets and dated cost reports. Quantify savings only with usage and pricing evidence. |
| Sustainability (AWS and provider-neutral) | Check unnecessary transfers, redundant processing, idle capacity and data lifecycle against useful work delivered. Avoid inferring emissions from configuration. |

Use existing local validation results and safe project-native checks under the main execution rules. With the user's explicit approval and scoped access, supplement these with the read-only [Azure portal inspection](../SKILL.md#azure-portal-inspection). For approved resources, inspect relevant overview, configuration, service health, monitoring and cost summaries where available without opening sensitive data. Compare deployed settings with local declarations and note discrepancies. Never change infrastructure or generate load. Distinguish configuration and point-in-time health from measured operation and demonstrated recovery. Missing infrastructure files, portal access or telemetry leave the affected checks Unknown. For each material gap cite the relevant decision, describe its impact and recommend a verification step with any trade-off, such as availability versus cost.

Apply the ratings below per pillar and across the workload. Use Red for any Red, otherwise Amber for any Amber, otherwise Unknown if any applicable pillar is Unknown, otherwise Green. Count each finding once even when it affects multiple pillars. Limit conclusions to the evidence inspected and avoid claims of certification.

## Reporting areas

Use these questions to place the tests, code review and architecture findings under the ten report headings. Keep each finding in its most relevant area and link shared actions from other affected areas.

1. **Data protection and privacy.** What personal information is collected, shared or logged? What evidence covers permissions, minimisation, retention and use by outside providers?
2. **Data residency.** Where are records, backups, logs and requests stored or processed? Distinguish account region from actual processing routes.
3. **Clinical safety and classification.** Could a failure affect care decisions? Look for documented intended use, safety reviews, decisions by qualified people and tests of critical calculations. Explain when the app has no clinical use.
4. **AI governance.** Who approves each AI workflow? Check examples, quality thresholds, human review, fallback decisions, cost and outcomes.
5. **Cyber security.** Review access tests, dependency reports, credential management, incident exercises and independent assurance records.
6. **Infrastructure, ownership and IP.** Who controls the accounts, code and rights to use it? Check environment separation, supported tools, licensing records and maintainability risks.
7. **Deployment.** Can the team change the app safely? Include test coverage and quality, automated checks, build consistency, release approval and rollback evidence.
8. **Records integrity.** Can people rely on the right record, see who changed it and recover earlier versions? Include validation, isolation, audit history and deletion tests.
9. **Resilience and continuity.** How are failures detected? Review restoration exercises, agreed recovery targets, capacity, performance and the costs of resilience.
10. **Technology leadership.** Who owns decisions, costs and unresolved risks? Check whether another person can operate the service, how decisions are tracked and how leaders review progress.

Use the priority rules below for each area. A Green rating requires evidence for applicable questions beyond the repository when the conclusion depends on actual operations or management decisions. Report test and architecture ratings as supporting evidence, outside the ten-area totals. Compare earlier reports only where the underlying checks match.

## Priorities and ratings

Assign one primary category per finding and cross-reference related effects. Use the highest applicable priority.

- **P0** requires direct evidence of ongoing severe harm or an imminent critical release failure. A test gap alone never qualifies.
- **P1** covers material risk to a critical workflow, such as an unprotected high-impact decision or a broken required suite.
- **P2** covers bounded regression exposure or recurring maintenance cost.
- **P3** covers minor improvements with limited impact.

Confidence is high for direct reproducible evidence, medium for corroborated static inference and low for tentative leads. Keep uncorroborated leads in limitations. Effort is small for a local change, medium for coordinated changes within a component and large for cross-system work or migration.

Rate each in-scope category across components using this order. Show component differences and missing evidence alongside the rating.

1. 🔴 Red when a supported P0 or P1 remains open.
2. 🟠 Amber when a supported P2 remains open.
3. ⚪ Unknown when evidence cannot establish the category's core checks, including unassessed critical components.
4. 🟢 Green when the core checks above have positive evidence across the relevant scope and at most P3 remains.

For coverage require a representative run or matching report and known measurement scope for Green. For quality and permissions require meaningful assertions on critical paths. For other categories require evidence for applicable checks above. Mark excluded categories out of scope. Do not calculate an aggregate score.
