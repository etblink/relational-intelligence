# RWSP-07 | What survives until use?

18 December 2026 Pacific · Provisional L1 · [#28](https://github.com/etblink/relational-intelligence/issues/28) · [Frozen timing and archive plan](https://github.com/etblink/relational-intelligence/commit/6b71e29ad7034099e1d851ce7512a7e341c70e24) · [Later transfer plan](https://github.com/etblink/relational-intelligence/commit/69e95eecec39e7a4631a56d365d274b42049af5a) · [RI reassessment](../../RI_REASSESSMENT_2026_12_18.md)

**Waiting for a check can cost a valid decision.** At a fixed time, consistent additional evidence only narrows the possibilities. At a later time the world can have changed. The distinction also matters when a source revision changes which evidence applies or a new protected direction changes the edit itself.

## 1. Timing

Use the [RWSP-06 observations and prices](../preaction/README.md). A means P minus A at price 1, nominal response (0,1) and squared norm 2. B independently meets the tolerance at price 4. Units are thousandths. C and F measure the same reference difference d with error radii 3 and 1 at prices 1/2 and 1. One result returns immediately. Ordering a second serial check allows movement of at most D from d to use. D is a movement allowance, with no assumed conversion to seconds. A genuinely fresh measurement of a changed state would require a different calculation.

For consistent readings let [a,b] be the intersection of their error intervals and [−100,100]. At use the possible differences are [a−D,b+D] clipped to the live box. A is certified exactly when

$$\max(|a|,|b|)+D\le 10.$$

Every point of the interval has a compatible reference by nearest-point projection. Empty evidence is a conflict. This specializes [RI channel expiry](../../quantum_information/RI_CHANNEL_DRIFT_RESULTS.md) to one reference epoch. At the same deadline additional consistent observations shrink the interval and preserve existing guarantees.

Example. C = 7 admits [4,10]. A works now. Waiting for F = 10 narrows the old value to [9,10]. With D = 1 the new interval is [8,11], which no longer guarantees A. A true 10 followed by 11 witnesses the loss. At this same later deadline C alone would already have allowed 11. The loss comes from elapsed movement. A policy free to act immediately can always retain that option.

### A sharp limit on rescuing a failed first check

For a first reading m of radius r in {1,3}, failure now means |m| > 10−r. All compatible reference values then have magnitude greater than 10−2r. Even a perfect second check of the old value cannot restore A for **D ≥ 2r**. Hence the limit is 6 for C first and 2 for F first. Below the limit, take m = 10−r+ε with 0 < ε ≤ 2r−D and choose the other interval to touch the first at its left endpoint. The only possible reference is 10−2r+ε and A is certified. The construction is within the live box. These cutoffs use the measurement premise, with no probability assumption.

### Replay

Each row has the same 32,805 weighted cases as one RWSP-06 condition. The shift and error choices are synthetic. At use take d−D,d,d+D if the policy waits and d otherwise. Repeated rows retain their weights. The continuous guarantee above covers the values between those endpoints.

C alone certifies 10,701 cases immediately. The first four numeric columns below **force** waiting. Lost and rescued compare both later checks with C now. The last two columns instead reuse the actual zero-delay sequential plan unchanged. Exposed counts its A choices with a possible violation. Failed counts actual violations among the three live values.

| D | C at deadline | Both at deadline | Lost | Rescued | Old plan exposed | Old plan failed |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 10,701 | 13,611 | 0 | 2,910 | 0 | 0 |
| 1 | 9,297 | 11,871 | 720 | 1,890 | 492 | 0 |
| 2 | 8,055 | 10,923 | 1,032 | 1,254 | 1,080 | 64 |
| 3 | 6,471 | 9,393 | 1,896 | 588 | 1,746 | 460 |
| 4 | 5,283 | 8,469 | 2,502 | 270 | 2,064 | 556 |
| 5 | 3,411 | 7,239 | 3,510 | 48 | 2,286 | 730 |
| 6 | 1,989 | 6,399 | 4,302 | 0 | 2,334 | 778 |
| 10 | 0 | 114 | 10,587 | 0 | 2,334 | 778 |
| 11 | 0 | 0 | 10,701 | 0 | 2,334 | 778 |

At D = 1, no observed failure would have revealed the 492 exposed decisions. At D = 3, both checks at the later deadline certify 2,922 more cases than C at that deadline while losing a net 1,308 relative to C now. Both comparisons are necessary to assign the cause correctly.

### Plan before paying

Both timing-aware policies have zero violations. Rechecking keeps the old purchasing plan and uses B if the certificate has expired. Replanning accounts for delay before choosing whether to pay. Use the original scenario weights conditional on the supplied forecast. The safety test uses only current observations and D. The best single-or-stop plan averages 3.50905 at every D.

| D | Recheck after buying | Replan before buying | Second purchases under replanning |
|---:|---:|---:|---:|
| 0 | 3.41385 | 3.41385 | 3,582 |
| 1 | 3.45885 | 3.45583 | 2,700 |
| 2 | 3.51262 | 3.48875 | 1,332 |
| 3 | 3.57353 | 3.50466 | 288 |
| 4 | 3.60261 | 3.50905 | 0 |
| 5 | 3.62291 | 3.50905 | 0 |
| 6, 10, 11 | 3.62730 | 3.50905 | 0 |

At D = 4 and 5 a rescue is still mathematically possible. It is too infrequent under these weights to justify the fee in any reached first-reply class. This economic result depends on the price and scenario design. The bound at 6 does not. Once A is certified immediately, no cheaper terminal action is available, so a positive-cost second purchase is dominated for this objective. Other objectives could value explanation or future use.

[Timing source](timing.py) · [Raw timing results](timing.json)

## 2. Does the same issue arise in Aster?

Replayed the existing [R2 evaluator and review fixtures](../../aster_integrated_inquiry/R2_REVIEW_DISPOSITION.md) with reports 11000, companion 000, and the exact reply that origins 0 and 1 differ. The query concerns the reports in its original version. Fold and Ring are two judgments in the archive. S means support, G a gap and O opposition.

| Evidence and target | Possible Fold results | Geometry-only Ring |
|---|---|---|
| Original reply retained, fault cap 1 | S | O |
| Reply removed | G or S | O |
| Reply restored | S | O |
| New version with origin partition fixed | S | O |
| New version with no origin continuity premise | G or S | O |
| Count withdrawn, reply retained | G | O |
| Fault cap relaxed to 2, reply retained | G or S | O |

The new-version comparison projects pairs of old and new admissible worlds, first requiring equal partitions and then allowing all combinations. It is a transfer test, not an observed revision. In the broader model worlds with partition (0,1,2,2,2) and (link,Q) equal to (1,0) or (0,1) have identical answers to every origin question and different Fold judgments. Repeating those questions cannot resolve the premise. Removing the comparison reopens a question. Withdrawing the count changes the target evidence and yields a definite gap. Neither event rewrites the historical answer.

[Archive replay](archive_check.py) · [Outputs and twins](archive.json)

## 3. Can an existing linear edit be repaired?

This [separate follow-up](TRANSFER.md) returns to [RWSP-01](../README.md) after the timing and archive results. Let W be an existing linear change and H contain the input columns whose responses must remain fixed, including all still-protected columns. Replace one protection by a requirement to annihilate b. Seek a correction E with EH = 0 and (W+E)b = 0. Put

$$z=(I-HH^+)b,\qquad y=Wb.$$

| Test | Consequence |
|---|---|
| y = 0 | Keep W. Zero is the minimum correction. |
| y ≠ 0 and z = 0 | Impossible. A witness Ha = b forces (W+E)b = WHa = y. |
| y ≠ 0 and z ≠ 0 | The unique minimum Frobenius norm correction is rank one, given below. |

$$E_*=-\frac{y z^\top}{\|z\|^2},\qquad \|E_*\|_F=\frac{\|y\|}{\|z\|}.$$

Every admissible correction satisfies Ez = −y since b−z lies in the span of H. The displayed correction meets this equality and vanishes on H. Any other solution adds a matrix K with Kz = 0, orthogonal to the displayed correction in the Frobenius inner product. Squared norms therefore add. This is a specialization of linear constraint completion related to [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md), with a new elementary norm argument. No new Lean result is claimed.

For example, preserve the first two coordinate responses of W = (1,0,0) and protect b = (1,0,ε). For nonzero ε the new row must be (1,0,−1/ε). At ε = 0 the obligations contradict each other. A feasible edit can therefore become arbitrarily costly near a conflict.

**Exact replay.** Of 5,184 old requests with one protected direction, 440 were feasible. All 440 unchanged protections retained the old edit. Replacing the protected direction with a different one produced 1,320 revisions.

| Disposition | Revisions |
|---|---:|
| Retain the edit | 192 |
| Rank-one repair | 432 |
| Incompatible obligations | 696 |

All 192 retained edits were zero. In two dimensions the old and new protected lines span the plane. A three-dimensional control retained a nonzero edit. The counts do not estimate frequencies on real neural layers. The computation checks only the declared columns. Changes elsewhere can be large.

**Recovery requires history.** In four dimensions keep responses on the first two axes and originally protect the fourth. Both (1,0,0,0) and (1,0,7,0) become (1,0,−1,0) after minimum repair to protect the sum of the first and third axes. Reinstating the fourth-axis obligation cannot tell which old row was used. Exact rollback needs retained information about the old edit or the correction.

[Correction source](repair.py) · [Outcomes by direction](repair.json)

## Reproduction and scope

Run in this directory on [the base revision's dependencies](https://github.com/etblink/relational-intelligence/tree/8a815ec840d23ad6098e59e75e32988eaff8c9a1/research) with the new study files. Tested on Python 3.12.16 and SymPy 1.14.0. The timing and archive scripts use the standard library.

```sh
set -eu
out=$(mktemp -d)
python3 timing.py > "$out/timing.json"
python3 archive_check.py > "$out/archive.json"
python3 repair.py > "$out/repair.json"
for name in timing archive repair
do
  cmp "$out/$name.json" "$name.json"
done
```

The timing code checks intervals via the inherited vertex calculation, replays every original zero-delay trace and compares recursion with direct branch savings. Aster uses the existing evaluator and a separate direct projection over the same worlds. Repair compares the original direct solver and a stacked pseudoinverse with the new projection calculation. After the primary repair replay, extra checks distinguished zero-only retention from a nonzero control and tested rollback with a distinct old protected axis. Counts were unchanged. All three outputs replayed byte for byte. Shared inputs and authorship. No independent qualification, neural intervention, physical BFSS dynamics, LAB-0, donor edit, paid compute or gate change.
