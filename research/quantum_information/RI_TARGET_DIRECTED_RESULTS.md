# Target-directed inquiry and exact accessible-span quotient — R1/R2

2026-12-15 Pacific. Provisional L1 synthetic exact research. [Prospective protocol](RI_TARGET_DIRECTED_PROTOCOL.md), [R1 source](ri_target_directed.py) blob e5b92ff0097fac4e5018dfbfaa000c9fdfd50df1 and [R2 source](ri_span_quotient.py) blob b4694242b8e204289f5f3b3cb6099ccd51869bc8. Both repository blobs verified against the pre-execution local hashes. Depends on [bounded lookahead](RI_BUNDLE_LOOKAHEAD_RESULTS.md), RI-LEAN-06 and target-relative compression. No model, actual evidence deletion, LAB-0, gate change or physical claim.

## R1: target-directed candidate generation

For each unresolved context, use DP on spans containing the current accessible space and that context's side-information row space. At each dictionary prefix, retain the cheapest affordable path to each such span. A minimum-cost path whose span contains the target provides a candidate bundle. Side information is only available at decoding: it is NOT added to the available space for encoding. Score candidate bundles and singletons using the exact retained-code optimizer with all mandatory and memory constraints. This relaxation permits bundles of arbitrary size within acquisition budget but can propose an insufficient recode; a single cheapest access bundle need not preserve other distinctions, and target-wise candidates need not optimize joint value. If the target is already available before recoding, this proposal returns the empty bundle; there may still be useful additional acquisition for hard-context compatibility.

Frozen two seeds 20270101 and 20270102, 40 cases each, five optional contexts and two mandatory contexts. All 80 cases and five controls pass resource/containment and direct difference-vector checks of all policies' selected hard and soft coverage; 400 optional target instances, no mandatory failure. Second stream constructs two parity targets from library triples/quadruples, not guaranteed minimum depth 3/4 because of other available relations. Shared eligible-code counts 1720+1650=3370. Same-author checks, not independent implementation.

| Seed | Policy | Loss | Acquisition cost | Bits | Scored subsets | Code checks |
|---|---|---:|---:|---:|---:|---:|
| 20270101 | greedy | 523 | 76 | 99 | 425 | 21735 |
| 20270101 | pair | 482 | 93 | 100 | 835 | 42457 |
| 20270101 | directed | 485 | 90 | 100 | 447 | 21846 |
| 20270101 | exact | 475 | 94 | 100 | 1026 | 59623 |
| 20270102 | greedy | 422 | 89 | 99 | 470 | 21178 |
| 20270102 | pair | 400 | 106 | 100 | 895 | 40978 |
| 20270102 | directed | 404 | 99 | 100 | 489 | 21503 |
| 20270102 | exact | 391 | 108 | 99 | 1047 | 48771 |
| Total | greedy | 945 | 165 | 198 | 895 | 42913 |
| Total | pair | 882 | 199 | 200 | 1730 | 83435 |
| Total | directed | 889 | 189 | 200 | 936 | 43349 |
| Total | exact | 866 | 202 | 199 | 2073 | 108394 |

Directed beats greedy in 10 cases, loses in none; loses to pair in 3, beats pair in none. Exact loss matches greedy 62/80, pair 75/80, directed 72/80. Directed additionally visits 7831 DP prefix states and executes 5811 affordable DP transitions; sum of per-case peak state counts 685. These are not commensurate with code checks; no timing or total compute advantage inferred. Directed resolves all coordinate parity controls d=2,3,4, pair fails d=3,4. Other controls: full dictionary insufficient and target accessible but retention prevents keeping hard and soft target together.

## R2: exact full-access-span quotient

Let W0 be the old row space, q_i the fixed library rows, c_i>0 their fixed additive costs. Define A(J)=W0+span(q_i:i in J). A final code is feasible exactly when it lies in A(J), meets dimension cap, and preserves all mandatory contexts. All optional coverage and retained dimension depend on that code and the fixed contexts, not the particular acquisition history. Consequently, among sets with equal A, a cheapest set is sufficient for the lexicographic loss/cost/dimension objective.

More strongly, after processing a fixed prefix of the dictionary, histories with equal A have the same available suffix. For any suffix K, both histories yield the identical A+span(q_i:i in K), and the cheaper prefix has no greater total cost. It cannot violate budget if the more expensive prefix was affordable. Thus it dominates the other for the specified objective. Initialize D_0(W0)=0, others infinity. At prefix i+1 retain the skip state A at cost D_i(A), and merge the take state A+span(q_i) at cost D_i(A)+c_i, keeping minimum per span and pruning over-budget. Induction on prefixes establishes the exact minimum-cost accessible span map; store a corresponding witness subset. Positive costs allow pruning; equal-cost lexicographic tie-breaking is consistent for distinct equal-cost prefixes (neither can be a proper prefix of the other with strictly positive costs). Score each reachable final A once, with the same exact code optimizer. This proves equivalence in optimal loss, cost and retained dimension to subset enumeration under the stipulated assumptions. No claim for path-dependent costs, differing authorization/provenance semantics, side-information at acquisition, adaptive observation outcomes, unknown libraries or forgetting during the episode. If such distinctions matter, they must be part of the state key.

