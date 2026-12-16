# Bounded-error relational cycle audit — R1 results

2026-12-15 Pacific. Provisional L1 analytical/synthetic research. [Frozen protocol](RI_CYCLE_AUDIT_PROTOCOL.md), [executed source](ri_cycle_audit.py) Git blob e96a0f104a6fecb3dc044ca28da05484fb380960, [complete stdout](RI_CYCLE_AUDIT_REPLAY.json) blob 94e0e57e77fdfb7c5f14caa378f1b444eb2593a8; both match local files. Second local execution reproduced stdout byte for byte. Depends on [relative-frame certificates](RI_RELATIVE_FRAME_RESULTS.md), [affine model-family audit](RI_FAMILY_AUDIT_RESULTS.md), [witness sufficiency](RI_WITNESS_SUFFICIENCY.md) and [diagnostic stopping](RI_DIAGNOSTIC_STOP_RESULTS.md). No model, physical experiment, LAB-0, biological mechanism, architecture or gate change.

## Exact cycle consistency

For a graph of nonzero labelled planar vectors regarded as complex numbers, each observed oriented ratio q_ij=v_j/v_i is nonzero and reverse orientation uses its reciprocal. Every cycle must have product one by telescoping. Conversely choose a nonzero root value in each connected component and propagate ratios along a spanning tree; every chord agrees exactly iff its fundamental cycle product is one. This suffices for all cycles and yields a global realization unique up to one nonzero complex multiplier per component. If separate norm constraints or physical upper bounds are supplied they must be checked too. This is elementary multiplicative synchronization, not a novelty claim or a demonstration of physical holonomy. A tree of exact ratios alone cannot reveal a cycle contradiction. A zero vector is not a valid ratio bridge.

## Bounded additive-coordinate errors

Study a distinct, restricted contract: real coordinates p_i, each observation giving a finite closed interval l_ij<=p_j-p_i<=u_ij, l_ij<=u_ij. Examples are log magnitudes or a justified unwrapped angular coordinate. Do not apply this to arbitrary wrapped phase errors, complex disks, or correlated errors without additional work.

This is the established simple temporal/difference-constraint network problem; see Dechter, Meiri and Pearl, Temporal constraint networks, Artificial Intelligence 49 (1991), 61–95, DOI https://doi.org/10.1016/0004-3702(91)90006-6. The transfer here concerns relational observation certificates, not a novel shortest-path algorithm.

Encode each interval by directed upper-bound arcs i->j of weight u_ij and j->i of weight -l_ij. Parallel constraints use the smallest arc weight. A negative-weight directed cycle is an explicit incompatibility certificate: summing the corresponding inequalities yields 0 bounded above by a negative number. Conversely in a graph with no negative cycles, add a super-source of zero-weight arcs to every vertex; shortest distances give a potential satisfying every arc constraint by the triangle inequality. Thus absence of negative cycles is necessary and sufficient for joint feasibility. Floyd-Warshall closure detects negative diagonal entries; equivalence to testing all simple directed cycles follows by splitting any negative closed walk into simple cycles.

For feasible data and vertices i,j in the same component, let d(i,j) be shortest directed path weight. Every feasible potential satisfies -d(j,i)<=p_j-p_i<=d(i,j). Both bounds are attained: take distance potentials from i or from j on that component, and any feasible potentials on other components. Convex interpolation realizes every intermediate difference. Across disconnected components the difference is unbounded since one component can be shifted independently. If endpoints are integers the constructed potentials and extremal differences can be integers. On a connected graph with four vertices and endpoints bounded by M, setting p_0=0 forces all coordinates to lie within [-3M,3M] along a simple path. Hence direct exhaustive anchored integer enumeration verifies feasibility and sharp endpoints for the replay; the real-valued proof is separate. No estimate of noisy channel behavior.

## Local cycle tests can all pass while joint consistency fails

Let p_0=0, p_1 in [0,1], p_2=p_3=0 from a spanning tree. One chord asserts p_2-p_1=0, implying p_1=0. A second chord asserts p_3-p_1=-1, implying p_1=1. Each chord separately is consistent with the tree, but both together cannot hold. The two checks implicitly choose different values of a shared uncertain relation. In the combined directed graph, cycle 1->2->0->3->1 has weight 0+0+0+1=1, while its reverse 1->3->0->2->1 has weight -1+0+0+0=-1, certifying contradiction. Exact fundamental-cycle tests suffice for exact nonzero ratios; independent feasibility of each fundamental cycle does not suffice for bounded uncertain relations. This is not a claim that all cycle tests fail: all directed negative-cycle checks are sufficient in this contract.

## Exact replay

Two fresh seeds 20270115/20270116, 40 four-vertex connected cases each; random spanning tree plus 1–3 chords, latent integer coordinates -1..1, perturbed center and radius 0 or 1. Floyd-Warshall feasibility agrees with exhaustive anchored integer enumeration and independent simple directed cycle enumeration in all 80. Six controls passed. No random error law is being estimated; deliberately perturbed observations may be inconsistent.

| Metric | 20270115 | 20270116 | Total |
|---|---:|---:|---:|
| Cases | 40 | 40 | 80 |
| Feasible | 23 | 26 | 49 |
| Inconsistent | 17 | 14 | 31 |
| Individual fundamental checks pass, joint fails | 3 | 1 | 4 |
| Feasible anchored integer potentials, summed | 70 | 92 | 162 |
| Pairwise target interval checks | 138 | 156 | 294 |
| Strictly tighter than tree-only | 78 | 77 | 155 |
| Point-identified targets | 86 | 94 | 180 |
| Sum of tree-only interval widths | 244 | 272 | 516 |
| Sum of full-graph widths | 83 | 116 | 199 |

Every target interval matches the exhaustive extrema and is contained in the corresponding tree-only interval. 61.43% reduction in summed widths among the 49 feasible cases, not an estimated real-world precision improvement. Inconsistent cases are excluded from the target-width comparison. Four cases pass all individual fundamental checks but fail the global test, not four errors in the exact closure. Additional edges can tighten certificates or expose contradiction, but may impose acquisition costs. No optimal audit-selection, runtime, memory, physical coherence, quantum-specific advantage or independent qualification claim.

## Decision

Preserve three separate outcomes: a sharp compatible interval, a disconnected/unbounded target, and contradictory evidence with a cycle witness. Global inconsistency cannot establish which measurement or domain assumption is incorrect. Do not silently discard contradictory evidence. Relational intelligence should test simultaneous compatibility instead of treating separately plausible stories as one consistent model. The decision-relevant follow-up is targeted explanation of a conflict when several evidence sources share a relationship: identify which proposed withdrawal would restore consistency, distinguish necessary from merely sufficient repairs, and do not confuse possible repair with identification of a false source. First check existing review-rule and witness-withdrawal research to avoid duplicating it. No new optimizer series or gate change.

## Provisional integration review

Source and complete replay hashes fetched on branch match local pins; re-execution matches byte for byte. PR #120 archive discrepancy was resolved by restoring JSON member order, and #120 merged before this study branched. The new study is a same-author application of established difference-constraint mathematics to our relative-frame certificate contract. No independent scientific qualification or new formal roots. All source, results and negative controls retained for provisional L1 integration.
