# RI-WD-04 · Which evidence can expose a hidden restriction?

19 December 2026 · L1 exploratory · #28 · Follows [RI-WD-03](../criterion_repair/README.md) at 31287c9b342f37226c13cbf463f0f3aaf9476e19. Prospective design after seeing the earlier BFSS example. No claim of blind task selection.

## Question and contract

The last learner reconstructed a candidate affine acceptance plane from a trusted anchor and membership answers. Challenge the assurance that every point it approves is valid. Allow an additional unknown rational polynomial equality on that plane, degree at most two, with zero denoting success. This models interactions the affine learner could miss. The candidate plane is fixed by the earlier receipt. Test only false approvals. No inference about valid changes outside the plane.

Can a procedure identify insufficient questions, synthesize separating queries of minimum cost for a universal all-pass certificate, and refuse assurance on insufficient evidence? Use the [RI-LEAN-06 kernel criterion](../../formal/RI_LEAN_06_RECEIPT.md) on polynomial coefficients. Each trusted pass gives one homogeneous linear equation. A trusted failure immediately refutes the claim. A polynomial invisible to all checked points and a new point with nonzero evaluation are an explicit counterexample to sufficiency.

## Protocol

Replay the archived seven-query schedule. Count only actual approvals and the anchor as inherited evidence, never the deductions made under the affine premise. Use a separate synthetic reliable judge of the expanded contract. Compare reuse of trusted earlier approvals against treating all inherited answers including the anchor as potentially sharing a mistake. The latter mode purchases fresh checks only. Check that untrusted answers alone cannot license a conclusion.

Generate integer changes about the anchor preserving the candidate rule, first all single transfers in both directions, then moves of at most two transfers. Price each new point by max(1, half the L1 distance from the anchor). Count each judgment separately. Search in increasing cost, keep rank-increasing requests only, and issue them until refuted or certified or out of budget. Predict every single transfer remains insufficient, even with both orientations, while coordinated changes close the quadratic gap. Compare with asking every available question. Verify minimum cost separately by ranks at each price and missing-row counterexamples. Price assumptions are constructed. The objective is worst-case assurance on the all-pass path.

## Controls and acceptance

Freeze the planner before scoring. Use two implementations of the rank calculation, concrete invisible polynomials, direct answers from planted mixed terms and clean cases, a one-unit budget shortfall, an untrusted shared omission, and a higher-degree violation. Test sensitivity to increasing the promised bound to three. Preserve any failed prediction. Require explicit abstention for rank gaps, valid witnesses, agreement of independent arithmetic and no false certificate within the trusted degree-bound contract. Distinguish cost of verification from discovering a defect early. Avoid counting the same data as independent evidence. Archive scripts and receipts. Same-author synthetic L1 research only. No changes to the donor, models, physical trials, LAB-0, CI dispatch or new qualification.
