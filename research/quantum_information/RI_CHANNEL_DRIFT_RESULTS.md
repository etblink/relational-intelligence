# Time-dependent calibration certificates — R1 results

2026-12-15 Pacific. Provisional L1 analytical/synthetic research. [Prospective protocol](RI_CHANNEL_DRIFT_PROTOCOL.md), [executed source](ri_channel_drift.py), Git blob ecb50de2be305df37cc293da18b9fb705416069d verified against the pre-execution pin. Depends on [channel calibration](RI_CHANNEL_CALIBRATION_RESULTS.md), [witness withdrawal](RI_WITNESS_WITHDRAWAL.md), [costed diagnostic inquiry and stopping](RI_DIAGNOSTIC_STOP_RESULTS.md). No physical experiment, model, LAB-0, biology, consciousness mechanism, architecture or gate change.

## Exact consistency and projection

Let c:R -> [0,1] be a scalar logical gain, with |c(s)-c(t)|<=v|s-t| for a declared v>=0. Reference i at time t_i gives bounded observation interval [a_i,b_i] after intersecting [0,1]. Assume a_i<=b_i. A consistent gain path exists iff a_i<=b_j+v|t_i-t_j| for every ordered pair i,j. Necessity follows from the bound. For sufficiency define L(t)=max(0,max_i(a_i-v|t-t_i|)) and U(t)=min(1,min_i(b_i+v|t-t_i|)); for empty references take 0 and 1. Pairwise inequalities and the triangle inequality imply L<=U everywhere; both envelopes are v-Lipschitz (finite maxima/minima of v-Lipschitz functions). At reference times each satisfies its interval: L(t_i)>=a_i and <=b_i, U(t_i)<=b_i and >=a_i. Both are thus admissible paths, and every admissible path is sandwiched between them. For any fixed target time, convex combinations of these paths realize every intermediate gain. This proves sharpness over continuous time, not just a discretization. Rejection of a history certifies that the joint assumptions are inconsistent, not which reference, noise family, or drift bound failed.

For an independently prepared target with unknown input x in [-1,1], observed y at time t with absolute error <=eps, use the sharp static interval from RI_CHANNEL_CALIBRATION_RESULTS.md with gain interval [L(t),U(t)]. The path witnesses and admissible scalar target states realize every point of the resulting coherence interval. This assumes the gain bound and scalar channel family apply at the target time; the input is not itself assumed constant or subject to drift. Do not transfer a past-state certificate to a new state. No probabilistic confidence level follows from deterministic bounds. If no bound relates future gain to past gain, the old reference can be exact and yet the current gain can be anywhere in [0,1]. Two alternatives at a future zero output are c=1,x=0 and c=0,x=1; both can have identical calibration histories before an unrestricted change. Repeated past agreement cannot establish a future drift bound. An interval that is nonempty but broad is underdetermination, not contradiction. A sign certificate may survive long after a precision threshold fails.

## Exact replay

All five control groups and finite comparisons passed. Local stdout Git blob 520f6766c15e7019e61f74762b6f615172007ee1. All admissible four-time quarter-grid paths exhaustively enumerated for each rate; compare pairwise/envelope criterion to independent path filtering at reference times 0 and 2 and target time 3. Reading and error grids as frozen. Target membership compared to direct multiplication interval, 33 input values per target tuple. These are deterministic synthetic cases, not measured frequencies or evidence of a real channel.

| Drift rate | Admissible grid paths | Histories | Inconsistent histories | Inconsistencies missed by last-only | Feasible histories strictly tightened vs last-only | Target tuples | Target tuples rejected | Strict target tightening among feasible | Target membership checks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 5 | 98 | 64 | 50 | 16 | 748 | 308 | 99 | 24684 |
| 1/4 | 95 | 98 | 36 | 22 | 4 | 1364 | 356 | 30 | 45012 |
| 1/2 | 295 | 98 | 24 | 10 | 0 | 1628 | 292 | 0 | 53724 |
| Total | 395 | 294 | 124 | 82 | 20 | 3740 | 956 | 129 | 123420 |

850 gain-grid membership checks on 170 feasible histories; exact projected endpoints and all aligned grid gains matched path enumeration. Among 2784 feasible target tuples, 392 yield the full [-1,1], 2104 certify strict sign, 1816 have interval width <=1/2. All feasible full-history target intervals are subsets of the corresponding last-reference-only intervals. Rejected histories are not counted in target tuples; strict target tightening counts only feasible full-history targets. Same author, no independent implementation or formal qualification. The drift grid is aligned to the measurement grid; the continuum proof is separate. No timing, memory-byte or empirical noise claim.

## Illustrative certificate expiry and repair

At t=0 observe gain z=3/4 with error <=1/16. Assume drift <=1/16 per step. Consider an independent target readout y=1/2 with error <=1/16 at each listed time. Require feasible input interval width <=1/2; this is an illustrative task tolerance, not a calibrated utility or a universal threshold.

| Time | Gain interval | Coherence interval | Width | Meets tolerance |
|---:|---|---|---|---|
| 0 | [11/16,13/16] | [7/13,9/11] | 40/143 | yes |
| 1 | [5/8,7/8] | [1/2,9/10] | 2/5 | yes |
| 2 | [9/16,15/16] | [7/15,1] | 8/15 | no |
| 3 | [1/2,1] | [7/16,1] | 9/16 | no |
| 5 | [3/8,1] | [7/16,1] | 9/16 | no |
| 5 with exact new reference z=3/4 | [3/4,3/4] | [7/12,3/4] | 1/6 | yes |

The old evidence does not become false; the precision guarantee no longer applies to a new target at a later time. Sign is still positive throughout this example. The fresh exact reference restores the specified precision only because reference access, noise family, and contemporaneous measurement are assumed. The last-only strategy discards diagnostic evidence: for example exact references 0 and 1 two steps apart violate rate 1/4 even though the last observation alone is plausible.

## Decision and scope

A certificate should record the target, its observation time, reference times and bounds, channel family, assumed drift bound and task tolerance. Distinguish contradiction, compatible but too imprecise, and compatible with required precision. Do not label the result as proof of an unknown real drift law or permission to discard original evidence. The current scalar proof is elementary bounded-Lipschitz interval propagation, not a new general theorem of quantum mechanics, consciousness or intelligence. The next genuinely distinct question is whether the target itself can be certified without a trusted gain reference, using invariants or jointly accessible relational observables. The scalar ambiguity shows it is not always possible; avoid repeated calibration scheduling optimization absent a decision-relevant reason. No additional gate or operational change.


## Provisional integration review

Reviewed PR #118 at immutable head 8c9c129e1697bbc773ebb8eeab5733a01343af31 against base f19d5adff6102cd28f3bf0b115096b542bba06a0. Exactly five changed paths: protocol, results, executable source, full replay stdout and knowledge-network index. Verified both repository blobs against local pins. Re-executed the local pinned source after the first replay; stdout matched byte for byte (Git blob 520f6766c15e7019e61f74762b6f615172007ee1). Reviewed the continuous-time interval-envelope argument and distinction between inconsistency, task-relative precision expiry and historical truth. No operational or gate changes, no independent scientific qualification. Integrate as provisional L1 evidence; no actual deletion or automatic scheduling authority.
