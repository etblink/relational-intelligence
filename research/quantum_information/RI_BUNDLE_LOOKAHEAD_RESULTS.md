# Bounded complementary acquisition — R1 results

2026-12-15 Pacific. L1 local exact synthetic research. [Prospective protocol](RI_BUNDLE_LOOKAHEAD_PROTOCOL.md), [executed source](ri_bundle_lookahead.py), Git blob 9627b680c7796c614b6c61b2a9706371bec264aa verified against the pre-execution hash. Continues [acquisition tradeoffs](RI_ACQUISITION_TRADEOFF_RESULTS.md), target-relative compression and RI-LEAN-06. No new gate, model, physical claim, or real evidence deletion.

## Method and limits

Each policy begins with the same two-dimensional old encoding over F_2^5. Two mandatory contexts, five optional contexts, six admissible linear acquisitions (positive integer costs 1–3), retention cap 2 or 3, acquisition cap 3–6. Side information is available at decoding only. All acquired values remain accessible throughout one decision episode; retention cap applies to the final encoding, not temporary storage. All policies use the same exact optimizer for the final code given an acquisition subset, maximizing optional covered weight subject to mandatory coverage and retention cap. Greedy depth 1, pair depth 2, triple depth 3 each select the strictly positive best gain per added cost among affordable additional bundles of size at most depth, with deterministic tie-break; stop when none improve. Exact enumerates all affordable subsets and minimizes loss then acquisition cost then retained dimension. This is not an adaptive measurement process with unknown outcomes, nor a scalar net-utility optimizing policy.

Two new seeds 20261229 and 20261230, 40 cases each. All 80 cases (400 optional context instances) passed mandatory coverage and direct difference-vector oracle checks of selected code losses for all four policies. Exhaustive enumeration of all 374 subspaces establishes exact linear code optimization within the specified domain. A shared eligible-code/weight precomputation is performed once per case; total eligible-code counts 1301 and 1160 (2461 combined), not a count of preparation operations. Per-policy memoization is separate. Subset evaluations count distinct scored acquisition subsets including the empty set. Containment checks count each eligible code examined per scored subset, not all operations, timing, FLOPs or memory. No actual wall-time claim. Same-author oracle checks, not independent implementation or external review.

## Results

| Seed | Policy | Loss | Acquisition cost | Retained bits (sum) | Distinct subset evaluations | Code containment checks |
|---|---|---:|---:|---:|---:|---:|
| 20261229 | greedy | 510 | 74 | 98 | 418 | 16195 |
| 20261229 | pair | 433 | 107 | 100 | 882 | 32634 |
| 20261229 | triple | 433 | 107 | 100 | 1058 | 40396 |
| 20261229 | exact | 433 | 103 | 100 | 1065 | 40838 |
| 20261230 | greedy | 496 | 90 | 98 | 465 | 14166 |
| 20261230 | pair | 460 | 104 | 100 | 844 | 25827 |
| 20261230 | triple | 460 | 104 | 100 | 947 | 28630 |
| 20261230 | exact | 457 | 103 | 100 | 949 | 28638 |
| Total | greedy | 1006 | 164 | 196 | 883 | 30361 |
| Total | pair | 893 | 211 | 200 | 1726 | 58461 |
| Total | triple | 893 | 211 | 200 | 2005 | 69026 |
| Total | exact | 890 | 206 | 200 | 2014 | 69476 |

Exact-loss matches: greedy 28+32=60/80; pair and triple each 40+39=79/80. Pair strictly beats greedy in 12+7=19, loses in zero; triple neither beats nor loses to pair in any case. Exact can match loss with lower acquisition cost. Pair captures 113/116=97.41% of the aggregate loss reduction of exact over greedy, with 288/2014=14.30% fewer distinct subset evaluations and 11015/69476=15.85% fewer code containment checks. Pair spends five more acquisition units than exact. No claim that increased depth always improves results or is faster. A small fixed synthetic workload with six acquisition candidates and many affordable sets is not a scaling result.

## Cost of choosing an inquiry

For a post-hoc scalarized cost L+C+lambda E, where L is weighted unresolved loss, C is acquisition cost and E is distinct subset evaluations, stipulate that loss and acquisition units have a common scale and lambda prices one subset evaluation. This is a sensitivity calculation on the four already chosen policies, not optimization of the scalar objective, calibrated pricing, measured compute time or a general decision threshold.

| lambda | Greedy | Pair | Triple | Exact | Lowest of four |
|---:|---:|---:|---:|---:|---|
| 0 | 1170 | 1104 | 1104 | 1096 | exact |
| .01 | 1178.83 | 1121.26 | 1124.05 | 1116.14 | exact |
| .1 | 1258.30 | 1276.60 | 1304.50 | 1297.40 | greedy |
| 1 | 2053 | 2830 | 3109 | 3110 | greedy |

For nonnegative lambda the lower envelope of these aggregate lines is exact until lambda=8/288=1/36 (approx .02778), pair from that point to lambda=66/843=22/281 (approx .07829), greedy thereafter, ties at boundaries. Triple is weakly dominated by pair in these aggregate quantities. Results depend on the stipulated conversion and the omitted preparation/validation, actual cost of a subset, and implementation overhead; not policy prescription outside this sample. Aggregates combine distinct cases rather than one episode. Choosing a policy per case, or optimizing scalar utility directly, could improve the envelope.

## Depth obstruction

All four explicit controls passed. Suppose mandatory target a is already retained and optional target b1+...+bd is worth 9. The d unknown bits are independent of a, library supplies each individual bit for cost 1, acquisition budget d, retention cap 2. Any proper subset of these observations leaves a nonzero kernel direction affecting parity. Hence every bundle of size <d has zero initial gain, and a positive-gain-only policy of depth <d stops. The full bundle recodes into two retained bits a and parity, obtaining zero loss. Verified controls d=2,3,4 with depths 1–3 and exact. With d=2 and acquisition budget 1 even exact fails. The general argument holds over F_2 for any d with the stipulated domain, independent coordinates and dictionary; the local enumeration only checked d<=4. A different inquiry policy may accept zero-immediate-gain steps, and a library with direct parity observations invalidates this obstruction. No counterexample to dominance among positive-ratio policies of differing depths was established in these random cases; no general monotonicity claim.

## Research decision

Do not fix the intelligence's search horizon at two. A depth bound improves one sample but misses complementary sets of higher order. Next minimal question: can an explicit target defect and the geometry of the admissible observation span expose a useful bundle without testing every candidate? A target-directed candidate should be compared against these same depth policies on fresh cases with library structure, high-order complementarity and decision-work accounting. Separately recognize target outside full admissible span, resource blocked, and merely unresolved under bounded search. No inference of practical speed, scientific qualification, nonlinear optimality or cognition. Preserve prior negative results. Consolidate before extending the empirical scope further.
