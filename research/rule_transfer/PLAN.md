# When can a system infer that a review rule still applies?

**12 December 2026 · L1 exploratory study · plan before execution.** Follow the [first study](https://github.com/etblink/relational-intelligence/tree/422e3605fdb8ea7ee10faab552113566ada4353b/research/review_rule) under [minimum sufficient rigor](../L1_ACTIVATION.md#minimum-sufficient-rigor). No VM, LAB-0, model, third-party packages, network use by the program, operational change or qualification.

## The test

The first study supplied a guarantee about rule transfer. Remove that flag. In a synthetic panel of four reviewers and four topics, give each reviewer and each topic a hidden bit. Their exclusive OR determines the rule for that pair. A 1 requires distinct authors and a 0 requires distinct sources. This stipulated structure means that switching reviewers either changes the rule on every topic or leaves it unchanged on every topic. Test its limits explicitly.

A diagnostic submission has two authors and one source, so a yes records 1. Use at most one reply per cell. Always include the original reviewer-topic pair 11. Never observe the new pair 00. Use the earlier three-report claim AAB/XYY with report 3 withdrawn. The surviving reports have one author and two sources, so target support is the complement of the hidden rule at 00.

Ask separately whether support survives at 00, whether the true rules at 11 and 00 agree, and what joint answers are possible. A reply, including the original, may be wrong. Treat guaranteed clean and at most one flipped reply as separate conditions. Score exact possibilities, including uncertainty and incompatible transcripts.

## Predictions and falsifiers

- Three paths with no shared observations should protect the target against a single bad reply. Three paths sharing a reply may all be wrong. Predict that resolving the old rule as well can require more observations.
- Compare all 16,384 fixed choices of the other 14 cells. Determine which layouts guarantee each answer over all 128 distinct rule tables and allowed errors. Cross-check minimum disagreement distances against graph connectivity after erasures. A single contradiction defeats the corresponding guarantee.
- On the three layouts below, test every binary transcript, including impossible ones. Compare a graph solver with conventional enumeration given the same replies. Compare copying the recorded source rule and majority voting across the indicated routes on compatible transcripts. Report errors against exact answer sets separately from contradictions of a definite answer. Keep uncertain answers distinct from invalid input.
- Allow an arbitrary exception only at the unobserved cell. Look for identical observed evidence with opposite targets. Do not treat a good fit elsewhere as proof of the assumed law.

| Layout | Observed cells | Three routes through middle cells |
|---|---|---|
| Shared | 01 10 11 12 20 21 23 30 31 | 11 21 31 |
| Separate | 01 02 03 10 11 20 22 30 33 | 11 22 33 |
| Crossed | 01 02 03 10 11 12 20 21 30 33 | 12 21 33 |

For middle cell ij use 0j, ij, i0. These are fixed designs, not an adaptive optimum. Preserve the complete counts, examples, source and reproducible outputs. A mismatch or missing case requires investigation. All checks share authorship. Run locally with standard-library CPython 3.12.16 on Linux x86-64 using isolated imports, one CPU process, 256 MiB address space and 30 seconds per run. Stop at the finite result.
