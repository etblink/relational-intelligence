# RI-ME-02 · What did the reviewer protect when they changed course?

21 December 2026 · Exploratory L1 · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Starting revision](https://github.com/etblink/relational-intelligence/tree/38263559688c5671ebe5f278330c5bf99e4aec0c/research/modeling_excellence)

## Question before computation

A reviewer may appear to spare another person because doing so also avoids waiting. Can a learner separate those priorities from choices alone? Can it tell from provenance when another check has lost its ability to change the verdict? Connect [RI-ME-01](../README.md), [reviewer burden](../../provenance/reviewer_burden/README.md), [shared origin](../../provenance/shared_origin/README.md) and the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md). The observer sees tasks, alternatives and first choices. No verbal explanation, duplicate flag or teacher parameter is an input to fitting.

### World and alternatives

Five independent underlying sources each fail with probability 1/4. A check fails if any source it uses fails. A already passed on two distinct sources. B uses two distinct sources and C one. Both are required to accept. Stop on the first failure. Every order must preserve the verdict. Each check has a private effort e, burden h on a contributor and delay t to the reviewer. All are synthetic. The teacher minimizes expected e+h, with B first on ties. The learner considers all 25 weights (u,v) in {0,1/4,1/2,3/4,1} squared for e+u h+v t, crossed with four beliefs about each pending check's remaining risk.

- Marginal uses all its sources.
- Exact repetition discounts only an exact match to A's whole source set.
- Any overlap treats any intersection with A as eliminating risk.
- Conditional uses only sources outside the passed set.

Compare the two possible orders by expected cost under each belief. Resolve the supplied two-hop references from report field to record to stable source. Distinct records may point to one source. The learner knows the semantics of these edges, the risk model, units and hypothesis family. It does not learn a causal model from prose. Evaluate whether the same observations identify a priority, a unique next action or only an equally good action. No claim about subjective care.

### Demonstrations and matched controls

Training has three B overlaps with A (0, 1, 2). C is disjoint from both. Efforts for B and C each range over 1, 2, 3. Burdens each range over 0, 1, 2. Take the Cartesian product. Ordinary demonstrations set t=h. A second menu permits the same work without waiting, t=0, with h unchanged. Costs, risks and available orders are unchanged between menus except for delay.

1. Compare verdict-only, all ordinary choices and all choices after adding the second menu. Record surviving hypotheses. Give an explicit pair indistinguishable under the first menu if one exists. For every surviving pair predict whether choices can diverge when delay is removed.
2. Starting with the ordinary survivors, greedily choose a demonstration from the second menu that minimizes the larger group. Break ties by lexicographic (overlap,eB,eC,hB,hC). Stop when no split remains. Compare with the smallest subset of second-menu examples sufficient to leave exactly the full-data survivors for this teacher. A hindsight certificate may depend on knowing the labels. The greedy rule may not. Separately find the smallest certificate over both menus, recording how minimality was checked.
3. Use a consistent renaming of source and record identifiers, reverse B's field order and change unrelated notes without changing the answer. A difference falsifies the implementation. Compare ignoring provenance, indiscriminately discounting partial overlap, and treating only exact repetition as relevant.

### Transfer and missing evidence

A uses sources 0 and 1. Enumerate all ten unordered B pairs and all five choices for C, including new intersections. Use efforts in {1,2,4}, burdens in {0,1,3} and delays exactly (0,2) and (2,0), with individual risks and source relations otherwise unchanged. Hold these delay patterns out of fitting and question selection. Count unanimous decisions and decisions guaranteed optimal under the teacher's actual objective. Compare individual baselines at the true weights and the delay-only conditional rival. Report tied choices separately from positive cost errors, mean excess cost and a witness. Use exact arithmetic.

Hide each of the two B references in turn. The possible hidden source can be any of the four other sources. The presentation order is arbitrary and conveys no information about the hidden source. Deduplicate identical partial views and count views separately from complete cases. For the final compatible hypotheses, request the missing link only if no one order is optimal for every completion and compatible objective. Compare this with asking whenever an exact imitation is ambiguous, always asking and never asking. Report how many requests are necessary for zero excess under the stated objective, a concrete conflicting pair and the effect of restoration. Preserve uncertainty if the objectives themselves disagree. Do not assign an invented price to a request.

### Checks and decision

Enumerate outcomes in a second implementation to check actual choices and costs, including joint dependencies. Record counterexamples, misses, code and output. Require no silent positive loss on cases labeled safe. If agreement depends on the proposed family, show a rival outside it or state that limitation. Stop after the finite comparison. No model execution, human trials, infrastructure work, LAB-0, architecture, promotion or gate change.
