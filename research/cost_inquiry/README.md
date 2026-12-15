# Cost-aware inquiry: when should a relational intelligence continue?

2026-12-15 Pacific. **L1_EXPLORATORY / COMPUTED / NOT_QUALIFIED.** Extends the exact finite decision problem in [continued inquiry](../continued_inquiry/README.md), following the owner's instruction to weigh inquiry costs. [Prespecified plan](PLAN.md), [implementation](study.py), [complete results](results.json). No new architecture, physical model, or gate.

## Question and mathematical contract

The three prespecified stopped states come from the earlier 328-stop census. The marked 4×4 binary tables are complete possible histories, not people; the current explanation family P is the earlier family with at most two distinct profiles on one axis and at most three on the other. The target bit 0 remains inaccessible. Distinguish visible incompatibility (no compatible P table can reproduce the permitted replies) from recovering the hidden target. The reward is only for detecting the former.

Each further inquiry costs the investigator one unit; observations in columns 0 and 1 impose one additional unit of burden on another hypothetical participant. This is a stipulated schedule, not measured harm. Impose a hard upper bound on accumulated burden on every path from the current state. Past inquiries are sunk, not included. Weight P histories by w and outside histories by one. The four weights and two rewards b are scenarios rather than empirical estimates.

Let S be the compatible set of possible complete tables, c remaining burden allowance, and W(S)=|S outside P|+w|S intersect P|. If no P table matches the visible replies, the terminal value is b|S|. If every visible completion matches a member of P, no permitted inquiry can expose a conflict and the value is zero. Otherwise:
    F(S,c) = max(0, max over affordable unread j of
      [F(S_j0,c-d_j)+F(S_j1,c-d_j)-W(S)]).
The branches are the reply-conditioned sets and d_j the external burden. Finite induction on unread bits proves optimality under these assumptions: stop or choose a feasible first query, then optimize the disjoint children. Tie rule favors lower weighted query cost, then lower position; stopping wins zero net gain. A randomized policy is a mixture of deterministic policies in this finite setting, so cannot improve the single-scenario optimum. An immediate-gain control queries only when one next reply can produce strictly positive expected net gain; it ranks such queries by immediate weighted benefit less cost, not future payoff. It may miss jointly informative sequences. Neither objective assigns value to unsupported guesses.

## Results

Three original controls reproduced their earlier complete-detection minimum costs (192, 700, 1280), original table counts and visible-P counts, and their reward-four, weight-one, unconstrained stopping results. Across three roots, two rewards, four burden caps and four weights, all 96 optimum comparisons matched a separately implemented explicit-table-set recurrence. Directly replayed optimal and greedy policies on every matching complete table; no false visible refutation or burden-limit violation. Cap monotonicity held. Same-author reference, shared premises; no independent qualification.

Main witness 46fe/0298, equal table weights, reward 4 per exposure. There are 64 complete histories and 56 detectable incompatibilities; the other eight have a permitted visible record consistent with P. Columns 0/1 carry external burden as declared.

| Max external burden | Detectable conflicts exposed | Total query cost | Net aggregate gain | Greedy net |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 40 | 144 | 16 | 0 |
| 2 | 44 | 152 | 24 | 0 |
| 8 (unrestricted; actual max 3) | 56 | 192 | 32 | 0 |

One unit of burden retains 40/56 of complete detection and half the unrestricted net gain; two units retain 44/56 and three quarters of the net gain. At reward 8, equal weights, cap 2 detects 52/56 with net 232 vs unrestricted 256, and cap 0 now detects 16/56 with net 32. Higher stakes can justify a longer zero-burden path, not necessarily increasing others' burden. Immediate-gain greedy never starts in this root, at either reward or any tested weight/cap.

