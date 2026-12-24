# RI-WD-13 · What must an observer remember before sharing a comparison?

20 December 2026 · Exploratory L1 mathematics · [#28](https://github.com/etblink/relational-intelligence/issues/28) · [Plan](https://github.com/etblink/relational-intelligence/commit/78ec1c3b74b736546574e97ad9f922b50e95e75a) · [Primary calculation](https://github.com/etblink/relational-intelligence/commit/54a7862269c76cb73aa6f805c4f18a89e01dfd04)

**A memory sufficient for every combination of individual readings can fail on one comparison.** To decide whether a proposed report will settle a protected fact, first specify which reports might become available. In the four-switch example, one new comparison increases the exact minimum from 18 to 26 states. Both fit in five bits with different shared tables. A larger set of distinctions need not require a longer fixed-width code.

## A pair of histories that forces the change

Four binary switches are called A, B, C and D. In both histories the observer knows A equals B. In the first they also know C is zero. In the second they instead know D is zero. All assignments consistent with those facts remain possible.

| Further reports | First history | Second history |
|---|---|---|
| Any subset of individual B, C, D readings | A determined exactly when B is included | Same |
| Whether B equals C, by itself | A determined | A still open |
| Whether B equals D, by itself | A still open | A determined |

In the first history agreement with C means B and A are zero. Disagreement means they are one. In the second history either comparison answer for B and C accommodates both values of A. Storing the entire table of individual-reading decisions loses this distinction. Once it is lost, recoding that table alone cannot recover it.

There is an earlier failure too. Compare A = B XOR C with A = B XOR D, with no other constraints. Each individual reading leaves A open in both histories. Reading B and C together settles A only in the first. This transfers the joint-change question in [RI-WD-08](../revision_memory/README.md) to the observer in [RI-WD-12](../selective_restraint/README.md). The two studies have different fixtures.

## Exact claim and scope

A history is summarized initially by its nonempty set H of possible worlds. Require H to be an affine subspace over the two-element field and A to be undetermined. This means the history consists of consistent binary linear equations with their answers. Let a be the row that reads A. Let U be all rows whose value is constant on H. Assume the observer uses all logical consequences. Reports are truthful linear readings, including comparisons up to a known inversion of the answer. We evaluate externally specified report sets without information from timing, selection or refusal. This is a test of whether both A values remain possible. It does not bound changes in probability.

For a report set Q write V for its row span. The observer can determine A after these reports exactly when

    a belongs to U + V   equivalently   (a + U) intersects V.

Indeed, write H as a translate of a direction space L. For any feasible answers the remaining directions are the vectors in L killed by every row of Q. Their annihilator is U + V by finite-dimensional linear algebra. If a is outside that sum, one remaining direction flips A while preserving every report. Translating any compatible world by that direction gives a witness of ambiguity. If a is inside, a linear combination of known answers gives A. Thus the determination flag is independent of which feasible answers arrive. This applies the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) with an explicit binary derivation.

**Minimality.** For a fixed menu of allowable report sets, encode H by the vector of determination flags, one per set. Equal vectors give identical answers to every allowed test. Unequal vectors have a separating test, so an exact deterministic summary cannot give them the same code. The number of different vectors is therefore necessary and sufficient, assuming shared decoding tables. For a menu closed under union, after receiving P the new answer at Q is the old answer at P union Q. A determined target is absorbing. Counts below concern initially open histories only. A streaming implementation can stop on determination or add a terminal indicator.

For the full parity menu, single rows that determine A are precisely a + U, since a is initially outside U. This set recovers U by translating back. Every subspace U avoiding a can occur by choosing its annihilator as H. Project along a onto the other three coordinates. A k-dimensional U avoiding a is a graph of a linear map on a k-dimensional projected subspace. There are respectively 1, 7, 7, 1 such projected subspaces for k from 0 to 3, with 1, 2, 4, 8 maps each. This gives 1 + 14 + 28 + 8 = 51 states as predicted.

