# RI-WD-03 · When can a learner repair its own success test?

19 December 2026 · Exploratory L1 · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Plan](https://github.com/etblink/relational-intelligence/commit/857d9dbe2a48d5459d537ac5fdbea31daf878014) · [Frozen learner](https://github.com/etblink/relational-intelligence/commit/89f6eb5793c1adb1d66706f735860c917d982e55) · [Primary results](result.json) · [Follow-up results](followup.json)

**The learner found a passing change that broke a protected response, reconstructed both requirements from examples and compiled a check using three extra readings.** It needed trusted judgments and a structural promise. A separate test shows why the judgments alone cannot establish that promise.

## One concrete mistake

[RI-WD-02](../fixed52_moment_dependency/README.md) showed how an incomplete computation can pass a final inequality. In this second task we use the two observables from [RWSP-01](../../protected_edits/README.md). A change D should leave X unchanged and increase Y by one. Checking only their combined response accepts both of these edits.

| Change on X | Change on Y | Combined | Correct? |
|---:|---:|---:|---|
| 0 | 1 | 1 | Yes |
| 1 | 0 | 1 | No |

The first line was supplied through one valid example. The learner generated the second while testing changes that keep the combined score constant. This rejection establishes that the original check can fail.

## What was given

The [archived calculation](../../quantum_information/bfss_witness_scrambling_check.js) gives two disjoint triples of signed monomials in [this record](../../quantum_information/bfss_witness_scrambling_results.json). The original order of masks is 65, 130, 260, 126, 189, 315. Each synthetic coordinate is the signed contribution of the corresponding term to a linear response. The judge converts back to individual responses, including the negative coefficient at mask 189, then evaluates the archived expansions directly. The source replay checks the underlying algebra. The edits, measurement menu and interface are investigator choices.

The learner receives an accepted vector a, the rule that every correct answer sums to one, and a source of reliable yes/no judgments about a plus a unit transfer from one coordinate to another. Valid responses are promised to form an affine subspace over the rationals. The learner receives neither the dimension of that space nor the grouping of terms. Its failure or success concerns this restricted problem. The investigator knew the target. No model, deployed weights, or autonomous choice of values is involved.

## How the rule was recovered

Translate by a. The old check allows the five-dimensional space of changes summing to zero. One rejected transfer cuts the upper bound on the valid dimension to four. Four linearly independent approved transfers give a lower bound of four. The bounds now agree, so every valid change lies in the span of the approved ones. The learner takes the annihilator of that span and evaluates its rows on a to recover the required constants. In the archived order this yields

$$
z_0+z_1+z_2=0,\qquad z_3+z_4+z_5=1.
$$

For the [RI-LEAN-06 coverage result](../../formal/RI_LEAN_06_RECEIPT.md), the state is a translated six-vector, the observation map M collects the total and permitted pair readings, and T contains those inferred constraint rows. The [checked source](https://github.com/etblink/relational-intelligence/blob/46f8717a50653bc91fc41327b416e1597d0ec2a5/research/formal/RI_LEAN_06_Coverage.lean) proves determination iff kernel inclusion, linear factorization and a defect criterion. The learner finds an exact factor F with FM = T. This application and the query bounds below have no new Lean qualification.

**Future checks cost three extra pair sums** when the total is already available and each distinct pair sum costs one. Read the three edges of the first triple. Half their sum recovers its total. Subtract that from the pooled reading for the second. Every smaller menu fails. For each of 20 assignments of the protected triple, a separate search found integer changes in the observation kernel that alter the required response for all 121 menus of sizes zero through two. The primary receipt also gives a witness for removing each chosen reading. Prices apply to the specified interface. A direct probe of the protected total would change the problem.

## Outcomes and cost of inquiry

| Validator | Correct approvals | False approvals | Correct rejections | False rejections |
|---|---:|---:|---:|---:|
| Combined score alone | 342 | 1,344 | 13,939 | 0 |
| Reconstructed test | 342 | 0 | 15,283 | 0 |

These counts exhaust the 15,625 integer points from −2 through 2 on each coordinate. This grid includes calibration examples. The derivation above supplies the extension to rational inputs under the premises. This is neither a blind dataset nor an empirical estimate of field accuracy.

| Calibration method | Questions on original order | Worst case over 720 orderings |
|---|---:|---:|
| All transfers, one orientation per pair | 15 | 15 |
| Smallest uniform fixed schedule for this certificate | 12 | 12 |
| Frozen adaptive learner | 13 | 13 |
| Follow-up that also skips forced rejections | 7 | 7 |

The primary learner averaged 9.5 questions and lost to the fixed schedule in the worst case. We retained this finding and [specified a follow-up](https://github.com/etblink/relational-intelligence/commit/fc201f57bf8bd9d5d82c628455578f220f1d04d7) before running it. The orderings are relabelings of one problem. A question means a call to the membership judge, separate from the three readings used on each future edit.

For a fixed schedule, each possible triple needs at least two internal edges to span its approved differences. Otherwise a smaller valid affine set through the anchor can agree on every queried transfer. Every triple has at least two edges if and only if the omitted edges form a matching. At most three edges can be omitted. Exhaustive enumeration of all 32,768 schedules found 15 schedules attaining twelve.

The follow-up connects coordinates whose difference is approved. Any two coordinates connected by a path have an approved difference by linearity. Once a transfer between two components is rejected, every transfer between those components must fail. Otherwise an approved transfer plus within-component differences would reproduce the rejection. This removes six redundant calls on the original order. All inferred replies agreed with the direct judge, and the same certificate was recovered in all 720 orderings.

**Seven is the deterministic worst-case minimum on these balanced splits when the learner must remain sound for arbitrary affine subsets through the anchor.** Fix a common anchor and vary the ten balanced splits up to complement. For any first two questions the judge can answer no twice. Enumeration of all 225 ordered pairs of questions leaves at least three splits consistent with both answers. Each true split needs four independent positive answers, since otherwise the smaller affine span of positive examples is indistinguishable. With a six-question budget all four remaining answers would have to be positive for every surviving split. That produces one transcript for several distinct goals. Hence at least seven calls are necessary. A prior guarantee of a two-group partition, other queries or permission to abstain on those splits changes this bound.

## When to abstain, and when the method can be wrong

- When the pool was already sufficient, five approved transfers recovered it and the compiler requested no additional readings.
- One question before the primary learner finished on the archived order, dimensions three and four were still possible. It withheld a rule.
- Two affine alternatives impose weighted sums fixed at the anchor, with weights (0,1,2,3,4,5) and (0,1,3,2,4,5) respectively, alongside the pool. Both reject every permitted transfer and disagree on (1,−2,1,1,0,0). Both learners abstained after 15 calls.
- Removing a single valid point can violate affinity without affecting any observed reply. The primary learner falsely approved that exception. The follow-up also exhibits a valid point outside **both orientations** of all unit transfers, (0,0,0,3,−2,0). Excluding it changes no permitted judgment. Agreement on these queries cannot establish affinity. The same issue applies if the judge itself omits a requirement.

The next useful test is whether an additional source can challenge the affine assumption or expose a shared mistake in the judgments. A self-check that relies solely on this query family cannot settle that question.

## Reproduction

Run from this directory with Python 3.12, SymPy 1.14.0 and Node 24.24.0. Leave assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
node ../../quantum_information/bfss_witness_scrambling_check.js > "$out/source.json"
cmp "$out/source.json" ../../quantum_information/bfss_witness_scrambling_results.json
python3 audit.py > "$out/primary.json"
cmp "$out/primary.json" result.json
python3 followup.py > "$out/followup.json"
cmp "$out/followup.json" followup.json
~~~

[learn.py](learn.py) is the frozen learner. [audit.py](audit.py) supplies the judge, scoring and minimum-menu counterexamples. [followup.py](followup.py) implements the additional deduction and checks the lower-bound cases. The initial audit stopped on an incorrect relative path before reading the data. Correcting its repository root left the learner unchanged. The fixed-schedule enumeration extends the original all-pairs baseline. Same-author verification only. No mathematical repository edits, gate change, operational authority or scientific qualification.
