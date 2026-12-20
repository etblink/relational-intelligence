# RI-WD-10 · Who pays for the second conclusion?

19 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · Provisional, synthetic · [Current guide](../../RI_CONSOLIDATION_2026_12_19.md)

**When the new decision is the only obligation, resolve it and report whether transfer is already established.** In this example a stronger guarantee costs one additional unit of worst-case reviewer burden. If both answers are required from the outset, plan for both. If the second answer is optional, the original decision strategy can be extended later under the same maximum reviewer burden, at a cost of up to two extra calls.

## What the second answer buys

In the [earlier review problem](../../rule_transfer/README.md), two surviving reports have one author and two sources. Standard S accepts them and standard A rejects them. There are four reviewers and four topics. Different hidden binary labels at the two endpoints give A (1), matching labels give S (0). This stipulated relation gives 128 tables. The first recorded reply is 11 (reviewer 1, topic 1). The new case 00 is inaccessible. No repeated cells. One reply may be false, including the first.

The first obligation is the correct outcome at 00. The second asks whether the true rules at 11 and 00 agree. An erroneous initial reply does not change the true rule. Each call costs one unit of investigator effort. Topics 0 and 1 also impose one burden unit on the respondent, following [cost-aware inquiry](../../cost_inquiry/README.md). Cap the total calls to each person separately. Count 11 everywhere. The units and caps are hypothetical. We impose no monetary exchange rate or cost of a wrong decision. A false definitive answer fails the test.

## Exact frontiers

With a cap of three or four calls per reviewer, these are the minimum worst-case calls at the smallest feasible burden limit. Increasing that limit gives no further reduction in worst calls. At two calls per reviewer no strategy guarantees even the new decision.

| Obligation | Strategy | Burden limit | Calls |
|---|---|---:|---:|
| New decision | Fixed set | 5 | 9 |
| New decision | Adaptive | 4 | 9 |
| Both | Fixed set | 6 | 10 |
| Both | Adaptive | 5 | 9 |

These are 48 combinations of obligation, cap and burden allowance for each strategy. The earlier [hand tree](../../rule_transfer/adaptive.py) also uses at most nine calls but can reach seven burden units on one path and four calls to one reviewer on another. Under a cap of three, the new joint tree uses at most five burden units and three calls to any reviewer. Equal call counts can conceal different burdens.

The [Aster result](../memory_questions/README.md) transfers only in a limited sense. Branching on replies helps respect the burden constraint here. It saves zero worst-case calls for the first obligation and one for both. Aster's factor of two does not transfer.

## What if the second answer is requested later?

Hold the individual cap at three. Settle the new decision with at most nine calls and four burden units. Only then permit a fifth unit if transfer is requested. Keep every earlier reply. The [second search](check.json) found no guarantee within nine or ten total calls. Eleven suffice. Planning for a future request and simply extending the frozen first strategy attain the same bound.

| Frozen first strategy with continuation | Settings | First calls / burden | Final calls / burden |
|---|---:|---:|---:|
| Both already settled | 1,152 | 8 / 4 | 8 / 4 |
| Both already settled | 640 | 9 / 4 | 9 / 4 |
| Further evidence needed if asked | 256 | 9 / 4 | 11 / 5 |

The 2,048 settings are 128 tables crossed with no fault or one fault at any of the 15 accessible cells. Many yield the same transcript. These counts describe the replay and give no probability of future demand or failure. A fifth unit is used on 256 settings under this continuation when both are ultimately requested. The proactive joint policy at the same cap uses it on 896 settings, but completes within nine calls. These are particular trees minimizing worst calls under different constraints, not optima for average burden.

### A transcript that requires two more calls

Ask 11, 02, 03, 10, 12, 20, 22, 01, 23. All answers are S except 01. The first three reviewers have reached their cap. Four tables remain. Start from all S and independently choose whether to flip topic 1 and reviewer 3. With no topic flip the error was 01. With a topic flip it was 11. In each case 00 is S. The topic flip changes 11 and hence transfer.

Only reviewer 3 is available. Their unknown label masks the answer to any one question. Replies 31 and 32 together establish whether topics 1 and 2 differ, independent of that label. Only 31 costs another burden unit. The earlier mismatch has already spent the error. The numbers in the JSON traces are cell indices 4 × reviewer + topic, so these last two calls have indices 13 and 14.

## Checks and limits

[Primary plan](https://github.com/etblink/relational-intelligence/commit/d6926222153f8a39f6995e6189aac61ace748a99) · [Primary results and follow-up plan](https://github.com/etblink/relational-intelligence/commit/dbe837a5584b04ae7085052f649e6aaf40ea8ed7) · [Verification](https://github.com/etblink/relational-intelligence/commit/f969a112a1b331acbcf2ed1c025ae7b45b977203).

- [study.py](study.py) checks fixed schedules by minimum distance between tables requiring different answers. The [second implementation](check.py) tests endpoint connectivity after every pair of deletions. A disconnection permits changing the hidden labels on a component, leaving at most two recorded differences. One possible erroneous answer on each side can hide those differences. The checks agree for all limits. The full fixed survey gives 157 viable decision schedules and 104 joint schedules before limits.
- The primary adaptive search minimizes worst remaining calls. In a transcript consistent without error, flipping every table by a fitting table normalizes the record to zeros. This preserves whether each answer is determined and which actions are allowed. If no table fits exactly then every remaining candidate has spent the fault. The next reply is truthful. The direct transcript checker enumerates compatible tables and tests both possible replies under the separate stage constraints. It shares the normalization argument. It rules out even the new decision within eight calls without burden or individual limits. The study also reproduced the prior joint eight/nine boundary.
- On the all-S path, flipping just row 0 or column 0 forces at least two observations there. For a row cap of two, answer the first row-0 query S and the second A, with S elsewhere. The original and row-flipped tables remain possible. Likewise a third column-0 observation can be forced, in addition to mandatory 11. For both goals, two observations each in columns 0 and 1 are necessary on an all-S path. Answer A on the last of those four. It takes another observation in that column to distinguish the all-S and column-flipped tables. These arguments give the individual and burden floors for adaptive policies.
- Every positive primary policy was replayed on all settings, checking transcript-dependent moves, limits and correct answers. [Primary histograms](results.json) list calls, burden, maximum individual load and count. The follow-up histograms list first calls, first burden, final calls, final burden and count. A first failed prefix is an example for the frozen policy. The separate search over all choices supplies the planned-policy negative result.
- If 00 can make a private exception, change only that entry. Every available reply stays the same while decision and transfer both reverse. No budget repairs that misspecification. An imposed cost ceiling can justify stopping with an unresolved question. It supplies no evidence for an answer.

Reproduce from this directory with Python 3.12.16, standard library, assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 check.py > "$out/check.json"
cmp check.json "$out/check.json"
~~~

Both files replayed byte for byte. The first follow-up equality check compared in-memory tuples with serialized arrays. Normalizing the comparison through JSON fixed that check. No primary score changed. Same-author cross-checks only. The reviewer structure, error budget, cost assignments and access rules are given. No inference about real people, agency, consent, intrinsic value or general intelligence follows. No model or LAB-0 execution. Stop here. The remaining practical issue is who is entitled to request the extra conclusion and how that person's priorities and the respondent's limits become known.
