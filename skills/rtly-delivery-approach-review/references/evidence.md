# Local evidence review

Start at level 1. Add each available source independently. Costs can be known even when conversations are unavailable. Show usable features / reviewed features for each source, by period and approach, and explain missing records. Repeat comparisons at the common evidence level before interpreting a change in visibility as improved delivery.

## Privacy boundary

Use only the project, period and records the developer authorised. Never search a home directory for conversations. Keep raw prompts, source, diffs, names, paths, timestamps, session and commit identifiers, and the mapping between them on the developer's machine. A local terminal connected to a hosted model can transmit tool output. Never print private records into a remote model context or send them for classification.

Use an approved on-device process for sensitive material. If local-only processing is unavailable or uncertain, use developer-coded facts or the [aggregate export](export.md) instead. Do not request raw transcripts in chat. Omit identifying traces from any remote report. With aggregate data alone, report only the supplied bands and coverage limitations. Do not reconstruct feature histories or claim to have inspected local records.

## 1. Git

Follow the history and workflow guides for timing, corrections, churn and stability. Record explicit AI attribution only from evidence such as an identified agent co-author trailer or a linked, documented generation record. A linked conversation establishes interaction with an agent. Attributing delivered code requires a declaration or a link from generated changes to the integrated revision. Count features with evidence and unknowns. Neither an absent trailer nor commit style establishes unaided work. Avoid developer rankings.

## 2. Agent history

Use explicitly selected local session exports or logs. Identify their schema from local documentation and structure. Process records in chronological order with roles, turn IDs, project context and available links to requests, applied patches and checks. Exclude system instructions, tool output, assistant paraphrases, generated summaries and quoted history from human turn counts. Deduplicate resumed or forked sessions by event identity. Treat ambiguous duplication as unknown.

Map each original request to independently acceptable outcomes and their delivery cycle. Prefer explicit feature, branch, issue, patch or review links corroborated by the actual change. Time proximity alone is insufficient. Keep unmatched turns separate. Use temporary local labels for analysis. Do not repeat original text.

| Measure | How to code the evidence |
|---|---|
| Specification timing | Find the first original user turn or explicitly approved proposal with a concrete expected result. Compare its order with the first implementation attempt, including earlier sessions. Record prior, together, later or unknown. A broad request alone is insufficient. |
| Requested batch size | Count distinct outcomes requested together before work began. Multiple examples for one behaviour count once. Report requested, planned and observed joint delivery sizes separately. Verify actual delivery from integrated changes and review records. Only classify a planned batch with evidence of a shared implementation and review cycle. |
| Corrective iterations | Count user follow-ups requesting repair of a missed existing expectation. Link prompts to actual attempts, diffs and verification. Multiple reminders before one attempt are several turns but one repair round. Keep unanswered requests and autonomous retries separate. |
| Human intervention | Count clarification and redirection turns separately. A clarification resolves ambiguity, a redirection changes the approach. Count distinct intervening turns once in the combined total. Track new scope separately from repairs. |
| Rework | Tie each observed repair to the original requirement and the changed behaviour. Deduplicate across Git and sessions. A prompt without an observed repair is evidence of a request only. |
| Acceptance | Record explicit acceptance, rejection or unknown from review decisions. Record verification results against the relevant revision separately. A passing check establishes acceptance only under a documented acceptance rule. Silence, a merge or a new task alone cannot establish acceptance. |

For mixed turns retain multiple labels but deduplicate the underlying human turn. Count shared requests once per cycle and mark the features affected. Keep human prompting and automated agent attempts distinct. With incomplete sessions report lower bounds or unknowns. Absence of an example in partial history cannot establish a no-spec comparison group.

For each approach compare correction cycles per feature before and after integration, repair turns, clarification and redirection rates, requested, planned and delivered batch sizes and acceptance coverage. Check whether earlier specifications reduced repairs or shifted work into clarification and review. Report where the evidence cannot separate these explanations.

## 3. Economics

Use linked usage statements and work logs. Keep input, output and cached token counts distinct with the provider's accounting convention. Avoid adding cached or reasoning tokens already included in totals. Deduplicate events by request ID. For cumulative usage use validated differences or final session totals with known starting counters. Do not sum running totals. Prefer actual billed charges and reconcile with invoices. Never infer costs from prompt length.

Report recorded tokens, AI charges, person-hours, correction hours and total cost per feature where attributable. Apply the [shared effort rules](efficiency.md#total-team-hours-per-feature) to shared usage too. Keep unallocated amounts at cycle level. Compare costs per accepted outcome in the same currency, scope and horizon and disclose missing cost components.

Calculate ROI only with a documented comparable baseline, a valued benefit and a positive incremental investment. Define the perspective, assumptions and period. ROI (%) = 100 × (incremental gross benefit − incremental investment) / incremental investment. For example, compare evidenced labour value saved with incremental model, setup and operating costs. Count each item once. Distinguish released capacity from realised cash savings. If costs already include investment, use net savings directly as the numerator. Without the required inputs report ROI as unknown and show the supported cost differences.