**Geometry.** Use the fraction of allowed report sets on which flags disagree. This is Hamming distance divided by the menu size, a metric on the distinct profiles. It is a pseudometric on histories. Under the eight raw subsets, the XOR example differs on BC and BD, giving distance 2/8. The comparison example has distance zero under that menu and positive distance once B versus C becomes available. The weights are a declared convention. Other weights, tasks or menus can change the geometry. No neural coordinates follow from this construction.

## Results and follow-up

The [primary enumeration](results.json) finds 307 nonempty affine supports, including 205 with A open. Two support generators agree. All 32,768 subsets of the 15 nonzero rows were checked for the same indistinguishability partition as their chosen basis. Direct grouping of worlds by answers agreed with the formula on all 205 × 67 = 13,735 support and span pairs. All 8,448 raw update checks and 9,840 raw relabeling checks passed.

| Allowed future reports | Report sets | Distinct profiles | Fixed bits | Stage |
|---|---:|---:|---:|---|
| No new readings | 1 | 1 | 0 | Planned |
| At most one individual B, C or D | 4 | 8 | 3 | Planned |
| Any subset of individual B, C, D | 8 | 18 | 5 | Planned |
| Individual readings plus B versus C | 16 | 26 | 5 | Follow-up |
| Individual readings plus all three pair comparisons | 64 | 36 | 6 | Follow-up |
| All nonzero parities of B, C, D | 128 | 36 | 6 | Planned |
| All nonzero parities including those involving A | 32,768 | 51 | 6 | Planned control |

After inspecting the primary results, a [separate calculation](followup.py) checked pairs of worlds with opposite A directly. It [confirmed](followup.json) the two additional menus and verified that also admitting the triple parity leaves the 36 classes unchanged. This is equality of memory partitions for this task. A new report can still provide information. All checks are by the same author.

**An excluded pattern.** Of 19 monotone raw profiles starting open, only the pattern where every pair suffices but no singleton does is missing. If every pair sufficed and no single reading did, the known space U would have to contain a+B+C, a+B+D and a+C+D (letters denote rows). Their binary sum is a, contradicting initial uncertainty. This exclusion depends on the binary affine assumptions.

**Other boundaries.** With A = B AND C, learning B = 0 settles A while B = 1 leaves A open. A single answer-independent flag then fails. Even within the affine model, A = B and A different from B with otherwise identical constraints can have the same full profile and yield opposite values after B is learned. The summary cannot reconstruct actual answers, predict their probabilities, optimize inquiry cost or decide who may ask. When future reports are unspecified, preserve the original evidence subject to retention rules.

## Why the video matters

[Juan Beltrán, 4:32](https://www.youtube.com/watch?v=Xfyh5zGKlec&t=272s) emphasizes equal immediate predictions with different futures. [Shalizi and Crutchfield](https://arxiv.org/abs/cond-mat/9907176) group histories by predictive distributions over futures. Here the equivalence relation uses future determination tests. [Shai et al.](https://arxiv.org/abs/2405.15943) and [Balcells et al.](https://arxiv.org/abs/2609.17376) study learned belief representations in controlled processes. Our profiles describe a specified decision problem. No result here establishes a fractal, Bayesian posterior, unique neural embedding, spontaneous restraint, physical mechanism or qualified architecture.

Keep [RI-LM-002](https://github.com/etblink/relational-intelligence/pull/163) unchanged. It observes choices and explanations. A later transfer test could compare the two histories above under matched wording, reverse the comparison, invert the known bit and include irrelevant changes. Predefine its scoring separately. No reason to infer internal geometry from behavioral success alone.

## Replay

Python 3.12.16, standard library, assertions enabled. Run from this directory. Both outputs were reproduced byte for byte. No live model, private log, LAB-0 execution or change of gate.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 followup.py > "$out/followup.json"
cmp followup.json "$out/followup.json"
~~~
