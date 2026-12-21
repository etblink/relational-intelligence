# RI-ME-05 · Which shared failures can a learner discover?

21 December 2026 · Exploratory L1 · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/1569fb0da678931bf6428685a1da5d2f7fb358b4) · [Results](results.json) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

**Two explanations can each make a teacher identifiable when considered alone, yet make opposite teachers fit the same evidence when considered together.** We found nine such cases. One extra measurement on three reports resolves each case under the specified calibration model. This matters when learning from a skilled person. Before attributing a pattern to their priorities, ask whether the way their decisions were recorded could have produced that pattern.

## The same six answers, two teachers

In [RI-ME-04](../self_correction/README.md), T values effort and contributor burden. X values effort and the larger of contributor burden and reviewer delay. Both permit the same 486 earlier answers. They take opposite positions on each of six diagnostic choices between checks B and C. We retain the other 99 rivals and all ties.

| Explanation | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| T would choose | C | C | C | B | C | C |
| X would choose | B | B | B | C | B | B |
| Recorded | B | B | B | B | C | C |

Suppose there are four hidden recording causes. Each entry below lists all the reports a cause can corrupt. Each report depends on two causes. The learner receives no names or group assignments.

| Possible layout | Cause 1 | Cause 2 | Cause 3 | Cause 4 | Explanation of the record |
|---|---|---|---|---|---|
| A | 012 | 134 | 035 | 245 | T with 012 reversed |
| B | 013 | 124 | 025 | 345 | X with 345 reversed |

In both layouts the pairs 04, 15 and 23 share nothing. Every other pair shares exactly one cause. Any two causes within a layout cover only five reports. A cause from A and one from B can cover all six. The record above is a concrete collision. Both layouts separately distinguish either teacher against **every** rival under the one-fault rule.

The learner can ask about 012. Do all three share one cause? Only A says yes. The procedure searches all triples. It receives no hint to look at these three.

## What was measured

Fix a binary matrix D with one row per report and one column per possible recording fault. Every row has exactly two ones. A fault may alter any subset of the reports in its column. The earlier 486 records retain separate causes. At most one cause can fail in a history. This concerns the recording process, separate from the risks of B and C inside a demonstration.

Assume access to an ideal, reliable calibration of the same dependencies. Each cause contributes an independent fair sign to each of its reports, producing Y = Dz. The initial measurement is the exact matrix G of second moments. Because the signs are centered with variance one, G = DDᵀ. Its entries count shared causes. A positive off-diagonal entry discovers a shared dependency under these premises. The learner cannot infer this calibration model from the six choices themselves.

For distinct i, j, k, let t count causes common to all three. The extra measurement is

$$
E[Y_i^2 Y_j Y_k] = G_{ii}G_{jk}+2G_{ij}G_{ik}-2t.
$$

Expanding the product, terms with an odd occurrence vanish. The three pairings count a cause occurring four times three times over. A sign has fourth moment one, so subtract two for each such cause. All third moments vanish. In the example, the extra measurement for 012 is **2 in A and 4 in B**. This uses a new expectation of a product. Recombining the old pairwise numbers cannot supply it.

**Negative control.** With independent standard Gaussian inputs the fourth moment is three, so the correction vanishes. In fact the characteristic function of Y at u is exp(−uᵀGu/2). Equal G then gives the same entire output distribution. Even unlimited passive calibration of that kind cannot separate A and B. The one-fault mechanism remains tied to individual columns.

## Exhaustive results

We enumerated 29,388 layouts on six labeled rows, ignoring column names and unused columns. Repeated columns are retained. No count of causes or constraint that the causes separate into intake and format types is supplied. A measurement class consists of all layouts with the same G.

| Evidence after measuring G | Classes | Further task |
|---|---:|---|
| Both teachers distinguishable from all rivals even across layouts | 14,665 | None |
| No compatible layout gives the guarantee | 12,010 | None to reject the guarantee |
| Guarantee depends on which layout holds | 534 | Resolve the relevant ambiguity |
| All layouts pass separately but explanations collide across layouts | 9 | Separate the explanations |
| Total | 27,218 | |

A failed guarantee means that **some** history has competing explanations. A particular observed history can still be decisive. The question here is whether the design guarantees identification before seeing a history.

Of 2,150 ambiguous classes, 1,607 need no extra question for this decision. Of the remaining 543, 533 need one and 10 need two in the worst case. A fixed pair chosen after G suffices even for those ten. Full reconstruction requires extra information in all 2,150 ambiguous classes. These are counts over finite possibilities, with no probability assigned to them.

