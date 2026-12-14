# What should a learner preserve before it knows the question?

**13 December 2026 · exploratory L1** · [Baseline](https://github.com/etblink/relational-intelligence/tree/f10160dc7789d305d09295f1cc91be65e4f82a5e/research/relational_gram) · [First withdrawal study](../review_rule/README.md) · [Scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

## Prediction

Learning which distinctions affect a future rule can reduce the memory required **even before the learner knows enough to apply the rule**. Test this with an 11-bit record. A derivation before execution suggests the universal record may just miss that budget until two carefully chosen decisions are observed. Competing explanations include a cheap representation already fitting, leakage of the eventual question and a learner that knows the true threshold in advance.

## What the learner is given

Each labelled report has one author and one source. Exact equality matters, arbitrary identity names do not. Start with complete information on each panel to isolate retention. Three independent reviewers each approve a panel if it contains at least one allowed pattern on one through four reports. Patterns use just the two equality relations up to simultaneous report permutation. The number four is supplied. A reviewer may require all four members to be present. The learner initially knows the decisions on four-report panels only. It may ask for one reviewer's decision on one smaller panel per question.

The separate teacher will use three rules. One requires three authors, another three sources and the third a common triple with both distinctions. The learner gets no formulas, no relation between the three reviewers and no guarantee that three reports suffice. A stronger control assumes witnesses have size at most three. A weaker control allows five.

## Protocol

1. Learn the possible smaller decisions from the four-report lessons. Identify what those lessons alone cannot determine. Check with explicit rival policies. Count additional yes/no questions needed for all three actual reviewers, distinguishing inference from the supplied pattern language. Check transfer to larger panels, including six reports.
2. For each possible subset of informative replies received **before** storage, the learner sees the equality data of five labelled reports once. Preserve one fixed-length message. Only later reveal the reviewer, its actual rule among the remaining alternatives and which reports survive. No access to the original panel, hidden ID, later labels about this panel or free orientation bits. Require all answers exactly, including for simultaneous withdrawals. Also count states for a single withdrawal and for individually named and joint questions.
3. Find the smallest number of states by grouping panels with identical answers to all allowed future questions under all still possible rules. Exhibit how to encode and read a sufficient record. Distinct future answers force distinct messages. Test the earliest point at which 2,048 states suffice, all competing single probes, the cost of full identification, and sensitivity to changed replies. Disclose shared decoder information and separately count individual replies. A bound on per-panel memory is not a measure of total system size.
4. Compare the learned record with storing named comparisons, the compact anonymous grouping from the previous study, and caching single-withdrawal decisions. For equal budgets include the best fixed subset of 11 named comparison bits if feasible. Report unresolved answers over all 2,704 ordered pairs of five-report partitions, all three reviewers and all choices of one or two withdrawals. Count a question as unresolved whenever compatible panels disagree. Preserve negative results.
5. After fixing a deletion-only strategy, challenge it with a fresh independent report. Record a separate plan before executing that extension.

Use separate code for the teacher and learner. Check against a second calculation and direct examples. Require zero incorrect answers on every claimed lossless scope. Any omitted alternative, reconstruction disagreement, memory beyond the declared cap or premature use of later information fails that claim. Preserve the actual outputs and any failed attempts. Exhaustive finite comparisons have no sampling interpretation.

Standard library only, CPython 3.12, 256 MiB address space, 30 seconds per invocation, one process at a time. All work is same-author, provisional, synthetic L1 research. No VM, HOST-0, LAB-0, CI dispatch, model, paid compute, external repository change, deletion of real evidence or qualification.
