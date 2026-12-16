# Learning which revisions to anticipate — R1 results

2026-12-15 Pacific. Provisional L1 exact synthetic research. [Prospective protocol](RI_REVISION_LEARNING_PROTOCOL.md); [executed replay](ri_revision_learning.py), Git blob bcb8239727d5eb095709e3479eb61cd58ab660e9, verified against the local pre-execution pin. Imports [revision-safe replay](ri_revision_safe.py) blob e4a427a612cf445eadcf5077eaefdc17cda3c59e, verified locally before execution. Continues [revision-safe abstraction](RI_REVISION_SAFE_RESULTS.md), [common-side quotient](RI_COMMON_SIDE_QUOTIENT_RESULTS.md), RI-LEAN-06 and [future memory](../future_memory/README.md). No real evidence deletion, LAB-0, model, architecture, gate change or physical claim.

## Question and mathematical scope

Can a learner select an equally compact currently sufficient encoding based on observed withdrawal frequencies, rather than knowing the future distribution? The candidate revision family itself is GIVEN; only its relative frequencies are learned. This is deliberately smaller than unknown-context discovery. All policies retain a minimum-dimensional currently sufficient linear code W contained in initial accessible A. For each of the three supplied future scenarios j, calculate the minimum permitted acquisition cost c_j(W) permitting a recode from W plus acquired observations, under identical repair caps. Define loss l_j(W)=c_j(W) if feasible, otherwise 10 (a stipulated unresolved penalty; feasible costs 0–3). Risk R_p(W)=sum_j p_j l_j(W). Minimize this quantity with deterministic tie-break, not the previous lexicographic count-of-blocked objective. The learner uses p_hat_j=(n_j+1)/(h+3) after h labeled withdrawal examples; uniform policy uses p_j=1/3; present policy uses lexicographic code order only. Oracle selects by true evaluation distribution and is not an attainable learner.

For any fixed code, exact population risk is a linear function of the probabilities. The oracle's risk is a lower bound within this candidate class, not necessarily a lower bound on blocked count alone. For any two distributions p,q and losses in [0,10], |R_p(W)-R_q(W)| <= 5 ||p-q||_1: subtract the constant 5 and apply the triangle inequality, using sum_j(p_j-q_j)=0. A q-optimal code's regret at p relative to a p-optimal code is at most 10 ||p-q||_1 by two applications of this bound and q-optimality. This is an elementary analytical bound, not a new formally qualified Lean result. It is not a sample-complexity or change-detection guarantee.

Explicit control: initially target a with side information b,c; A=span(a+b,a+c). The two one-bit encodings a+b and a+c are initially sufficient. Future contexts supply b alone, c alone, or neither; no reacquisition. Their loss vectors are (0,10,10) and (10,0,10). Reversing the frequency of the first two contexts reverses the risk optimum. Both-withdrawn failure is irreducible within this access and memory contract. A history dominated by one context cannot determine whether future frequencies will stay stable or reverse. The uniform prior, opposite learned choices and reversal all checked in the control. No claim a forecast can guarantee adaptability to arbitrary future changes.

## Execution and exact checks

Two fresh deterministic problem seeds 20270107 and 20270108, 40 cases each, same generator and repair constraints as previous revision-safe study. Training/test randomness separate from problem generation, seeds 20270207 and 20270208. Stable distributions (6,1,1)/8 and (1,6,1)/8, reversed for shift evaluation without retraining. Each case receives 64 generated training labels, compare nested prefixes 4,16,64, and 16 additional held-out draws in each evaluation environment. 80 cases, 1280 held-out outcomes per environment and policy; shifted and stable evaluations share case instances, not independent problem datasets. Total training counts after 64 per case: seed 20270107 (1937,315,308), seed 20270108 (346,1884,330). The shifted labels are not supplied to non-oracle policies. All initial codes and all candidate repair profiles checked against original-space difference-vector coverage oracle, exact affordable subset enumeration and selected recode verification; same author and shared span enumeration. All 80 cases and one control family pass. No wall-time or actual storage claim. All methods retain 112 value bits summed across cases (53,59 by seed); learned labels, probability estimates, codebook, enumeration and temporary storage are not included. No extra value bits is not zero extra learning cost.

