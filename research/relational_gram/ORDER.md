# How many relationships have to be compared at once?

**13 December 2026 · after the [two-relation measurements](coverage.csv).** The [first plan](PLAN.md) anticipated a possible failure at four types. The following general bound and constructions were derived in reasoning before this extension's execution. They concern exact intersection counts on binary data, without application of a physical or arithmetic complexity theorem.

## Question

Each exposed report pair has a subset of m relation types in which it matches. A question of order j gives the number of types shared by j distinct pairs. Order one gives the diagonal. Orders one and two together give the Gram matrix. The learner receives the number of types. Recover the multiset of columns of the observed binary incidence matrix, including multiplicities, up to a single permutation of the types. Keep report pairs named. Each type can be any equivalence relation on reports. This target concerns the exposed entries only. The order counts report pairs in a statistic, not the number of assumptions a learner can challenge.

## Hypothesis and adversarial test

Conjectured sharp worst-case order over unrestricted panel sizes is the smallest k with m < 2^k. Construct a decoder. Pick a coordinate that divides the remaining types and restrict attention to its smaller nonempty side. Conditioning on presence uses one additional factor. Conditioning on absence subtracts the presence count. Once all surviving types agree on every coordinate, recover the common profile and remove its multiplicity. Count distinct queries. Never give the decoder hidden assignments.

Test necessity using k+1 disjoint pairs of reports and types indexed by patterns of even or odd parity. An edge is shared exactly when its bit is one. All cross-pair entries are zero. This represents real equivalence relations on the synthetic reports. Compare the number of types individually offering at least k+2 different identities on these 2(k+1) active reports, a new rule for this extension. For four types specifically look for identical Gram matrices, different decisions and a separating triple intersection. Check whether full comparisons on fewer reports or partial observations alter the first failure.

## Checks and boundaries

- Enumerate multisets of four full partitions on up to five reports and compare full exact Gram keys. Use an independent argument or enumeration to verify the first collision. Test deletion of observations separately.
- Check the decoder on small exhaustive binary and partition inputs plus parity witnesses for several sizes. Compare with direct assignments and permute type names. Distinguish an adaptive query bound from the size of a stored tensor, bit costs and raw measurement costs.
- Retain any failure of the bound or decoder. Preserve negative transfer results. Same [scope and per-invocation limits](PLAN.md). No edits to the mathematics program.
