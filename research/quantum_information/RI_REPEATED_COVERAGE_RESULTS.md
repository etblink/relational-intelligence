# Repeated adaptive coverage — R1 and event-aware R2 local results

2026-12-15 Pacific. L1 synthetic exact-arithmetic comparison; not Lean-qualified implementation or model execution. [Frozen R1 protocol](RI_REPEATED_COVERAGE_PROTOCOL.md), [prior maintenance identities](RI_REPEATED_COVERAGE_PLAN.md), [RI-LEAN-06 receipt](../formal/RI_LEAN_06_RECEIPT.md). R1 replay source blob b04b24abc428fc200d7f00216cdbda23a9625014, frozen before execution; repository matches executed source. R2 source blob 05898eb86e89890547af91b3af18ee15c5b9e0e2 frozen on branch before execution, verified match. Python Fraction, SymPy 1.14.0. Executed both scripts locally; no new gate, actual evidence deletion, model, architecture, paid compute or physical claim.

## Mechanism and invariant

For active witness rows M (m by n), keep an invertible m by m coefficient transform U and echelon R=UM. Nonzero rows of R form a solving basis; rows of U corresponding to zero R form a complete independent dependency basis. Admission augments U by one independent coefficient coordinate and reduces the incoming row. For withdrawal of coordinate j, choose the last row k of U with U[k,j] nonzero. Earlier rows are updated by subtracting the appropriate multiple of k; later rows already have zero in column j. Earlier nonzero leading pivots survive because k has strictly later pivot or is a zero row of R. Delete row k and column j of U, and row k of R. After the elimination, the remaining rows of U have zero removed coordinate and form a basis for that hyperplane (invertibility before deletion); their restrictions form an invertible reduced transform. Domain expansion appends U times the new raw column; old nonzero rows retain pivots, old zero rows are reduced/reinserted in the expanded basis. Replacement is deletion followed by admission. This is an analytical invariant argument; implementation itself not verified in Lean.

## Correctness

Three deterministic streams, 60 events each, initial n=8, m=7, caps n<=16 and m<=20. Actual event totals add 53, drop 48, replace 24, expand 21, empty targets 15, precision-outside-scope 14, target-only 5. Total 180 events, 825 target decisions per method (68 positive reconstruction, 757 explicit kernel defects). R1 fresh rebuild and dynamic each validate every post-event transform by direct identity R=UM, pivot checks, exact SymPy ranks of U and M, and every target certificate against raw active rows. All agree. R2 repeats identical correctness checks with event-aware rebuild and dynamic on SAME streams, checks agreement with R1 fresh decisions; these are repeated checks, not additional independent cases. No stale positive certificate, no false insufficiency within this dataset. Exact error-free domain only; precision-change markers leave the exact contract unchanged, not evidence of uncertain-observation handling. Shared row routines and authorship; separate SymPy rank algorithm and direct certificate verification are not external semantic review.

## Measured comparison

Times are local medians in ms (R1 three repeats; R2 five repeats alternating order). Each includes initialization, basis maintenance/rebuild, target certificate extraction and slot/bit accounting; excludes stream generation, verification oracle, import time and trace profiling. Memory is separate tracemalloc peak in bytes, not process RSS or total memory including input stream. Max slots count dense R and U entries, not bytes. Bits = max numerator/denominator bit length in basis coefficients; not all intermediates. A vector elimination includes both row and coefficient updates, not a scalar FLOP count. Both algorithms have equal dimension caps, not a byte budget; no eviction/fallback.

| Seed | Events | Targets | R1 fresh ops | Dynamic ops | R1 fresh ms | R1 dynamic ms | Fresh peak bytes | Dynamic peak bytes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20261215 | 60 | 270 | 1200 | 546 | 52.655 | 29.031 | 53904 | 44120 |
| 20261216 | 60 | 290 | 931 | 580 | 49.066 | 33.484 | 37672 | 39128 |
| 20261217 | 60 | 265 | 590 | 365 | 28.424 | 19.036 | 29768 | 27464 |

R1 total operations 2721 vs 1491 (-45.20%); sum of per-seed medians 130.145 ms vs 81.551 ms (1.596x). R1 baseline deliberately rebuilds on every event including no change to M. This is unnecessarily expensive for target-only or precision-marker events.

R2 sensitivity strengthens baseline to rebuild only on add/drop/replace/expand, reuse unchanged basis otherwise; same frozen streams, shared exact routines and cap. Source fixed before R2 execution. No held-out evaluation or independent replication.

| Seed | R2 event-aware ops | Dynamic ops | R2 event-aware ms | Dynamic ms | Event-aware peak bytes | Dynamic peak bytes | Max slots (both) | Max bits event-aware/dynamic |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20261215 | 1045 | 546 | 45.746 | 28.530 | 51488 | 44120 | 351 | 11/11 |
| 20261216 | 887 | 580 | 44.153 | 33.806 | 37616 | 39128 | 192 | 11/13 |
| 20261217 | 510 | 365 | 26.012 | 18.570 | 29768 | 27464 | 147 | 8/8 |

R2 sum of medians 115.911 ms vs 80.906 ms (1.433x); 2442 vs 1491 counted eliminations (-38.94%). Faster in all three streams against stronger baseline; in second stream traced peak memory and coefficient growth are worse. Same max basis slots. Small synthetic matrices, one environment, correlated timing samples, no broad statistical or asymptotic performance claim. Not representative of an actual intelligence workload. R2 uses the same dense coefficient-tracking reference; no comparison to optimized dynamic linear-algebra libraries or sparse solvers.

R2 raw untraced seconds per repeat (event-aware / dynamic):
- 20261215: [0.044523325999762164,0.04651168499913183,0.051865469999938796,0.0434967860001052,0.04574590900028852] / [0.028530047999993258,0.026896448000115925,0.0320024190004915,0.024803183000585705,0.028682590999778768]
- 20261216: [0.04415346700079681,0.04281868799989752,0.04071113400004833,0.04476326100029837,0.045784951999849] / [0.031618043999515066,0.03526395400058391,0.033806109000579454,0.036286983000536566,0.03152593499999057]
- 20261217: [0.02601165000032779,0.02268706100039708,0.02601776199935557,0.027170925000064017,0.023067492000336642] / [0.017481734000284632,0.020026512000185903,0.018569973999547074,0.017647776000558224,0.019205487000363064]

## Decision and next question

The maintained-basis mechanism is an exact constructive candidate for repeated updates. Its practical merit is workload-dependent. Do not extend to autonomous RI, use on untrusted real evidence, or claim memory-bounded operation. Next minimal question: when storage or coefficient growth is expensive, can a hybrid policy decide when to maintain the transform, when to compact, and when to rebuild without sacrificing any currently required certificate? Freeze a byte/accounting budget, define evidence availability and costs, compare to event-aware rebuild and simpler policies on new streams including adversarial coefficient growth and dense redundant observations. Preserve a blocked status distinct from a genuine kernel defect if resource budget prevents verification. No requirement to formalize further until there is a useful target; no architecture selection.
