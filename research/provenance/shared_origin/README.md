# RI-WD-06 · Two analyses can share one mistake

19 December 2026 · [Plan](https://github.com/etblink/relational-intelligence/commit/396dc1a511abd4767ee681782810c43037e81f8a) · [Frozen test](https://github.com/etblink/relational-intelligence/commit/bae7ca56ed1c592ddf6b416e1995f9b7bcfc6dda) · [Results](receipt.json) · [Program decision](../../RI_CONSOLIDATION_2026_12_19.md)

**The original calculation passed.** A deliberate sign error in an isolated copy changed 16 of 73 answers while the entire primary results file stayed byte-for-byte identical. The detailed distance record and a previously archived point exposed the error.

## How the shared dependency was established

[RI-WD-05's audit](../assumption_diagnosis/audit.py) generates challenge answers with `planted`. The [distance study](../assumption_diagnosis/distance.py) imports that function. In all three cases the test checked that both modules resolve to the same Python function object. The two computations address different questions. They provide only one source for the intended cubic labels. The earlier formal coverage results and the distance argument do not certify that this source implements the intended experiment.

The [RI-WD-04 receipt](../evidence_adequacy/receipt.json) gives a point chosen before either RI-WD-05 analysis. At displacement (0, −1, 1, −1, 1, 0) the intended value is 2. The altered version gives 0, reversing the decision. A separately coded check enumerates triples with zero sum and a total movement of at most two units. With zero-based indices, the intended veto applies exactly when z₁ lies outside {0,1} and z₄ is nonzero. This test avoids the later generator. The investigator, intended contract and some mathematical premises are still shared.

## Controlled intervention

[check.py](check.py) verifies the pinned files and copies only the required inputs to temporary directories. It runs both original consumers under each condition. The alternate expression reorders factors. The fault changes the factor z₁−1 to z₁+1. All other trial inputs had the same digest.

| Condition | Changed labels | Earlier point | Primary results identical | Detailed distance record identical |
|---|---:|---:|---|---|
| Original | 0 | 2 | Yes | Yes |
| Reordered factors | 0 | 2 | Yes | Yes |
| Reversed shift | 16 | 0 | Yes | No |

All three runs gave eight rejected points, minimum compatible degree three, and distance eight to a quadratic explanation. The shift exchanges the old and new sets of eight rejected points. Negating the displacement preserves the symmetric menu and the family of degree-bounded polynomials. This explains why the scalar conclusions survive. The two fields that changed are `halfway_rejections` and `nearest_tables_by_flipped_points`. Comparing the complete second receipt was already a useful safeguard.

## What to revalidate

| Claim | Decision after the intervention |
|---|---|
| The intended cubic labels were used | Reject the altered copy on the earlier witness. Check the complete table before reuse. |
| Which points separate the explanations | Recompute the affected lists. A scalar distance cannot reconstruct them. |
| Minimum degree and distance in the reflected example | Retain for this transformation, justified by symmetry and replay. |
| Other seven trial inputs | Keep the input records. The digest check covers their values in this intervention. |
| One erroneous upstream source can be treated as one flipped bit | Reject that inference. One edit changed sixteen labels. |

This is a concrete use of [Aster origin witnesses](../../aster_origin_witness/README.md), [shared errors](../../protected_edits/shared_errors/README.md), [grouped conflicts](../../quantum_information/RI_CONFLICT_REPAIR_RESULTS.md) and [selective revalidation](../RI_SELECTIVE_REVALIDATION_RESULTS.md). Group evidence by the dependency relevant to the claim. Two analyses can share a generator while checking distinct consequences. A shared dependency shows exposure. Establishing an actual error requires a distinguishing observation and grounds for trusting it.

## Reproduction

From this directory with Python 3.12.16, SymPy 1.14.0 and assertions enabled, run the quick current-source check first. It reads both current consumers and the pinned earlier witness. A menu change requires a new scope decision.

~~~sh
python3 guard.py
~~~

For the three isolated replays at the [baseline](https://github.com/etblink/relational-intelligence/tree/46cfbb7d50e52e204d4db0d73ba0f44ce20c1dff), run the following from the checkout containing this study. The full test pins historical inputs and should stop if they have changed.

~~~sh
set -eu
out=$(mktemp -d)
python3 check.py > "$out/receipt.json"
cmp receipt.json "$out/receipt.json"
~~~

The quick check passed all 73 original labels. Additional manual controls caught both the reversed shift and a separate one-point change at the origin that leaves the earlier witness intact. The complete run compared six consumer executions against archived bytes. Same-author exploratory L1 evidence. No historical receipt was overwritten. This does not detect undisclosed dependencies, establish probabilistic independence, or qualify a deployment.
