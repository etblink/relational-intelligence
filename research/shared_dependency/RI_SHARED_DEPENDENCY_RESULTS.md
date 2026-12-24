# How often does sharing hide a fault?

23 December 2026 Pacific · L1 exploratory audit · provisional, not qualified · no model was run

**The planned gate failed, so the model comparison does not go ahead.** It needed 15 cases where a fault passed unnoticed and 15 where none did. There were 9 and 5. RI therefore has no evidence, for or against, that relational inquiry finds unlisted shared dependencies better than an ordinary tool.

The audit did find a pattern worth using: **RI's checks usually confirm that the answers are right. They less often confirm that the method described is the method that ran.**

## What was done

In 34 cases, a study and the program that checks it use the same code or data. One small fault at a time was put into the shared part of a disposable copy. The study and its check were then rerun. The [plan](RI_SHARED_DEPENDENCY_PILOT_PLAN.md), the cases and all [661 faults](faults.json) were [published before any of them ran](https://github.com/etblink/relational-intelligence/tree/8569692b3631170094fd982ce5edeaa82dbfb36d/research/shared_dependency).

## What happened

| Outcome | Faults |
|---|---:|
| No result changed | 213 |
| The study itself stopped | 292 |
| The check objected | 107 |
| The check crashed | 29 |
| A result changed and the check passed | 20 |
| **Total** | **661** |

- Two of the 20 were caught by another study's check. **18 remained silent**, in 9 cases from 8 studies.
- 207 of the 292 study stops came from a test the study makes on itself. The study runs first, so its check never saw those faults.
- 21 of the 107 objections came from a frozen value: 20 from one stored file hash and one from a stored total. Those would not notice a mistake that was present from the start. The other 86 recompute something or test a known answer.

| Gate | Needed | Found |
|---|---:|---:|
| Cases with a silent fault | 15 | 9 |
| Cases with none, and at least five faults noticed by the check | 15 | 5 |
| Undecided | | 20 |

The forecast made beforehand was that fewer than 15 cases would have a silent fault and that the gate would probably fail.

## Where faults stayed silent

| Study | What the fault changed | Why the check passed |
|---|---|---|
| [Withdrawal discovery](../provenance/withdrawal_discovery/README.md) (4 faults) | The question budget and the rule for choosing questions | It confirms each answer, not the budget or the rule |
| [Assumption inquiry](../assumption_inquiry/EVIDENCE.md) (2) | What the "balanced" and "evidence alone" methods do | It confirms the best fixed and adaptive methods, and replays the others as given |
| [Future memory](../future_memory/EVIDENCE.md) (5) | Which bits are kept when counting memory states | These counts are not recomputed |
| [Selective revision](../provenance/selective_revision/README.md) (2) | The priority order for questions | Answers stay correct under any order |
| [Reviewer burden](../provenance/reviewer_burden/README.md) (1) | How an erroneous reply is simulated | The altered replies still lead to correct answers |
| [Relational Gram](../relational_gram/EVIDENCE.md) (2) | Which panels are listed, and which side is called even | It uses the same generator |
| [Repair search](../repair_search/EVIDENCE.md) (1) | Source lists in one file | The altered list entries are not compared with anything |
| [Continued inquiry](../continued_inquiry/EVIDENCE.md) (1) | One missing input row | Both sides read the same shortened file |

**At least 11 of the 18 changed a number quoted in a write-up.** That does not mean the published numbers are wrong. It means no listed check would notice if they were. They are the budget and coverage figures in withdrawal discovery, the "balanced" and "evidence alone" rows in assumption inquiry, and the 474-state row in future memory.

One of these was tested directly. A [separate count from the definition](recount.py), using none of the study's code, gives the published 474, 27 and 1,369 states. The others have not been rechecked.

## What to do with this

1. **Do not run the model comparison on this material.** The cases are too few, and most are undecided.
2. **For future RI checks, test the method as well as the answers.** Recompute the budget, the selection rule and each baseline from their written description, without importing them.
3. If a published figure listed above is going to support a later claim, recompute it first.

The archived studies were not changed.

## Limits

- One author wrote nearly all of these studies. This describes RI's own programs and gives no general rate.
- A silent fault is one the check did not notice. Some amount to a different valid setting, not an error in reasoning.
- "None found" means none among at most 20 small faults per case. Larger or combined faults were not tried.
- The 20 undecided cases are not safe cases. In many, the study stopped before its check could be tested. In others, the shared data had so much repetition that changing a row did nothing.
- Three undecided cases also passed a silent fault drawn for another case. Counting them would give 12, still short of 15.
- **One correction after seeing outcomes.** 18 deliberate objections had been labelled crashes, because those checks raise a different error type. They were reread and moved. Both labelings are kept in [`summary.json`](summary.json). The gate counts are the same under either.
- The same author designed, ran and reviewed this. It is not independent review.
- The script for the earlier 99-fault test in section 3 of the plan was not kept, only its [outcomes](inject.json).

## Repeat it

Export `research/` from the commits below into folders with these names, then run the steps in order. The full run took about 27 minutes on two processors with Python 3.13.

```
main                                            36e1e3b22003dc30bdc0d30738a9176f063832d2
ri-me-01-modeling-excellence-20261221           0e1c671dc6af2a90baad7ee7a1a86cb2c1eb6ec5
ri-reflection-sufficient-evidence-20261221      e1ffd8abe645d37f064742c8fddf5dd446070b57
ri-wd-13-disclosure-memory-20261220             55a32227fabb17152d13e15830ee9f1db153b345

python3 stage1.py TREES WORK baseline 2
python3 stage1.py TREES WORK plan
python3 stage1.py TREES WORK run 2
python3 stage1.py TREES WORK elsewhere 2
python3 callers.py      # expects /tmp/trees and /tmp/stage1
python3 summarize.py
python3 recount.py
```

[Outcomes](outcomes.jsonl) · [Reruns against other checks](elsewhere.jsonl) · [Failing comparisons](callers.json) · [Cases and exclusions](cases.py) · [Known-answer control](control.txt)
