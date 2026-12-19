# RWSP-06 | When should a forecast be checked before acting?

18 December 2026 Pacific · Provisional L1 mathematics · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/bf1d7646bb4c4e05b1b4c116bba4df071be73211) · [Subsequent pricing test](https://github.com/etblink/relational-intelligence/commit/4679c3caa0569209f5fef5655dbd65f00350aa01)

**Use current evidence to decide whether the action meets its error limit. Use history to choose which evidence to buy only when the pricing assumptions justify it.** A forecast can be contradicted while the cheaper action is safe. Agreement can leave a harmful change undetected. With arbitrary changes after the check, even a perfect check cannot guarantee the action.

## A check answers two questions

All readings below are in thousandths. [RWSP-05](../forecast/README.md) supplies an exact forecast p from five observations under a fixed rotation. Allow that law to fail. A coarse check C of the current difference d has absolute error at most 3. First consider immediate use.

- Forecast 9, check 9. The interval [6,12] contains 9. The true difference could be 12, outside the allowed [−10,10].
- Forecast 0, check 5. The interval [2,8] excludes 0. Every value meets the action limit.

Excluding p rules out that predicted value at the check epoch under the measurement assumptions. It cannot identify the cause. An interval containing p cannot certify persistence of the law.

The [RWSP-02 menu](../acquisition/PLAN.md) supplies P, A and B. P minus A gives nominal change (0,1) on X,Y at price 1 and squared norm 2. B costs 4 and independently meets the tolerance. The ordered coordinates come from the [BFSS witness](../../quantum_information/BFSS_WITNESS_SCRAMBLING.md) via [RWSP-01](../README.md). Only the generator and nominal response reuse that structure. The checks, prices, error bounds, stable fallback and timing contract are synthetic premises.

## Sharp action test

Use C at cost 1/2, F at cost 1, both or neither. F has error at most 1. Each check reads the same d. Intersect [−100,100] with the closed error interval of every purchased check. Empty evidence is a conflict. Otherwise write the result as [a,b]. The true difference x when acting is in [−100,100] and obeys |x−d| ≤ L regardless of query order or number.

The exact live interval is **[max(−100,a−L), min(100,b+L)]**. For any x inside, its nearest point in [a,b] provides a compatible d. This construction requires no probability or error independence. Use P minus A only when the whole interval lies in [−10,10]. An interval disjoint from the allowed range proves failure. Any other nonempty interval leaves both outcomes possible. B covers both failure and uncertainty. Conflicting checks cannot be used as a guarantee.

A single check m of radius r certifies the cheaper action exactly when |m| + r + L ≤ 10, for consistent evidence. The most movement one can allow after observing several checks is 10 − max(|a|,|b|). If this quantity is negative even immediate use lacks a guarantee. At L = 10 only a point interval at zero suffices. At L > 10 no interval suffices. Without a bound connecting the check to use, identical perfect readings at zero can precede either 0 or 20. Even the guarantee for B is conditional on its own bound holding at use.

This is a direct current measurement of the relation. [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) gives the exact linear kernel criterion behind the choice of what to check. A sum of P and A residuals cannot determine their difference. The vector (6,−6) has zero sum and difference 12, while (0,0) has the same sum and difference 0. Measuring a common component alone therefore leaves a decision-changing ambiguity. The noisy interval argument above is a separate derivation.

## What the first check exposed

At L = 0, the 32,805 weighted cases give this cross-tabulation for C alone.

| Current check vs p | A guaranteed | A guaranteed to fail | Undecided |
|---|---:|---:|---:|
| Contradicted | 6,264 | 11,286 | 4,320 |
| Compatible | 4,437 | 2,718 | 3,780 |

The table includes forecasts already outside the tolerance. Restricting to favorable forecasts, acting on history alone failed in 10,260 of 21,627 uses. Requiring C to agree with a favorable forecast still allowed **1,188 violations in 7,209 uses**. A total of 2,772 of those 7,209 uses admitted a possible violation under the continuous bounds. The difference between possible and realized violations matters for a guarantee.

## Paying for evidence

The [design](PLAN.md) crosses 135 exact prefixes with nine shifts of d from p, three error choices for each check and three changes from d to x. Repeated cases retain their weights, including the three identical changes when L = 0. Each L has 32,805 rows. L is an allowed amount of movement in thousandths, independent of any particular clock. Equal weights are pricing assumptions. The action test always covers all real values consistent with the bounds.

Following [costed diagnostic stopping](../../quantum_information/RI_DIAGNOSTIC_STOP_RESULTS.md), start with all weighted rows or group them by p. At each node compare stopping with purchasing either remaining check. Stopping costs 1 if certified, otherwise 4. A purchase costs its fee plus the weighted mean of optimal costs after its possible replies. Ties prefer stopping, then C, then F. A fixed subset pays for every selected check upfront. Unpriced replies fall back to B. The forecast can influence purchase decisions. It never shrinks the safety interval.

| L | B alone | C only | F only | Both upfront | Best fixed given p | Sequential without p | Sequential given p |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 3.5214 | 3.8058 | 4.2553 | 3.5091 | 3.4336 | 3.4139 |
| 2 | 4 | 3.7634 | 4.0461 | 4.5011 | 3.7444 | 3.6882 | 3.6407 |
| 6 | 4 | 4.3181 | 4.4543 | 4.9148 | 4.0000 | 4.0000 | 3.9584 |
| 10 | 4 | 4.5000 | 5.0000 | 5.4896 | 4.0000 | 4.0000 | 4.0000 |
| 11 | 4 | 4.5000 | 5.0000 | 5.5000 | 4.0000 | 4.0000 | 4.0000 |

At L = 0, the forecast-aware policy went directly to B in 1,944 cases. It bought C in the other 30,861, adding F in 3,582. It used the cheaper response in 12,747 cases. Both sequential policies respected the limit across all five designs. Most of the immediate saving came from checking and stopping. Adding p to the sequential policy saved another 0.0198 on average.

For a proposed check sequence let K be the total fees incurred and r the probability of certifying the cheap choice. Expected cost is 4 + E[K] − 3r. Buy evidence for savings only if **3r > E[K]**. A final unassisted C therefore needs a chance above 1/6 and F above 1/3. With arbitrary departures and worst-case cost, a harmful difference can always force B after a paid check. B alone minimizes worst-case cost at 4. The table optimizes means under the design law and excludes the computation cost of planning.

## Pricing sensitivity after the first run

The [follow-up](SENSITIVITY.md) keeps both decision trees fixed and varies only the distribution of departure sizes. Replace a fraction t of the original uniform law by any law on the same nine shifts. If the original mean is M and the worst conditional shift mean is W, the worst mixture costs (1−t)M + tW, attained by concentrating the replacement on a maximizing shift. When M < 4 ≤ W the smallest replacement eliminating savings against B is (4−M)/(W−M).

| L | Without p, replacement to tie B | Given p, replacement to tie B | Worst shift given p |
|---:|---:|---:|---:|
| 0 | 94.44% | 86.36% | ±20 |
| 2 | 65.17% | 48.02% | ±20 |
| 6 | Already tied | 13.02% | ±6 |
| 10, 11 | Already tied | Already tied | All equal |

At L = 2, replacing half the uniform law with departures of +20 raises mean cost to **4.0148 with p** and **3.9274 without p**. The original cost ranking reverses. The deterministic error guarantee remains intact. A planner that can revise its strategy can always choose to ignore p. This comparison evaluates previously fixed policies under different weights. These figures are design sensitivities, with no estimated real-world frequencies.

## Reproduction and limits

Python 3.12 standard library. Run in this directory with [forecast](../forecast/) at [the base revision](https://github.com/etblink/relational-intelligence/commit/47eb7750c2b05d8f45bea0dfe0e9bdd7b53b886b).

```sh
set -eu
out=$(mktemp -d)
python3 run.py > "$out/decisions.csv" 2> "$out/summary.json"
cmp decisions.csv "$out/decisions.csv"
cmp summary.json "$out/summary.json"
python3 sensitivity.py > "$out/sensitivity.json"
cmp sensitivity.json "$out/sensitivity.json"
```

- [run.py](run.py) regenerates all hidden states, checks support and containment and solves the finite trees. [compare.py](compare.py) enumerates vertices in the reference/live plane and separately prices both first actions by direct continuation savings. All projection and price checks agreed. [Exact totals](summary.json)
- [Decision traces](decisions.csv) aggregate rows with identical p,C,F and delay. Divide p625, C625 and F625 by 625 for the reading units used here. The final letter A means P minus A, B means fallback. Earlier letters give checks in order. Blind omits p from pricing and aware includes it. Multiplicity is the number of represented rows. The generator reconstructs all hidden states, including repeated live outcomes.
- [sensitivity.py](sensitivity.py) reconstructs the grid using the separate scalar generator, verifies multiplicities and that each choice depends only on allowed prior replies, rechecks terminal safety and prices by actual branch, then computes the [conditional means](sensitivity.json). All three archived files matched byte for byte on replay. No failed numerical checks or repairs in these runs.

Same authorship and shared inputs. No independent qualification, physical test, model access, LAB-0, donor change, paid compute, deployment or gate change. The open issue is whether obtaining a second check consumes enough time to invalidate its extra precision. This design assumes a shared reference epoch and a uniform movement budget for all routes. It does not establish a real movement bound or a sensor contract.
