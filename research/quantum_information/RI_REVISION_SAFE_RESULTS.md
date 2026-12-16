# Revision-safe abstraction — anticipating side-information withdrawal

2026-12-15 Pacific. Provisional L1 exact synthetic research. [Frozen protocol](RI_REVISION_SAFE_PROTOCOL.md), [executed replay](ri_revision_safe.py), Git blob e4a427a612cf445eadcf5077eaefdc17cda3c59e verified against local pre-execution pin. Extends [common-side quotient](RI_COMMON_SIDE_QUOTIENT_RESULTS.md), [target-relative compression](RI_TARGET_COMPRESSION_RESULTS.md), RI-LEAN-06. No real evidence deletion, model execution, LAB-0, architecture or gate change.

## Mathematical formulation

A is the initial available row space, W<=A the code retained before a possible context revision. Initial contexts require T_i<=W+S_i. A scenario j replaces S_i with S_ij<=S_i, keeping targets fixed. With no further access, current W remains sufficient exactly when T_i<=W+S_ij for every revised context. If new library observations Q_J are acquired, a repaired code U must satisfy U<=W+span(Q_J), dim U<=k, and T_i<=U+S_ij for each i. Cost is fixed positive additive, acquisition budget B. The encoder cannot read the decoder's side rows, nor all of the formerly available A. This is a conditional value-encoding model, not a source archive or provenance deletion policy.

For a family of alternative scenarios, the minimum dimension of a single zero-acquisition code sufficient for all of them is the minimum of dim W over W<=A satisfying the union of the context constraints. Thus the common-side quotient theorem still applies, but only with D contained in the intersection of the side spaces over every included context AND scenario. It can be smaller than the original common side space. This is a direct consequence of the prior projection/lift theorem, not a new formal theorem or a claim that an actual intelligence knows all future scenarios.

Example a,b independent bits, initially target a+b, decoder supplies a, A=span(a,b). Codes span(b) and span(a+b) both have dimension one and equal image modulo span(a). Withdraw a. The first code no longer determines the target; if a is a permitted observation, it can be repaired at cost of acquiring a. The second remains sufficient without new access. If a cannot be acquired, first code remains insufficient. This exhibits distinct revision behavior of equally compact lifts; selecting a robust representative can protect a future distinction at zero additional initial value bits, without asserting that every quotient has such a lift.

Anticipatory optimization here enumerates feasible current W, then each scenario's minimum affordable acquisition and recode, and compares the resulting vector by number of blocked scenarios, sum of costs for feasible scenarios, initial dimension, deterministic tie-break. Restricting to the current minimum m compares like initial bit budgets. Allowing up to one extra bit expands the feasible initial-code set, so the lex objective cannot worsen. This ordering does NOT guarantee pointwise improvement in every scenario, lower total cost alone or better expected utility under an unspecified distribution. The scenarios are alternatives, not a sequence; forecast and library are supplied, not inferred.

## Local exact replay

Two fresh seeds 20270105/20270106, 40 cases each, five-bit state, all 374 linear subspaces. Three possible withdrawals per case: first shared side coordinate, second, both. Extra side rows can preserve some of the removed span. All 80 cases and five controls passed; current and post-repair mandatory coverage checked with separate exhaustive difference-vector oracle, along with minimum-cost acquisition subset for each selected policy and feasibility classification. Same author; shared subspace/span enumeration, not independent implementation. Final repair cap m+1 shared by all policies, acquisition budget 2 or 3, fixed five-row library. No access to original A at repair except through retained code and permitted library. Sum of initial bits is across separate cases; costs are sums across alternative feasible scenarios, not one joint budget or expected cost.

| Seed | Policy | Initial bits | Blocked | Zero-cost repair | Paid repair | Sum cost | Inaccessible | Resource-blocked |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 20270105 | present | 63 | 56 | 14 | 50 | 82 | 16 | 40 |
| 20270105 | anticipatory same dimension | 63 | 32 | 50 | 38 | 56 | 12 | 20 |
| 20270105 | extra bit allowed | 85 | 11 | 63 | 46 | 67 | 3 | 8 |
| 20270106 | present | 56 | 49 | 20 | 51 | 84 | 11 | 38 |
| 20270106 | anticipatory same dimension | 56 | 25 | 37 | 58 | 99 | 5 | 20 |
| 20270106 | extra bit allowed | 84 | 12 | 65 | 43 | 57 | 2 | 10 |
| Total | present | 119 | 105 | 34 | 101 | 166 | 27 | 78 |
| Total | anticipatory same dimension | 119 | 57 | 87 | 96 | 155 | 17 | 40 |
| Total | extra bit allowed | 169 | 23 | 128 | 89 | 124 | 5 | 18 |

Of 240 case/scenario instances per policy, feasible outcomes 135, 183 and 217 respectively. Same-dimension anticipation reduces blocked count by 48 (45.71% relative), with fewer blocked scenarios in 30/80 cases and equal blocked count but strictly lower feasible-repair cost in 14/80. Extra allowed reduces blocked count by another 34, fewer blocked in 21/80 cases and equal blocked but lower cost in 29/80, relative to same-dimension anticipation; retains 50 more bits in total. Sum cost includes a different number of successful repairs, so not a matched-service cost comparison. No claim of robust effectiveness on unlisted contexts or arbitrary libraries. Some failures are structural inaccessibility even with all library rows, others arise from acquisition budget or retained dimension. No wall-time or byte memory benchmark.

## Research decision

A revision-safe representation is relative to a declared family of revisions and access options. Choosing a different equally compact lift is useful before paying for redundancy. The next question is whether a policy can adapt when the revision family itself is uncertain, using explicit coverage defects and new evidence to update the anticipated contract. A full worst-case robust encoding can be unnecessarily expensive if future contexts are unconstrained. Investigate the smallest well-posed unknown-context model and avoid broadening scope before consolidation. Preserve original evidence/provenance independently; no authority to actually erase or reacquire any source follows from this study.

## Provisional integration checkpoint

Reviewed PR #114 at fdd4495e2b638b9765fd0c8d6dd78d0682dd6f91, base 78b2b03aeae306679139b0871d65f98f55aaa430. Seven changed paths: two protocols, two results, two executable sources and knowledge-network index. Both source hashes fetched at immutable review head match their prospective pins. The earlier common-side quotient source was re-executed locally in this turn; every recorded non-timing value reproduced exactly. The new revision-safe replay executed all 80 cases and five controls after its prospective protocol commit. No operational or gate changes. Reviewed the same-dimension lift counterexample and robust-family reduction; uncertainty and access assumptions remain explicit. Same-author review and direct oracle checks only. Integrate as provisional L1 research, not independent scientific qualification. No change to formal proof count or L1 exit.
