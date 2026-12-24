# RI-WD-15 · When is it worth checking a relationship?

20 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · [WD-14](../conditional_disclosure/README.md) · Exploratory finite calculation

**Check a relationship when the answer can change what an existing record warrants.** After one withdrawal, with a two-access budget, that policy supports a safe next question in 1,536 of 2,048 histories. Every fixed pair reaches at most 1,024. Both methods can use exactly the same trusted relationship check. With two local records intact, a fixed local pair ties the best adaptive policy. The relationship check is an extra source of evidence whose availability is assumed.

## The decision

Each of two contexts has its own unknown bit r. For fresh independent fair inputs B,C,D, the protected bit A equals C if B = r and D otherwise. Given B, ask for one of C,D if both values of A remain possible after either answer **for every compatible rule**. Otherwise stop. The safe choice is D when B = r, C otherwise. A learner uncertain about r must stop. This robust criterion is stronger than uncertainty after averaging rules.

A historical record is a complete past example B,C,D,A. Each costs one access. When C differs from D the example identifies the rule. Matching values leave both rules possible. Each context has two records with independently sampled inputs. A source withdrawal removes its evidential authority. All recorded facts were generated truthfully. A new case shares only the context rule with past examples. There is no timing signal, content index or free copy.

## Read timing and the missing rival

The [initial plan](PLAN.md) preceded [enumeration](study.py). Each entry is the percentage of cases allowing a warranted next question at one record access. The notice concerns only the target context. “After target” means before the notice. All decisions see the notice.

| Rule premise and notice | Before target | After target, local | After target, other | After notice, local |
|---|---:|---:|---:|---:|
| Independent, intact | 25 | 50 | 0 | 50 |
| Independent, one withdrawn | 12.5 | 25 | 0 | 50 |
| Known shared, intact | 50 | 50 | 50 | 50 |
| Known shared, one withdrawn | 37.5 | 25 | 50 | 50 |

The other-context column is [post hoc](FOLLOWUP.md). It removes the apparent timing advantage under known sharing. [All address policies](rivals.py) confirm these optima, including 4,096 maps from the six target/notice states. The calculation marginalizes the three unread records. The fresh B only swaps which action is safe.

Ignoring a withdrawal produces 32,768 unsupported choices in 131,072 independent-rule withdrawal cases and zero actual exposures because old records stay true. In the same slice, deleting the sole identifying example loses the warrant in 32,768 cases. Where both identify, all 32,768 retain it. Across notices, incorrectly transferring an informative opposite record yields 192 unsupported choices in 384 reduced cases. Of those, 96 expose A. Apparent safety can hide a broken justification.

## Where a relationship can come from

Under the [transfer plan](TRANSFER_PLAN.md), all four rule pairs start possible. Each local record restricts one coordinate, so the remaining pairs form a Cartesian product. The [support check](transfer.py) finds nine nonempty products. Current equality or difference becomes certain only once both bits are determined locally. If both local bits were 0 and the sole evidence for the first is withdrawn, the second still equals 0. Both (0,0) and (1,0) remain possible. Reusing the earlier equality to recover the first bit would reuse the withdrawn source.

Allow a separate, accurate comparison of the **current rules** for one access. Of seven nonconstant binary partitions up to output reversal, only equality versus difference leaves both bits open on either answer and determines either bit given the other. A known difference supports transfer by inversion. This observation must have support that survives the withdrawal. Equality today establishes neither common origin nor future stability. Flipping the relation when solely relying on it exposes A for all eight rule-pair and B combinations. If the link is withdrawn, revoke dependent actions unless another live justification survives.

## Failed forecast and exact correction

I predicted no gain at two accesses. The first assertion equating the adaptive optimum with the fixed optimum failed at one surviving local record and budget two. Buying the comparison first does give only 50%. The mistake was assuming the second access had to be chosen in advance.

1. Read one other-context example. With probability one half it identifies that rule. Then buy the comparison, which determines the local rule in either case.
2. Otherwise read the surviving local record. It identifies its rule half the time. Stop if still uncertain.

Coverage is 1/2 + (1/2)(1/2) = 3/4. The expected number of comparisons is 1/2. Both branches cost two accesses. A fixed pair can contain at most one local record. Without a comparison, the other records cannot help. With one, only one record can be read. Either way coverage is at most 1/2.

| Live target records | Accesses | Local only | Best fixed, comparison available | Best adaptive, comparison available |
|---|---:|---:|---:|---:|
| 1 | 2 | 1/2 | 1/2 | 3/4 |
| 1 | 3 | 1/2 | 3/4 | 7/8 |
| 2 | 2 | 3/4 | 3/4 | 3/4 |
| 2 | 3 | 3/4 | 3/4 | 7/8 |
| 2 | 4 | 3/4 | 7/8 | 15/16 |

For n live local records, two other records and budget k, the adaptive optimum here is **1 − 2^−min(k,n+2)**. Along the path with only uninformative records, even a comparison leaves both target values possible. Each new record independently has probability 1/2 of being uninformative. This bounds success from above. For k positive, try up to min(2,k−1) other records, switching to the comparison on the first identifying example. If all fail, use the remaining accesses locally. This attains the bound. A fixed plan has to choose between up to n local attempts or reserving one access for the comparison. Random mixtures cannot beat the best deterministic coverage under this distribution.

The [second implementation](verify.py) groups complete histories by literal observations, independently optimizes the second query per first reply, and evaluates the constructive policy for budgets zero through five. With one live target, starting locally or with the comparison gives 1,024/2,048. Starting at either other record gives 1,536/2,048. With two live targets, the best fixed and adaptive pairs both give 12,288/16,384. Counts omit the symmetric target name and fresh B. These checks have the same author.

## Research decision

[Discover AI, Part II](https://www.youtube.com/watch?v=0EX_L0qZHzk&t=1697s) explains how existing memory informs a write. [Yuan, Wang and Benti, Table 5 and §5](https://arxiv.org/html/2612.27029v1) compare read schedules and describe interference. Their [released inference code](https://github.com/sdkyuanpanda/FWEM/tree/b7caf86a9abd2dc7090dc699e06edf59be0fafe2/fwem/models) separates writer, store and reader. Only the methodological question transfers here. FWEM does not supply this comparison. No neural memory was run.

Reuse the [earlier transfer counterexample](../../rule_transfer/README.md) before extending the family. The relevant question for [RI-BFSS work](https://github.com/etblink/relational-intelligence/pull/165) is which distinctions a summary must preserve to support a later request. Here dependency on a still-valid equality witness matters. No physical dynamics or new formal qualification follows.

Stop varying read budgets. Next seek an existing pair of records with a separately checkable relation, trace its dependencies, and remove the source supporting one side. If the relation collapses with it, keep the decision open. Compare with full recomputation and an ordinary exact learner given identical access. This study uses a supplied family and an assumed comparison channel. It does not learn a shared causal mechanism, validate a model or justify a deployment.

## Replay

Python 3.12.16, assertions enabled. The first two scripts use different multiplicities. Compare rates within the stated cases. The last script reads transfer.json.

~~~sh
set -eu
out=$(mktemp -d)
for entry in study:results rivals:rivals transfer:transfer verify:verification
do
  python3 "${entry%:*}.py" > "$out/run.json"
  cmp "${entry#*:}.json" "$out/run.json"
done
~~~

[Initial counts](results.json) · [Rivals](rivals.json) · [Transfer](transfer.json) · [Verification](verification.json)
