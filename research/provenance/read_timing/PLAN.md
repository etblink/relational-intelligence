# RI-WD-15 · When should a learner consult a record?

20 December 2026 · Exploratory L1 · [#28](https://github.com/etblink/relational-intelligence/issues/28) · [WD-14](../conditional_disclosure/README.md)

Motivation from [Discover AI, Part II](https://www.youtube.com/watch?v=0EX_L0qZHzk&t=1697s) and [FWEM, Table 5](https://arxiv.org/html/2612.27029v1). Hold storage and inference constant, change only information available at read selection. This is an ordinary finite inference experiment. No neural implementation, model, LAB-0, qualification or architecture decision.

## Before execution

WD-14 supplies two possible rules. In each of two contexts independently, A selects C when B equals the hidden rule bit and D otherwise. The learner knows this family, never the bits. Each context has two individually identified historical records of B,C,D,A. Cross all four rule pairs, every assignment of the 12 historical input bits, both target contexts, both fresh B values, and three equally weighted notices for the target (neither record withdrawn, first withdrawn, second withdrawn). Notices are exogenous. A withdrawn record loses evidential authority, with no implication of falsity. No historical A concerns the fresh case.

A read returns one fixed-address record. No index of content, side state or revisits. Compare all four fixed addresses chosen before context, the two target-relative slots chosen before notice, and one surviving target slot chosen after notice (first if tied). Final decisions always see target, fresh B and notice. Include zero reads, all surviving target records, and misuse of stale evidence. Repeat with no withdrawal and with the two contexts known to share a rule (same rule histories, shared premise available to the learner). On a restricted stress slice where both target records independently identify the rule, check revision after a source withdrawal preserves the surviving warrant. Also count losses when only the removed source discriminates.

Require both fresh A values possible after every outcome under each surviving rule. Read a fresh C or D whenever guaranteed safe, otherwise stop. Count warranted readings, unsupported choices, wrong readings that actually expose A, and missed full-evidence opportunities separately. Check with enumeration of compatible hypotheses against direct inference, both reply values, swapped slots and context names. Report integer counts. Identifying a rule means resolving this two-element family only.

Expect late selection to improve warranted coverage over the best fixed and target-only choices, with zero unsupported choices. Expect the notice advantage to vanish with no withdrawals. A shared rule can make another context useful. Test whether this changes the ordering. Withdrawn truth may mask an unsupported decision. Reject any gain that relies on hidden labels or disclosure. No assumption that waiting is free outside this study. Preserve boundaries even if the ordering fails.
