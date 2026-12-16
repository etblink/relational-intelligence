# Source-group conflict repair — R1 results

2026-12-15 Pacific. Provisional L1 analytical/synthetic evidence. [Frozen protocol](RI_CONFLICT_REPAIR_PROTOCOL.md), [executed source](ri_conflict.py) blob f49b3c78059dfc3da65fcbacfab7a7fa9ae3d1a9 and [complete stdout](RI_CONFLICT_REPAIR_REPLAY.json) blob a8079b702e60d2e09d232ca1c32178ec317df426, repository pins match local bytes. Imported original ri_cycle_audit.py blob e96a0f104a6fecb3dc044ca28da05484fb380960. Two local executions produced byte-identical stdout. Continues [cycle audit](RI_CYCLE_AUDIT_RESULTS.md), [witness withdrawal](RI_WITNESS_WITHDRAWAL.md), [review rule](../review_rule/README.md), [costed diagnostic stopping](RI_DIAGNOSTIC_STOP_RESULTS.md). No real evidence deletion, physical experiment, model, LAB-0, architecture or gate change.

## Exact source-group repair criterion

Let S be a finite set of source groups; each group supplies a conjunction of difference-interval constraints. A retained subset K is compatible if there is one common potential satisfying all its constraints. Compatibility is downward closed under subset inclusion, and the empty set is feasible. Let C be the collection of inclusion-minimal inconsistent source subsets. A counterfactual withdrawal D restores compatibility iff D intersects every member of C. Indeed, if D misses a conflict, that conflict remains. Conversely, if S minus D is inconsistent, finiteness allows a minimal inconsistent subset inside it. Inclusion-minimal withdrawals therefore correspond exactly to inclusion-minimal hitting sets of C. With strictly positive additive withdrawal costs all minimum-cost withdrawals are inclusion-minimal. This is the elementary finite conflict/hitting-set correspondence, not a new general diagnosis algorithm. Whole-source grouping is part of the access contract; treating dependent reports as independent changes the repair problem.

Necessary withdrawal relative to a declared repair family is membership in the intersection of its withdrawal sets; possible withdrawal is membership in their union. Neither alone identifies a false source. A minimum-cost repair is a preferred consistency-restoring action under the stipulated loss, not a truth claim. For example two groups asserting p1-p0=0 and p1-p0=2 cannot both be right; equal costs make either withdrawal optimal. Unequal costs can favor withdrawal of the true source. A third truthful source agreeing with the first makes a single withdrawal of the second sufficient, while removal of both agreeing sources may still be a consistent alternative. These are counterfactual alternatives, not authorizations to delete or suppress a record.

For any chosen nonempty repair family R, the feasible set of a scalar pairwise target is the UNION over D in R of its sharp projection interval on S minus D, using the preceding cycle-audit theorem. Disconnected targets give the whole real line in that alternative. A convex hull provides extrema but can include unattainable values: in the two-source control the optimal target set is {0,2}, not [0,2]. A point certificate across all considered alternatives requires all their intervals to be the same singleton. It is conditional on the repair family containing a valid explanation. Restricting R to cost optima may exclude the true alternative; a precisely determined target can then be wrong. No inference of truth from consistency or optimization.

## Exact local replay

40 fresh constructed contradictory four-vertex/four-source cases; seeds 20270117 and 20270118 (20 each). Source 1 provides a planted shifted exact measurement; all other source groups contain the latent true differences. Six additional pair constraints assigned random groups with radius 0 or 1; source 1 centers shifted by +1. Removing source 1 is always sufficient. Source costs 1..3, no inferred source reliability. All 16 masks per case evaluated; feasibility cross-checked with direct simple-cycle enumeration; all hitting conditions verified; all minimum-cost alternatives retained. Exact union membership checked at 25 half-integer points per case by adding target equality to each retained graph and using the directed cycle oracle. Five controls passed: tied conflicting alternatives with nonconvex target, cheaper truthful-source withdrawal, corroboration, internal source contradiction, empty evidence. Same-author verification, no independence or formal qualification.

| Metric | Seed 20270117 | Seed 20270118 | Total |
|---|---:|---:|---:|
| Cases | 20 | 20 | 40 |
| Source-mask feasibility checks | 320 | 320 | 640 |
| Hitting equivalence checks | 320 | 320 | 640 |
| Minimal conflicts (summed) | 26 | 30 | 56 |
| Inclusion-minimal repairs (summed) | 39 | 40 | 79 |
| Minimum-cost repairs (summed) | 24 | 27 | 51 |
| Multiple minimum-cost repairs (cases) | 4 | 7 | 11 |
| Some minimum-cost repair retains planted bad source (cases) | 11 | 8 | 19 |
| Every minimum-cost repair retains planted bad source (cases) | 7 | 1 | 8 |
| At least one common necessary withdrawal among cost-optimal alternatives (cases) | 16 | 13 | 29 |
| Point target across all minimum-cost repairs (cases) | 16 | 13 | 29 |
| Unbounded target across some minimum-cost repair (cases) | 0 | 0 | 0 |
| Union vs convex hull gap observed (cases) | 4 | 7 | 11 |
| Union membership checks | 500 | 500 | 1000 |
| Minimum withdrawal cost (summed) | 32 | 41 | 73 |

All counts refer to deterministic synthetic cases or alternatives, not real source accuracy or likelihood. In the eight cases where every cost-optimal repair retains source 1, its exact shifted constraint forces a wrong point target relative to the planted latent difference, even though the remaining constraints are jointly feasible. This follows from the generator and retained exact measurement, not a separate empirical error rate. In 19 cases at least one cost-optimal alternative retains source 1; in the other 21 all cost-optimal repairs remove it. Eleven cases have more than one cost optimum; all eleven exhibit a tested gap between the exact target union and its convex hull. The finite half-integer checks verify selected points; continuum union characterization follows from the prior analytical projection. No runtime or scalable diagnosis claim. The four-source search is exhaustive and cannot establish practical performance on large conflict graphs.

## Decision and consolidation boundary

The meaningful transfer to RI is a separation between detecting an inconsistent joint model, proposing a consistency-restoring change, and justifying which explanation is true. Record all viable counterfactual repairs or explicitly disclose the family restriction; retain provenance and uncertainty rather than overwrite the evidence. A source cost is not a probability of error. Independent corroboration or trusted discriminating remeasurement is needed to justify attribution. Preserve current results and stop the narrow sequence of planar/interval synthetic examples at a sensible consolidation boundary. The next useful question is whether existing RI evidence contracts can represent the distinct certificate types (coverage, contradiction, conditional repair, justified choice, expiry) with a common explicit assumption and provenance interface. Review the existing F2/F5 and source-inquiry work before inventing new structures. No actual source withdrawal, architecture change, LAB-0 or L1 exit.

## Provisional integration review

The preceding interrupted cycle-audit study was already merged as PR #121. The new protocol was committed before executing the pinned local script; both executions agree byte for byte, and source and stdout were fetched after upload with exact matching Git blobs. The imported cycle-audit source was verified locally against its canonical pin. Reviewed the minimal-conflict equivalence, conditional repair target union, cost-vs-truth limits and explicit planted-fault controls. Same-author review, not independent scientific qualification. Integrate as provisional L1 research only.
