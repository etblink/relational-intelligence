# When a good fit hides a missing distinction

**12 December 2026 · exploratory result.** In a synthetic review task, waiting for a contradiction left **276 wrong predictions** on 2,016 cases that required a new distinction. Testing a rival explanation before committing exposed all 276. Asking more questions corrected 120. For the other 156 the available evidence could never settle the answer.

## What changed

The [previous study](../structure_discovery/README.md) grouped four reviewers and four topics by identical response patterns. A diagnostic reply signals which standard applies. Standard A requires two distinct authors. Standard S requires two distinct sources. The withheld question is whether the [earlier claim](../review_rule/README.md) remains supported after losing report 3. Its remaining reports share an author but cite two sources. The claim survives under S.

The system starts with at most two patterns on each side. It can split one reviewer or topic role by assigning a different response pattern to a member of an existing group. Each proposed split has an explicit simpler parent. Only the affected row or column changes. We supplied that operation. The system has no evidence that any particular parent was historically real.

## How a wrong prediction can survive every check

Consider this complete visible record. Only the question mark is hidden.

| Reviewer | Topic 0 | Topic 1 | Topic 2 | Topic 3 |
|---|---|---|---|---|
| 0 | **?** | S | S | S |
| 1 | S | A | A | A |
| 2 | S | S | S | S |
| 3 | S | S | S | S |

With two reviewer patterns, reviewer 0 must match reviewers 2 and 3. This forces S. A third reviewer pattern permits A at the hidden entry with every visible reply unchanged. No recheck of those fifteen entries can distinguish the two possibilities.

This happens on **exactly the same 96 records** that lost certainty in the earlier study when only one side was guaranteed to have at most two patterns. The comparison matched every record individually. In each of these 96 cases an error is possible even with perfect observations.

## Replaying the earlier questions

We reused the earlier question tree unchanged for up to nine clean replies. Each row scores the same 2,016 distinct tables requiring exactly one additional role on one side. The first three rows use identical evidence. The last row allows additional previously unasked questions, always excluding the target.

| Response to the evidence | Correct | Wrong | Uncertain | No explanation |
|---|---:|---:|---:|---:|
| Keep the original assumptions | 1,134 | 276 | 90 | 516 |
| Consider new roles only after a contradiction | 1,182 | 276 | 558 | 0 |
| Test new roles before committing | 708 | 0 | 1,308 | 0 |
| Then ask targeted follow-up questions | **1,632** | **0** | **384** | **0** |

Caution costs information. Of 1,182 initially correct decisions in the second row, 474 were withheld in the third. Additional questions recovered 414 of those, corrected 120 earlier errors and resolved 390 previously uncertain cases. The remaining 384 cases have an indistinguishable rival even with all visible replies. Of the 120 errors corrected, 40 took one more question.

On the original 520 tables, the number of definite and correct decisions changed from 448 to 340 on the same evidence, then to 360 after follow-up. None of those old cases produced a wrong prediction.

### A case the system repaired

For table `m1191`, the old explanation predicted S on the first nine replies. A competing topic split predicted A. The system asked reviewer 2 about topic 3. The reply S ruled out every remaining S prediction for the hidden case. All four surviving tables agreed on A. This withdrew support for the claim. The question never requested the answer at reviewer 0, topic 0.

## A contradiction can have more than one cause

In a separate test using all fifteen recorded replies, we also allowed one recording error under the original assumptions. Among 5,232 explainable records that contradicted the original clean model, **1,200** admitted both a bad record and a genuine need for a new role.

- In 768 of those 1,200, both routes already gave the same definite prediction.
- In 306 other records the system knew the discrepancy was a recording error but needed a recheck to recover all available predictive information.

A reliable recheck was a supplied capability in this test. The clean replay above used no such capability.

## Limits

This is a constructive test of one proposed repair operation. It does not establish open-ended invention of new concepts, independent discovery of the right role ceiling or a real change of policy. Allowing a third role on **both** sides reduces the 1,632 certain predictions on clean novel tables to 912. A later study would need evidence that justifies a restriction or exposes an exception independently of the outcome to be predicted.

[Methods, counts and reproduction](EVIDENCE.md) · [Initial plan](PLAN.md) · [Follow-up plan](FOLLOWUP.md) · [Paired results](paired.txt). Same-author checks only. L1 remains open. No formal qualification.
