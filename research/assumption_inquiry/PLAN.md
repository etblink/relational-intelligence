# Can a program tell when its own preference supplied an answer?

**13 December 2026 · before execution.** [Baseline](https://github.com/etblink/relational-intelligence/tree/3af939e3f6646e074e2a9dacb4d57f838e25fa47/research/repair_search) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [F5](../../specifications/STRUCTURAL_COUNTERFACTUALS.md) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

The previous study found a missed assignment after inspecting a specific table. Here give the program a fresh problem, a way to retain the origin of each exclusion, and a generic way to reconsider exclusions. Give it no list of compromised predictions, responsible preferences or useful comparisons. Can it find a contrary explanation and choose a relationship to inspect before committing? Does testing each preference separately suffice?

## Problem and controls

Return to [withdrawal](../review_rule/README.md) with a new rule. Each of five reports has one author and one primary source. Report 5 has been withdrawn as support. Its metadata remain comparable. A claim is supported when **the same three** of reports 1 through 4 have three different authors and three different sources. No initial approval is asserted. No group sizes or frequency model are known.

Use every pair of equality partitions on the five reports. Each distinct pair counts once per layout. For authors observe comparisons 12, 13, 23, 34, 45 in that order. Withhold 14 throughout. Permit queries 15, 24, 25, 35. For sources relabel this layout by every permutation of reports 1 through 4, fixing 5. Each reply is equality or inequality on one relation. Only comparisons in the two menus may be asked. Neither the latent partitions nor the support bit is visible to the inquirer. These are exhaustive cases with correlated layouts, not independent trials.

Within each relation, tentatively prefer the least number of distinct identities compatible with the initial comparisons. Keep ties. Predict only when the surviving explanations agree. Record which internal choices excluded each feasible alternative. Test these responses to a definite prediction.

1. Trust the preference. Compare with refusing to guess on all cases.
2. Withdraw each internal choice separately, keeping the original thresholds fixed. Withhold the prediction if either test exposes disagreement.
3. Find the inclusion-minimal sets of choices whose withdrawal permits an opposite conclusion. Return explicit contrary witnesses. Compare with a direct answer from hard evidence alone. Count certainty, uncertainty, wrong decisions, correct decisions withheld, and failures of isolated tests. Separate visible histories from actual worlds.
4. As a provenance control, replace either or both preferences with reliable external upper bounds of the same numeric value on the initial counts. The initially selected explanations are identical. Restrict scoring to worlds satisfying each guarantee. Check which predictions can now be justified. Keep reliable premises fixed when examining internal choices.

## Choosing questions

For every answer still open under the comparisons alone, plan at most two exact checks, each costing one. Use the number of worlds whose answer is forced at the end, then fewer total checks, then menu order. Compare the best adaptive plan with the best fixed subset chosen for the same visible record with early stopping. Compare also with choosing the most balanced split at each step, and asking every available question as a ceiling. Stop after certainty. The planner can decline questions that cannot improve coverage. Score recoveries of right and wrong tentative decisions separately, including records with no initial prediction. Report cases that no permitted questions can settle. A program that simply starts with all feasible explanations has the same information. Test what the preference audit adds to that baseline.

## Risks and checks

Predict that some decisions require withdrawing both preferences at once. Test whether planning helps in this domain. Retain negative results. Any unjustified definite answer by the full procedure, missed dependence, mismatch with a separate labelled calculation, use of an unavailable reply or failure of a witness counts against the corresponding claim. Keep controls and examples inspectable. No claim that this small solver invents its own representation or learns to monitor itself from experience.

Use isolated CPython 3.12, standard library only, sequential invocations with 256 MiB address space and 30 seconds each. Use deterministic batches if needed. No VM, HOST-0, LAB-0, L3 evaluation, model access, paid compute, CI dispatch or gate change. Same-author checks only.
