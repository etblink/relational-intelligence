# RWSP-05 | Can observations bound the next change?

18 December 2026 Pacific · Provisional L1 mathematics · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/cc576f9b73d75d74eee15a978f03c53f0b5ae492) · [Subsequent audit plan](https://github.com/etblink/relational-intelligence/commit/99055a7ca35730eb37d805f2c456b30b536783b7)

**Five exact observations suffice in the worst case for a constant offset plus a single fixed rotation. Four can leave opposite decisions possible.** The process assumption carries the inference across time. No finite history can certify that an unrestricted process will continue to obey it.

For noisy observations the first rule justified 996 cheap choices. Accounting jointly for the errors on repeated readings raised this to **1,504 of 4,320**. Each of the other 2,816 records admits a compatible path that would violate the tolerance. The data permit no more guaranteed cheap choices on this grid under the continuous family. These are synthetic cases, including duplicates, with no population interpretation.

## The decision

In the AB menu of [RWSP-02](../acquisition/PLAN.md) and [RWSP-04](../relative_error/README.md), P reads X+Y, A reads X and B reads Y. We want nominal change (0,1) with squared coefficient norm at most 2. P minus A costs 1. B costs 4 and already meets tolerance 0.01. The true residual difference of P and A at use lies in [−0.10,0.10]. Either sign is possible.

Below, **one unit means 0.001**. The live limit is 10 in absolute value. The prediction is for the true difference on the next use. If the interval is [L,U] and the last measurement is m, a valid drift allowance about m is max(|L−m|,|U−m|). For change from the last true value add its observation error bound. Testing the interval directly can retain asymmetric information. The rule keeps B when it cannot certify the cheaper option. Contradictory evidence invalidates the assumed model for that record.

## What the BFSS calculation contributes

The [archived witness calculation, sections 3–4](../../quantum_information/BFSS_WITNESS_SCRAMBLING.md) gives conjugation of X into cos(2t)X + sin(2t)Y and expectation gaps 2 cos(2t), 2 sin(2t). Its ordered coordinates enter [RWSP-01](../README.md). Equal increments of that constructed unitary give a fixed plane rotation. The transfer tested here assumes a calibration contrast is a fixed scalar projection of that rotation plus a constant offset, at equal steps through use.

$$d_j=b+a\cos(j\theta)-v\sin(j\theta).$$

There is no claim of physical Hamiltonian evolution, observable access or a neural error law. The BFSS construction supplies a precise candidate family. Its validity for readout residuals remains an extra premise. The other mathematical dependency is the [RI-LEAN-06 coverage criterion](../../formal/RI_LEAN_06_RECEIPT.md). At fixed angle, observations and the next target are linear in (b,a,v), and the recurrence supplies a factorization. Comparing different unknown angles requires the additional proof below.

## Why five and where the guarantee stops

Write q = 1 + 2 cos θ. The shift polynomial (z−1)(z²−2 cos θ z+1) gives

$$d_{j+3}=d_j+q(d_{j+2}-d_{j+1}),\qquad -1\le q\le3.$$

The first five exact readings give two equations for q. If either multiplier is nonzero it fixes q. If both vanish, the middle three readings agree and the recurrence forces the first and last to agree with them. The next reading then has that same value for every compatible angle. At q = 3 and −1 check separately for constant and period-two histories, since a repeated polynomial root allows spurious trends. In the interior any three initial values define a unique waveform for that angle. Exact data can identify the next value even when they leave underlying parameters undetermined.

**Four fail.** Both rotations below produce (0,10,10,0) before the decision. The fifth value differs.

| cos θ | sin θ | b | a | v | Fifth | Decision |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 1 | 5 | −5 | −5 | 0 | A suffices |
| 3/5 | 4/5 | −5/2 | 5/2 | −55/4 | −12 | Keep B |

**Without a continuation assumption**, any number of zero readings can precede 0 or 20. Both respect the live box and give different choices. Earlier [time-dependent calibration](../../quantum_information/RI_CHANNEL_DRIFT_RESULTS.md) used a supplied rate. This study substitutes a fixed family for that rate. A successful fit cannot exclude a break on the next step.

## How observation error propagates

Let two permissible paths fit the same five readings within ε. Their difference obeys a fifth-order recurrence with polynomial

$$p(z)=(z-1)(z^2-2cz+1)(z^2-2dz+1),$$

where c,d are the two cosines. This annihilates both paths, including coincident angles. All five roots have modulus one. Expanding the product bounds the absolute nonleading coefficients by 5,10,10,5,1. Each past difference is at most 2ε. Hence the next values differ by at most **62ε**. The midpoint of the true feasible range has error at most **31ε**, also limited by the live box. This bound concerns the exact feasible range. A computational outer interval can be wider.

The factor 31 cannot be uniformly reduced for unrestricted amplitudes. Use c = 1−1/n and d = 1−2/n. The construction in [replay.py](replay.py) uses two waves symmetric about sample 2, with offsets chosen so their difference is (2,−2,2,−2,2). Their midpoint readings permit either wave with ε = 1. Half the next separation is 8(1+c)(1+d)−1, approaching 31. Scaling both waves and ε together fits any fixed box while preserving the ratio. This is a worst-case limit over noise scales. It need not be attained for a fixed ε or a more restricted family.

## Frozen replay

The [plan](PLAN.md) crosses 135 paths with a clean history and all 32 sign corners of observation error 1. No true angle is passed to the prediction rule. The last three readings alone give a baseline by varying q over its full range. With five measured values m, impose for j = 0,1

$$|m_{j+3}-m_j-q(m_{j+2}-m_{j+1})|\le 2\epsilon(1+|q|).$$

Split at q = 0, intersect the half-lines and bound the next value by m₂ + q(m₄−m₃) plus or minus ε(1+2|q|). All extrema occur at interval endpoints. This relaxation lets a repeated measurement have different errors in different equations. The [boundary enumeration](reference.py) checked [interval clipping](forecast.py) and the scalar generator checked the two-coordinate rotation. Model guarantees apply to all bounded errors under the assumptions. The counts cover only the listed cases.

| Records | Hindsight cheap | Last three guaranteed | Five guaranteed initially | Largest past step selected A | Of those, false cheap | Next value outside past-step interval |
|---|---:|---:|---:|---:|---:|---:|
| 135 exact | 89 | 29 | 89 | 21 | 0 | 24 |
| 4,320 noisy | 2,848 | 200 | 996 | 292 | 34 | 594 |

Both structural intervals covered every held-out value. Five readings narrowed 114 exact and 3,738 noisy intervals relative to three. The past-step rule centers at the last reading and uses the largest observed absolute step as radius. It can fail even inside the fixed rotation family. [Raw replay](outcomes.csv) · [Totals](summary.json)

## Subsequent audit of the 1,852 missed cheap outcomes

This separate [follow-up](FOLLOWUP.md) was designed after seeing the first counts. Among the 3,324 noisy records deferred to B, a joint check recovered **508** and found unsafe alternatives for **2,816**. Of those, 1,344 happened to be cheap in hindsight. The other 1,472 actually exceeded the limit. The predictor never sees the next value. We compare to it only for scoring.

For example, observed (−21,−11,−1,−11,−21) fits the true sequence (−20,−10,0,−10,−20) followed by −10. Shift every true value down by two. The same observations still fit within one unit, and the next value becomes −12. Both use the same angle. Even knowing the frequency would leave this choice unresolved.

### Joint error test

At fixed q stack the three recurrence residuals of the five observations and candidate next truth z. The five error coefficients are the columns

$$(−1,0,0),\ (q,−1,0),\ (−q,q,−1),\ (1,−q,q),\ (0,1,−q).$$

The residual must be a sum of those columns weighted by errors in [−1,1]. In direction n the maximum dot product is the sum of the absolute dot products with the columns. A single violated support inequality excludes z. The columns span three dimensions, and every facet contains two independent generator directions. Testing both orientations of their cross products suffices. At the endpoint angles this relaxes the waveform, which is safe for exclusion. Every recorded unsafe witness uses an interior angle.

- [audit.py](audit.py) finds a compatible unsafe next value at a fixed interior q or excludes both tails throughout an interval. For constant n the margin at a threshold is affine minus a sum of absolute affine terms. Its minimum is bounded below by the smaller endpoint margin. The sign of the last component points into the excluded tail. A strict violation with zero last component excludes the whole history.
- The first sweep left [200 open](initial.json). Including directions perpendicular to the next-value axis reduced that to [30](second.json). Both retained depth 10. Each open row stores one undecided interval. It makes no assertion about the others.
- [boundary.py](boundary.py) resolved [all 30](boundary.csv) using normals varying with q. A cross product of two affine columns is quadratic. Its dot product with any column or the threshold residual is cubic at most. On each interval sum the trilinear endpoint evaluations grouped by the number of right endpoints. These are Bernstein coefficients up to a common positive factor at each index. Subtracting the sum of absolute column coefficients bounds the margin below by the triangle inequality. Nonnegative coefficients and a fixed nonzero tail direction in the interior exclude that open tail. A strict history contradiction needs a positive coefficient and zero tail direction. Check endpoints separately.
- [verify.py](verify.py) rechecked all **1,504** cheap cases with the varying normals and all **2,816** counterexamples by solving for the first three true readings at triples of active box constraints. This bounded three-dimensional feasible set attains linear extrema at vertices. All matched. [Final counts](check.json)

The result assumes the generating premise is consistent. Excluding unsafe paths alone cannot prove that any path exists. The grid has an explicit true path for each record. No general consistency checker for new noisy histories is claimed. The continuous angle and amplitude family allows alternatives outside the generator grid.

## Reproduction and review

Python 3.12 standard library. Run in this directory. Each CSV path is a zero-based index into the product in [replay.py](replay.py), angle varying fastest. Mask −1 is exact. Bit j set means +1 on observation j, otherwise −1. Values in the first CSV are in thousandths. The audit scales by 625 internally. The optional first sweep is slower.

```sh
set -eu
out=$(mktemp -d)
python3 replay.py > "$out/outcomes.csv" 2> "$out/summary.json"
python3 audit.py > "$out/second.csv" 2> "$out/second.json"
python3 boundary.py > "$out/boundary.csv"
python3 verify.py > "$out/check.json"
for f in outcomes.csv summary.json second.csv second.json boundary.csv check.json
do
  cmp "$f" "$out/$f"
done
# Optional historical sweep
python3 audit.py --initial > "$out/initial.csv" 2> "$out/initial.json"
cmp initial.csv "$out/initial.csv"
cmp initial.json "$out/initial.json"
```

The first fixture run stopped on the four-reading example. The offset formula omitted the cosine term. During repair we also restored the missing constant in the stability construction. The corrected fixtures pass before generation. The first full cross-check could not certify path 52 mask 0 because its subdivision straddled q = 3/2. Adding the individual inequality breakpoints to the interval partition resolved this without changing the verdicts. The historical sweep header was clarified to indicate one unresolved interval. [Initial rows](initial.csv) · [Second rows](second.csv)

Same authorship and shared assumptions throughout. No independent qualification, physical BFSS dynamics, model access, LAB-0, donor changes, paid compute, deployment or gate change. Next test whether an audit observation at use can detect a departure from the assumed rotation before committing to the cheaper response, and at what cost.
