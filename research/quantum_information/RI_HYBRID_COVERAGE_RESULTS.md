# Hybrid retained-cache coverage — R3 timeout and R4 bounded comparison

2026-12-15 Pacific. L1 synthetic exact-arithmetic study, [prospective protocol and revision record](RI_HYBRID_COVERAGE_PROTOCOL.md). [Historical information-theory provenance](RI_INFORMATION_THEORY_PROVENANCE.md), [R1/R2](RI_REPEATED_COVERAGE_RESULTS.md). No model or gate change.

R3 [source](ri_hybrid_coverage.py), Git blob 337c9278585d502de4004c09e53888a58d2db900, exceeded 200-second local command limit and yielded no complete output. No comparative result, no isolated bottleneck identification. R4 [source](ri_hybrid_coverage_r4.py), blob 1f254aae758f3fb1dec1d6b257f9c70e2c534116, prospectively frozen after R3 timeout, completed. Both repository hashes verified against local frozen source. Reduced workload, new seeds, changed budget as recorded in protocol, not replacement of timeout.

## R4 exact checks and observed costs

48 events, 192 targets (160 positive, 32 defects), four policies agree, each independently checks certificates against active rows and exact SymPy ranks at every event. Shared solver/author; not independent implementation or external review. The 900-byte limit refers only to retained exact encoded basis payload, not process or working memory. Raw active observations available to all; no evidence deletion. Both budgeted policies asserted compliance at each retention boundary. Oversized ephemeral working bases allowed. Times are local three-repeat medians including initialization and encoding checks, excluding verification, generator and imports. Peak traced bytes measured separately, not RSS.

| Seed | Policy | Eliminations | Builds | Evictions | Rebuild attempts | Retained peak encoded bytes | Working peak encoded bytes | Max bits | Median ms | Peak traced bytes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20261225 | event rebuild | 886 | 18 | 0 | 0 | 1357 | 1357 | 13 | 26.271494 | 38720 |
| 20261225 | dynamic | 429 | 1 | 0 | 0 | 1669 | 1669 | 13 | 16.691162 | 42012 |
| 20261225 | budget rebuild | 1172 | 25 | 22 | 0 | 779 | 1357 | 13 | 35.425512 | 38728 |
| 20261225 | hybrid | 1166 | 23 | 22 | 1 | 779 | 1357 | 13 | 35.731661 | 38672 |
| 20261226 | event rebuild | 1059 | 21 | 0 | 0 | 1893 | 1893 | 26 | 35.150414 | 45296 |
| 20261226 | dynamic | 469 | 1 | 0 | 0 | 3833 | 3833 | 61 | 19.770724 | 54566 |
| 20261226 | budget rebuild | 1219 | 25 | 22 | 0 | 791 | 1893 | 26 | 40.285603 | 44738 |
| 20261226 | hybrid | 1212 | 23 | 22 | 1 | 791 | 1893 | 26 | 41.850230 | 44738 |

Sum of medians: event-aware 61.422 ms, dynamic 36.462 ms, budget rebuild 75.711 ms, hybrid 77.582 ms. Dynamic unbounded faster, but increased serialized footprint in both streams and coefficient growth 61 vs 26 bits in dense seed. Both bounded methods evicted 44 times in 48 events; hybrid's two attempted rebuilds do not prevent eviction. Hybrid uses 13 fewer counted eliminations and four fewer builds than budgeted rebuild but is slower on both streams, around 2.47% larger summed medians. Timing differences are small and no statistical generalization warranted. No comparative claim of speed advantage for hybrid. Neither bounded policy meets a strict working-memory budget; the full raw matrix and transient certificate costs are outside the retained-cache metric. No persistent byte serialization/reload implemented; metric is the encoded representation size of retained Python objects.

## Next decision

Do not optimize the failed whole-basis eviction strategy by threshold tuning on these two cases. Instead ask whether a smaller sufficient retained representation can serve a declared target family, while separately preserving source/provenance access and an exact fallback. The earlier information-theoretic study suggests using target-relative residual uncertainty rather than global state reconstruction as the relevance criterion, with explicit memory and future-query costs. Shannon entropy under a specified finite law is not serialized coefficient size. Next compare target-certificate caching vs whole-basis maintenance and event-aware reconstruction on fresh workloads, preserving distinctions between current sufficient support and future structural adaptability. No further theoretical expansion or model integration yet.