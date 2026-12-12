# Which questions reveal the structure of a decision?

**12 December 2026 · exploratory calculation.** With nine clean replies, a system choosing its next question from the answers so far resolved both the withheld decision and the pattern behind it in **448 of 520** possible tables. The best fixed schedule resolved **280**. These are exact counts for a finite problem. The system sometimes had to leave a question open.

## What changed

The [previous study](../rule_transfer/README.md) supplied a particular rule for combining reviewer and topic. This time the system knows only that each side has at most two roles and that the same unknown Boolean function combines them. Neither the role assignments nor the function is given. We removed reply errors from the nine-question comparison to isolate the effect of uncertainty about structure. We tested one possible error separately with full access to the other fifteen cells.

Four reviewers each evaluate four topics. A diagnostic submission has two authors citing one primary source. Acceptance signals the author standard (A). Rejection signals the source standard (S). Withhold reviewer 0 on topic 0 throughout. The question is whether the earlier [three-report claim](../review_rule/README.md) still has support when report 3 is removed. Its remaining two reports have one author and two sources, so support survives under S.

The system groups reviewers with identical response patterns and does the same for topics. The resulting patterns can be constant A or S, depend only on reviewer or topic, form a checkerboard, or have just one A or one S block. These seven forms describe observable behavior. Several hidden explanations can produce the same behavior.

## What the questions bought

One point requires the correct decision **and** the correct observable form to be uniquely determined by the evidence. Uncertainty earns no point, even if a guess would have been right. All schedules begin at reviewer 1 on topic 1.

| Strategy | Replies allowed | Tables resolved out of 520 |
|---|---:|---:|
| Earlier study's separate layout | 9 | 228 |
| Best of all 3,003 fixed schedules | 9 | 280 |
| Ask what separates the most competing answers now | 9 | 410 |
| Plan ahead for the best final count | 8 | 440 |
| Plan ahead for the best final count | 9 | **448** |
| Plan ahead for the best final count | 10 | **456** |
| Ask every available question | 15 | **456** |

The remaining 64 tables form 32 pairs that disagree at the withheld cell and agree everywhere else. The planner cannot settle those cases within the original assumptions.

## A decision that can be checked two ways

We next weakened the assumption. Suppose only one side has at most two response patterns, and we do not know which side. The other side may have any number. Now there are 2,872 possible tables. The original 520 remain the scoring cases. The extra tables can challenge an inference.

Here is one actual nine-question history from the [revised plan](priorities.csv). Each entry is a recorded standard. A dash marks a question never asked.

| Reviewer | Topic 0 | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|---|
| 0 | **?** | S | S | S |
| 1 | S | A | A | S |
| 2 | S | — | S | — |
| 3 | — | — | — | — |

- **If reviewers have at most two patterns**, topic 2 separates reviewer 1 from both 0 and 2. Reviewers 0 and 2 must therefore match. Reviewer 2 gives S on topic 0.
- **If topics have at most two patterns**, reviewer 1 separates topic 1 from both 0 and 3. Topics 0 and 3 must therefore match. Reviewer 0 gives S on topic 3.

Either explanation forces **S**. The system can justify keeping support without knowing which restriction holds. The two arguments share observations. They are logically distinct checks, not statistically independent trials.

## How much certainty survives a weaker assumption?

| Priority within nine replies | Both answers certain under the original model | Decision certain under the wider model |
|---|---:|---:|
| Maximize the original score, first successful tie | 448 | 152 |
| Maximize the original score, then favor robust decisions | 448 | **340** |
| Maximize robust decisions, then the original score | 442 | **346** |
| All fifteen replies for comparison | 456 | 360 |

The second strategy preserved the very same 448 joint resolutions. It used 8.86 questions on average versus 7.98 for the first. Among the 244 cases where both used exactly nine, it gained 42 robust decisions and lost six. The rest of the net gain came from cases where it asked more questions. The third row illustrates the cost of putting robustness first.

**If both sides may have a third role, every one of the 456 originally conclusive full records admits a contrary prediction.** Flipping only the withheld entry can create at most one new row pattern and one new column pattern. The counterexample works even with perfect records.

## What this establishes

A finite system can select discriminating questions, identify an observable form and make some predictions that survive a weaker structural assumption. It received a space of possible structures and an exact observation model. It has not established that real review behavior belongs to that space, or independently discovered which constraints to impose. Conventional symbolic inference sufficed.

[Evidence, proof and reproduction](EVIDENCE.md) · [Initial plan](PLAN.md) · [Follow-up comparisons](FOLLOWUP_PLAN.md). Same-author checks only. L1 remains open. No model, infrastructure, LAB-0 or qualification change.
