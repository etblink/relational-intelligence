# Acquisition, retention and consequential uncertainty — R1 results

2026-12-15 Pacific. L1 exact synthetic research. [Prospective protocol](RI_ACQUISITION_TRADEOFF_PROTOCOL.md), [executed source](ri_acquisition_tradeoff.py) Git blob 561450719af43a914528f0a6d8609055d861b1ee, matches the pre-execution local hash. Initial repository transcription omitted two blank lines; corrected and hash rechecked. No new experimental gate, model, actual evidence deletion or physical claim.

## Problem

Old memory W0 is a linear row subspace over F_2. An admissible acquisition set J supplies rows q_j at stipulated positive costs c_j. A recode W must lie in A_J=W0+span(q_j:j in J); dim W<=k and sum c_j<=B. For every mandatory context i, require row(T_i) subset W+row(S_i); side information S_i is available only at decoding. For optional future contexts, charge full stipulated weight l_i if the target fails this test. Minimize total unresolved weight, then acquisition cost, then retained dimension, then deterministic lexicographic tie-break. This is a finite constrained linear-encoding optimization, not Bayesian expected loss, a learned preference or general intelligence. The hard contract is always feasible by retaining W0. No guarantee about changing mandatory requirements.

For each affordable dictionary subset, enumerate every feasible W. Their (acquisition cost, retained dimension, unresolved loss) triples give the exact nondominated frontier within this finite class; exact optimum cannot be worse in loss than any listed policy under equal caps. The source comment mentioning dimensions >=old dimension is imprecise: actual unrestricted enumeration allows all dimensions from 0 through k, provided mandatory contexts hold. Only the append policy requires W0 subset W. Preserve the executed source exactly, with this clarification.

## Controls and analytical significance

All five explicit controls pass. Complementarity: old W0=span(a), mandatory a, future target b+c, library {b,c} of cost 1 each, k=2, B=2. Either single acquisition has zero immediate benefit. Together acquire b,c and retain a,b+c, satisfying both. Positive-marginal-gain greedy stops with loss 9; exact selection incurs cost 2 and zero loss. Therefore this objective is not generally submodular as a function of acquisition sets, even with an optimal recode after each set. An unrestricted free choice of any linear query would change the example; the stipulated library is essential.

Same-budget recoding: retain a given b at decoding; future b given a. With acquisition b at cost 2, k=1, the parity a+b suffices, whereas append-only cannot recover the new target. Other controls distinguish dictionary inaccessibility, cost blocking, and individually attainable but jointly competing targets.

## Exact replay

Two new deterministic seeds 20261227 and 20261228; 40 cases each, 374 subspaces of F_2^5; four optional contexts, two mandatory contexts per case; memory caps 2 or 3 bits and acquisition caps 2–4 cost units. All four selected policies checked against an exhaustive 32-state difference-vector oracle for all mandatory and weighted optional outcomes. All 80 cases and five control groups pass. This is a same-author direct oracle, not independent implementation; optimization/minimality relies on the finite exhaustive enumeration. No runtime measurement, RAM claim, actual source retrieval or nonlinear optimality.

| Seed | Available weight | Keep loss/cost/bits | Append loss/cost/bits | Greedy loss/cost/bits | Exact loss/cost/bits |
|---|---:|---|---|---|---|
| 20261227 | 810 | 658/0/80 | 479/38/99 | 428/55/93 | 418/61/94 |
| 20261228 | 772 | 657/0/80 | 538/30/98 | 470/47/88 | 460/51/89 |
| Total | 1582 | 1315/0/160 | 1017/68/197 | 898/102/181 | 878/112/183 |

Exact loss lower than keep in 56 cases, append in 26, greedy in 6 (3 each seed); exact never worse in weighted loss. Reduction versus keep 33.23%, append 13.67%, greedy 2.23%. The exact policy spends 10 more acquisition units than greedy and retains two more bits in aggregate, so no unconditional net utility or efficiency advantage. The per-case objective is lexicographic and budgeted, not a scalarized net benefit. Aggregates are sums across separate problems, not one shared memory.

## Why a question remains unanswered

Across 320 optional future contexts, exact policy covers 136, leaves 184 unresolved. Classifications are conditional on known target, library, costs and hard contract:

| Reason | Seed 20261227 | Seed 20261228 | Total |
|---|---:|---:|---:|
| Covered | 73 | 63 | 136 |
| Dictionary-inaccessible even without budget/cap | 13 | 28 | 41 |
| Individually unattainable under budgets and mandatory contract | 54 | 49 | 103 |
| Individually attainable, omitted by chosen joint optimum | 20 | 20 | 40 |

Last category does not assert that every optimal code omits that context; ties may differ. Full-dictionary impossibility concerns the declared access model, not reality. Resource blocking includes retention and hard-contract interactions, not merely insufficient acquisition funds. These are counts, not probability estimates. Frontier sizes 1 through 6 occur with frequencies 18,33,15,7,4,3 respectively (80 cases, 195 nondominated triples). All possible reason checks use span enumeration except direct oracle on selected and all-access codes.

## Decision

The useful insight is the distinction between myopic information value and joint information value, combined with explicit resource reasons for uncertainty. A policy must not infer that zero immediate improvement implies that further inquiry is useless. Yet exact subset and subspace enumeration grows rapidly. Next minimal question: can a bounded lookahead discover valuable complementary acquisitions without exhaustive search, and when is the additional search itself worth its cost? Compare a declared depth-2 bundle strategy with greedy and exact on fresh streams, charge decision computation and acquisitions separately, include a depth-3 counterexample, preserve all negative results. No claim of practical advantage yet. Consolidate the current research before expanding further; retain prior records and exact hashes.
