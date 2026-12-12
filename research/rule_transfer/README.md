# When should a system reuse what it learned?

**12 December 2026 · exploratory result on synthetic data.** A system can know the correct decision for a new case while still being unable to tell whether the same rule governed the original case.

In this four-reviewer, four-topic problem, allowing one erroneous reply gives the following exact worst-case costs. All costs include the initial reply. The new reviewer-topic combination is never queried.

| Required answer | Minimum replies |
|---|---:|
| Predict the new decision using a fixed set of questions | 9 |
| Predict it and establish whether the original rule applies, using fixed questions | 10 |
| Establish both, choosing later questions from earlier answers | **9** |

The adaptive system sometimes stopped after seven replies. Two separate search procedures ruled out a guarantee in eight. This is an advantage of choosing questions. Conventional inference achieved it.

## What the system was given

The [first study](../review_rule/README.md) told the system when a rule carried over. Here it must infer whether two cases follow the same rule. Each case uses one of two standards. A requires distinct authors. S requires distinct primary sources. A diagnostic submission by two authors using one source passes under A and fails under S.

We hid the sixteen rules while supplying a restriction on how they vary. Each reviewer and each topic has a hidden binary label. Different labels give A, matching labels give S. Thus a switch of reviewer either reverses decisions on every topic or preserves them on every topic. This assumption is the reason inference across cases is possible. We have no evidence that actual reviewers follow it.

Two digits denote reviewer and topic. The original case is **11**, the new case **00**. Any one recorded reply may be false, even the first. For the new decision we remove report 3 from the earlier example. The surviving reports have one author and two sources. The claim keeps support under S and loses it under A.

## A case that separates prediction from transfer

Ask about 01, 02, 03, 10, 11, 20, 22, 30 and 33. Suppose every reply indicates S except 11, which indicates A.

| Compatible explanation | Faulty reply | True 11 | True 00 | Does the original rule apply? |
|---|---|---|---|---|
| All cases use S | 11 | S | S | Yes |
| Only reviewer 1 uses A across topics | 10 | A | S | No |

Both explanations fit the entire record. All compatible explanations say the claim keeps support. **A correct prediction alone cannot establish that the system correctly transferred the old rule.**

## How the adaptive strategy works

Encode A as 1 and S as 0. The four corners of every rectangle have even parity because each hidden label occurs twice. Ask about seven cells forming two rectangles whose only shared cell is 11.

| First rectangle | Second rectangle |
|---|---|
| 11, 01, 02, 12 | 11, 10, 20, 21 |

- If both checks pass, all seven replies are correct under the one-error bound.
- If both fail, the shared reply at 11 must be wrong. Reverse it.
- If only the first fails, the error is confined to 01, 02 or 12. Ask 03 and 13. Those replies must be truthful and, together with 11, determine 01.
- If only the second fails, ask 30 and 31 to determine 10 in the same way.

The corrected values at 01, 11 and 10 determine 00 by even parity. Compare the true 11 and 00 to answer the transfer question. The [hand strategy and search](adaptive.py) both worked for all 128 hidden tables crossed with 16 possible fault settings. These 2,048 settings include repeated transcripts. The result is a worst-case guarantee within the model, without a probability assumption.

## Why the evidence layout matters

The [fixed survey](distances.csv) covers every one of the 16,384 schedules that include 11 and omit 00. A guarantee here holds for every allowed transcript on that schedule.

| Fixed schedules | Examined | Guarantee the new decision | Guarantee both answers |
|---|---:|---:|---:|
| 8 replies | 3,432 | 0 | 0 |
| 9 replies | 3,003 | 2 | 0 |
| 10 replies | 2,002 | 16 | 4 |

The new decision needs three independent routes in the sense that a single false reply can affect at most one of them. With nine replies the two successful designs each pair three cells of row 0 with three of column 0 via three nonoverlapping middle cells, one of which must be 11. In either design, reviewer 1 and topic 1 each occur only twice. Changing either hidden label changes the original rule and only two observed cells. A single error can hide the difference. A tenth cell added to that design cannot repair both weaknesses, because 11 was already asked. Extending either successful nine-cell design therefore takes **eleven** fixed replies to guarantee both. Designing for both from the start takes ten.

As a negative control, three routes sharing 01 can all be wrong together. In an all-S world, flip just 01. All three votes say A. An alternative table with only reviewer 0 using A produces the same shared-layout observations without any error. Counting three votes overstates what the evidence supports.

## What remains unidentified

If 00 can make its own unrestricted exception, changing only that entry reverses both answers while preserving every available observation. Even seeing all fifteen other cells cannot exclude this rival. More observations elsewhere cannot establish the missing assumption.

The system inferred which rule applied under a supplied family of relationships. It did not discover or justify that family. An important next test is to offer competing explanations of change and ask which affordable observation would separate them, including cases where no observation can.

[Complete methods, falsifiers and reproducible evidence](EVIDENCE.md) · [Fixed plan](PLAN.md) · [Adaptive plan](ADAPTIVE_PLAN.md). Same-author checks only. L1 remains open. No LAB-0 run or independent qualification.
