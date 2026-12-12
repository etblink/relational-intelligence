# Can a learner construct a missing distinction from smaller examples?

**12 December 2026 · exploratory L1 plan recorded before execution.** [Baseline](https://github.com/etblink/relational-intelligence/tree/f08307fa0eb37f2fc0b1b99b8dd62899552081e5/research/explanation_repair) · [Scope](../L1_ACTIVATION.md#minimum-sufficient-rigor)

The earlier system had a specific operation for adding a role. Remove it, the role counts, the axis to revise and all parent witnesses from the learner. Ask whether generic operations on relationships and small labeled examples suffice to recover the distinctions used by that repair.

## Access

A panel records A or S for each reviewer and topic. Keep the two axes distinct. The learner can submit any binary panel with one to four entries on each axis and at most nine total cells. For each submission an external synthetic teacher returns only whether the entire panel is permitted. The learner never sees a four-by-four label during induction, nor another response to 00 during prediction.

The sole structural prior is closure under selecting, reordering and repeating entire rows and columns of a permitted panel. Therefore a permitted example licenses its images and a forbidden image rules out a proposed source. No coordinate names carry meaning. Report the consequences of dropping the repetition assumption. In an unclassified case give both possibilities. Absence from the positive catalog alone is no rejection.

Compare two independently labeled settings. First use the old family with at most two distinct profiles per side. Then learn afresh from the clean expanded family of the preceding study, which also admits three profiles on one side when the other has at most two. The evaluator alone gets these formulas. A change of setting invalidates any presumption that old negative labels still apply. No recording errors in this study.

## Predictions, controls and stopping

1. Starting without labels, ask about small panels that maximize the smaller number of still-unknown equivalence classes settled by either reply. Break ties by larger sum then increasing area, height and row-major code. Compare with an ordered scan skipping implied replies. Count actual queries and the smallest sufficient signed example set by order boundaries. Do not claim the query heuristic is optimal.
2. Compute consequences for all 65,536 four-by-four panels as the maximum example size ranges from one to nine. Predict that the two-sided learner will fully determine the expanded family by nine. Check every implication, ambiguity and minimal witness class against a separate direct enumeration. Preserve the learned examples and the first case in which the old and new interpretations diverge.
3. Withhold cell 00 and require the true panel to be permitted. Predict the set of possible responses from only the fifteen other entries. Compare every answer with the earlier explicit-repair reference, separately on the 520 original and 2,016 novel tables. Test whether the 96 silent failures are now recognized as ambiguous. Compare against retaining the old examples, relying only on positives and imposing no repetition law. Distinguish possible generation from justified exclusion.
4. A false implication, missing case, contradictory labels within one setting, target access or incorrect answer set under a claimed complete characterization invalidates that claim. Do not tune after seeing outcomes. Retain failures and limits. A small-example oracle and the closure assumption are supplied. No claim of inventing the representation, general intelligence or empirical validity.

Local isolated CPython 3.12, standard library, synthetic inputs, one process, 256 MiB address space and 30 seconds per invocation. Same-author checks. No VM, LAB-0, CI dispatch, paid computation or model access.
