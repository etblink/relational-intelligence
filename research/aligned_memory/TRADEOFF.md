# How much does it cost to keep a question answerable?

**December 2026 · follow-up to the [first results](scores.csv).** Preserve the original experimental comparison. It shows that a two-report flip makes otherwise unavailable archive comparisons useful. A one-report flip needs fewer rechecks when any old comparison can be retrieved.

For the 20 fresh-report questions, let U count cases left open by the stored message alone. Let B count cases still open after every old comparison between the three withdrawn reports. Among all deterministic memories with at most 2,048 states that preserve all the old withdrawals, test the following claim.

$$
U\ ≥\ 5{,}248, \qquad U+B/2\ ≥\ 7{,}872.
$$

Any two panels in the same memory state differ only on weak axes. If they differ on four named comparisons, all four target distinctions are invisible to the restricted archive. In every other nonzero case there are at least six differences. Use counts of disagreeing pairs of panels to turn this into a bound on the total number of open answers. Count ambiguity inside each possible archive transcript. This should apply to cells with any number of panels, including ones the original positive-pair construction could never group.

Construct mixtures of the first and both flip policies on disjoint squares of four panels. The prediction is that mixes give 329 points along the bound without changing the storage cap, the previous withdrawal guarantee or the fact of exact alignment when both views use the same policy. Check all points. Verify the hypotheses used by the counting argument on all pairs of panels sharing a withdrawal record. Confirm the experimental outcomes with a literal implementation, including the transfer errors and the one-question guarantee. The scope and task family remain the same as the [original plan](PLAN.md).
