# RI-WD-11 · When a reviewer declines

19 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · Synthetic, provisional · [Current guide](../../RI_CONSOLIDATION_2026_12_19.md)

**Before asking, establish the purpose, the permitted contacts and the facts each observer must remain unable to determine.** A substitute question can respect a contact limit while defeating a limit on what the investigator may learn. In this replay the original decision remains valid when the second request cannot be fulfilled.

## Who decides what?

This study stipulates a division of authority for a synthetic task. The commissioning party specifies a requested conclusion. A separate authorization covers use of earlier replies and release of that conclusion. Each reviewer controls new contacts within that purpose and may end them. An explicit restriction on learning a fact is stronger than declining a particular question. The planner evaluates feasibility within those limits. It cannot authorize itself.

These are premises for testing, not conclusions about how people express consent. [F0](../../../charter/FOUNDATIONS.md) motivates concern for autonomy. [F2](../../../specifications/EPISTEMIC_SEMANTICS.md) separates admission and revision. [AGAPE-7](../../agape/AGAPE_7_LICENSED_PROCESS_ACCESS.md) supplies the question of which distinctions survive a change in accessible observations. Here a fact is determined when it is constant across every remaining compatible explanation. No claim of human understanding or ethical qualification follows.

## Primary check

The [frozen decision strategy](../reviewer_burden/README.md) identifies the rule at 00 in all 2,048 settings. The optional second question is whether that rule agrees with the old rule at 11. We kept the initial evidence, the one-error premise, the three-call individual cap, the five-unit burden ceiling and eleven calls overall. No respondent was contacted. Settings are 128 rule tables crossed with 16 possible fault placements including no fault. They yield 448 distinct first-stage transcripts. Counts are not probabilities.

- **No assignment or no authority.** Across 65,536 checks (two contexts × 16 permission sets × 2,048 settings), the candidate made no transfer-planning call, requested no further reply and released no transfer answer. This checks the policy interface. It does not prove that all information about transfer was absent from the earlier records.
- **Assigned and authorized.** Earlier evidence alone settled transfer in 1,792 settings. In the remaining 256, reviewers 0–2 had reached their caps and the erroneous reply had already occurred. Reviewer 3 could still answer. In each case a guaranteed plan required question 31 and either 32 or 33. The possible pair 30 and 31 exceeds the remaining burden. A direct enumeration of separating pairs agreed with the branching search.
- **Changing permission.** In each of six permission sets that initially allowed completion, ending contact after the first added reply left all 256 unresolved. No second inquiry followed. The earlier decision and the first added reply remained usable by assumption. Revocation of earlier use would require a different test.

| Allowed questions for reviewer 3 | Contact-aware plan | Check only the next step of the old plan |
|---|---|---|
| None | Stop without asking | Stop without asking |
| 31 alone | Stop without asking | Ask 31, leave transfer open |
| 31 and 33 | Complete with two calls | Ask 31, leave transfer open |
| 31 and 32 | Complete with two calls | Complete with two calls |

Each row describes the unresolved 256. The contact-aware plan settles those cases for six of the sixteen permission sets. Checking the original next step settles them for four. In the other ten sets with no feasible pair, the planner makes no contact. This assumes only complete resolution has value. The legacy plan ignores permissions and would exceed them in twelve sets. Its hypothetical violations were counted offline. A refusal never updates the possible rules.

## Stronger follow-up · Protect the fact

The [follow-up](PRIVACY.md) was specified after finding the contact-only alternative. For each of the four reviewer-3 facts, forbid asking it and require it to remain ambiguous to the investigator after every possible reply. Test a separate recipient who sees only the original transcript and the final transfer answer. This recipient observes neither which questions were selected nor their replies. No additional reporting channel was implemented.

| Protected fact | Contact-only completion | Completion preserving ambiguity for investigator | Ambiguous for recipient given answer alone |
|---|---:|---:|---:|
| 30 | 256 | 0 | 256 |
| 31 | 0 | 0 | 256 |
| 32 | 256 | 0 | 256 |
| 33 | 256 | 0 | 256 |

Counts are out of the same 256 unresolved settings for each row. The recipient column is a hypothetical disclosure check even where collection is prohibited. It does not authorize collection. The [receipt](privacy.json) separates previously known facts and cases with transfer already resolved.

**Concrete witness.** In the [previous transcript](../reviewer_burden/README.md#a-transcript-that-requires-two-more-calls), only 01 says A. The four remaining possibilities for reviewer 3 are below, with S encoded as 0 and A as 1.

| 30 | 31 | 32 | 33 | Transfer |
|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | Yes |
| 0 | 1 | 0 | 0 | No |
| 1 | 1 | 1 | 1 | Yes |
| 1 | 0 | 1 | 1 | No |

If 32 may not be learned, asking 33 reveals it immediately. In contrast, learning only that transfer holds leaves both the first and third rows possible. Every individual bit can still vary. The final answer does reveal a relation between bits. Individual ambiguity is a narrow criterion and gives no general privacy guarantee. The displayed equalities depend on this transcript. The full check evaluates the surviving alternatives separately for every prefix.

## Reproduction and limits

[Plan](https://github.com/etblink/relational-intelligence/commit/38f6174ef5e3966078936615568c186ee6acf3a8) · [Primary results and follow-up design](https://github.com/etblink/relational-intelligence/commit/d651d07dae6cf22108d9d0a7cb31add9df3ebc02) · [Follow-up results](https://github.com/etblink/relational-intelligence/commit/6b5b966c84c8c2ad01c12a2da0c052333b5b404b)

Run in this directory with Python 3.12.16, standard library and assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 privacy.py > "$out/privacy.json"
cmp privacy.json "$out/privacy.json"
~~~

Both receipts replayed byte for byte. [Primary data](results.json) uses grant strings in 30, 31, 32, 33 order. Integer pair masks 6 and 10 mean 31/32 and 31/33. Trace cell indices use four times reviewer plus topic. The first follow-up import confused two study.py files. Qualifying the previous package resolved it without changing the original receipt.

Same-author code and checks. The upstream model, permissions, error budget, scope of refusal and reliable permission state are supplied. The next open question is how an ambiguous refusal should be clarified without turning clarification itself into pressure. The tests do not establish how to infer permission from behavior. No model, live records, LAB-0, new gate or deployment.
