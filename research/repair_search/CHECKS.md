# Choosing which copies to verify

**13 December 2026 · after the [repair search](repairs.txt) and [labelled enumeration](enumerate_repairs.txt), before selecting checks.** Keep the [original case and limits](PLAN.md). A check returns the authoritative A or S at one named position of C or D. Unchecked copies are fallible without a bound. For scoring enumerate all 262,144 actual pairs, one per possible set of copying errors. Also break down effort by the number of actual errors. These are artificial weights.

## Questions

1. Does a single extra parent suffice for the corrected reports together with B and visible Y? Stop with a definite verdict only if all unseen replies give it. A fit does not establish that there was in fact only one source.
2. What if the learner must also establish whether **any** copy was wrong? If no error is found, every position must be checked. If one is found the first question is still open unless it already has a definite answer.

## Planned tests

- Starting from the 81 minimal one-parent repairs, find a smallest set of checks sufficient to exclude a common source if all checked copies match. Then require success whenever at most one checked entry differs, without assuming any limit on the unchecked entries. Enumerate smallest sets. Compare the latter with choosing the next check after a mismatch. Derive the minimum worst-case depth on paths with at most one mismatch, assuming the learner must stay sound on all paths. The first mismatch can change which repairs are minimal.
- Compare row order with early stopping, a fixed order starting with a shortest clean proof then the remaining positions in row order, and an adaptive procedure. Assume the unchecked values tentatively agree with their copies. Generate the inclusion-minimal **additional** changes that would reverse the tentative structural verdict. Choose an unchecked position covering the most current alternatives, recompute after every reply, break ties in row order. If the structure is settled and the second task still requires a comparison, use the first unchecked position. Include full verification. Measure total, worst, no-error and single-error effort. Do not assume a greedy strategy is optimal.
- Test both tasks for zero decision errors and no repeated queries. Replay through callbacks with a separate labelled answer check. Check that the learner can recover from a discrepancy pattern absent from its initial minimal list. Report any adverse tradeoffs. The first enumeration found that the two parents jointly compatible with B and visible Y have identical small-project capabilities. Verify that fact independently before relying on a factorization into two report tests.

These experiments distinguish the existence of a reporting error from whether the corrected evidence still requires a structural revision. Testing a physical cause would require further evidence.
