# RI-CR-02 · When should an intelligence stop trusting a simplification?

21 December 2026 · Exploratory L1 · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/8716b8d74839cf5204d421ead39b53c3b5267a30) · [Initial data and follow-up](https://github.com/etblink/relational-intelligence/commit/991bafdbc1282b26a9fc8641bb2f940427692124) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

**A simplification can cease to be exact while remaining sufficiently accurate for a declared action. Conversely, agreement with the old evidence can hide a consequential change.** The difference depends on which relationships are observed, their reliability and the tolerance of the action.

We use the existing [conditional reflection calculation and seed chart](../README.md). [RWSP-06](../../protected_edits/preaction/README.md) previously separated forecast agreement from action safety in a scalar bounded-error problem. This study extends the distinction to a family of weighted questions and to hidden failures of relational observations. [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) supplies the existing exact linear sufficiency criterion. No new mathematical architecture or qualified donor claim follows.

## 1. An old conclusion with a current check

Keep the 54,264 unordered six-draw empirical laws on 16 atoms (s,t,u), with s in {−2,−1,1,2}, t,u in {−1,1}. Each multiset defines a finite probability distribution assigning mass 1/6 to each draw, including repetitions. In the reflection problem use w=e1 and z=e2. For all weights depending on t and the norm squared, the worst possible error of substituting zero is

$$
B(d)=\frac{1}{6}\sum_{i=0}^{3}|d_i|,
$$

where d contains the sums of s in the four cells ordered (t=−1, |s|=1), (−1,2), (1,1), (1,2). This is the sharp bound from [RI-CR-01](../REFLECTION.md). One use of zero can be safe under a positive error tolerance even if it is no longer exact. This is a mathematical action criterion, with no intrinsic claim about acceptable real-world error.

There are 572 distinct seven-moment signatures of laws with B=0. Assume one such historical signature is known with certified exact cancellation. The current law may be any law in the six-draw family. Obtain seven current raw sums (s,t,u,s²,st,su,tu). The cases evaluated here are those in which all seven reports are equal to the historical numbers. Their true values can still differ by up to a declared integer radius. The law stays fixed during all queries and use of the approximation.

Additional questions return the sum of s multiplied by a sign weight on the four cells. A global sign reversal carries the same information. Of eight weights up to sign, the constant and t-sign weights were already checked in the low moments. The six remaining questions form the menu. Each term in any of these sums has magnitude at most two. The measurement model permits any integer in the specified closed interval around each true sum, including simultaneous worst-case choices. It supplies no sampling theorem, probability model of mistakes or assurance that these error bounds apply to a real instrument.

An answer is certified if all laws compatible with the evidence agree on whether B is at most the required tolerance. Inconsistency is a separate outcome and uncertainty can be reported. Our enumeration begins with a nonempty compatible set containing the historical law. On the later valid-report branches a nonempty subset always survives.

## 2. Why an ambiguity can be unavoidable

Two laws of opposite decision status share a possible report on a question q exactly when

$$
|q(d)-q(d')| \le 2\epsilon,
$$

where epsilon is that question's raw-sum error radius. The interval endpoints and all true sums are integers. If the inequality holds for all available questions, choose a common integer response to each, and both laws remain compatible with the entire transcript. This proves impossibility even for adaptive repeated queries under the arbitrary repeated-error contract. More computation cannot separate the pair.

For a fixed set of questions, every opposite-decision pair must be separated by at least one of those questions. This is also sufficient because no resulting transcript can be compatible with both statuses. [The main program](monitor.py) selects the smallest fixed subset of the six questions using that condition. The adaptive comparison partitions the live laws by each possible new reading, minimizes depth over questions, and takes the worst branch. A query that may leave the entire current set unchanged cannot improve worst-case depth. A fixed set gives an upper bound on adaptive depth.

The [separate checker](check.py) enumerates atom multiplicities using a different ordering and computes intersections of all possible reported-answer sets directly. It checks the fixed minimum and the adaptive lower bound without using the pair criterion. All finite nonzero minimum depths here are one or two. If no one-question solution exists, an adaptive solution also needs at least two in the worst case.

## 3. Results

Rows count historical signatures, each evaluated under its own current compatible family. The counts apply separately to each regime. They do not estimate frequency, population reliability, sample complexity or probability of future drift. Minimum depth means enough to decide either safe or unsafe under every allowed response. A dash in the table means zero.

| Low moment radius | Extra radius | Required bound | Already safe | Minimum 1 question | Minimum 2 questions | No universal decision with menu |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0–3 | 0 or 1/3 | 534 | 38 | — | — |
| 1 | 1 | 0 or 1/3 | 534 | 38 | — | — |
| 0 | 4 | 0 or 1/3 | 534 | — | — | 38 |
| 2 | 0 | 0 | 96 | — | 476 | — |
| 2 | 0 | 1/3 | 192 | — | 380 | — |
| 2 | 1 | 0 | 96 | — | — | 476 |
| 2 | 1 | 1/3 | 192 | — | 380 | — |
| 2 | 2 or 4 | 0 | 96 | — | — | 476 |
| 2 | 2 or 4 | 1/3 | 192 | — | — | 380 |

The first line summarizes four separately enumerated radii. See [first results](results.json) and [sensitivity checks](sensitivity.json) for all ten regimes and both tolerances. Adaptive depth equals the fixed minimum wherever a universal decision exists in these cases. This is a negative result for worst-case adaptivity in this menu. It makes no statement about average burden.

The historical low signatures alone certify exact zero for 534 of 572 when current low measurements are exact. For the other 38, they admit false zero claims even with no measurement noise. Trusted extra evidence is useful. When the original radius grows to two and the extra radius is one, **exact cancellation is no longer universally decidable for 476 signatures. With a tolerated error of 1/3, every signature admits a reliable decision, and at most two extra readings are needed.** In 96 of the 192 already-safe cases at radius two, even the signed cell vector is ambiguous. Full recovery of the law is unnecessary for this guarantee.

### The small-radius finding has a mundane explanation

The first experiment found no change when low radii increased from zero to one. For six draws, t,u and tu sums are even. The squared s sums have step three. Once s² is fixed, the number of magnitude-one atoms is fixed, which determines the parity of s,st,su sums. Therefore a change of at most one in all seven actual sums forces exact equality at the indicated reference numbers. The follow-up changes the radius and explicitly checks this by direct comparisons. The robustness belongs to this finite discrete domain. It is not generic resilience.

### Concrete failure and a bounded success

For exact low moments compare six draws with t=u=−1 throughout:

| Law, listed by s values | Sum s | Sum s² | d | Worst error B |
|---|---:|---:|---|---:|
| −2,−1,−1,1,1,2 | 0 | 12 | (0,0,0,0) | 0 |
| −1,−1,−1,−1,2,2 | 0 | 12 | (−4,4,0,0) | 4/3 |

All seven low sums coincide. With extra radius four both can report −4 on every extra query, as checked from the original atoms. With radius three a suitable question separates them. A decision-maker cannot establish the precise reason for the changed law from this one observation.

At low radius two and extra radius one, opposite exact-zero decisions can share a transcript. For example s values −1,−1,−1,−1,1,1 instead of −1,−1,−1,1,1,1, with t=u=−1. Their errors are 1/3 and zero. Both can preserve the historical seven reports under radius two and return −1 on every extra check under radius one. For a tolerance of 1/3 this pair is no longer an obstacle. Exhaustion over every candidate pair, rather than that one example, establishes the table.

At low and extra radius two, there is also a pair with errors 1/3 and 1 that shares the entire available transcript. The actual six atoms and common_extra values are preserved in the sensitivity data (key 2,2, example 2/unresolvable). This is a failure of the tolerant decision as well.

### Worst-case decision versus a particular transcript

An unresolvable historical signature need not lead to abstention on every future transcript. For example, when low and extra radii are both two, all six new readings may be zero. In this specific transcript, the maximum possible B across any of the 572 original signatures is 1/3. In 476 of those signatures a nonzero error may be hidden, but no violation of the 1/3 limit is possible. Other transcripts still admit a decision-changing ambiguity. The model should report which situation actually applies. These observations use every extra question, with no claim that this fixed transcript needs the whole menu.

### Try a current transcript

[decide.py](decide.py) takes reported sums, error radii, tolerance numerator and any available additional readings. It returns the sharp minimum and maximum error over the compatible finite cell vectors. If every vector is within the tolerance it certifies safe use. If every vector exceeds it, it reports unsafe. An empty set is a conflict. Otherwise it suggests a minimum sufficient fixed set of remaining questions, or shows two concrete laws with opposite decisions that can admit every future question. The sufficiency decision applies to a stable measurement epoch. This implementation can accept arbitrary low-moment transcripts in this finite alphabet, though the exhaustive policy counts above concern the specified unchanged-reference transcripts.

For the default example, 19 cell vectors fit the low readings, and the possible error spans 0 to 4/3. With tolerance 1/3, low radius two and extra radius one, two additional checks suffice for any valid response. The command prints their zero-based indices and the exact weights for use in those checks.

```sh
python3 -B decide.py
python3 -B decide.py --extra 0 0 --extra 1 0
```

## 4. A whole-model assumption can fail without this action failing

A six-draw search found no pair with the same seven moment sums and signed cell sums in which both have B=0 but exactly one is fully reflection symmetric. The initial program assumed a pair existed and failed with StopIteration. We retained the zero count and used a separate eight-draw construction. Take s,t,u each ±1. The uniform law on all eight triples and the uniform law on the four triples satisfying stu=1 have the same means and second moments. Represent the latter by doubling each of its four draws. Both have zero signed cell sums in the Gram context. Only the first is symmetric under s→−s with t,u fixed. A question involving stu distinguishes the laws. Every Gram weight in this study still cancels in both.

Thus the tested aim and the full assumption can separate. A suitable extra question can invalidate the assumption without requiring a different action. If a new target involving u is requested, the earlier evidence needs reconsideration. This control has eight draws and was deliberately excluded from every six-draw count.

## 5. A hidden dependency change in the seed chart

[Audit calculation and data](audit.py) · [Results](audit.json)

Return to the two finite-field matrices from [RI-CR-01](../SEED.md). The 16 candidate coordinates are grouped into seven sectors linked by six occupation groups. An anchor fixes coordinate zero to one. Use the same two mixing generators and their per-group row bases. The earlier exact replay proved that each group constrains adjacent sectors to their common relative direction in that chart. This experiment introduces a new synthetic **reporting** assumption, with no change to the donor construction. The underlying vector can be arbitrary with the anchor fixed, and all six groups initially report zero. At most one group may have reported incorrectly, in the sense that the true readings can be different from its report. Trusted checks reveal the actual current readings of an entire group. We analyze the branch where all purchased checks return zero.

If group g has been rechecked and returns zero, its equations hold. A remaining alternative is that some unverified group g was false, in which case every group except g remains an exact zero constraint. Union the compatible affine solution sets for every such alternative and for no fault. A coordinate is certified precisely when it is fixed across this union. It is fixed by the anchor and the connected prefix of checked groups. To prove necessity of a particular prefix check, take the saved normalized direction v and form a perturbation whose coefficients equal v on every sector strictly after the proposed cut and zero before it. This leaves the anchor and every other group unchanged and changes the cut's readings. Every coordinate after the cut changes since all entries in v are nonzero. The code checks each cut directly by modular arithmetic. For sufficiency, verified prefix groups propagate the original relative scale from the anchor.

| Target sector | Coordinates in donor order | Minimum trusted group rechecks on the zero branch |
|---:|---|---:|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 2–5 | 2 |
| 3 | 6–9 | 3 |
| 4 | 10–13 | 4 |
| 5 | 14 | 5 |
| 6 | 15 | 6 |

All 64 audit subsets for each generator and all 16 target coordinates agree with direct elimination over every possible faulty group. The checker uses the earlier verified exact withdrawal results and directly tests the preserved perturbations against each group. There are 422 certified targets and 1,626 ambiguity witnesses across 2,048 target/availability/generator cases. These counts match RI-CR-01 withdrawal counts because with this single-silent-fault model the set of certified coordinates on the all-zero branch is the same prefix. This is a new observation contract on the same relations. It does not assert that a lost physical symmetry can be measured or repaired at will.

An early-sector decision does not require checking downstream groups. A downstream query may be affected by a missed upstream report despite agreement in every later group. Repeated copies of a report from a common potentially faulty group do not provide the independent trusted check stipulated here. Actual audit costs may be vastly different across groups. Minimality counts group rechecks on the specified branch, not arbitrary extra measurements, data volume or the cost of reconstructing the physical seed. Nonzero rechecks require updating the compatibility set and are outside this zero-branch calculation.

## 6. Timing and applicability

The decision tests are conditional on a stable current law throughout the measurements and subsequent use. A hidden change after the final check can defeat even exact access. For instance, a six-draw law with s=−2,2,−1,1,−1,1 at constant t=u=−1 has B=0. Replace its −2 draw with +2 after monitoring finishes. The new B=4/6 exceeds 1/3, while the historical and checked transcripts are unchanged. A known one-replacement bound would allow at most a 4/6 increase by the triangle inequality. Without a bound on future change, no observational certificate guarantees the subsequent decision. This is an analytic control checked by the separate program.

A learner should distinguish at least three questions: whether its earlier assumption still holds, whether its present information warrants a particular answer to a given accuracy, and whether it has a justified stability contract until that answer is used. This motivates a model-independent test of reliable self-correction. Before a consequential decision, quantify feasible alternatives and ask for evidence only where those alternatives affect the answer. Honor the declared bounds and their provenance. The capacity to revise must include recognizing when the available evidence cannot settle the matter. This is relevant to Logos and adaptability as operational research aims. No conclusion about Agape, theology or cognition is drawn from these arithmetic tests.

## Replay

Python 3.12 standard library only. The two donor-derived row bases are consumed from the checked-in RI-CR-01 evidence; no external fetch or model execution is needed.

~~~sh
set -eu
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 -B monitor.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 -B monitor.py --sensitivity > "$out/sensitivity.json"
cmp sensitivity.json "$out/sensitivity.json"
python3 -B audit.py > "$out/audit.json"
cmp audit.json "$out/audit.json"
python3 -B check.py
python3 -B decide.py --test
~~~

The program stores signed sums before dividing by six and records a complete overlapping transcript for each impossible regime and tolerance. The direct checker validates those against the raw atoms and all recorded count tables. The added zero-transcript counts refine the same experiments. Both calculations are same-author work. The earlier finite field chart is an assumption, with independent scientific review still open. No new Lean theorem was needed. No donor edits, CI dispatch, LAB-0, L1 gate change, model or architecture selection.

**Next minimal question.** Can a learner choose whether to acquire a more accurate reading, accept a weaker but useful conclusion, or abstain, taking the actual consequences of a wrong decision and verification burden into account? Any such comparison must declare what access and costs are available and who bears those costs. The present menu has equal costs and no real-world loss estimates.