The relevant state space is the lattice of subspaces containing W0, isomorphic to subspaces of F_2^n/W0. Here n=5, dim W0=2, so at most 16 such subspaces (1+7+7+1) per case. This explains why compression can occur even when target subsets are numerous. In general the number of subspaces grows rapidly with quotient dimension; if all subsets induce distinct spans there is no compression of final scored states. DP also incurs prefix traversal and storage, and still relies on exact feasible-code enumeration. This is not a runtime theorem or an unbounded practical optimizer.

Reused R1's 80 cases, not a new independent sample. For every case, compared entire DP cost-and-witness map against exhaustive affordable subset enumeration; exact equality, selected hard and soft coverage independently checked by direct difference vectors (same author), objective tuple loss/cost/bits matches in all 80. All four controls passed (redundant dictionary, budget failure, memory failure, empty dictionary). Strict reduction in number of scored states in all 80 cases.

| Seed | Method | Loss | Cost | Bits | Scored states | Code checks | DP visits | DP transitions |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 20270101 | subsets | 475 | 94 | 100 | 1026 | 59623 | 0 | 0 |
| 20270101 | spans | 475 | 94 | 100 | 359 | 17443 | 1020 | 723 |
| 20270102 | subsets | 391 | 108 | 99 | 1047 | 48771 | 0 | 0 |
| 20270102 | spans | 391 | 108 | 99 | 380 | 16372 | 1046 | 751 |
| Total | subsets | 866 | 202 | 199 | 2073 | 108394 | 0 | 0 |
| Total | spans | 866 | 202 | 199 | 739 | 33815 | 2066 | 1474 |

64.35% fewer distinct scored states and 68.80% fewer candidate-code containment checks; sum of per-case peak DP state counts 739 (monotone reachable-state map, not peak working memory). DP accounting excludes skip-copy overhead, span construction scalar cost, oracle and reference verification, as well as shared precomputation. No observed wall-time improvement; counts do not establish one. R1 heuristic remains recorded, not silently replaced by R2.

## Decision

Exact state quotienting is a useful direction: identify equivalence of available information before evaluating the final objectives. Preserve costs and witness subsets even while quotienting decision states. This relates to IBI and target-relative sufficiency conceptually; it does not establish a new physical or cognitive theorem. Next minimal question: can we avoid enumerating every retained code when accessible span or target family grows, and when does a coarser target signature fail to preserve future acquisition options? Consider exact dominance conditions, adversarial histories with same current coverage but different future accessibility, and charged runtime/memory evaluation before generalizing. No scientific qualification, model integration or gate change.

## Preservation audit and provisional integration review — 2026-12-15 Pacific

Owner reiterated the standing requirement to preserve research as it develops. Checked PR #113 at immutable head ba8bcc8bd8c9812126d3c658dbd5c2911cb870be, base 9dfced36a89a90cd3e40a9323bb5ac8b2244e0d5 (merged PR #112). Exactly five changed paths: this record, prospective protocol, both Python replays, and knowledge-network index. Fetched and inspected both executable sources; repository Git blob hashes match the original local files and prospective protocol pins. Re-executed both original local Python scripts in this turn. All outputs reproduced the recorded R1 and R2 totals, per-seed outcomes and controls, including R1 five controls and R2 four controls, 80 cases in each replay on the same case family. R2 reproduced exact full-span cost/witness-map equality and identical loss/cost/bits in all 80 cases. No new independent dataset or independent authorship; R2 oracle/reference validation is same-author. Reviewed the mathematical prefix-dominance argument with fixed suffix availability, positive additive costs and path-independent feasibility/objectives; no extension to path-dependent costs, authority or provenance. No workflow, gate or formal source changes. Prior PR #112 remains merged on main; preserve R1 heuristic's weaker loss and all stated R2 cost-accounting limitations. Integration into main is appropriate as provisional L1 research, not scientific qualification.

Standing preservation practice: record prospective questions and scope before execution; pin executable inputs and source; preserve actual results including failures, counterexamples and evidence ceilings; connect each result to its dependencies in the knowledge network; recheck source integrity at integration boundaries. Do not infer scientific qualification from merging. This note records a completed checkpoint, not an automatic future action.
