# Amortized reorganization
2026-12-21. Conditional cost model: acquisition n(A+VA), persistent reorganization T+n(O+VR)+R, repeated transformation n(T+O+VR+R). Equivalent target correctness/reliability, nonnegative additive costs, stable reusable transform, no interference or maintenance assumed. Strict advantage iff n delta>T+R where delta=A+VA-O-VR; if delta<=0 no strict advantage. Synthetic A=5, VA=1, T=8, O=1, VR=1, R=2. Results:
[
  {
    "n": 1,
    "acquisition": 6,
    "reorganize": 12,
    "repeatTransform": 12
  },
  {
    "n": 2,
    "acquisition": 12,
    "reorganize": 14,
    "repeatTransform": 24
  },
  {
    "n": 3,
    "acquisition": 18,
    "reorganize": 16,
    "repeatTransform": 36
  },
  {
    "n": 4,
    "acquisition": 24,
    "reorganize": 18,
    "repeatTransform": 48
  },
  {
    "n": 5,
    "acquisition": 30,
    "reorganize": 20,
    "repeatTransform": 60
  },
  {
    "n": 6,
    "acquisition": 36,
    "reorganize": 22,
    "repeatTransform": 72
  },
  {
    "n": 7,
    "acquisition": 42,
    "reorganize": 24,
    "repeatTransform": 84
  },
  {
    "n": 8,
    "acquisition": 48,
    "reorganize": 26,
    "repeatTransform": 96
  },
  {
    "n": 9,
    "acquisition": 54,
    "reorganize": 28,
    "repeatTransform": 108
  },
  {
    "n": 10,
    "acquisition": 60,
    "reorganize": 30,
    "repeatTransform": 120
  }
]
First strict advantage n=3; n=10 acquisition 60, persistent 30, repeated 120. Not empirical or universal; acquisition may itself be cached, making repeated acquisition unfair. Matched cache baseline with setup A+VA=6 and per-use cost O+VR=2 gives 6+2n, strictly cheaper than reorganization 10+2n in this example (assuming same target reuse and verification). Therefore compare reuse opportunities on both sides; distinct queries sharing representation may differ from repeated identical query. Next use distinct target family, cache baseline, and maintenance/interference costs. M.10 open; BFSS dependency audit and verbatim June packet archival outstanding.