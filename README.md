# Reinvently skills

Agent skills published alongside [Reinvently](https://reinvently.co.uk) research. Each one is short enough to read in full before you install it. Please do.

| Skill | What it does | Write-up |
|---|---|---|
| [app-healthcheck](skills/app-healthcheck/SKILL.md) | Reviews test confidence, access-control testing, maintainability, dependencies, CI/CD and architecture. Prioritises improvements and compares earlier results. | [Assessment criteria](skills/app-healthcheck/references/assessment-criteria.md) |
| [delivery-approach-review](skills/delivery-approach-review/SKILL.md) | Traces repeated work per feature and checks whether specification-first batching appears to reduce it. | [Workflow ratings](skills/delivery-approach-review/references/workflow.md) |
| [vet-agent-skill](skills/vet-agent-skill/SKILL.md) | Reviews a third-party agent skill for security risks before you install it. Read-only: it never runs the skill under review. | [How to vet an AI agent skill before you install it](https://reinvently.co.uk/blog/how-to-vet-ai-agent-skill/) |

## Install

Clone the repository and review the entire folder of the skill you want. Record the commit you reviewed.

```bash
git clone --depth 1 https://github.com/Reinvently-ai/reinvently-skills.git
git -C reinvently-skills rev-parse HEAD
```

Set `skill` to the folder name from the table and choose the destination for your agent.

```bash
skill=app-healthcheck
dest="$HOME/.agents/skills"  # Codex
# dest="$HOME/.claude/skills"  # Uncomment for Claude Code
mkdir -p "$dest"
cp -R "reinvently-skills/skills/$skill" "$dest/"
```

For other Agent Skills clients, copy the whole folder into the client's skills directory. Review the diff before updating.

## app-healthcheck

Open the application repository and ask for a review. In Claude Code use `/app-healthcheck` in place of `$app-healthcheck`.

```text
$app-healthcheck
$app-healthcheck Run a full application health check.
$app-healthcheck Focus on test coverage and permissions.
$app-healthcheck Run a Well-Architected review of the application and infrastructure code.
$app-healthcheck Compare against last week's report in reports/previous.md.
$app-healthcheck Perform a static review without executing tests.
$app-healthcheck Work offline using only the bundled checks.
```

Full reviews can execute project tests in isolation. Use static mode for untrusted code. No other skills are required. Missing tools leave measurements unknown. The [Markdown report](skills/app-healthcheck/references/report-template.md) separates measured coverage from evidence that tests catch regressions.

### Well-Architected checks

Full reviews assess operational excellence, security, reliability, performance efficiency and cost optimisation. AWS and provider-neutral reviews also assess sustainability. The report rates each pillar using repository evidence and flags unknowns. The bundled checks work offline without cloud credentials.

### Use of external skills

By default the agent checks the public [Awesome Copilot catalogue](https://github.com/github/awesome-copilot/tree/main/skills) when available. It matches skills locally without sending application details. If a skill adds a useful check, the agent explains the proposed steps and risks and asks for your approval for that specific revision and run. Approved skills run within the original review limits without permanent installation.

If you decline or cannot respond, the bundled review continues. Unattended reports list proposals for your review. Request an offline review to skip catalogue access entirely.

### Recurring reviews

For weekly reviews, keep dated reports privately and supply the previous report with the same scope and test settings. The skill returns its report inline unless asked to save it. See [licence and attribution](skills/app-healthcheck/LICENSE).

## delivery-approach-review

The review shows what the team had to redo for each feature and how often. It compares related features planned and reviewed together against comparable work delivered separately, with and without prior acceptance examples. In Claude Code use `/delivery-approach-review`.

| Evidence level | Local sources | What the review can establish |
|---|---|---|
| 1. Git | Repository history | Churn, corrections, stability and explicit evidence of AI involvement |
| 2. Agent history | Selected local sessions | Whether requirements came first, which features were requested together, repair prompts and human intervention |
| 3. Economics | Usage, billing and work logs | Token consumption, costs, team effort and ROI when a credible comparison exists |

```text
$delivery-approach-review
$delivery-approach-review Did agreeing examples before batching features reduce repeated work?
$delivery-approach-review Compare repair prompts with actual corrections using the selected local sessions.
$delivery-approach-review Export grouped metrics locally for review. Do not share the file.
$delivery-approach-review Use our work logs to show total team hours per feature and how much went to corrections.
$delivery-approach-review How has our workflow changed over the last six months? Where could we improve?
$delivery-approach-review Compare the last three releases. Are we integrating changes faster without more rework?
$delivery-approach-review Did our team shift from exploration towards spec-driven delivery?
$delivery-approach-review Use the attached effort and acceptance records to compare planned batches with separate delivery.
```

Follow the [local evidence guide](skills/delivery-approach-review/references/evidence.md) before using private records. Keep raw conversations and sensitive code on-device. If using a hosted agent, prepare the [optional Python 3 export](skills/delivery-approach-review/references/export.md) locally from coded counts. It emits ranges for groups of at least five delivery cycles. Review the file before sharing because small teams can still be recognisable.

The main measure is confirmed correction cycles per feature. When Git hides pre-merge work, the review compares only the visible follow-up. It reports throughput and integration time alongside six supporting measures. **Rework ratio** tracks how much original code needed correction. **Code churn** includes other rewrites and removals too. **First-pass success** tracks features without corrective follow-up. **Iteration count** and **time to stability** show how often features need follow-up and how long corrections take. **Specification timing** shows whether concrete requirements came first.

Each feature row includes [total team hours](skills/delivery-approach-review/references/efficiency.md#total-team-hours-per-feature) and the hours spent correcting it. The review uses recorded effort from planning through the follow-up window, normally 14 days after integration. Partial logs give a lower bound. Git alone can support a workflow rating but leaves labour hours unknown.

The review ranks opportunities and proposes one measurable experiment. The optional [labour efficiency comparison](skills/delivery-approach-review/references/efficiency.md) uses recorded effort to calculate stable outcomes per person-hour.

## vet-agent-skill

Ask your agent to check a skill folder, `SKILL.md` or repository URL before you install it. It clones the skill into a temporary directory, flags oversized files, runs [Snyk Agent Scan](https://github.com/snyk/agent-scan) on that copy if `SNYK_TOKEN` is set (one path only, never the whole machine), reads every instruction and script, lists every external URL, checks the publisher, and returns PASS, WARN or FAIL with the evidence for each finding.

Snyk Agent Scan needs a free Snyk account, has a daily limit on the free tier, and uploads the skill's content to Snyk for analysis. The skill asks before scanning a private or internal skill.

A clean result is not clearance. Scanners and reviews both miss things.

## Licence

MIT. See [LICENSE](LICENSE).
