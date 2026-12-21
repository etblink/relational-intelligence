# RI-ME-03 · When may a learner challenge its teacher?

21 December 2026 · Exploratory L1 · [Tracker](https://github.com/etblink/relational-intelligence/issues/28) · [Pinned predecessor](https://github.com/etblink/relational-intelligence/tree/7138e9b99e4c871411c06772a6e0c04a501d0ce9/research/modeling_excellence/priorities)

## Question before computation

Can a learner notice a later action that violates a teacher's own stable priority despite one costly mistake in earlier demonstrations? Same decision problem as [RI-ME-02](../priorities/PLAN.md). Reuse the [one-error inquiry](../../provenance/assumption_diagnosis/README.md) and [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md). Replace a single prescribed answer with the set of equally good answers. No model access, human evaluation, training, LAB-0, architecture proposal or gate change.

### What is observable

A check has effort e, contributor burden h and reviewer delay t. Compare the original 100 supplied hypotheses plus the outside conditional rule X with cost e + max(h,t). The two synthetic teachers tested are X and the original conditional rule T with cost e + h. Each teacher remains fixed for the study. Learner input consists of the menu and observed first actions. Teacher identity, optimal sets, mistake location and later evaluations are withheld from fitting. The learner knows the hypothesis family and one-error allowance.

Use the original 486 demonstrations with B first on ties as a baseline. Reverse each first action separately, including harmless tie reversals. Never charge the teacher for a tie. A history is compatible with a rule if at most one choice has strictly positive excess cost under its own assumed probabilities and objective. Record the retained hypotheses and whether a costly training exception can be localized without pointing at a tie. Also test *arbitrary* tie choices by a worst-case separation argument. A rule outside the family or a change of purpose can defeat the inference.

### New questions

Keep the three overlap patterns and effort and burden ranges of the predecessor's training menu. Permit the two new delay pairs (1,3) and (3,1), in that order, then lexicographic overlap, eB, eC, hB, hC. The 8,100 old transfer cases with different delay pairs are excluded from selection. They are a reused test domain, not unseen prospective data.

For each teacher versus every other hypothesis count cases where they strictly prefer opposite orders. An arbitrary tie offers no guaranteed separation. Seek a smallest fixed set of distinct additional demonstrations separating both teachers from all rivals despite one costly mistake **in total across the original and added history**. Require three strict oppositions per pair for guaranteed separation. Give a lower bound or exhaustive minimality check and an explicit ambiguity if one demonstration is removed from a shortest design. If impossible, report the surviving ambiguity even with the entire menu. The design may use both named teachers and the family, never the identity behind a given response. Minimize the added count only, with deterministic first witness in menu order. Test independent action flips on the selected history. Show how the guarantee can fail outside its fault bound.

### Later actions

Evaluate both possible proposed orders on each transfer case without updating the learner from the proposed action. This decision is outside the earlier error budget. Challenge only when every retained rule strictly prefers the alternative. Accept when every rule permits the proposal. Otherwise withhold judgment. An empty fit is a model conflict. Compare the original record, the record with added demonstrations, and a naive baseline that challenges any difference from T's B-on-ties choice. Count true costly actions, false challenges, missed costly actions, acceptable ties and abstentions for each teacher. Score challenge effectiveness against the teacher's own objective. Preserve correctness of the final verdict separately. Record a case where two plausible teachers justify different responses to the same action.

### Acceptance

A single false challenge, false acceptance, or mistaken identification under the stated robust guarantee defeats that claim. Report underdetermination rather than choosing a convenient hypothesis. Reconstruct costs, separations and outcome counts by a separate same-author calculation before relying on them. Keep failures, assumptions, code and machine-readable results. No claim of identifying intrinsic values, moral truth, or a cause for any single action.
