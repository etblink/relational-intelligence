# A surprising report · what should be checked?

**12 December 2026 · exploratory L1 plan before execution.** [Baseline](https://github.com/etblink/relational-intelligence/tree/c74a3eecf00d5fefcd806ec0fe207edd64248c6f/research/continued_inquiry) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

The preceding learner checked its structural assumptions against clean observations. A separate [earlier experiment](../explanation_repair/README.md) studied one bad record or a new role. Now allow a data error, a mistaken interpretation and a structural exception to coexist. Can a learner decide which evidence to check and when a structural revision is warranted?

## Access and decision

Keep the 128 historical projects and the assumption that selecting, reordering and repeating whole profiles preserves a possible table. P is their least closure. V consists of the fifteen visible entries of every P table with 00 hidden. Every actual project is a fixed binary four-by-four table. A diagnostic pass means A and a failure means S. The corrected visible record conflicts with P exactly when it is outside V. A fit leaves the hidden entry and the truth of the policy open.

Start after all fifteen visible decisions have been recorded. The costs below count **additional** checks, separately from the earlier question acquisition task. Never inspect 00. On this one project:

- At most one reviewer used the opposite pass/fail convention across that reviewer's visible decisions. A calibration on a known example tells whether a specified reviewer used that convention.
- At most one visible entry was copied incorrectly. Comparison to the original raw response tells whether a specified entry was copied incorrectly. This source comparison alone does not establish what the raw code meant.
- Both checks are stipulated reliable, each costs one unit, and neither reports the underlying policy. The two mistakes can overlap. No other fault is assumed. The archive remains clean.

There are five choices of convention (including none) and sixteen of transcription (including none). Evaluate all 32,768 possible recorded panels crossed with these 80 settings. Worlds use the corrected **visible** record and the fault settings. Each corresponds to two full tables differing only at the hidden position. These equal weights define a finite comparison, not an estimate of real error frequencies.

## Plan and predictions

1. Generate the possible corrected records from the observed replies and P alone. Test when a contradiction survives all admissible corrections. Separate single-copy, single-convention and joint possibilities. Predict that some apparent conflicts can be removed only by considering both kinds of mistake together. Quantify misleading fits, false refutations from trusting the record, and what remains undecidable even after checking one channel completely. Give concrete indistinguishable alternatives.
2. For a panel that really has no mistakes, characterize the minimum proof effort when the learner is not told that fact. For every proposed correction that reverses the visible verdict it must check at least one of the implicated sources. Test whether all necessary checks follow from considering single changes. Derive and check the minimum using the relationships between the two channels.
3. Find a safe adaptive strategy minimizing total additional checks for equal weight per setting. At each panel minimize effort across all 80 settings, breaking equal-cost ties by shorter effort on the no-error path. Compare with learning both error locations completely, resolving copying first then checking only relevant conventions, resolving conventions first then checking only relevant copies, and taking the cheaper of those two schedules for each panel. Test whether more flexible inquiry improves on the cheaper schedule. Report cost on the no-error path and any tension with the minimum for that path. Count which type must come first for minimum total cost. Do not claim a worst-case optimum from a mean.
4. Require zero false refutations and zero missed *visible* conflicts for the complete strategy. Check classifications, optimality, clean path costs and the legality of chosen checks by separate computation. Preserve any false claim, implementation failure or resource limit. Separate exact detection, recovery of the fault locations, predicting 00 and inferring a replacement rule. A novel pattern can be established only with adequate evidence. No automatic change to P.

Use local isolated CPython 3.12 and the standard library, one process at a time, at most 256 MiB address space and 30 seconds per invocation. Same-author checks. No VM, HOST-0, LAB-0, model, CI dispatch, paid compute or gate transition.
