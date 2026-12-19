# RWSP-03 | Recognizing shared error sources before buying a reading

18 December 2026 Pacific. L1 exploratory follow-up to [RWSP-02](../acquisition/README.md) and [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md), under [#28](https://github.com/etblink/relational-intelligence/issues/28). Base 9b6f366ff5c997930de969d838adaadd0896e3e7. The BFSS connection is the same ordered pair of archived responses as in RWSP-01. No new physical access assumption.

## Frozen question

When do calibration records suffice to change a protected linear edit, and how much additional provenance must we obtain to buy at the lowest achievable price?

Keep the [previous menu, synthetic prices, radii, coefficient caps and target](../acquisition/PLAN.md) and compare all 450 decisions with [their recorded outputs](../acquisition/decisions.csv). Let the three probes in each menu (P, first optional, second optional) have an unknown fixed partition into sources. All five partitions are possible. A probe's additive error equals its listed positive radius times its source's current value in [-1,1]. Different sources can take any simultaneous values, including equal ones. Future values may differ from past values. One free historical calibration gives the exact normalized residual sign at each probe, with source values restricted to ±1 during calibration. Test all four sign patterns up to global reversal. Unequal signs exclude a common source. Matching signs alone cannot guarantee it.

Require a single purchase and coefficient vector valid across every compatible partition and future value. Keep exact nominal response (0,1). Compare the grouped worst error to explicit source corners and check joint feasibility with exact rational arithmetic. Retain the empty, one and two addition options. Use the least price, then fewer purchases then alphabetical order, and minimum squared coefficient norm for that choice. Test the optimistic shortcut of grouping equal signs by checking the actual selected weights against every compatible partition. Record false assurances by observed record and by compatible truth. No probability model.

## Trusted checks

One check reveals whether a chosen pair shares a source. Minimize the worst number of adaptive checks needed for a common feasible purchase at each remaining partition's own minimum price. Allow any price tie and require a common vector. A group of entirely infeasible worlds may stop with a certified impossibility. Compare to learning the whole partition and to fixed pair sets without early stopping. Count checks separately from purchase prices. No presumed exchange rate.

## Predictions, controls and failure rule

- Without a structural promise, expect robust passive decisions to match the original box baseline, even after any finite calibration history consistent with the model. Test forbidding the three-source partition as a separate conditional sensitivity analysis. With two sign groups this promise identifies the partition.
- Expect at least one optimistic failure and one price advantage from verified common origin. Check subtraction vs addition, exact boundary cases, zero purchases, and a wrong two-source promise with a third source. Test an explicit example of repeated coincident calibration followed by divergence.
- Verify all five partitions, all menus and thresholds, all eligible audit leaves, and worst-case depth via a separate exhaustive decision-tree check. Check the numerical solver against a second exact route for individual and joint partition sets reached by audits. Any discrepancy fails the affected result. Preserve adverse evidence and distinguish any later exploratory extensions.

Same-author synthetic calculation. No model access, checkpoint edit, LAB-0, paid compute, deployment, scientific qualification or change of gate.