Controls: 02fe/0050 at b=4,w=1 needs no external burden to achieve its optimal 128 exposures, net 256 (also obtained by greedy). At b=8,w=1 cap 0 gives 128 exposures/net 768; cap 2 gives 220/net 1112; unrestricted gives 234/net 1172. In 02fe/0000, b=4 always stops; even b=8 only the weight-one unrestricted scenario starts (168 exposures, cost 1280, net 64). Thus neither continued inquiry nor restraint is uniformly preferred; the value of the declared attainable information and cost structure determines the result.

## Uncertain prevalence

All 24 scenarios with w=128 optimally stop. Applying the weight-one unrestricted policy unchanged at w=128 can have negative value: in the main witness at b=4, net +32 at w=1 (expected gain 1/2) becomes -2254 at w=128 (expected gain -1127/286). This is a change in evaluation weights, not newly observed evidence or a correctness failure. The high-threshold control at b=8 changes from +64 to -33464. No empirical prevalence inferred.

For any fixed sound policy, H exposures, C_o query count outside P and C_p query count on P, the aggregate net is bH-C_o-wC_p. It is nonincreasing in w. Normalization uses positive |S outside P|+w|S intersect P|. If the optimum at the largest allowed weight is positive, its chosen policy's normalized net at smaller weights is at least its value at the largest weight (numerator no smaller and denominator no larger). No policy can beat the largest-weight optimum in worst-case expected net since that weight is in the uncertainty set. If its optimum is zero, stopping achieves zero everywhere. Therefore optimizing at the maximum weight suffices for maximin expected net in this particular prevalence family, for fixed b and cap. No claim about general distributionally robust control, learned priors, unknown rewards, or independently justified cost limits. This is a direct analytical argument, not a checked Lean theorem. Replay confirms the endpoint behavior for the declared cases; all largest-weight optimal policies stop, so that empirical check alone is not evidence of a nontrivial robust policy.

## Reproducibility and limits

CPython 3.13.5, standard library. Initial attempts under a 256 MiB virtual memory limit timed out. Restricted repeated scans to matching root histories, explicitly cleared completed reference caches, and used isolated Python without site imports. No test cases, objectives, constraints, or expected criteria changed. Ordinary invocation completed in 2.43 s (99,856 KiB peak RSS); bounded isolated replay passed in 1.27 s (11,904 KiB peak RSS), byte-identical JSON. Timing is descriptive, not a performance benchmark.

Replay from repo root:
    (ulimit -v 262144; timeout 60 python3 -I -S -B research/cost_inquiry/study.py) > /tmp/cost-inquiry.json
    cmp /tmp/cost-inquiry.json research/cost_inquiry/results.json

Executed source SHA-256 3d5f4e23683e0e167111872af950014984d1f913b0941f2c597b74a270812937; Git blob 5dcf713c05d4df35407b2174559dbb4071364bb3. Output SHA-256 3f188b25f862e780aa94664e452ef5c5c6fe774bcd5ffbf66b490ad327e26d33; Git blob 975fc008ee7a2820129743ac53698d425219685c. Both repository blobs verified against executed local bytes. The full output gives chosen first action (−1 stop), exposure counts, investigator and external burden counts by family membership, maximum burden, aggregate and normalized net, and endpoint-policy transfer evaluations.

The study tests three prespecified synthetic states, not a representative population, learned preference model, or autonomous intelligence. External burden is a hard illustrative constraint, not a moral scalar or an operational definition of Agape. It does not certify that actual persons consent, establish objective cost/benefit commensurability, settle hidden targets, or resolve uncertainty about the entire possible-world family. The relationship to Logos, Agape and SCC is motivational: distinguish warranted knowledge from the value of attaining it, retain uncertainty when questions are unaffordable or unidentifiable, and examine the assumptions underlying the stopping rule.

**Next minimal question:** what evidence would justify revising the assigned value of resolution, the believed prevalence of frame failure, or the burden estimate, without using a desired conclusion as evidence? Prefer a source-bound question with an actual informative probe, rather than another unconstrained simulation. Retain the earlier decision to formalize LAP mathematics selectively in Lean. No LAB-0, gate transition, model training, physical access or qualification asserted.
