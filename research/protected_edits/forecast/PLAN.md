# RWSP-05 | Prospective test of learning a bound on the next contrast

18 December 2026 Pacific. Provisional L1 mathematics under [#28](https://github.com/etblink/relational-intelligence/issues/28). Base 4070a17598c753f55a920e95513359bc1a14e705. Follows [RWSP-04](../relative_error/README.md) and [time-dependent calibration](../../quantum_information/RI_CHANNEL_DRIFT_RESULTS.md). Reuse the [BFSS witness rotation](../../quantum_information/BFSS_WITNESS_SCRAMBLING.md), the nominal [P,A,B menu](../acquisition/PLAN.md) and [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) for fixed-law determination.

## Question and boundary

Can observations bound the next absolute residual difference of P and A without a supplied drift rate? Give an unrestricted counterexample. Then assume the difference is a constant plus a scalar projection of a single fixed planar rotation, sampled at equal steps including the next use. Unknown offset, amplitude, phase and angle. The archived witness gives the rotation algebra. Its transfer to a residual process is a new premise. No identity or model parameters are given to the predictor. Test whether five exact observations suffice in the worst case and whether four can force incompatible price decisions. Derive and challenge a stability bound for two distinct laws fitting the same noisy record. Test whether an unannounced break can defeat any useful guarantee from the history alone.

## Frozen synthetic replay

Use units of 1/1000. At steps 0 through 5 generate b plus the first component of a rotation of (a,v), where b,a,v independently range over -10,0,10 and the cosine ranges over -4/5,-3/5,0,3/5,4/5 with positive sine. For each trajectory take the exact first five readings and all 32 choices of independent signs of bounded perturbations of magnitude 1 on those five readings. These are deterministic endpoints. The sixth true value is held out. Treat every grid record separately including duplicate prefixes.

Predict with the continuous angle range, using the third-order recurrence coefficient q = 1 + 2 cos(angle). On each sign interval clip q by the necessary error inequalities from the first two recurrence residuals. Propagate the remaining range through the last three readings with a uniform additive observation error bound. Compare to using the last three alone. The interval is an outer bound, with no claim of optimality or a complete consistency test at positive noise. Also test using the largest past observed step as a future drift cap about the latest measurement. Record both missed next values and incorrect cheap choices.

Use live difference box [-100,100]. At squared norm cap 2 and tolerance 10 choose P minus A (price 1) only for a nonempty forecast entirely inside [-10,10], otherwise retain B (price 4) when available. Treat contradictions separately. The holdout concerns the error on the live response. No extra observation error is added to that output.

## Controls and disposition

Use exact rationals. Cross-check rotation by a scalar sequence and interval clipping by direct evaluation at candidate boundaries. Require every generated truth inside both structural intervals, nesting with added history and point prediction on exact histories. Count cheap choices and missed opportunities separately by noise level. Check zero differences, ambiguous four-step histories, near-degenerate angles, a contradictory exact record, both price thresholds, an unrestricted break and a sequence approaching the proposed stability limit. Preserve discrepancies and repairs. No extrapolation of grid frequencies to a population. Same authorship. No model access, LAB-0, donor changes, physical experiment, paid compute, deployment, gate change or new qualification.