The table gives raw per-seed results in order (exact risk numerator / exact blocked numerator / held-out blocked / held-out loss). Divide exact risk/blocked numerator by 8 for the sum of case expectations, and by 320 for per-case mean in one stream. Held-out counts/loss use 640 outcomes per stream.

| Environment | Policy | 20270107 | 20270108 |
|---|---|---|---|
| stable | present | 1263 / 98 / 188 / 2478 | 1240 / 99 / 202 / 2521 |
| stable | uniform | 929 / 67 / 128 / 1823 | 961 / 72 / 148 / 1963 |
| stable | learn4 | 885 / 62 / 114 / 1702 | 937 / 72 / 148 / 1922 |
| stable | learn16 | 847 / 57 / 104 / 1626 | 934 / 72 / 148 / 1919 |
| stable | learn64 | 847 / 57 / 104 / 1626 | 934 / 72 / 148 / 1919 |
| stable | oracle | 847 / 57 / 104 / 1626 | 934 / 72 / 148 / 1919 |
| shifted | present | 1353 / 108 / 229 / 2812 | 1120 / 89 / 174 / 2198 |
| shifted | uniform | 1039 / 82 / 170 / 2133 | 816 / 62 / 121 / 1605 |
| shifted | learn4 | 1090 / 87 / 182 / 2254 | 842 / 62 / 121 / 1661 |
| shifted | learn16 | 1142 / 92 / 186 / 2302 | 854 / 62 / 121 / 1688 |
| shifted | learn64 | 1142 / 92 / 186 / 2302 | 854 / 62 / 121 / 1688 |
| shifted | oracle | 1024 / 82 / 170 / 2097 | 812 / 63 / 123 / 1595 |

Aggregated exact mean risk = numerator / (8*80); all policies use the same held-out outcomes within each environment.

| Policy | Stable mean risk | Shifted mean risk | Stable blocked /1280 | Shifted blocked /1280 |
|---|---:|---:|---:|---:|
| present | 3.9109375 | 3.8640625 | 390 | 403 |
| uniform | 2.953125 | 2.8984375 | 276 | 291 |
| learn4 | 2.846875 | 3.01875 | 262 | 303 |
| learn16 | 2.7828125 | 3.11875 | 252 | 307 |
| learn64 | 2.7828125 | 3.11875 | 252 | 307 |
| oracle | 2.7828125 | 2.86875 | 252 | 293 |

Exact-risk wins/losses versus uniform and oracle matches by stream, for h=4/16/64:
- Stable 20270107: wins 2/3/3, losses 0/0/0, matches 39/40/40.
- Stable 20270108: wins 4/5/5, losses 0/0/0, matches 39/40/40.
- Shifted 20270107: wins 0/0/0, losses 2/3/3, matches 36/35/35.
- Shifted 20270108: wins 0/0/0, losses 3/4/4, matches 36/35/35.

With stable frequencies, learn16 matches the informed minimum risk in 80/80 cases and improves on uniform in eight (ties in 72). Exact mean risk 5.77% below uniform. Learn64 gives no additional observed improvement. Under reversal, learn16/64 lose to uniform in seven cases (ties in 73), match shifted oracle in 70/80, and mean risk increases 7.60% relative to uniform. More observations of the old regime did not protect against the new regime. Held-out risk estimates fluctuate; the exact population comparison is the main evidence here. The informed oracle can have a larger blocked count while minimizing combined loss. No assertion 16 labels suffice generally; sample has many policy ties. Frequencies and penalty were stipulated, not learned utility, and contexts known in advance. No statistical confidence interval, arbitrary nonlinear optimality, independent implementation or scientific qualification.

## Decision

Learning which already-known context occurs most frequently improves selection under the stationary law in this study, yet can harm adaptation after shift. Keep a distinction between forecasting, validating current coverage, and deciding when to revise the forecast. Next minimal question: can a policy choose equally compact representations with bounded regret when the forecast itself may be unreliable? Compare a distribution-robust or minimax-regret selector to empirical and uniform selection under predeclared uncertainty sets, then investigate how an observed defect can reveal a genuinely new context outside the original family. Do not conflate the two questions. Preserve the negative shift result and explicitly account for the cost of tracking forecast evidence. No new gate or formal proof roots.
