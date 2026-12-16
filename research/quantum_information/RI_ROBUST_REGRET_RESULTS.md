# Bounded-regret revision selection — R1

2026-12-15 Pacific. Provisional L1 analytical/synthetic study. [Frozen protocol](RI_ROBUST_REGRET_PROTOCOL.md); [executed source](ri_regret.py) blob 2708ba4c2820d607df657f85bb504088fd7eda85, verified identical to local pre-execution pin. Imported exact local hashes: ri_revision_learning.py bcb8239727d5eb095709e3479eb61cd58ab660e9; ri_revision_safe.py e4a427a612cf445eadcf5077eaefdc17cda3c59e. Related to [EBMM methodological intake](RI_EBMM_RESEARCH_TRANSFER.md) and [revision-frequency learning](RI_REVISION_LEARNING_RESULTS.md). No model, LAB-0, actual deletion or gate change.

## Exact result and scope

Let R_p(w)=sum p_j l_j(w) for a finite feasible code family, with fixed loss vectors (acquisition cost or stipulated blocked penalty). Regret g_w(p)=R_p(w)-min_v R_p(v)=max_v [R_p(w)-R_p(v)]. This is convex as a maximum of affine functions. For a finite convex hull P of distributions p_i, g_w(sum alpha_i p_i)<=sum alpha_i g_w(p_i)<=max_i g_w(p_i), and endpoints belong to P, so worst-case regret is exactly the largest endpoint regret. Worst-case risk also attains its maximum at an endpoint by linearity. This removes the continuous distribution search, but not code enumeration or the need to justify the ambiguity set. It is an elementary analytic argument, not a new Lean qualification. Robust choices are deterministic, restricted to currently sufficient minimum-dimension linear codes, with ties by empirical risk then code key.

Control loss profiles (0,10,0), (10,0,0), (3,3,10) are abstract illustrative profiles, not asserted realizable by the binary generator. For p=(6,1,1)/8 and q=(1,6,1)/8, the third minimizes both worst risk and worst regret (21/8). At outside distribution (1,1,6)/8 its loss is 66/8 vs 10/8 for the first. Thus hull-robust is not universally robust.

## Actual local replay

Two fresh problem seeds 20270109/20270110, 40 each; training seeds 20270209/20270210, 16 observations per case. Four evaluation laws (stable, reverse, midpoint, outside), each with 16 independent test draws per case, common among methods; 1280 heldout outcomes per environment. Exact profile checks and nine grid mixtures pass in all 80 cases, plus control. Same-author direct difference-vector and subset checks inherited from prior study; no independent review. All methods use 115 initial value bits total (56,59); no charge for forecasts, library, metadata, code enumeration or learning overhead. No timing or practical efficiency claim. Oracle knows evaluation distribution.

| Policy | Stable mean risk | Reverse | Midpoint | Outside |
|---|---:|---:|---:|---:|
| Present-only | 3.409375 | 3.5890625 | 3.49921875 | 5.9015625 |
| Uniform | 2.1375 | 2.528125 | 2.3328125 | 4.059375 |
| Empirical | 2.1015625 | 2.5859375 | 2.34375 | 4.125 |
| Minimax regret | 2.1234375 | 2.5453125 | 2.334375 | 4.13125 |
| Minimax risk | 2.1234375 | 2.5453125 | 2.334375 | 4.13125 |
| Informed oracle | 2.1015625 | 2.434375 | 2.3328125 | 4.0453125 |

Mean risks use denominator 640 except midpoint 1280. Exact sum of each case's worst endpoint regret numerators (divide by 8 for summed regret; 640 for mean): present 1117; uniform 83; empirical 97; minimax regret 79; minimax risk 79. Regret strictly improves over empirical in 2/80 and uniform in 1/80, weakly no worse in worst-case regret by construction. 18.56% reduction vs empirical and 4.82% vs uniform in aggregate worst-case regret; not a large or general practical result. Uniform has lower reverse, midpoint and outside mean risk than robust in this sample; robust sacrifices 14/640 stable loss vs empirical and improves reverse by 26/640. Risk minimax and regret minimax produce identical aggregate outputs here (not asserted universally equivalent). Both robust methods slightly worse than empirical outside the assumed hull. Keep uniform as serious baseline. No new architecture recommended.

Heldout blocked/loss (1280 outcomes per environment):
| Policy | Stable | Reverse | Midpoint | Outside |
|---|---|---|---|---|
| Present | 304/4390 | 354/4676 | 309/4332 | 646/7504 |
| Uniform | 179/2798 | 242/3332 | 196/2893 | 408/5143 |
| Empirical | 180/2739 | 245/3416 | 197/2916 | 419/5218 |
| Minimax regret/risk | 183/2795 | 242/3340 | 198/2906 | 419/5224 |
| Oracle | 180/2739 | 232/3180 | 196/2893 | 408/5119 |

Exact blocked numerators (same denominators as risk) present 151,171,322,326; uniform 86,116,202,206; empirical 87,117,204,212; robust both 87,117,204,212; oracle 87,112,202,206. Per-seed worst regret numerators (20270109,20270110): present 564,553; uniform 71,12; empirical 85,12; robust both 67,12. Strict improvements occur in first stream only. Full stdout separately preserved in local replay results; deterministic numeric outputs reproducible by pinned script, no runtime measurements.

## Decision
Do not tune a larger ambiguity set to these evaluated cases. The unresolved problem is not selecting a yet more conservative code inside a supplied family, but learning that the family itself is inadequate. Next consider a minimal out-of-family target/side-information change with explicit observed defect, compare rejection/revision of candidate contexts to uniform/robust benchmarks, charge new evidence and metadata. Require a specific decision-relevant test before further optimization. No general superiority, learned ambiguity-set claim, or independent scientific qualification.
