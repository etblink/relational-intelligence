# When does one project help predict another?

**13 December 2026 · exploratory L1 plan before execution.** [Baseline](https://github.com/etblink/relational-intelligence/tree/153afde252b8d0d96c68637cf5bec466ff5c8937/research/report_checks) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

## Question

The [previous result](../report_checks/README.md) established a pattern even though no particular reviewer pair was certain. Can the learner retain that pattern, make better decisions on new projects, and preserve justified conclusions through a correction? Could keeping the alternatives and their common source teach more than keeping only the guaranteed pattern?

## Fixed inputs and assumptions

Use the previous worked example `m3560`, chosen because it illustrates the earlier result. This is a single source study. Use the 128 synthetic historical records from the [archive](../decision_inquiry/archive.csv), reading only the dimensions and pass bits. A is one and S is zero. Bit positions increase along rows, starting at zero. From a table, select any ordered list of rows and any ordered list of columns, allowing repetition independently. Call the resulting tables its images. Each image comes from a single table. P is the set of images of historical records, evaluated at the requested dimensions.

Keep the original source uncertainty. At most one reviewer has a reversed reporting convention and at most one visible entry was copied incorrectly. Apply both corrections to the recorded bits, allowing overlap. Each of the 80 settings has two possible hidden answers at 00. All 160 source alternatives are initially possible. Never use the source's hidden bit as a learner input.

1. **Permission.** Assume only that images of permitted tables are permitted. Measure how many four-by-four tables the archive, the archive plus the guaranteed two-row pattern `AASS/ASAS`, and the intersection of all possible source extensions justify. Compare with the union. Check whether the template suffices for all certain positive additions. Test whether permission alone ever forces the missing answer.
2. **Prediction under a stronger assumption.** For this comparison only, require every later project to be an image of a historical record or of the **same** fixed true source. The learner sees a new, accurate three-by-three project B in full. It then sees fifteen decisions on a different four-by-four project Y with 00 withheld. No names or correspondences link the projects. The tasks are synthetic and exhaustive. B and Y can have any separate selections of rows and columns. No assumption of independent sampling or real-world frequency.
3. **Correction.** After the first forecast, reliable checks disclose the actual convention and copy settings, including their possible absence. Both choices for the hidden source entry remain. Recompute the forecast on the same later projects. This correction refines the original alternatives. No sound, definite prediction may be lost or reversed. Separately test the risk of treating the uncorrected report as accurate.

## Comparisons and failure conditions

Enumerate every B and Y jointly realizable under at least one source. Count each distinct ordered pair of labelled complete tables once, regardless of how many sources or maps explain it. Use the missing bit of Y only for scoring. Return A or S when only that answer fits, ambiguous when both fit and conflict when neither fits. Compare these procedures.

- Treat P as exhaustive, or P plus the guaranteed template as exhaustive, on Y alone.
- Trust the original report as copied and interpreted correctly, keeping its missing bit unknown. Use B and Y jointly.
- Pool all possible source images. This allows a different source interpretation on each project.
- Keep the source support of each possibility. Require one interpretation that fits B and the proposed completion of Y together.

Predict a strict gain in definite, correct forecasts over pooling, with no mistakes or spurious conflicts on the stated domain. Count gains where neither project can be obtained from the other and neither is historical. Look for a case in which the target also has fewer than four distinct rows or fewer than four distinct columns, to limit reliance on exact source copies. Report nulls. For correction, count triples of B, full Y and compatible disclosed setting once each. Check persistence and the number of new decisions. Give a concrete counterexample when the shared-source requirement is removed if one exists.

Cross-check with a separate construction of image membership and of the scoring totals. A wrong committed answer or an impossible verdict on a compatible input refutes the corresponding soundness claim. The controls may fail. Preserve negative evidence, examples, discrepancies and execution failures. No change to P or adoption of a general rule transferring evidence between contexts.

Use isolated CPython 3.12 with its standard library. One local process at a time, at most 256 MiB address space and 30 seconds per invocation. Aggregate equivalent cases with multiplicities and split bounded runs if needed. Same-author checks only. No VM, HOST-0, LAB-0, model access, paid compute, CI dispatch, qualification or gate change.
