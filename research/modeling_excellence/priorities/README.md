# RI-ME-02 · What did the reviewer protect when they changed course?

21 December 2026 · Exploratory L1 · [Plan](https://github.com/etblink/relational-intelligence/commit/ea12438e596d81333dfec37f9a29490f0f5d693b) · [Initial results and follow-up question](https://github.com/etblink/relational-intelligence/commit/0ecb63485ba39082f55ad3315e444f4f4dfa830e) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

**Watch both the changes and the refusals to change.** In 243 matched situations, the teacher kept the same choice when personal waiting time disappeared. In 67 of 81 comparisons, the teacher changed course as evidence became redundant. Together those observations separated two priorities within a specified model. A different rule reproduced every demonstration and still made 504 costly choices on new cases.

## One demonstration that matters

A reviewer has already passed check A. Checks B and C remain. Either can reject the proposal. Both must pass for acceptance. B inspects two new sources. C inspects one. Each independent source fails with probability 1/4, so B can reject with probability 7/16 and C with probability 1/4. Each takes one unit of the reviewer's effort. B also takes one unit of a colleague's time.

When the reviewer waits for the colleague, two decision rules choose C first. One counts the colleague's time. The other counts only the reviewer's own delay. **Let the reviewer move on immediately while the colleague still has to do the work.** The two rules now separate.

| Expected cost after removing the wait | B first | C first | Choice |
|---|---:|---:|---|
| Effort plus burden on colleague | 41/16 | 40/16 | C |
| Effort plus reviewer's delay | 25/16 | 28/16 | B |

For the first rule, C can spare the colleague work on a quarter of cases. The synthetic teacher stays with C. A learner observing only the final acceptance or rejection cannot tell the rules apart. This comparison is about the effect of a supplied priority. It does not establish compassion or any other private motive.

## What was learned

We stipulated the teacher's criterion as minimizing expected effort plus contributor burden. A symbolic learner knew the available checks and their costs, the stopping rule and a set of rival explanations. It received first choices without an explanation. It tested four ways to account for shared sources crossed with 25 possible weights. The cost of a performed check is

$$
e+u h+v t,
$$

where e is investigator effort, h is contributor burden, t is waiting time, and u and v independently range over 0, 1/4, 1/2, 3/4 and 1. Equal costs select B. This fixes effort as the unit. There is no model training or human participant.

| Information given to the learner | Rules remaining | What the record determines |
|---|---:|---|
| Final dispositions alone | 100 | All orders give the same verdict on each world. |
| 243 ordinary choices with t = h | 5 | Conditional risk and u + v = 1. |
| Ordinary menu plus the example above | 1 | u = 1 and v = 0 on the quarter grid. |
| Both full menus, 486 choices | 1 | Same rule, including when weights vary continuously in the unit square within the conditional model. |

All ten pairs of ordinary survivors disagree somewhere on the no-wait menu. A learner choosing the most even split without seeing the answer used two additional demonstrations. A teacher who knew the answers needed just the one above after the ordinary menu. With no initial archive, three carefully selected demonstrations suffice and no two do for this teacher in the 100-rule family. These are different information budgets.

### Three examples instead of an archive

Each pair in the table lists B then C. C is fresh in all teaching examples. Overlap counts B's two sources that A already checked.

| Wait | Overlap | Effort | Burden | First |
|---|---:|---|---|---|
| Equal to burden | 0 | 3, 3 | 2, 0 | B |
| Equal to burden | 1 | 3, 1 | 1, 2 | C |
| None | 1 | 3, 1 | 0, 2 | B |

Each demonstration excludes a set of wrong explanations. The union of these three sets covers all 99 rivals. The primary search discarded dominated sets. The second calculation kept all distinct sets and exhausted every smaller subset. This is a hindsight teaching result. It does not guarantee that three unguided observations suffice.

### Is the result an artifact of the grid?

The single no-wait example chooses C exactly when u > 3/4. On a grid spaced by 1/16, four values survive along u + v = 1. Its apparent precision depended on grid spacing.

The complete menus give a stronger result under the assumed tie preference. With one fresh source in each check, let s denote u+v in the ordinary menu and u in the no-wait menu. If B has effort 1 and burden 1 while C has effort 2 and burden 0, choosing B implies s ≤ 1. Swap those costs and another B choice implies s ≥ 1. Taken together, these examples force s = 1 in each menu. Thus u = 1 and v = 0 within the conditional additive model. Exact equality uses deterministic ties and exact costs. It should not be read as a precision estimate for people.

**Counterexample outside the model.** A rule counting effort plus the larger of burden and waiting time agrees identically on both menus because delay never exceeds burden there. It differs on 684 of 8,100 transfer cases. Of these, 180 are tied under the teacher's objective and 504 cost more. The [follow-up](boundary.json) gives an explicit case. A next demonstration should make delay exceed the associated burden. This rival was identified after the first calculation.

## Recovering source relationships

The check records point to separate record IDs, which in turn point to source IDs. The learner follows these links, then compares source sets. No duplicate flag is supplied. The meanings of the links, reliability of the provenance, failure model and candidate ways of using the overlap are supplied.

After A passes, a pending check with m distinct sources outside A can reject with probability 1 − (3/4)ᵐ. Thus B's probability drops from 7/16 to 1/4 to zero as overlap increases. The following patterns occurred in both menus when only overlap changed.

| B with no overlap | B with one overlap | B with full overlap | Cost settings |
|---|---|---|---:|
| B first | B first | C first | 50 |
| B first | C first | C first | 17 |
| C first | C first | C first | 14 |

Renaming roots and records, reversing B's input fields and editing an unrelated note together left predictions unchanged. The transfer menu also allowed C to reuse a source from A or B. For two checks only, the expected cost of B first is its own cost plus the probability B passes times C's cost. It does not require B and C to be independent of each other.

### New situations

The test varies source combinations, efforts and burdens, using only held-out delay pairs (0,2) and (2,0). Of 8,100 cases, 900 tie under the teacher's objective. Each row counts a different rule on the same cases. Excess is measured against the teacher's stipulated objective.

| Rule | Matched first choice | Different but tied | Costly differences | Mean excess |
|---|---:|---:|---:|---:|
| Ignore links | 6,464 | 76 | 1,560 | 229/2160 |
| Discount only exact repetition of A | 6,588 | 324 | 1,188 | 27/400 |
| Treat any overlap as complete redundancy | 6,372 | 540 | 1,188 | 4/45 |
| Conditional risk, count waiting instead of burden | 6,633 | 261 | 1,206 | 227/2880 |
| Fitted conditional rule | 8,100 | 0 | 0 | 0 |

Before the no-wait demonstrations the five compatible rules agreed on the exact action in 6,633 cases. A common optimum existed in another 405. In the remaining 1,062, compatible priorities required opposite actions. After both menus, all 8,100 decisions were determined in the supplied family. The teacher is in that family by construction.

### When should the learner request a missing link?

Hide either of B's references. Ignore the ordering of its fields. This gives 4,050 distinct partial views, each consistent with four underlying sources for the hidden field. Ask for the link only when **no single action minimizes cost across every completion**. A missing link alone is insufficient reason to interrupt someone.

| Policy | Link requests | Partial views where a positive loss remains possible |
|---|---:|---:|
| Always request | 4,050 | 0 |
| Reproduce the exact teacher choice | 828 | 0 |
| Preserve an optimal action | 612 | 0 |
| Never request, choose as well as possible from the view | 0 | 612 |

The last column is a worst-case possibility per view. No price or probability distribution was assigned to the missing link. Among the 3,438 safe views, B is always preferred in 2,484 and C is strictly preferred in 738. In another 216, C is always optimal but the teacher sometimes chooses B on a tie. Copying that convention requires 216 extra requests. Restoration left zero unresolved actions over 16,200 view-completion pairs. Each complete case appears twice.

For a necessary request, let A cover sources 0 and 1. B cites 0 and a missing source. C cites 2. B costs 1 and C costs 2 under the fitted objective. If the missing source is 1, C should go first. If it is 3, both checks have equal residual risk and cheaper B should go first. Choosing the wrong order costs 1/4 in either world. If C costs only 1, C is safe in both worlds, even though exact imitation can require the missing source.

This uses the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) for exact action and its decision counterpart for ties. For a partial observation, intersect the sets of optimal actions over its compatible worlds. A guaranteed optimal decision exists exactly when that intersection is nonempty. A policy seeing the same observation in every such world has to select a common action. Conversely, selecting any action in the intersection suffices. This comparison connects [reviewer burden](../../provenance/reviewer_burden/README.md) and [shared origins](../../provenance/shared_origin/README.md) to the [first study](../README.md).

