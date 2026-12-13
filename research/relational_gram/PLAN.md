# How much relational information should a learner keep?

**13 December 2026 · exploratory L1 plan.** [Starting point](https://github.com/etblink/relational-intelligence/tree/4fe0463ed6768c84a24e29af4cffcf8cef428f9a/research/assumption_inquiry) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28) · [F5](../../specifications/STRUCTURAL_COUNTERFACTUALS.md)

## Transfer to test

[ATG-05](https://github.com/etblink/math/blob/1e6ea81fdd58747ce344c538d9abedc1685a9ada/research/hopf-persistence/arithmetic-tensor-geometry/ATG-01-06_EVIDENCE.md) compares pairs using a sum of products over an internal index. Borrow just that operation. For report pair e let v(e) be the two bits recording a common author and a common source. Store K(e,f) = v(e) · v(f). Its diagonal D(e) counts how many identities the pair shares. We assume exact binary observations, independent equality relations, and unlimited identities. No arithmetic tensor geometry theorem, Clifford algebra, physical hypothesis or arithmetic invariant is needed.

A preliminary calculation on complete comparisons found that D lost the two partitions up to a global swap in 340 of 2,704 five-report assignments. K retained them. One named bit on a pair of count one, if any, recovered their orientation. Reproduce this known result. The new questions concern missing evidence, acquisition cost and the number of relation types.

## Missing evidence

Use every pair of equality partitions on five labelled reports. Only reports 1–4 count as support. Report 5's metadata can help. Test all 1,024 subsets of the ten unordered report pairs. The mask is known. Each exposed pair has both bits available before summarization. No hidden pair may be used by the encoder or queried later.

For each summary record all possible answers given the worlds matching it. Resolve only singleton answer sets. Compare four stores on identical observations.

- D alone.
- K restricted to exposed pairs, including the diagonal.
- D plus the grouping of count-one pairs by which kind of match they have, with group names forgotten. Test a single pivot row and this grouping for equivalence to the entire Gram matrix.
- Named bits for each exposed pair. Compare also with K marked by the author bit of the first count-one pair when there is one.

Test the joint support rule from the previous study (one active triple distinct on both axes), how many of the two separate rules pass (three distinct authors, three distinct sources, counted separately), and which named rules pass. Also measure recovery of the two full partitions up to swapping the types. Count unresolved mask and world combinations by evidence size, weighting each combination once. Seek a smallest example where K helps an actual decision. Check global type exchange, report relabelling, and an explicit loss of orientation. Determine where the additional structure changes nothing.

## Costs and limits

Both D and K can be computed from the same exposed bits. Charge those reads equally. Compare storage with the compact control. Separately suppose a learner inherits only D. A named binary question reveals the author bit on one exposed singleton. A relative binary question reports whether two exposed singletons match in the same way. A relative oracle is an additional capability. Do not count a derived comparison as a free measurement. Compare minimum worst-case cost to recover (i) the available K, (ii) the possible answers K gives for joint support and for the count of separate rules. Include permanently ambiguous results. Start with all four-report masks and the complete five-report panel. Extend through all five-report masks if feasible. Allow deterministic batches. Check the optimizer by a separate calculation or a direct bound with witnesses.

## Scope extension

After the two-type comparison, challenge the encoding with more types. We suspect three are reconstructible up to a permutation via singleton sets and their complements. Four may already fail because three sets of size two can meet pairwise without a common member. Explore higher intersections if necessary. Record a separate plan before testing that extension.

Preserve negative results and counterexamples. Any inferred certainty inconsistent with a feasible assignment, encoding disagreement, hidden read or mismatch with the reference fails the corresponding claim. Standard-library CPython 3.12 only, one isolated process at a time, 256 MiB address space and 30 seconds per invocation. Same-author checks only. No VM, HOST-0, formal LAB-0, L3 evaluation, models, paid compute, CI dispatch, other repository edits or qualification.
