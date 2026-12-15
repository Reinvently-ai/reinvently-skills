# Reinvently skills

Agent skills published alongside [Reinvently](https://reinvently.co.uk) research. Each one is short enough to read in full before you install it. Please do.

| Skill | What it does | Write-up |
|---|---|---|
| [rtly-app-healthcheck](skills/rtly-app-healthcheck/SKILL.md) | Shows what could go wrong for users, whether your checks would catch it and what to fix first. | [Assessment criteria](skills/rtly-app-healthcheck/references/assessment-criteria.md) |
| [rtly-delivery-approach-review](skills/rtly-delivery-approach-review/SKILL.md) | Traces repeated work per feature and checks whether specification-first batching appears to reduce it. | [Workflow ratings](skills/rtly-delivery-approach-review/references/workflow.md) |
| [rtly-vet-agent-skill](skills/rtly-vet-agent-skill/SKILL.md) | Reviews a third-party agent skill for security risks before you install it. Read-only: it never runs the skill under review. | [How to vet an AI agent skill before you install it](https://reinvently.co.uk/blog/how-to-vet-ai-agent-skill/) |

## Install

Clone the repository and review the entire folder of the skill you want. Record the commit you reviewed.

```bash
git clone --depth 1 https://github.com/Reinvently-ai/reinvently-skills.git
git -C reinvently-skills rev-parse HEAD
```

Set `skill` to the folder name from the table and choose the destination for your agent.

```bash
skill=rtly-app-healthcheck
dest="$HOME/.agents/skills"  # Codex
# dest="$HOME/.claude/skills"  # Uncomment for Claude Code
mkdir -p "$dest"
cp -R "reinvently-skills/skills/$skill" "$dest/"
```

For other Agent Skills clients, copy the whole folder into the client's skills directory. Review the diff before updating.

## rtly-app-healthcheck

Use this when you’re deciding whether to release an update or where to spend time improving the app. The report starts with what’s working, what could affect users and what the team should do first.

For example, a test might confirm that customers can open their own invoices. Does it also check that they can’t open someone else’s? If that check is missing, the report explains what to test next. A missing test alone doesn’t mean anyone has seen the wrong invoice.

### What does it check?

- **Everyday tasks.** Which parts of the app do the tests cover? Would they catch a wrong result?
- **Privacy.** Do the tests check who can see or change information?
- **Updates.** What could make the app difficult to change? Are any tools it relies on no longer supported?
- **Releases.** Which checks run automatically before an update? Could the team undo a bad release?
- **Reliability and cost.** How would the team spot a problem and recover? Where might the app slow down or waste resources?

The report uses **red** for serious risks, **amber** for issues that need attention and **green** where the evidence looks good. **Unknown** means there wasn’t enough information to judge. Each finding includes the evidence behind it.

### Try it

Open the app’s project folder. In Claude Code, use `/rtly-app-healthcheck` in place of `$rtly-app-healthcheck`.

```text
$rtly-app-healthcheck What should we fix before the next release?
$rtly-app-healthcheck Would our tests catch a customer seeing someone else’s order?
$rtly-app-healthcheck What has improved since the report in reports/previous.md?
$rtly-app-healthcheck Inspect our Azure infrastructure in the portal as part of the review.
$rtly-app-healthcheck Work offline. Read the files without running the app or its tests.
```

A full review can run the app’s tests in a separate copy. It leaves your project unchanged. If you don’t trust the code, use the last example. For regular reviews, keep a private copy of each report and ask the agent to compare the same parts of the app next time.

For Azure workloads, the agent opens the Azure portal in a browser and inspects the deployed infrastructure alongside the code review. You sign in yourself when prompted. It picks the subscription and resources from your infrastructure files, stays read-only and does not change settings or open secrets. Offline and static reviews never open the portal.

### Optional extra checks

The built-in checks work offline without access to your cloud account. When online, the agent can look for useful checks in [GitHub’s Awesome Copilot collection](https://github.com/github/awesome-copilot/tree/main/skills). It does not send your app’s details in catalogue queries and asks before using any extra skill. If you decline or don’t respond, the review continues.

See [how the checks work](skills/rtly-app-healthcheck/references/assessment-criteria.md), the [report template](skills/rtly-app-healthcheck/references/report-template.md) and [licence and attribution](skills/rtly-app-healthcheck/LICENSE).

## rtly-delivery-approach-review

The review shows what the team had to redo for each feature and how often. It compares related features planned and reviewed together against comparable work delivered separately, with and without prior acceptance examples. In Claude Code use `/rtly-delivery-approach-review`.

| Evidence level | Local sources | What the review can establish |
|---|---|---|
| 1. Git | Repository history | Churn, corrections, stability and explicit evidence of AI involvement |
| 2. Agent history | Selected local sessions | Whether requirements came first, which features were requested together, repair prompts and human intervention |
| 3. Economics | Usage, billing and work logs | Token consumption, costs, team effort and ROI when a credible comparison exists |

### What you need to calculate each metric

**Running the skill in a Git repository gives you Level 1.** The skill does not automatically search your machine for agent conversations, read your timesheets or connect to your billing account.

**`0/13` means the review found usable records for zero of the 13 features reviewed.** Each source has its own count. You can have hours for 8/13 features and charges for 3/13 even if conversations are unavailable for all 13. Missing evidence leaves the corresponding result unknown. It never establishes zero AI use, zero effort or zero spend.

| Report row | Records to provide for each feature | What can be calculated |
|---|---|---|
| **Agent conversations** | Select the original implementation sessions, including resumed sessions and follow-ups. Provide ordered turns with role, time or sequence, session and turn IDs, the original request, acceptance examples and subsequent instructions. Link them to a feature and its code changes. A later conversation about the review cannot establish what was requested before coding. | Prior specification, features requested together, repair requests, clarifications and redirections. Match prompts to actual changes to count correction cycles. Two reminders followed by one repair count as two prompts and one correction. |
| **Human effort records** | Provide a work log or timesheet with feature or batch ID, date, contributor label, activity and **active minutes**. Include everyone’s planning, specification, prompting, implementation, review, testing and corrections. Identify repair time separately. | Total person-hours = recorded team minutes ÷ 60. Partial logs give a lower bound. A complete total without activity labels gives hours but leaves the correction split unknown. Commit gaps, chat duration and unattended agent runtime cannot establish human effort. |
| **AI expenditure** | Provide a usage or billing export with request or session ID, date, charge, currency and a link to the feature or batch. For token totals include model, input, output and any cached tokens, identifying cumulative counters. | Sum unique billed charges per feature. Token counts alone establish usage. A flat subscription or project invoice alone cannot establish actual spend per feature. |

### How to supply the evidence

**Using a hosted agent?** Follow the [local evidence guide](skills/rtly-delivery-approach-review/references/evidence.md). A terminal on your machine can still send file contents to a hosted model. Prepare the [optional Python 3 export](skills/rtly-delivery-approach-review/references/export.md) on-device from coded counts. The exporter accepts one JSON object per delivery cycle. It cannot read raw conversations, timesheets or invoices directly. It emits ranges for groups of at least five delivery cycles, so it cannot reproduce exact per-feature figures. Review the file before sharing because small teams can still be recognisable.

1. **Choose the project and period.** Name the integration branch and release tags or dates. Include records from planning before the first commit through the follow-up window, normally 14 days after integration. A shallow clone or squash merge can hide earlier work.
2. **Link records across sources.** Use one local feature ID per independently acceptable outcome. Map it to the issue, PR or commit, the relevant session or turns, time entries and billing request IDs. Dates alone are insufficient. For shared work, record the batch ID and allocation. Without a documented split, shared hours and costs stay at batch level.
3. **Point an on-device agent at the selected files.** The paths below are illustrative. Use the exports you actually have. The review can use each source independently. Keep raw sessions, code, billing records and the linking file private.

```text
$rtly-delivery-approach-review Compare v1.0..v1.1 with v1.1..v1.2 on main.
Use Git and the following local records.
  /private/review/feature-map.csv
  /private/review/sessions/
  /private/review/time.csv
  /private/review/usage.csv
Show coverage for each source, list unmatched features and explain missing calculations.
```

**Worked example.** Feature F7 maps to PR 42 and session S9. Its work log records 90 implementation minutes, 30 review minutes and 15 repair minutes. Two distinct requests in S9 were billed at £0.40 and £0.60. F7 used **2.25 person-hours**, including **0.25 hours of repairs**, and **£1.00 of AI spend**. At £40 per person-hour, its combined labour and AI cost was **£91**.

### What can Git alone measure?

Use the initial implementation diff and subsequent changes on the integration branch. Compare features with the same observable stages and a full follow-up window. Mark missing history or uncertain attribution as unknown.

| Metric | Calculation |
|---|---|
| **Correction cycles per feature** (primary) | Confirmed corrective rounds ÷ eligible features, including features with no corrections. When earlier work is hidden, compare post-integration rounds only. |
| **Rework ratio** | Original implementation lines changed or removed to correct a confirmed mistake ÷ original implementation lines tracked. Count each line once. |
| **Code churn** | Original lines rewritten or removed for any substantive reason ÷ original lines tracked. A change in requirements can cause churn without a defect. |
| **First-pass success** | Features with no corrective follow-up ÷ features with complete follow-up and resolved classifications. |
| **Iteration count** | One initial implementation plus distinct correction cycles per feature. |
| **Time to stability** | Elapsed time from the first known implementation to the last confirmed correction in the window. Report features without corrections separately. |
| **Specification timing** | Compare the first concrete requirement or acceptance test with the first implementation. Same-commit evidence leaves the order open. |

### What additional evidence do comparisons need?

- **Specification-first batching** requires a dated concrete example before coding and evidence that at least two related features were deliberately planned for one implementation and review cycle. A dated ticket revision or prior acceptance test can establish specification timing without a transcript. Compare similar features delivered separately and in batches. A bulk merge alone cannot establish the plan.
- **Acceptance and efficiency** require a dated acceptance decision or documented acceptance rule with a matching result, plus follow-up records. Divide outcomes still accepted without a known unresolved regression after 14 days from acceptance by total team hours, including failed attempts and repairs. The [efficiency index](skills/rtly-delivery-approach-review/references/efficiency.md) also needs a comparable baseline with a positive rate.
- **Cost and ROI** require labour rates and attributable AI charges for total cost. ROI additionally needs a comparable baseline, a monetary value for the benefit and a positive incremental investment. Without those inputs the review leaves ROI unknown.

### Example requests

```text
$rtly-delivery-approach-review
$rtly-delivery-approach-review Did agreeing examples before batching features reduce repeated work?
$rtly-delivery-approach-review Compare repair prompts with actual corrections using the selected local sessions.
$rtly-delivery-approach-review Export grouped metrics locally for review. Do not share the file.
$rtly-delivery-approach-review Use our work logs to show total team hours per feature and how much went to corrections.
$rtly-delivery-approach-review How has our workflow changed over the last six months? Where could we improve?
$rtly-delivery-approach-review Compare the last three releases. Are we integrating changes faster without more rework?
$rtly-delivery-approach-review Did our team shift from exploration towards spec-driven delivery?
$rtly-delivery-approach-review Use the selected local effort and acceptance records to compare planned batches with separate delivery.
```

The review ranks opportunities and proposes one measurable experiment.

## rtly-vet-agent-skill

Ask your agent to check a skill folder, `SKILL.md` or repository URL before you install it. It clones the skill into a temporary directory, flags oversized files, runs [Snyk Agent Scan](https://github.com/snyk/agent-scan) on that copy if `SNYK_TOKEN` is set (one path only, never the whole machine), reads every instruction and script, lists every external URL, checks the publisher, and returns PASS, WARN or FAIL with the evidence for each finding.

Snyk Agent Scan needs a free Snyk account, has a daily limit on the free tier, and uploads the skill's content to Snyk for analysis. The skill asks before scanning a private or internal skill.

A clean result is not clearance. Scanners and reviews both miss things.

## Licence

MIT. See [LICENSE](LICENSE).
