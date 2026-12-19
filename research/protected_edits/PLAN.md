# RWSP-01 | Prospective test of exact linear edits

18 December 2026 Pacific. L1 exploratory mathematics under [#28](https://github.com/etblink/relational-intelligence/issues/28). Base d5eb52dee740197d9f18fe7e79ab2fa0299665d6. The kernel criterion was proposed in discussion before this plan. The enumeration and controls have yet to run.

## Question

Given fixed feature columns X, desired changes R and protected directions B, when can a linear map D satisfy DX = R and DB = 0? Can we measure the extra conflict imposed by protection, including conflicts invisible on individual columns?

## Dependencies and predictions

- Reuse [RI-LEAN-06](../formal/RI_LEAN_06_RECEIPT.md), especially factorization_iff and defect_iff. Related to [witness sufficiency](../quantum_information/RI_WITNESS_SUFFICIENCY.md), [BFSS witness scrambling](../quantum_information/BFSS_WITNESS_SCRAMBLING.md), [Yao v4](https://arxiv.org/abs/2611.34612v4) sections 3.2–3.4 and [AlphaEdit](https://arxiv.org/abs/2410.02355). No claim of a new general factorization theorem or benchmark replication.
- Baseline estimates exact solvability with and without protection directly from the original equations. Compare to projecting X off span(B) and testing the kernel. Predict agreement. For unprotected feasible targets, predict the dimension of R applied to the projected kernel equals the least possible rank of DB among unrestricted exact fits. Check the lower bound on a constructed attaining solution. Test the extra squared error from protection separately.
- Rival explanations include inconsistent requested changes, an individual input lying in the protected span, and excessive sensitivity despite exact feasibility. Retain failure witnesses. Distinguish preserving an output difference from preserving both endpoints.

## Frozen checks

Enumerate all binary 2 by 2 X, ternary (-1,0,1) 2 by 2 R and six protected spaces (zero, two axes, both diagonal lines and the whole plane), 7,776 cases. Use exact arithmetic. Compare against direct simultaneous equations without a projector. Validate feasible maps, explicit kernel witnesses for all rejections, nonnegative and additive squared errors, and the rank claim on every unrestricted feasible case. Record counts including both obstructions together. Check a rescaled redundant basis, a two-column conflict with individually feasible requests, a difference-only control, a fixed-feature collision, and near-alignment at epsilon = 1, 1/10, 1/100, 1/1000 and 0. Fail the affected claim for any discrepancy. Record deviations, errors and repairs.

Same-author synthetic exploration only. Counts describe the chosen grid. No neural model, checkpoint changes, LAB-0, new architecture, physical dynamics inference, external deployment, paid compute, gate change or qualification.
