# RI-WD-14 · Can a perfect forecast still omit a distinction needed for a decision?

20 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · Exploratory finite mathematics. Extends [RI-WD-13](https://github.com/etblink/relational-intelligence/tree/c4e119df62ea478bb6eb410a85d157f58009e910/research/provenance/disclosure_memory). Keep the live [RI-LM-002](https://github.com/etblink/relational-intelligence/pull/163) separate. No access to outcomes, inference, model edits or gate change.

## Question fixed before enumeration

Let B, C, D be independent fair bits sampled once. Let a protected bit A be a publicly specified nonconstant Boolean function of them. Every future report reads one still-hidden input, without noise. Known rules may differ between histories. Test the minimum number of initial distinctions required for each of the following tasks, with names of coordinates and replies retained.

1. Predict only future raw readings for the same externally specified queries.
2. Retain the prior and all one-reading conditional probabilities of A.
3. Predict for every fixed subset the probability that A will be determined after the readings.
4. Classify A as open or determined on each possible partial assignment.
5. Starting open, offer exactly the readings that leave A open on both replies, updating only along offered branches. Also test the stronger rule of leaving the exact probability unchanged on both replies.

Enumerate all 254 nonconstant rules, with the 70 balanced ones and the 14 nonconstant affine rules as separate controls. Prediction for task 1 should need one class. For task 4 expect respectively 127, 35 and 7 classes by complement symmetry and reconstruction along cube edges. No count predicted for task 5. Count profile classes exactly with a shared decoder. Test that observing a reply is equivalent to restricting the remaining rule. Distinguish full diagnostics and usable decisions.

## Matched test and controls

Compare the rule that selects C when B is zero and D otherwise against its reverse. Predict agreement on tasks 1–3 and opposite permissible second readings after either B value. Test each answer, both probability standards, both target polarities and coordinate permutations. A fixed second reading should determine A with probability one half. An informed choice should always allow one more reading while preserving equal odds. Compare with stopping and with a policy that knows B but lost the selector identity. Preserve any discrepancy. Use a direct world tally and a separate check from truth tables and cube edges. Verify a geometric prediction by comparing edge disagreements with the boundary of the inputs where rules disagree. Report controls and scope even if the hypothesis fails.

The motivation is [Beltrán's example](https://www.youtube.com/watch?v=Xfyh5zGKlec&t=272s) of equal immediate predictions with different futures. Here the observation target is deliberately limited to B, C, D. Predicting the joint law including A is a stronger control. No claim about neural representations, a preferred embedding, independent qualification, or real privacy protection.
