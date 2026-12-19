# RI-WD-01 | Which conclusions survive evidence withdrawal?

19 December 2026 Pacific · Provisional L1 · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/50adeb882694c61f4220b2c23c48872dc75d6f00) · [Pre-transfer implementation](https://github.com/etblink/relational-intelligence/commit/abc693251249eba6e36502d62d8f070190da621e)

**A learner can recover every minimal sufficient evidence set from controlled withdrawal answers under a fixed monotone evaluation rule.** It needs access to combinations of inputs. Testing one withdrawal at a time can miss two records that back each other up. Even all possible answers can leave the internal dependency graph ambiguous.

## Why this matters to selective revision

[RWSP-08](../../protected_edits/rollback/README.md) computes a counterfactual repair assuming a later requirement still applies. Before invoking that repair, ask whether the later requirement retains a valid justification. [Selective revalidation](../RI_SELECTIVE_REVALIDATION_RESULTS.md) supplied the links to its evaluator. [Declaration intake](../RI_DECLARATION_DEPENDENCY_RESULTS.md) found visible source references. This experiment withholds all links from the query procedure and recovers the sets sufficient for each evaluator output.

For the mathematics record, the earlier R1 failure can be documented by a receipt or a prior audit. Remove either and that historical statement still has support. Remove both and it loses support. The audit alone cannot document every other claim made by the receipt. In particular, the inspected R2 proof and consumer matches together need the receipt, source match and consumer match. A documentary gap leaves the historical run outcome unchanged.

Aster gives a different example. In the first [transfer record](aster.jsonl), packet ++++, reading REEM0, version now, Fold has two sufficient pairs, {G2,W2} and {M2,W2}. Withdrawing G2 preserves Fold support via M2 and W2. Also withdrawing M2 removes it. Withdrawing W2 alone removes both routes. Ring opposition from G1 survives all those withdrawals. These predictions are conditional on the reading, source grouping and version.

## What the learner knows

In each setting there are n anonymous input slots and m flags. A question retains a chosen subset and returns all m bits. This is simulated access to an existing evaluator. No edge list, proof sets, term meanings or expected outcomes enter [the learner](learner.py). The experimenters knew the fixtures. The harness can afford complete enumeration for scoring. Its cost is separate from the logical questions the method needs. No source is actually removed.

For each bit assume that turning on more inputs cannot turn a true result false. In Aster, support and opposition are separate flags. A shift from support alone to conflict can add opposition while leaving support present. Treating the composite status as one ordered bit would be unsound. We tested monotonicity on every adjacent pair of masks for both tasks, including each version separately.

For a proposed retained set X, a queried true subset proves true. A queried false superset proves false. Otherwise leave the bit unresolved. This is sharp under just the stated premise. One compatible completion makes true exactly the upward closure of the true answers. Another makes false exactly the downward closure of the false answers. They disagree on every unresolved bit. Inconsistent replies invalidate the contract. An unobserved violation of monotonicity can still defeat the inference.

After complete determination, retain every minimal true set. A new retained set passes precisely when it contains at least one such set. For a fixed evaluator the union of all minimal true and maximal false masks across outputs is a lower bound on the number of questions required for exact recovery. Changing one boundary bit at its mask preserves monotonicity and all answers elsewhere, so a method correct for arbitrary monotone outputs must query that mask. The boundary also suffices once known. It is unavailable to the method at the outset.

## Test and cost

The [primary wrapper](original.js) exposes the original [nine documentary predicates](../RI_SELECTIVE_REVALIDATION_PLAN.md). [Primary scoring](primary.py) first reproduced the previous 24-event output byte for byte. The nine flags are supplied access, match and premise indicators. All 512 masks are hypothetical, including combinations that may be inaccessible outside the fixture. The [transfer](transfer.py) uses all 16 signed packets, eight default readings and two snapshots from [the archive](../../archive_revision/prototype.py). Each of 256 settings has six active findings and six output bits. Its 64 masks are scored separately. The reading is held fixed within a setting.

All procedures start with full retention and each single deletion. Predicting the union of individually lost flags for multiple deletions made 128 errors in 4,518 unseen documentary labels and 8,064 in 87,552 unseen Aster labels. Every error was an unsupported positive. With the same initial information the monotone rule made zero wrong definite predictions and left 1,496 and 39,808 labels respectively unresolved. The absence of errors is conditional on these fixtures and the monotonicity contract.

We then allowed n+1 more questions per setting, for a cap of 20 or 14 in total. Every method skips completely determined masks.

- **Few deletions first** tries the largest remaining evidence sets first.
- **Adaptive** counts how many unknown labels each possible answer would force by monotonicity. For each output it takes the smaller count and sums those minima. It maximizes that score, then the sum of both counts, then prefers the smaller deleted mask.
- **Few retained first** tries the smallest remaining evidence sets first. We added it [after seeing the primary run](COMPARISON.md), before running Aster. Both fixed methods break ties by smaller deleted mask.

### Short budget

Count only labels on masks that **none of the three** asked about at the budget checkpoint. These are 4,248 documentary and 55,392 Aster labels. Every definite prediction matched direct evaluation.

| Method | Documentary resolved | Aster resolved | Aster unresolved |
|---|---:|---:|---:|
| Few deletions first | 2,982 | 32,942 | 22,450 |
| Adaptive | 3,326 | 40,958 | 14,434 |
| Few retained first | 3,679 | 47,755 | 7,637 |

The first two methods spent all 3,584 available Aster questions. Few retained first spent 3,568, finishing four settings early. In the originally planned two-method comparison, adaptive resolved 3,404 versus 3,068 of 4,338 common unseen documentary labels and 49,830 versus 40,688 of 66,048 common unseen Aster labels. Adding the third method changes the shared evaluation set.

### Complete recovery

| Questions including the initial probes | Documentary | Aster across 256 settings |
|---|---:|---:|
| Every mask | 512 | 16,384 |
| Few deletions first | 464 | 14,500 |
| Adaptive | 101 | 7,758 |
| Few retained first | 145 | 8,256 |
| Mandatory boundary | 18 | 2,808 |

All three methods recovered all nine documentary flags across the full domain and matched every literal Aster proof set. Of 1,536 Aster output instances, 448 had no support route for that bit and 608 had multiple routes. There were 1,952 minimal sets in total. The learner was fixed before transfer. It had no training phase. The common checks and the two tasks share authorship.

For these settings, start with small retained sets when the question budget is tight. Adaptive querying used fewer calls to finish. Neither result establishes query optimality, fastest runtime or superiority on larger archives. The implementation precomputes subset relations over all masks and scans candidates. The primary wrapper also materializes the full table for evaluation. The query counts measure information access only. Repeating the study on larger lattices would incur exponential work.

## Limits and next decision

Even perfect withdrawal results cannot always distinguish a direct dependency from a mediated one. Let C equal the conjunction of two inputs. E can either read C or compute the same conjunction directly. Every intervention on those two inputs yields identical (C,E). To distinguish the mechanisms would require a trusted trace or a justified independent intervention on C. A source citation, admission authority and an evaluator's behavioral dependence are separate facts.

The practical consequence for RI is to retain **alternative sufficient routes** alongside a conclusion and its version. On a withdrawal, test those routes before applying rollback. If coverage is incomplete, use the bounds above and preserve uncertainty. If the evaluation rule, interpretation or authority changes, revalidate the premise first. A failed positive check alone is no authorization to retract a claim or modify an operational system.

This settles the bounded question with simulated access. The unresolved gap is obtaining valid withdrawal answers for an actual research claim without assuming a complete evaluator. Stop the synthetic comparison here. An independently checkable provenance trace would be more useful than another query-order variant.

## Reproduction

Run from this directory using Python 3.12.16 and Node 24.24.0. Only standard libraries are required. [Pinned inputs](https://github.com/etblink/relational-intelligence/tree/0e2980832088c48a608ec35e292be852bc9d4ff4/research) have Git blobs 36ea32949eb8d744b60603093f6194ea86346198 for the original JS, 55cf558fbb9849d3ddca0395f48fb8bf03e25d81 for its published replay, 7635ea92ae4882e992f0e0426b1d6d7d5fab66af for the archive evaluator and 01914b9b39a9a6dd4de9c0ebc9910cac25cf20e2 for its data.

```sh
set -eu
out=$(mktemp -d)
python3 primary.py > "$out/primary.json"
python3 transfer.py > "$out/aster.jsonl" 2> "$out/aster.json"
for f in primary.json aster.jsonl aster.json
do
  cmp "$out/$f" "$f"
done
```

[Documentary traces](primary.json) · [Aster totals](aster.json) · [Aster traces](aster.jsonl) · [Checker](audit.py)

Mask bit zero is the first listed input. Set bits mean retained. Traces list masks in query order and budget gives the checkpoint length. Supports follow the listed output order. The checker compares the method against enumerated immediate neighbors and direct extremal completions, tests the single-deletion ambiguity, a single-route control, indistinguishable direct and mediated rules and a nonmonotone counterexample. All three files replayed byte for byte. No change to the primary results after the additional control. No independent qualification, LAB-0, model, deployment, donor edit or gate change.