## Reproduction and limits

[Plan and menus](PLAN.md) · [Primary code](study.py) · [Results](results.json) · [Scope check](BOUNDARY.md) · [Interval code](boundary.py) · [Separate check](check.py)

Python 3.12.16, standard library, assertions enabled. The separate check enumerates joint outcomes of the three remaining independent sources, reconstructs both menus and verifies the costs, counts and minimum demonstrations. Same author and assumptions throughout. No independent adjudication, model inference, LAB-0, architecture change or qualification.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 boundary.py > "$out/boundary.json"
cmp boundary.json "$out/boundary.json"
python3 check.py
~~~

In results.json the hypothesis list uses integer quarter weights. Choice 0 denotes B and 1 denotes C. Demonstration keys order mode (0 ordinary, 1 no wait), overlap, B and C effort, then B and C burden. Transfer terms list efforts, burdens and delays in that order. A signed gap is C-first cost minus B-first cost. Numeric suffixes 64 and 16 indicate multiples of 1/64 and 1/16 respectively. Zero-count categories may be absent. The partial view code C_tie denotes a common C optimum with a variable preferred action.

**Decision.** Retain contrasting situations, alternatives, stable relationships and what each choice costs other people. Test the outside rival before attributing a stable priority to a demonstrator. This study demonstrates identification under supplied assumptions. It does not demonstrate that a learner spontaneously values another person's time or has adopted a human attitude.
