# RI-CR-01 · What information is sufficient for this answer?

21 December 2026 · Exploratory L1 · [Plan](https://github.com/etblink/relational-intelligence/commit/ea3dae185e872c61be0699d58156f9e031975fb4) · [Initial data and follow-up plan](https://github.com/etblink/relational-intelligence/commit/a23d34a21942ee58be190d80f4d0115c55a2443f) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

**A partial description can justify a particular answer. Its validity can change when we ask a finer question or withdraw a premise.** We tested this in two different mathematical settings. The first concerns which averages vanish, the second which coefficients can be inferred from invariance.

| Minimal question | Result and limit |
|---|---|
| Does cancellation require the full law to be reflection symmetric? | [No for a restricted set of weights](REFLECTION.md). A signed sum in each accessible cell exactly captures the worst possible error. The complete reflection-orbit test does require symmetry. |
| When can a correlated Gaussian pass? | [A finite span criterion](REFLECTION.md#a-criterion-for-correlated-conditional-gaussians) is necessary and sufficient for the stated Gram weights. Six of 729 exact cases pass despite failure of the single-direction reflection. Outside the Gaussian family even equal means and covariances can give different answers. |
| How much of the fermionic seed can relations determine? | [In the pinned modular chart](SEED.md), the first two occupation groups and a scale convention fix six coefficients while ten dimensions are still free. Both mixing generators give the same local relations. A nonmixing control contributes zero rank. |
| Can we retain only the smallest current basis? | Fifteen source rows determine the intact line. Preserving the full solution space for every group withdrawal using only rows retained under their original group requires 24. The proof and a lost inference are [recorded here](SEED.md#when-the-smallest-current-summary-fails). |

## Evidence and scope

The [mathematics review](https://github.com/etblink/math/commit/9133be8812ccf0e01f9270a3b6caf655678519da) independently assessed the [RI-LEAN-07 baseline](https://github.com/etblink/relational-intelligence/tree/0712ec3f024da95e74fe63b435e360e16067c755/research/formal). We checked the RI receipt, integral source and structure argument against the three blob IDs in that review. Preserve the Gaussian transfer and matched-radial classification for reuse. The qualified BV and BW work stays closed. The present analysis does not use the 415 classes as a cache for correlated consumers.

We consulted the mathematics [atlas](https://github.com/etblink/math/blob/9133be8812ccf0e01f9270a3b6caf655678519da/research/maintenance/knowledge-atlas/README.md), its historical V7 index and rotation supplement, and the later [handoff](https://github.com/etblink/math/blob/9133be8812ccf0e01f9270a3b6caf655678519da/research/maintenance/PROJECT_LEAD_HANDOFF_2026_12_19.md). The later seed certificate and active handoff supply scope beyond the index. [RI-LEAN-06](../formal/RI_LEAN_06_RECEIPT.md) already supplies the abstract linear factorization and defect criterion. [Earlier finite witness work](../quantum_information/RI_WITNESS_SUFFICIENCY.md) supplies the observation-fiber question. [Revision-safe abstraction](../quantum_information/RI_REVISION_SAFE_RESULTS.md) motivates testing withdrawals. Those receipts do not qualify the new probability arguments, finite arithmetic or donor-to-native correspondence.

## A model-independent test for justified answers

1. State the requested quantity, observable information, allowable operations and which assumptions could change. Include how the information was obtained. Knowing that a statistic would suffice does not grant access to it.
2. Treat descriptions as interchangeable for a particular answer only if they agree on that answer in every allowed context. Equal first and second moments suffice for a Gaussian law with those premises. The six-draw counterexample defeats that rule after a family change.
3. Produce a checkable justification, an error bound or a pair of compatible alternatives with different answers. For inconsistent premises first report a conflict. A certificate from inconsistent constraints is vacuous.
4. Seek additional evidence only when it can separate relevant alternatives. Recheck the justification after a premise changes. A lossy summary may call for reopening source evidence even when the original answer happened to be correct.

[ask.py](ask.py) is a small executable example. For a coordinate in the normalized finite-field chart and a set of available groups it searches increasing subset sizes. It gives a combination of source equations and the anchor, or a kernel perturbation changing that coordinate while preserving all available observations. It constructs the answer from the available equations. The stored direction is used only for testing. Existence of a consistent normalized solution is checked separately for the pinned matrices and inherited by all their subsets. Exhausting two mixing generators, 64 availability patterns and 16 targets yields **422 minimum-group certificates and 1,626 ambiguity witnesses**. Minimality counts groups, each charged one. This is a calculation on precomputed relations. It establishes no savings in constructing the source representation.

For example, query coefficient 3. With all groups available the answer is −4 modulo p from groups 2 and 6. Remove group 6 and a concrete perturbation changes that answer even if every other group is present.

~~~sh
python3 -B ask.py 3
python3 -B ask.py 3 --keep 2 10 14 18 22
~~~

This is a testable standard for reasoning across methods. The relevance to Logos is the demand for a justification that can be checked. Adaptability here means revising what remains warranted after evidence changes. No cognitive mechanism, machine consciousness or physical interpretation is inferred. The natural IBI question in the [seed analysis](SEED.md) concerns what overlapping constraints determine before selecting coordinates and scale.

## Separate question about indirect benefit

The [prior incentives study](https://github.com/etblink/relational-intelligence/tree/0e1c671dc6af2a90baad7ee7a1a86cb2c1eb6ec5/research/modeling_excellence/intervention) leaves open whether helping always returns some benefit to the helper. We used a deliberately small three-participant example, independent of the seed and reflection results.

An accepted offer from A gives B an additional option at time one. B may decline the offer or keep the new capability without sharing. If B shares, C gains a service at time two. At time three C may enable a benefit of 16 to A. B never pays A. A discounts by one half per step and pays a cost of one or three on acceptance. A declined offer costs zero by assumption. The [16 cases](reflection.json) under returns list acceptance, sharing, return link, cost, B's option count, C's gain, A's discounted gross return and A's net change.

| Accepted and shared | Gain at C | Discounted return to A | Net for A |
|---|---:|---:|---:|
| Link present, cost 1 | 1 | 2 | +1 |
| Link present, cost 3 | 1 | 2 | −1 |
| Link absent, cost 1 | 1 | 0 | −1 |

The change to the return link preserves B's expanded options and C's gain. It defeats the necessity of an indirect material return in this model. A positive return and covering the cost are different claims. We did not model every possible good, the value of the act in itself, long-run persistence, strategic selection or the experience of love. The example cannot settle the broader philosophical question. The [charter](../../charter/FOUNDATIONS.md) keeps Agape distinct from an instrumental payoff.

## Replay

The following uses Python 3.12.16, standard library only. It checks compact evidence, including independent elimination and polynomial moment calculations, without a donor checkout.

~~~sh
set -eu
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 -B reflect.py > "$out/reflection.json"
cmp reflection.json "$out/reflection.json"
python3 -B check.py > "$out/checks.json"
cmp checks.json "$out/checks.json"
python3 -B ask.py --test
~~~

For the upstream replay set MATH to a read-only checkout of etblink/math at 9133be8812ccf0e01f9270a3b6caf655678519da. Only three source files under the indicated directory are consumed. [seed.py](seed.py) checks their Git blob IDs, runs copies in a temporary directory, and extracts the actual generator images. This step used NumPy 2.3.5 and SciPy 1.17.0. The temporary workspace keeps generated donor results outside the source tree. Numerical mode preparation may depend on the environment. A mismatch deserves investigation before reuse.

~~~sh
set -eu
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B seed.py "$MATH/research/computational/python-first-20261124/bfss-physical-implication/local-exact" > "$out"
cmp seed.json "$out"
~~~

All new checks are same-author work. Lean was deferred because the linear criterion is already checked and the probability extension currently has no native consumer. The upstream extraction does not independently verify the donor program. No change to L1, O5, the donor repository, operational authority or architecture. The next discriminating test is whether a bounded, noisy observer can detect when its declared Gaussian or reflection premise has ceased to hold. Any such test must specify which additional measurements are actually available.
