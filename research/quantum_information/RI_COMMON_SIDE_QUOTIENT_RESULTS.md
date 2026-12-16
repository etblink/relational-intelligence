# Common-side-information quotient — R1 results

2026-12-15 Pacific. Provisional L1 exact synthetic research. [Prospective protocol](RI_COMMON_SIDE_QUOTIENT_PROTOCOL.md), [executed Python](ri_common_quotient.py), Git blob 6ae72f27a7829e073b75987e22748856b3717bef, verified against frozen local file. Depends on RI_TARGET_DIRECTED_RESULTS.md, RI-LEAN-06 and RI_TARGET_COMPRESSION_RESULTS.md. No model, actual deletion, LAB-0, gate change or physical claim.

## Exact reduction and proof

Let V be a finite-dimensional row space over a field, W0 the old memory, A(J)=W0+span(q_j:j in J) the available rows after acquiring J. Each context supplies S_i at decoding and requests T_i. Hard constraints and weighted optional coverage are determined by T_i <= W+S_i, where the retained code W <= A(J), dim W <= k. Acquisition costs are fixed positive additive and bounded, library and contexts fixed; acquired values available throughout one episode. No path-dependent authority or provenance in this mathematical objective.

Choose a subspace D <= intersection_i S_i and quotient map pi:V -> V/D. Then for every W and every context, T_i <= W+S_i iff pi(T_i) <= pi(W)+pi(S_i). Indeed W+S_i contains D, so membership is equivalent to membership of the projection. For any W <= A, its image lies in pi(A) and has dimension no greater than dim W. Conversely, any code U <= pi(A) has a lift W <= A with pi(W)=U and dim W=dim U: choose a basis of U and a preimage of each basis vector in A; these preimages are linearly independent by applying pi. Hence projection preserves the optimal loss/cost/minimum-retained-dimension tuple in both directions. In particular an optimal full-space code cannot need any kernel component for this objective. This does not require the encoder to access D itself. Decoder-side information is not silently promoted to acquired information. Reconstruct the lifted code from actual accessible rows and retain a witness to the acquisitions.

Acquisition histories with equal projected available span at a common processed prefix have equal projected successors for every remaining subset because pi commutes with linear span/sum. With fixed positive additive costs, keep cheapest prefix (ties deterministic) and budget-prune as in RI_TARGET_DIRECTED_RESULTS.md. This gives an exact DP for projected accessible spans; score each span against projected feasible codes and lift the winner. The reduction is exact for loss, acquisition cost and retained dimension, not necessarily the same code or tie-selected history. If n=dim V, d=dim D, r=dim pi(W0), the available-span lattice is bounded by the number of subspaces of a space of dimension n-d-r. Code enumeration in the quotient is bounded by the number of subspaces in dimension n-d (within the retention cap). No general polynomial complexity or speed claim. When D is zero the projected DP has no structural state reduction. The implementation chooses a declared coordinate D, not an algorithm for discovering the largest common subspace; the argument works for arbitrary D with a suitable quotient basis.

## Two unsafe equivalences

Present target coverage is not a congruence for future acquisition. In GF(2)^3 let target be a, histories A=span(b), B=span(c), no side information. Both have zero target coverage. Acquiring the same available row a+b makes a recoverable from A but not B. A coverage-only state key can therefore discard a useful future path.

A common-side quotient also depends on the declared future context contract. Histories span(a) and {0} project identically modulo span(a); if a later context no longer supplies a, target a distinguishes them. Preserve full acquisition provenance and context assumptions, do not infer actual deletion authority. This is a failure of applying an old equivalence to a changed domain, not a failure of the theorem under its assumptions. No claim that this D is the coarsest possible equivalence for arbitrary fixed target families.

## Local replay

Two new deterministic seeds 20270103 and 20270104, 40 cases each, fixed 5-bit universe, old rank 2, two hard and five optional contexts, six dictionary rows, positive integer costs and capped memory/acquisition as in protocol. Both optimizers passed 80/80 objective comparisons, 80/80 full-span maps against exhaustive affordable subset enumeration, 80/80 projected maps against projected reference maps, and direct exhaustive difference-vector checks on all selected codes in original space. All five controls passed: lift without possessing the common bit, zero common space, entire domain common, equal present coverage with unequal future access, and common-side contract withdrawal. Same author; not independent scientific review.

| Seed | Method | Loss | Acquisition cost | Retained bits | Scored spans | Eligible codes (sum) | Containment checks | DP visits | DP transitions |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20270103 | full | 281 | 56 | 94 | 351 | 4985 | 44645 | 993 | 730 |
| 20270103 | projected | 281 | 56 | 94 | 135 | 354 | 1238 | 546 | 454 |
| 20270104 | full | 383 | 79 | 98 | 355 | 3070 | 27596 | 990 | 667 |
| 20270104 | projected | 383 | 79 | 98 | 214 | 634 | 4450 | 705 | 518 |
| Total | full | 664 | 135 | 192 | 706 | 8055 | 72241 | 1983 | 1397 |
| Total | projected | 664 | 135 | 192 | 349 | 988 | 5688 | 1251 | 972 |

Strict reduction in scored states in 60/80. 50.57% fewer scored spans and 92.13% fewer candidate-code containment checks; DP prefix visits 36.91% fewer, transitions 30.42% fewer. The objective's minimum retained dimension is identical, not reduced relative to full optimal encoding. These are sums across separate cases.

| Declared d | Cases | Full states | Projected states | Full checks | Projected checks |
|---:|---:|---:|---:|---:|---:|
| 0 | 14 | 115 | 115 | 3095 | 3095 |
| 1 | 33 | 285 | 157 | 14587 | 2021 |
| 2 | 33 | 306 | 77 | 54559 | 572 |

Exploratory one-pass untraced sum of local solve times (fixed full-then-quotient order): seed 20270103 0.1909980970021934 s vs 0.01387527800306998 s; seed 20270104 0.12018179499955295 s vs 0.022883145000378136 s. Context-specific preparation and lift included; shared enumeration of subspace universes and verification excluded. ~8.5x ratio on this one small designed workload; not a controlled repeated timing, no memory measurements, no runtime guarantee. No charged provenance maintenance or actual information acquisition. Code containment checks do not include all scalar work. The comparison uses the existing full-space DP and exact code enumeration rather than claiming advantage over all implementations.

## Decision and boundary

The mathematical reduction is a conditional information equivalence, not an authorization to discard source evidence. The hard/soft context family must explicitly carry the common side-information guarantee. Next minimal question: how should an intelligence maintain the smallest *revision-safe* abstraction if the common guaranteed side information may be withdrawn? Investigate exact repair or explicit failure using the preserved original acquisition witnesses, with costs of reacquiring unavailable values distinguished from those of changing representation. Also consider fixed target-family refinements only if congruence under all admissible future acquisitions is proved. No model, gate change, wider qualification or new formal proof roots.
