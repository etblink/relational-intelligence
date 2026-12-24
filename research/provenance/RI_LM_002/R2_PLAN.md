# RI-LM-002-R2 · Output budget amendment

20 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · [Original plan and procedure](https://github.com/etblink/relational-intelligence/tree/584ec605102f841297e065d6427a7dae0236c18e/research/provenance/RI_LM_002) · [Original scoring rules](PLAN.md)

## Disposition of R1

The operator's local diagnostic reports 10 received, then T11 incomplete with finish reason `length`. Completion usage reached 2,048 out of 2,048 requested, including 2,034 reported reasoning tokens. Nonempty text was present. Fourteen tokens remain outside the reported reasoning count. That arithmetic does not identify the number of visible words or establish the correctness of any choice. The model and declared plan checks passed. This is a technical stop. Keep the original folder unchanged and unscored. Evidence is operator-supplied status, without inspection of the raw log. No responses, prompts from the log, paths or private reasoning are recorded here.

## Separate proposed run

An increased completion allowance may permit all 24 first responses to terminate normally. R2 is conditional on the observed R1 failure. It is neither a continuation of R1 nor independent evidence from fresh tasks. Use exactly one fresh run from T01 through T24, without copying answers, checking partial scores or selecting the better attempt. No selective retry. Keep the original SHA-256 pinned prompts, order, key, temperature zero request, message construction, visible answer rubric and scoring function. Keep reasoning settings unchanged. Require one matching Q4_K_M model at 16,384 context. Increase the completion cap to 8,192 on **every** request. Increase the local socket timeout from 450 to 1,200 seconds for longer generations. The larger cap leaves room in the existing context for the short prompts. It cannot guarantee a complete reply. Changing the budget may change behavior.

Use a new directory and run label. Record per-trial status and server-reported usage without sending logs externally. Preserve all partial output. Stop on any transport, truncation, tool-call, model mismatch or missing-text failure. Keep malformed but otherwise complete text for strict scoring. No score or review package until all 24 are received. If interrupted, investigate before any further study. No automatic restarts, fallbacks or uploads.

Primary outcome remains complete four-choice blocks out of six. Report pair contrasts, condition totals, response patterns, invalid choices and the separate explanation review. Only six correct blocks with sound explanations warrant considering transfer. Record R1's interruption alongside any R2 outcome. No claims about motivation, learning, general intelligence or internal geometry.

## Verification before delivery

Compare every planned request against the pinned runner, allowing only the output cap to change in the request body. Replay complete, invalid and shortcut responses, the T11 failure after ten successful replies, missing or changed model metadata, an existing output directory and tampered inputs. Verify exclusion of private fields. Inspect the extracted Windows package and run a scripted loopback simulation. Only the operator can initiate real inference. No paid compute, training, model edits, external service, LAB-0 or gate change.
