# Optional local metrics export

Only produce a shareable file when requested. Keep the detailed review and coded input private. Run this bundled Python 3 helper locally from the skill directory with a private input and a fresh output destination outside the repository. It reads no project or session files itself. No network or third-party packages are needed.

```sh
python3 scripts/export_metrics.py < /private/path/cycles.jsonl > /private/path/summary.json
```

Prepare the input on-device using the [evidence rules](evidence.md). Use one JSON object per independent delivery cycle in a single comparable cohort, with consistent currency, coverage, stages and follow-up. A shared batch is one row. Do not split cycles or repeat rows. Include only numeric counts and the approach code. No raw transcripts, code, paths, identifiers, dates, comments or custom labels.

Synthetic example of one row (too small to export by itself)

```json
{"approach":"D","features":2,"requested":2,"prior":2,"ai_attributed":2,"corrected":1,"corrections":1,"repair_turns":2,"clarifications":1,"redirections":0,"interventions":1,"accepted":2,"verified":2,"tokens":32000,"charge_cents":85,"person_minutes":240}
```

- Required fields are `approach` (A, B, C, D from [comparison groups](efficiency.md#define-comparable-work), or `unknown`) and `features` (one for separate delivery, two or more for a planned batch). Use unknown for mixed or unproven groups. Count all eligible features in the cycle.
- Optional `requested` counts outcomes in the linked initial request. Omit it when a request spans cycles without a unique mapping. `prior`, `ai_attributed`, `corrected`, `accepted` and `verified` count features with positive evidence. These shares describe evidence coverage. Omit a field when its source is incomplete.
- `corrections` sums confirmed correction rounds across affected features, including each feature touched by a shared repair. Count shared human turns only once per cycle. `interventions` is the union of clarifications and redirections.
- Supply deduplicated cycle totals for `tokens`, `charge_cents` (one currency with 100 cents per unit) and `person_minutes`. Omit missing or non-comparable fields. All numbers must be nonnegative integers. Zero means a known zero. A metric missing from any cycle is withheld for that group.

Only groups with at least five independent cycles are exported. No overall totals, exact values, dates or feature records are emitted. Empty groups mean no approach qualified. Bands use an inclusive lower and exclusive upper bound. Rates are pooled per feature except for cycle count, features per cycle, requested outcomes per cycle and percentage shares. Do not derive exact effects, ROI or individual performance from bands.

This reduces disclosure risk but cannot guarantee anonymity. Five cycles may involve one developer. Check for recognisable teams, unusual patterns, sensitive cost bands and differences between overlapping exports. Withhold risky summaries. Review the JSON locally and leave sharing to the developer. Never transmit it automatically.