Knowing the layout certifies 15,883 layouts. Pooling possible explanations at G alone certifies 15,313. The extra questions recover the remaining 570. Treating all reports as separately fallible would certify every layout, including 13,505 that fail even with the layout known. The [actual RI-ME-04 repair](../self_correction/format.json) is uniquely recovered from G, including its two separate singleton causes on row 5. It needs no extra question.

## What connects to the Hypothesis of Everything?

In “Which distinctions survive?” in [Kotler's manuscript](https://zenodo.org/records/25173180), the [earlier RI example](https://github.com/etblink/relational-intelligence/blob/f10160dc7789d305d09295f1cc91be65e4f82a5e/research/relational_gram/EVIDENCE.md#four-types-on-six-reports) compares a triangle of pairwise overlaps with a single common cause and three private causes. We embedded those three rows as 012 and gave 345 two common causes. In the triangle layout at least three faults are needed to cover all six rows. With the common cause, two suffice. The triangle passes the full teacher test, the other layout fails. The unused column of the manuscript's triangle drops out here.

The nine cases give a stronger caution. Even fixing the number of active causes at four and every column size at three leaves an ambiguity. Let J be the four-by-four all-ones matrix. Because J² = 4J, the matrix U = J/2 − I is orthogonal. Multiplying any binary row of weight two by U complements its bits. Thus DU represents layout B up to column permutation when D represents A. The Gram matrix stays fixed. The family of allowed **individual faults** changes. The algorithm verifies this complement relation in all nine cases.

This gives a precise test for Incidence Before Identity. Discarding cause names preserves every decision here. Discarding the distinction between all orthogonally equivalent descriptions can erase which interventions are possible. A proposed invariant must preserve the distinctions the intended question needs.

The manuscript uses Clifford relations to recover incident planes from a normalized tensor built from products of expectations. Our fourth moment supplies additional information under a different distributional premise. The two measurements have different meanings. [RI-LEAN-05](https://github.com/etblink/relational-intelligence/blob/0c40d516e75d23d5a48bdfb958149cab4cd125ea/research/formal/RI_LEAN_05_RECEIPT.md) recovers a Gram matrix under its rank-three response hypotheses. It makes no claim that the Gram matrix identifies individual latent causes. This study provides no physical evidence for Hopf persistence, a preferred spatial frame, or the Hypothesis of Everything.

## Why the tests work

**Separation.** For a teacher and rival, each strict disagreement must be covered by one of the two explanations' possible faults. Conversely, coverage suffices. Choose a permitted answer for the unaffected party at each disagreement, and a mutually permitted answer everywhere else. Each earlier strict disagreement consumes one fault. Only 12 of 200 ordered comparisons have fewer than three earlier disagreements. Pool all single-cause supports across compatible layouts before testing coverage. Each explanation may use its own compatible layout. This applies the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) to the joint observation of calibration and answers.

**Reconstruction.** Fix a row i. Rows sharing both its causes form a block. Rows sharing just one split into at most two groups. Two such neighbors share the same cause with i exactly when their triple count with i is positive. Attach the block to each group, filling any vacant slots with the block alone. This recovers the two incident supports, including possible multiplicity. Take the maximum multiplicity of each support seen at any row. Every nonempty support is recovered at one of its members. This argument works for any number of rows of degree two.

**Question selection.** At each step stop if all layouts fail separately or if the pooled guarantee holds. For reconstruction stop only at a single layout. Otherwise try each separating triple, partition by answer, take one plus the largest remaining depth, then minimize over questions. Distinct answers for t and the measured moment correspond one-to-one at fixed G. Only this menu and unit cost per exact moment are covered.

## Replay

Run from this directory with Python 3.10 or later. [Discovery](discover.py) grows rows. [The separate check](check.py) finishes columns incident to each incomplete row, counts labeled assignments by inclusion-exclusion, rebuilds supports from measurements, and compares all 64 diagnostic transcripts using archived distances and freshly calculated preferences. It checks the worst-case bounds with fixed question sets. Both implementations are by the same author.

~~~sh
set -eu
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B discover.py > "$out"
cmp results.json "$out"
python3 -B check.py
~~~

In the JSON, integer masks use bit i for row i. Answer +1 means B and −1 means C. Pair and triple arrays follow lexicographic order starting at zero. The histogram records layout count per class, number individually safe, pooled status, two query depths and class count. All nine cross-layout transcripts are included. Exact sign averages are checked on the five named witnesses, including reversed column order. Full enumeration uses the derived moment formula.

**Next question.** If the available calibration is Gaussian, can a controlled change to one source reveal the distinction, and what access to that source would the intervention itself presume? No architecture, model experiment, independent qualification or gate change follows from this calculation.
