# Evidence and arguments

**13 December 2026 · provisional L1** · [Overview](README.md) · [Initial plan](PLAN.md) · [Starting point](https://github.com/etblink/relational-intelligence/tree/f10160dc7789d305d09295f1cc91be65e4f82a5e/research/relational_gram) · [F5 observation criterion](../../specifications/STRUCTURAL_COUNTERFACTUALS.md)

## Timing and assumptions

Each labelled report has one author and one primary source. Each assignment is a pair of partitions. Reports remain addressable by ID. The identity names carry no other information. We test complete, truthful observations. Each reviewer independently accepts if some nonempty group of at most four reports has a permitted pattern of equalities, invariant under reordering the group and renaming the identities on either axis. This supplies monotonicity under adding reports and a bound on witness size. We supply neither a threshold of three nor a link between reviewers.

1. Learn from all 225 four-report panels, with one answer per reviewer on each. These are 675 shared labels, equivalent to 33 panel patterns up to report permutation. Smaller teaching queries cost one binary reply each.
2. Using only those lessons and early replies, construct a public encoder for all compatible rules. Read the equality data for each five-report panel. Save one fixed-length message for it. The future request cannot influence this message.
3. Supply the remaining rule information, the reviewer and surviving IDs to the decoder. **The message is its only information about that panel.** Counting early questions measures what is needed before storage. It does not waive the cost of learning any remaining rules before answering.
4. Separately stress the stored information with a new report. Treat ambiguity as uncertainty. All scores weight each labelled partition pair and question once. They are exhaustive counts, with no sampling or real-world frequency interpretation.

Shared rules, the indexing scheme and dictionaries are outside the per-panel budget. They can be generated from the public task and the available replies. We measure the number of distinct messages and the ceiling of its base-two logarithm. Python object sizes, code, temporary working memory, computation time, physical storage, original identities and full provenance are outside the bound.

## What the lessons identify

The [teacher](teacher.py) uses explicit sets of identities. P accepts three distinct authors, Q accepts three distinct sources, R requires both on a common triple. These names are opaque to the [learner](infer.py). It canonicalizes each small pattern under simultaneous permutations and excludes it for a reviewer if any rejecting four-report panel contains it. All patterns of size one and two were excluded. The remaining choices are as follows.

| Probe ID | Reviewer | Distinct authors in triple | Distinct sources in triple |
|---|---|---:|---:|
| 0 | P | 3 | 1 |
| 1 | P | 3 | 2 |
| 2 | P | 3 | 3 |
| 3 | Q | 1 | 3 |
| 4 | Q | 2 | 3 |
| 5 | Q | 3 | 3 |
| 6 | R | 3 | 3 |

For these seven cases the two counts specify the entire pattern up to renaming. No other pattern survives. For a direct check, appending a copy of one member of a rejected triple cannot create a qualifying group under the teacher. Every accepted triple forces all its four-report extensions to pass.

**All seven bits are independent under the supplied language.** Choose any subset of the seven and retain every approved four-report pattern as a witness. This fits all lessons. Rejecting one extra triple, even when all its extensions pass, is therefore legal. On any group of at least four reports the answer is already determined by the four-report lessons. Any successful witness extends to an approved four within that group. Consequently there are exactly 128 different sets of response functions. Even with adaptive teaching questions, omitting one unknown bit leaves a pair of indistinguishable rules with opposite answers. All seven actual replies were positive.

With a supplied witness bound of three, only the all-positive table fits. A duplicated member of a target triple gives a four-panel where either copy can complete the same pattern and other candidate witnesses repeat an identity on a required axis. With a bound of five, an extra approval for five identical reports changes a prediction without affecting any lesson or small probe. Larger-panel performance is conditional on the witness assumption.

[Teacher output](teacher.txt) · [Lessons](lessons.csv) · [Probes](probes.csv) · [Replies](replies.csv) · [128 alternatives](rules.csv) · [Inference output](infer.txt). The [transfer check](transfer.py) used the learned table to answer for all six-report panels and all their five-report subpanels. All 865,389 individual decisions agreed with direct evaluation, including 612,349 approvals. These are larger applications of the supplied composition rule. [Output](transfer.txt).

## Minimum memory for a specified future

Two panels can share a message exactly when their answers coincide for every permitted later reviewer, rule and survivor set. If an answer differs, the decoder would receive identical inputs for opposite outcomes. Conversely, assign an index to each distinct vector of future answers. This attains the lower bound.

A compact way to construct the vector uses the fifteen fixed four-report outcomes and thirty triple expressions. Each triple outcome is zero, one or the name of an unresolved probe. Keeping only a generic question mark would lose distinctions between expressions controlled by different probes. The seven bits are independent, so expressions differ exactly when some permitted later assignment separates them. At recall substitute the later answers. Smaller sets fail. The five-report set passes for a reviewer if any four passes. The [encoder](memory.py) sorts the distinct expressions into a common dictionary and retains a rank. A second calculation explicitly grouped panels by the full answer tables across all remaining rules and all 32 survivor sets. It matched [every one of the 2,187 transcripts](frontier.csv), including hypothetical negative replies. Each of seven bits can be unknown, zero or one.

### Why the record initially needs 2,069 states

Call an axis viable if it has at least three identities. There are 52 partitions of five reports. Exactly 16 are nonviable, represented by four binary labels relative to report 1. The remaining 36 are viable. Under the actual teacher, a viable partition can be reconstructed from its successful triples. A pair has distinct identities exactly when some such triple contains it. All nonviable partitions give the same empty set. Thus each named axis needs 37 states, and the two independent axes need $37^2=1{,}369$. The common-triple rule follows by intersecting the two sets of triples.

Before any extra replies the actual rules are among the possibilities, so the distinctions above are necessary. If both axes are viable, they are fully determined. If neither is viable, no answer depends on the pattern. If only one is viable, the extra distinction is which of its successful triples are monochromatic on the weak axis. The two still unknown probes for one versus two identities can separate precisely these cases.

| Viable class sizes | Number of viable partitions | Distinct patterns of monochromatic successful triples |
|---|---:|---:|
| 3, 1, 1 | 10 | 8 |
| 2, 2, 1 | 15 | 10 |
| 2, 1, 1, 1 | 10 | 14 |
| 1, 1, 1, 1, 1 | 1 | 16 |

- For 3, 1, 1 every successful triple contains both singleton reports. Any subset of the three other reports can complete a monochromatic triple, including the empty subset.
- For 2, 2, 1 the matching choices in the two pairs form a rectangle. There are three nonempty subsets on each side, plus the empty rectangle.
- For 2, 1, 1, 1 the three singletons can all match on the weak axis, giving four choices for the repeated pair. Otherwise choose the two matching singletons and a nonempty subset of the repeated pair, or take the empty pattern. This gives $4+3\cdot3+1$.
- With five singletons the weak assignment has a class of at least three. Its monochromatic triples recover that class, with the other reports forming the complement.

Each orientation gives $10\cdot8+15\cdot10+10\cdot14+16=386$ mixed cases. Hence $36^2+1+2\cdot386=2{,}069$. Affirming both probes 0 and 1 makes one mixed count drop from 386 to 36. The other is unchanged. This leaves 1,719 states. Affirming 3 and 4 as well reduces the second count to 36, giving 1,369. The other three replies concern only triples distinct on both axes and cannot change this partition on the actual positive path.

Once all rules are known, a single withdrawal requires 474 states for all reviewers and 27 for R alone. Two withdrawals already ask about every triple and require 1,369 states for all reviewers. [Counts by task](states.csv) use reviewer bits P = 1, Q = 2 and R = 4. [Execution output](memory.txt).

## Choosing questions

The first selector considered every fixed pair of probe IDs. It minimized the number of reply branches over budget, then summed the state counts across the four branches, breaking ties by index. It chose 1 and 4 without reading the actual replies. Both were positive. This required **2,069 states**, missing the 11-bit budget by 21. On the actual replies none of the seven single questions helped. Only the pairs 0 and 1 or 3 and 4 fit. A different path can miss by just one state. A negative reply to probe 0 alone leaves 2,049 states.

The [adaptive follow-up](QUESTIONS.md) was designed after seeing the failure. It used all branches of the exact transcript table. For a partial transcript $w$, stop when its cost fits 2,048 states. Otherwise try each unasked probe. For a probe with children of worst depths $d_0,d_1$ and total depths $s_0,s_1$, the resulting costs are

$$
d=1+\max(d_0,d_1),\qquad s=2^u+s_0+s_1,
$$

where $u$ bits remain unknown. For the worst-depth objective we use the smaller total as a local tie breaker, then the lower probe ID. For the total-depth objective reverse the priorities. Minimizing either primary quantity follows by induction on remaining questions. The mean uses equal weights on all 128 policies as an explicit comparison.

| Strategy | Largest early question count | Mean under equal weighting | Actual path |
|---|---:|---:|---|
| Shortest universally sufficient fixed list | 4 | 4 | 0, 1, 3, 4 |
| Minimize worst depth | 3 | 2 | 1, 3, 4 |
| Minimize total depth | 4 | 1.875 | 1, 0 |

The worst-depth procedure asks probe 1. If rejected, stop with 1,810 states. If accepted, ask 3. A rejection of 3 calls for 0. An acceptance calls for 4. The worst terminal cost is 2,029. This tree does not rely on knowing future teaching replies. For a lower bound, the [explicit check](audit.py) finds an adverse first reply for every choice of first probe such that every second probe still has an over-budget branch. For each fixed set of three there is also an over-budget assignment. The fixed set 0, 1, 3, 4 always fits.

[Search](schedule.py) · [Trees](schedules.csv) · [Output](schedule.txt). A dash in a transcript means unknown. Positions run from probe 0 on the left to 6 on the right. The [direct audit](audit.txt) decoded every terminal policy, panel and survivor set for both adaptive procedures and checked each against explicit answers. That is $128\cdot2{,}704\cdot32\cdot3=33{,}226{,}752$ individual checks per procedure. Many checks share inputs.

## What fails at the same budget?

We count unresolved answers over the 2,704 labelled partition pairs, the three reviewers and the 15 choices of withdrawing one or two reports. For each message group we take the union of possible answers on each question. Where the group disagrees, every panel in the group contributes one open answer. All comparisons here use the actual rules at recall.

| Method | States used | Unresolved after one withdrawal | Unresolved after two |
|---|---:|---:|---:|
| Full named partitions | 2,704 | 0 | 0 |
| Counts per pair | 1,293 | 14,000 | 23,800 |
| Anonymous grouping | 1,378 | 13,340 | 23,800 |
| Cache all single-withdrawal answers | 474 | 0 | 23,160 |
| Best fixed 11 literal bits | 816 | 17,212 | 27,508 |
| Best rank-coded fixed subset | 2,021 | 2,982 | 6,210 |
| Either adaptive record on the actual path | 1,719 | 0 | 0 |
| Collapse nonviable axes with the rules given | 1,369 | 0 | 0 |

The first line exceeds the budget. The literal control spends 11 bits on 11 fixed comparisons. Its best selection happens to admit just 816 distinct patterns. We therefore gave the control the same ability to index distinct outcomes as the learner.

The [literal search](controls.py) covers all 167,960 choices of 11 among 20 bits. The [compressed search](ranked.py) checks all 1,048,576 subsets. For a selection of author comparisons and a selection of source comparisons the attainable counts multiply because the two partitions are independent. Of 1,048,365 feasible subsets, 1,140 are maximal under inclusion. Checking these suffices because adding a comparison never increases uncertainty. Simultaneous report permutations and exchange of the two axes preserve total loss. The searches need 822 and 12 representatives respectively. The best compressed selection keeps 17 comparisons. One optimum omits author pair 45 and source pairs 23 and 45. This covers fixed subsets. It does not show that every alternative encoding must lose answers.

In the CSV masks the low ten bits encode author equality, the upper ten source equality. The order is 12, 13, 14, 15, 23, 24, 25, 34, 35, 45. For the [counterexamples](counterexamples.csv), bit $3i+j$ indexes lexicographic four-report subsets, then triples, with $j=0,1,2$ for P, Q and R. In one example, source labels 00112 and 01012 have the same single-withdrawal outcomes with constant authors. On reports 1, 2, 5 the latter alone gives three distinct sources.

[Controls](controls.csv) · [Raw search](subsets.csv) · [Ranked search](ranked.csv) · [Raw output](controls.txt) · [Ranked output](ranked.txt).

## Using the whole budget

[Arrival plan](ARRIVAL.md) · [Equal-capacity follow-up](SPARE.md). Keep two old reports and add a sixth report with both identities fresh. For P and Q the new question is exactly whether the two old reports differ on the corresponding axis. We score the 20 named pair questions on every panel, or 54,080 in total. R is outside this score. The new challenge was introduced after the original encoding was fixed.

| Record | States | Unresolved arrivals | Most open per panel |
|---|---:|---:|---:|
| Full named partitions | 2,704 | 0 | 0 |
| Original anonymous grouping | 1,378 | 22,200 | 20 |
| Original single-withdrawal cache | 474 | 34,040 | 20 |
| Original adaptive record on the actual replies | 1,719 | 13,100 | 20 |
| Smallest withdrawal record with all rules given | 1,369 | 16,640 | 20 |
| Redesigned after two useful replies | 2,048 | 5,868 | 7 |
| Redesigned after four useful replies | 2,048 | 5,248 | 4 |

The original codes were evaluated without adjustment. Designed refinements deliberately anticipate the new questions. Equating the smallest record with the best use of a fixed budget would obscure this distinction. A learner can always retain more when space permits.

### Lower bound for any exact withdrawal memory

Consider an encoder that must preserve all original answers under the actual teacher, possibly under additional rules too. Within a message, only an axis with fewer than three identities can vary. Represent such a partition by five binary colours with report 1 fixed to colour zero, so complementary labellings count once. Any two different partitions change at least four pair relations. A change to a subset of $r$ labels flips $r(5-r)$ pair relations.

A cell of $s$ panels with $u$ unresolved named pairs costs $su$. To bound $u$ on one varying axis, record for each report the sequence of its colour changes from a fixed panel in the cell. Two reports have a constant equality relation precisely when their sequences agree. If there are $b$ different sequences, the axis can take at most $2^{b-1}$ distinct values, since one group contains report 1. The most constant pairs occur with a largest group of size $6-b$ and all other groups singletons. Thus at least 4, 7, 9 or 10 pairs vary for respectively 2, 3–4, 5–8 or 9–16 distinct partitions on an axis.

If both axes vary, at least eight pairs are open. Together these bounds imply $su\ge8(s-1)$, with equality only for singletons or two panels differing on exactly four comparisons. For one varying axis this follows immediately from the four size ranges. Summation over at most 2,048 messages gives

$$
8(2{,}704-2{,}048)=5{,}248.
$$

A nontrivial merger also forces at least four open questions on some panel. Exact answers to **all** new questions require all 2,704 named partitions, hence 12 bits.

### Attaining the bound

The [design](arrival.py) pairs two weak partitions by flipping a single report in one column, leaving the other column fixed. Each pair of panels gives a single message with four unresolved comparisons per member. For each of the 36 possible viable columns in either orientation, pair up the 16 weak columns. That gives 576 pairs. Choose another 80 disjoint pairs among panels where both columns are weak. This yields 656 pairs and 1,392 singletons, with 2,048 messages. The [actual pairs](merges.csv) spread flips over reports. Each named pair question is open on 260 to 264 panels. Label order affects this choice of matching. The scheme does not claim equivariant tie breaking.

Four early approvals on probes 0, 1, 3 and 4 suffice. [Checking the transcript classes](capacity.csv) verifies the design is valid for all eight remaining policies. With at most three early replies on the actual path, the budget-fitting transcripts allow at most 511 disjoint pairs even if distance is ignored. The upper bound sums the integer halves of the permitted cell sizes. Since equality in the bound requires 656 pairs, four early replies are necessary for the optimum on this path. [Original scoring](arrival.csv) · [Output](arrival.txt).

### Exact price of knowing less

The [second design](spare.py) uses the full budget after only probes 0 and 1 were affirmed. All twelve budget-fitting transcripts of length two or three on the actual path give the same partition up to swapping axes. Each message must stay inside one of these 1,719 cells.

| Panels in a cell | 1 | 3 | 7 | 9 | 16 | 256 |
|---|---:|---:|---:|---:|---:|---:|
| Number of cells | 1,647 | 10 | 15 | 10 | 36 | 1 |

For each message group of size $s$ the same bounds give $su\ge10s-12$. With one varying axis this follows by the four size ranges above. With two, either both have two values and $s\le4$, or at least one has three or more values and $u\ge11$. For odd $s$ the excess over $10s-12$ is at least two, including a singleton. Each odd cell must have at least one odd group. The ten size-three cells give a stronger correction. Within each, any two panels differ on six pairs, and all three together vary on nine. These counts are checked directly. Keeping three singletons, a pair and a singleton, or one triple gives excess 6, 6 or 9 respectively. Therefore the total is at least

$$
10\cdot2{,}704 - 12\cdot2{,}048 + 2(1{,}647+15+10)+6\cdot10=5{,}868.
$$

The [explicit refinement](splits.csv) attains it with 1,702 singletons, 191 pairs and 155 groups of four. Four-member groups vary two report labels within one weak axis. At least one group of size three or more is unavoidable because the pair capacity is only 511. This forces at least seven unresolved questions on some panel. The construction attains seven. [Output](spare.txt).

A [separate readback](verify_records.py) rebuilt both codes from the recorded groups. It checked each merger against literal withdrawal answers under all compatible policies, recomputed the new questions from pair differences and checked all 834 representatives of the fixed controls. [Output](verify_records.txt). This establishes the finite comparison under the assumptions. It does not establish general learning efficiency or an optimal strategy for a different future question distribution.

## Reproduction and provenance

Internal mathematical arguments and deterministic calculations, with common authorship. The second computations use the same task definitions. The direct audit uses literal labels and explicit possible future tables in place of the expression representation. The rules are constructed for this task. No independent referee, model training, real-world deployment, CI dispatch or qualification. The [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) and the suspended HOST-0 work are unchanged.

| Stage | Plan or prior result | Source | Outputs |
|---|---|---|---|
| Lessons | [Plan](https://github.com/etblink/relational-intelligence/commit/036e07519cf0fb67fb3238fb23e1ad6961df7826) | [Teacher and learner](https://github.com/etblink/relational-intelligence/commit/6fe8e8ce02fe1a7fe89684d6a931ee5b11a52292) | [Possible rules](https://github.com/etblink/relational-intelligence/commit/ad9faa51d48d3c864ed2bd55c5413e53745eea8a), [replies](https://github.com/etblink/relational-intelligence/commit/fcd13b5dcc56b9435ebb97187736a257f042db42) |
| Initial storage | [Plan](https://github.com/etblink/relational-intelligence/commit/036e07519cf0fb67fb3238fb23e1ad6961df7826) | [Encoder](https://github.com/etblink/relational-intelligence/commit/fcd13b5dcc56b9435ebb97187736a257f042db42) | [First miss and counts](https://github.com/etblink/relational-intelligence/commit/bd135114724bf2e1f91b8a89a535d333b2f3334f) |
| Adaptive teaching | [Follow-up](https://github.com/etblink/relational-intelligence/commit/071d96ad8a73d02b2969d54ce90648ba97b682e1) | [Search](https://github.com/etblink/relational-intelligence/commit/21400b84d75807396e877dec28c5dc17c6da317e), [audit and transfer](https://github.com/etblink/relational-intelligence/commit/45995194c089b8a5c009f06a08ec43a228c1e24b) | [Trees](https://github.com/etblink/relational-intelligence/commit/d11887a681ffb2615e974a9895dc6c0f4e53702b), [checks](https://github.com/etblink/relational-intelligence/commit/b92cb0f5bce0abb44d105bf02defa107583dbe1f) |
| Fixed comparisons | [Plan](https://github.com/etblink/relational-intelligence/commit/036e07519cf0fb67fb3238fb23e1ad6961df7826), [extension](https://github.com/etblink/relational-intelligence/commit/5530eef93b5af75f72cf0f18c85ce423f9bf1ef5) | [Literal](https://github.com/etblink/relational-intelligence/commit/8fd7751f1601e05921e2282b8472a211fcdef579), [ranked](https://github.com/etblink/relational-intelligence/commit/052395703a4c2d1f0df5299ada64cbfc5336e1ed) | [Literal](https://github.com/etblink/relational-intelligence/commit/7a9fc83065cb20fb83b027db655ab454d88bafce), [ranked](https://github.com/etblink/relational-intelligence/commit/7989adaf9c8c968803cad1d95a8fc6736c6a0406) |
| New evidence | [Arrival plan](https://github.com/etblink/relational-intelligence/commit/5530eef93b5af75f72cf0f18c85ce423f9bf1ef5) | [Pair design](https://github.com/etblink/relational-intelligence/commit/7989adaf9c8c968803cad1d95a8fc6736c6a0406) | [Outcomes](https://github.com/etblink/relational-intelligence/commit/f7ff3b33bca4dfab683954ecc7e732726e907735) |
| Equal budgets | [Refinement plan](https://github.com/etblink/relational-intelligence/commit/bdec35dcd5f9ba2c47a26c9c2b8bbc468c9d8ca1) | [Refinement](https://github.com/etblink/relational-intelligence/commit/c9594a9638bd1710eb9dc904827be029075683bd), [readback](https://github.com/etblink/relational-intelligence/commit/564b9c3f69cd2064d0a8f0cfcaba399ccbbc6afc) | [Splits](https://github.com/etblink/relational-intelligence/commit/564b9c3f69cd2064d0a8f0cfcaba399ccbbc6afc), [verification](https://github.com/etblink/relational-intelligence/commit/d580c1ca613acf1f04dcfbcf56b993ec3903d343) |

From the repository root, run the following Bash commands with GNU timeout and standard-library CPython 3.12.16. Each invocation is limited to 256 MiB of address space and 30 seconds. The documented replay starts from only the eleven Python files. All eleven text outputs and fifteen CSV files matched byte for byte.

```bash
set -e
orig="$PWD/research/future_memory"
tmp=$(mktemp -d)
cp "$orig"/*.py "$tmp/"
cd "$tmp"
for module in teacher infer respond memory schedule audit transfer controls ranked arrival spare verify_records; do
  if [ "$module" = respond ]; then
    (ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c \
      'import sys; sys.path.insert(0,"."); import teacher; teacher.respond()')
  else
    (ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c \
      'import sys,importlib; sys.path.insert(0,"."); importlib.import_module(sys.argv[1]).run()' \
      "$module") > "$module.txt"
  fi
done
for out in *.txt *.csv; do cmp "$out" "$orig/$out"; printf 'matched %s\n' "$out"; done
for out in "$orig"/*.txt "$orig"/*.csv; do test -f "$(basename "$out")"; done
```

See the [study overview](README.md#research-decision) for limits and the next question.
