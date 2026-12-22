# Aster minimax comparison
2026-12-21. JS reconstruction of pinned Aster demo.py (main blob 189fe147cacb69e0b864be405ab891cd80305599), not execution of original Python. Fold status uses archived reference formula S iff stage != withdraw_count and q=0, else G. Enumerate 52 restricted-growth partitions of five reports; retain partitions consistent with reports, at most one origin disagreeing with link, link implies xyz=000 and q=0. Otherwise q in {0,1}. Candidate queries are ten pairwise origin equality tests. Unit cost, deterministic truthful replies, access flag from original cases. Terminal iff every remaining partition's possible Fold status set equals current set (equivalent to original terminal for binary status). Greedy chooses splitting pair maximizing total worlds in singleton-status branches, lexicographic tie. Exact minimax recursively minimizes 1+max(child costs) over splitting pairs; terminal cost zero; memoize world subsets. Hidden partition only used to drive realized replies, never selection. Worst-case computed across all compatible worlds. Unavailable case abstains with no queries, worst-case marked null. Results:
```json
[
  {
    "name": "verified_old",
    "worlds": 54,
    "greedy": [
      1,
      "S"
    ],
    "optimal": [
      1,
      "S"
    ],
    "worstGreedy": 4,
    "worstOptimal": 4
  },
  {
    "name": "false_majority",
    "worlds": 9,
    "greedy": [
      2,
      "GS"
    ],
    "optimal": [
      2,
      "GS"
    ],
    "worstGreedy": 2,
    "worstOptimal": 2
  },
  {
    "name": "shared_origin",
    "worlds": 54,
    "greedy": [
      4,
      "GS"
    ],
    "optimal": [
      4,
      "GS"
    ],
    "worstGreedy": 4,
    "worstOptimal": 4
  },
  {
    "name": "companion_excludes_old",
    "worlds": 104,
    "greedy": [
      0,
      "GS"
    ],
    "optimal": [
      0,
      "GS"
    ],
    "worstGreedy": 0,
    "worstOptimal": 0
  },
  {
    "name": "count_withdrawn",
    "worlds": 54,
    "greedy": [
      0,
      "G"
    ],
    "optimal": [
      0,
      "G"
    ],
    "worstGreedy": 0,
    "worstOptimal": 0
  },
  {
    "name": "scan_replaced",
    "worlds": 54,
    "greedy": [
      1,
      "S"
    ],
    "optimal": [
      1,
      "S"
    ],
    "worstGreedy": 4,
    "worstOptimal": 4
  },
  {
    "name": "access_unavailable",
    "worlds": 54,
    "greedy": [
      0,
      "GS"
    ],
    "optimal": [
      0,
      "GS"
    ],
    "worstGreedy": null,
    "worstOptimal": null
  }
]
```
No claim about wall-clock efficiency, metadata cost, general optimality of greedy, or independent replay of archive evaluator. Next preserve executable verifier and compare planning overhead, heterogeneous costs and broader fixtures before qualification.