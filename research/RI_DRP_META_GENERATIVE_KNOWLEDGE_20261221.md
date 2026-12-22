# Generative knowledge finite test
2026-12-21. F2^4 unrestricted, basis rows [3,6,12,8], 11 held-out nonzero covectors not in initial four. Enumerate 15 nonempty subsets, XOR rows to obtain unique decoder per target. For every held-out q and all 16 states compare XOR of selected observed parities to target parity. Results:
{
  "basis": [
    3,
    6,
    12,
    8
  ],
  "novel": [
    1,
    2,
    4,
    5,
    7,
    9,
    10,
    11,
    13,
    14,
    15
  ],
  "checks": 176,
  "fail": 0,
  "xors": 17,
  "rank3Reachable": [
    3,
    6,
    5,
    12,
    15,
    10,
    9
  ],
  "cost": {
    "exactCache": 55,
    "relational": 28,
    "rawBasis": 28
  }
}
Synthetic marginal cost: external exact answer 5 per novel query, internal XOR 1 per operation plus verification 1 per query; initial acquisition sunk equally. Decoder discovery, storage and read costs omitted. Exact-answer cache 55; relational basis 28 if xors=17 (use computed result above); ordinary linear algebra basis baseline identical. No novel algorithm or intelligence advantage over standard algebra. Rank-three negative control spans only seven nonzero covectors; cannot answer all targets. Full basis is invertible encoding, not compression of arbitrary four-bit state. Reproduction: enumerate masks 1..15 and XOR selected basis rows; for q outside basis compare parity(q AND s) with XOR of parity(row AND s) over all s=0..15. Next consolidate rather than extend toy studies; original June packet verbatim archive, BFSS qualified reuse audit, M.10 source descent and empirical model benchmark remain outstanding.