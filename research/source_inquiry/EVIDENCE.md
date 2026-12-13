# Evidence for investigating the source assumption

[Study](README.md) · [Previous experiment](https://github.com/etblink/relational-intelligence/tree/e31458ae85c85b040bda9da62407c42d32b75a80/research/linked_projects) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

## Sequence and scope

| Question | Plan before that stage | Implementation and outcomes |
|---|---|---|
| Can an inquiry undermine H1 or decide the target? | [Initial plan](https://github.com/etblink/relational-intelligence/commit/ad5ec0b0f5c80cf478f1d5b6e4b1e03be82bd34b) | [Alternatives](https://github.com/etblink/relational-intelligence/commit/08edb8c81798ac2f66da7cd9e222fddb1f1881c9) · [Limits and planner](https://github.com/etblink/relational-intelligence/commit/19fe0a543fdf278d823f95847c8bc7ed02cc60ae) · [Results and audit](https://github.com/etblink/relational-intelligence/commit/2eaebe0330c454d3dccd00db3984f48f46de8e51) · [Audit result](https://github.com/etblink/relational-intelligence/commit/c7c3aa4170ce5475d6ea762a9d562cf365de5924) |
| What if the learner can inspect only ordinary decisions? | [Observation plan](https://github.com/etblink/relational-intelligence/commit/c7c3aa4170ce5475d6ea762a9d562cf365de5924) | [Inquiry](https://github.com/etblink/relational-intelligence/commit/8ca826e7cea112f0d2709beb49a8d3ca327870ca) · [Costs](https://github.com/etblink/relational-intelligence/commit/96381cdaf6589e1f50e2e88a5c22c499de3b009b) |
| How much positive evidence could force a reversal? | [Reversal plan](https://github.com/etblink/relational-intelligence/commit/96381cdaf6589e1f50e2e88a5c22c499de3b009b) | [Search](https://github.com/etblink/relational-intelligence/commit/fc7f848fa8d263c04bf9106f504928fe708ad35e) · [Results](https://github.com/etblink/relational-intelligence/commit/4be7e1e394dde71c0b56843ba8b582ae83124c2b) · [Second route](https://github.com/etblink/relational-intelligence/commit/02bcb2cfb00b8ed6f8a80ea1f8ce14eb61c5b567) · [Check result](https://github.com/etblink/relational-intelligence/commit/c2da641a3d7f2cb9552f29b6d257ccebff8f60b4) |
| Can the learner find the answer without seeing the new reports in advance? | [Sequence plan](https://github.com/etblink/relational-intelligence/commit/4be7e1e394dde71c0b56843ba8b582ae83124c2b) | [Policies](https://github.com/etblink/relational-intelligence/commit/c2da641a3d7f2cb9552f29b6d257ccebff8f60b4) · [Outcomes and second optimization](https://github.com/etblink/relational-intelligence/commit/f03e1b968e6a6791dcabc2e0f684ce121c447dbb) · [Check and witnesses](https://github.com/etblink/relational-intelligence/commit/a68f29e47ca07d70442bae00842ac714c6c17b98) · [Example counts](https://github.com/etblink/relational-intelligence/commit/5155b623a91a4ec1b03d9736e1f3ddf05daa7cd7) |

These are exploratory, same-author calculations. Later questions and examples were motivated by earlier outcomes. The original hypothesis, rival, allowed operations and comparison objectives were supplied. The solver computes predictions and chooses questions. This is a bounded application of the [F5 observation criterion](../../specifications/STRUCTURAL_COUNTERFACTUALS.md) within a mathematical example. No formal L3 evaluation, gate change or permission to change a deployed system follows.

## Fixed problem

For an $h$ by $w$ table, bit $iw+j$ is row $i$, column $j$. One means A and zero means S. The small codes are decimal. Four-by-four labels after m are hexadecimal. The visible target clears bit zero as a placeholder. A possible source comes from the prior recorded panel `m3560`. At most one reviewer's visible entries are reversed and at most one visible bit is copied incorrectly. Enumerate all 80 settings and both possible values at 00. The [earlier numbering](../linked_projects/EVIDENCE.md#what-the-source-permits) gives indices 0 through 159.

A family consists of the [128 historical projects](../decision_inquiry/archive.csv) and one or two possible source tables. A later project can select ordered rows and columns independently, allowing repetitions, from one family member. Historical-only cases are already represented because including an unused source cannot restrict possibilities. H1 allows one extra parent, H2 allows up to two. A project requiring more than one historical or extra table within its own map is excluded.

Take every complete three-by-three B and every visible four-by-four Y. Keep a visible input if H1 permits just one target answer and H2 permits both. [Reconstruction](families.py) recovers all 834,120 inputs from the previous comparison. It represents B and **both** candidate completions of Y by their distinct profiles up to reordering and repetition. No actual target bit enters the choice of action. We compare the possible conclusions under H1 and H2 while holding the observed inputs fixed. Evidence against H1 invalidates that restriction under our other assumptions. It cannot establish that H2 is exhaustive.

## Reliable capability questions

A question specifies a three-by-three table and asks whether the fixed family can generate it. The reply is reliable in both directions. A no therefore carries more information than failure to see a project. The archive allows 248 of the 512 tables regardless of the extra parents. The other 264 reduce to [twelve questions](questions.csv) up to profile reordering. There are 40 distinct reply vectors from one parent, and 292 from up to two. A pair's replies are the bitwise union of its members' replies.

For each visible input the learner forms three sets of complete reply vectors.

- $H$ contains those possible under H1.
- $O$ contains those possible under H2 with the original answer.
- $R$ contains those possible under H2 with the opposite answer.

These sets can overlap. Initially $H\subseteq O$. Intersect all three with the vectors matching each reply. If $O$ and $R$ both become empty, the observation is incompatible with the model. On compatible inputs, H1 is refuted when $H$ becomes empty. Keep the answer only when $R$ is empty, reverse only when $O$ is empty and otherwise abstain. A surviving H1 explanation cannot justify the opposite answer.

The 834,120 inputs give 1,124 different triples of sets. Count one case per **labelled visible input and feasible complete reply vector**, including both labels within a case if possible. The comparison has 61,738,920 such cases. This weighting is a design choice. The number of parent pairs producing a reply vector has no effect on its weight.

### What different questions buy

[Planner](inquiry.py) · [All scores](scores.csv) · [Examples and ties](inquiry.txt)

| Question strategy | H1 refuted | Target decided |
|---|---:|---:|
| First two patterns in canonical order | 18,222,696 | 13,961,052 |
| Best single question for refutation | 29,217,348 | 14,595,120 |
| Best single question for decision | 17,753,796 | 27,013,356 |
| Best fixed pair for refutation | 41,918,724 | 21,470,796 |
| Best adaptive pair for refutation | 44,642,268 | 27,031,356 |
| Best fixed pair for decision | 28,879,776 | 37,259,820 |
| Best adaptive pair for decision | 36,897,372 | 37,683,504 |

Each policy is selected for its visible input. For one objective maximize its count, breaking ties by the other count and then by increasing question IDs. For a given first question, the two branches have separate second choices and their scores add. Optimize each branch, then compare all twelve openings. A strict tradeoff after the secondary tie break proves that no single policy attains both maxima. That occurred on 569,520 inputs for one question, 729,252 for two fixed questions and 501,336 for two adaptive questions. Adapting strictly improved the refutation optimum on 230,148 inputs and the decision optimum on 111,564.

[Second calculation](audit.py) generates labelled targets by direct maps, reconstructs possible providers from each target, and partitions reply vectors by each pair of replies. It compares every legal two-question tree, with twelve choices of opening and eleven choices after either reply, giving 1,452 ordered trees per distinct problem. It matches all outcome columns and counts of objective disagreements. [Result](audit.txt).

### Four outcomes from two questions

B = 95 and target `m336c` give A under H1. There are 60 feasible complete reply vectors. The best single challenge asks question 9, exposing 34 conflicts and settling zero answers. Question 10 exposes 31 conflicts and settles 29 answers. The best adaptive policy for both objectives starts with question 11. A slash separates reviewer rows.

| First reply to ASS/SAS/SSS | Next question | Second reply | H1 | Target under H2 | Vectors |
|---|---|---|---|---|---:|
| No | ASS/SAS/SSA | No | Fits | A | 10 |
| No | ASS/SAS/SSA | Yes | Refuted | Open | 16 |
| Yes | AAA/ASS/SAS | No | Refuted | S | 3 |
| Yes | AAA/ASS/SAS | Yes | Refuted | A | 31 |

All branches are realizable. [Direct examples](witness.txt) include parent pairs 7 and 9 for reversal, 0 and 32 for retention after refutation, and two different pairs with opposite labels for the unresolved branch. A fixed pair optimized for the decision settles at most 38 cases, compared with 44 here.

### When even all twelve checks fail

[Information limits](limits.csv) · [Vector counts](families.txt) · [Witness construction](witness.py)

| Access | H1 status | Keep | Reverse | Undecided |
|---|---|---:|---:|---:|
| None | Fits | 0 | 0 | 61,738,920 |
| All possible positives only | Fits | 0 | 0 | 3,690,936 |
| All possible positives only | Refuted | 16,169,436 | 548,676 | 41,329,872 |
| All twelve yes/no replies | Fits | 3,071,880 | 0 | 98,388 |
| All twelve yes/no replies | Refuted | 45,349,344 | 2,730,528 | 10,488,780 |

For the positive comparison, give all the examples that happen to be possible but allow no inference from absence. A candidate vector must contain the positive set. This deliberately optimistic bound does not guarantee that a finite sample will contain those examples.

Every original input has some full vector permitting both target answers. On 92,340 inputs a vector actually permits an H1 explanation and an opposite H2 answer. For B = 95 and `m0262`, single parent 74 permits S. Parents 74 and 78 together permit A. Both give precisely the yes set {1, 3, 6, 8, 9, 11}, vector 2890. Thus no adaptive ordering of these checks can distinguish these worlds.

The [earlier three-project example](../linked_projects/README.md) has a stronger obstruction. The S completion of `m0036` generates its A completion by selecting columns 1, 1, 2, 3 in that order. Any family permitting S also permits A. Even complete knowledge of the family cannot force a reversal to S from the previous A prediction unless the project generation rule or available map information changes.

## Ordinary observations on one new project

Remove the capability checks. The learner may inspect individual entries of a fixed accurate three-by-three C. Count each visible input and labelled C once, 427,069,440 cases. This is a different access model and denominator from the reply-vector comparison.

Let $M(T)$ be the possible extra parents that can produce project $T$, including every parent if $T$ is historical. Denote the old target completion by $Y_o$ and the opposite by $Y_r$. By construction $M(B)$ and $M(Y_o)$ intersect, whereas $M(B)$ and $M(Y_r)$ are disjoint.

- H1 fits after observing C exactly when $M(C)$ meets $M(B)\cap M(Y_o)$.
- The old answer always remains possible under H2. One parent can explain B with $Y_o$, leaving a second available for C. Every three-by-three C is possible from some parent or historical project.
- Under H2 the competing answer survives exactly when $M(C)$ meets $M(B)\cup M(Y_r)$. The two disjoint requirements of B and $Y_r$ consume both parent slots. C must share one of them.

Apply these tests to all completions of partially observed C. [Entry selection](observe.py) uses exact lookahead. A refutation on a partial table counts all its completions if none fits H1. Otherwise with no budget left the score is zero. With budget left, try every unobserved entry, add the two child scores with one fewer read, and maximize. The subproblems are equivalent under independent row and column permutations. For fixed sets, compare every projection, counting missing reply patterns times their numbers of completions. The [second calculation](check_observe.py) uses every labelled partial table without that reduction.

| Reads | Row order | Best fixed set | Best adaptive questions |
|---|---:|---:|---:|
| 0 through 5 | 0 | 0 | 0 |
| 6 | 0 | 698,112 | 1,731,456 |
| 7 | 1,076,544 | 2,034,720 | 7,370,784 |
| 8 | 12,531,168 | 12,531,168 | 35,029,152 |
| 9 | 53,728,272 | 53,728,272 | 53,728,272 |

[Refutations by budget](observations.csv) · [Counts](observe.txt) · [Check](check_observe.txt). On 734,760 inputs some C can challenge H1. On just 51,120 inputs some C can settle the answer. A total of 480,816 cases retain the old answer with certainty after nine reads. No case forces the opposite. No eight-read transcript permits a definite answer, as every pair of C tables differing in one cell contains a completion leaving both answers possible. A historical C always leaves H1 intact, so no decision-tree choice guarantees an informative project.

## How much positive evidence can reverse an answer?

Take any number of new accurate projects beyond B. Observing a nonhistorical project requires its pattern to occur in the family's vector. Historical observations impose no constraint. A collection of positive requirements $E$ forces a reversal exactly when some vector in $R$ contains $E$ and no vector in $O$ does. [Search](reversal.py) propagates feasibility from each vector to all its subsets and finds the smallest such $E$. Repeated observations add no requirement. These are existential evidence sizes under the stated family model, without a promise that the projects will occur.

| Minimum additional complete projects | Original inputs |
|---|---:|
| 2 | 32,724 |
| 3 | 72,720 |
| 4 | 15,768 |
| 5 | 2,808 |
| 6 | 324 |
| No positive collection suffices | 709,776 |

[Full-project counts](reversal.csv) · [Partial observations](reversal.txt). The value −1 in the first column denotes impossibility. In the second it means that a two-project proof does not exist. These counts weight each input once. The earlier 548,676 cases count every feasible complete vector that could supply sufficient positive evidence.

For partial reports, any historical completion makes the observation uninformative. The remaining observations reduce to 48 distinct sets of possible pattern IDs. Their cheapest representations have six to nine entries. Check every pair of distinct sets by intersecting the families allowing each disjunction. Repeating an identical condition is redundant. All 32,724 possible two-project reversals require all 18 entries. The reference enumerates the $3^9$ partial tables and checks the intersections separately. With three or more informative projects at least six entries are needed per project. Hence no reversal from ordinary observations in this study is possible below 18 entries.

There is a structural explanation for the two-project bound. If C and D can share one parent, B and the old answer can still use the other. The only incompatible pair of small patterns for this catalog is 0 and 10, with 18 and 6 labelled realizations respectively. [Earlier incompatibility count](../linked_projects/memory0.csv) and [patterns](questions.csv). Changing any one entry changes the number of As and breaks that pair. Each missing entry therefore leaves a completion compatible with the original answer.

## How the learner chose entries

The [selected example](README.md#a-revision-from-ordinary-decisions) is B = 10, visible target `m12de`, C = 84 and D = 239. [Parent counts and literal maps](witness.txt) verify incompatibility of C with D, C with the S completion and D with the S completion. Parents 8 and 125 generate all the observations with A.

The [policy](sequence.py) is optimized for **all** 262,144 C and D pairs at this B and visible target. It sees neither new report in advance. Its task is to recover two full-evidence conclusions, whether H1 fits and which answers H2 still permits. A third parent would always allow the original answer in this example, since B with S already uses one and C and D may each use one more. Consequently the revised A answer is conditional on the supplied upper bound.

A partial state has a set of possible final classifications, one per unseen continuation. If they all agree, stop. This is stronger than checking only whether a prediction is already definite. It permits stopping with an unresolved target when *no continuation could change that assessment*.

For an unfinished state with $u$ unknown cells the minimum total read cost across its equally weighted completions is

$$
V(s)=2^u+\min_{q}\bigl(V(s_{q,S})+V(s_{q,A})\bigr).
$$

The first read is necessary on all completions. Any correct strategy then solves both subproblems. Conversely combining their optimal strategies attains the recurrence. Settled states cost zero. Row and column permutations reduce each partial report to one of 738 classes. For a fixed order, use a state consisting of the positions already queried. Charge the number of full pairs still requiring a question after this prefix, then minimize over the next position. Any already settled state stays settled as more information arrives. This justifies the charge even for early stopping. Ties in execution use increasing cell index with C before D.

[Separate optimization](check_sequence.py) builds the full outcome matrix from labelled parent maps. It finds four distinct outcome rows. It groups partial reports by the unordered alternatives available after every possible next question, starting with those outcome rows at the leaves. Equal alternatives give the same optimal continuation by induction. This second reduction has 242 states per report. It also compares every labelled fixed prefix, then executes the three strategies against all report pairs. [Results](check_sequence.txt).

| Strategy | Total reads | Mean reads | Largest depth |
|---|---:|---:|---:|
| Row order with early stopping | 3,902,720 | 14.8877 | 18 |
| Best fixed order with early stopping | 3,808,640 | 14.5288 | 18 |
| Best adaptive policy | 3,055,648 | 11.6564 | 18 |

[Depth distribution](depths.csv) · [Read-by-read example](trace.csv) · [Totals](sequence.txt). The status integer adds 4 if H1 fits, 1 if S is possible in H2 and 2 if A is possible in H2. In the trace it describes current evidence. In the depth table it describes the full evidence. There were 153,664 final cases with status 7, 108,264 with status 3 and 216 with status 2. All pairs had at least one explanation under H2. All 216 reversals took 18 reads. They comprise the two orders of the $18\times6$ realizations of patterns 0 and 10. No gain in worst-case cost is claimed.

## Reproduction and limits

Use a fresh copy of this directory's nine Python files. Include [images.py](../linked_projects/images.py), [reference.py](../linked_projects/reference.py) and [patterns.csv](../linked_projects/patterns.csv) in the sibling linked_projects directory, and [archive.csv](../decision_inquiry/archive.csv) in decision_inquiry. All four inputs match the [baseline](https://github.com/etblink/relational-intelligence/tree/e31458ae85c85b040bda9da62407c42d32b75a80/research). Run from the copied source_inquiry directory with Bash and CPython 3.12.16. Results in that copy are overwritten.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import families; families.run()') > families.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import inquiry; inquiry.run()') > inquiry.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import audit; audit.run()') > audit.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import observe; observe.run()') > observe.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import reversal; reversal.run()') > reversal.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import check_observe; check_observe.run()') > check_observe.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import sequence; sequence.run()') > sequence.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import check_sequence; check_sequence.run()') > check_sequence.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import witness; witness.run()') > witness.txt
```

A fresh copy reproduced all nine text and seven CSV outputs byte for byte. No random sampling. One standard-library Python process per invocation with a 256 MiB address-space limit and 30-second timeout. Code reuse is explicit. The main solver uses the previous reduced-table routines. The second routes use the earlier labelled-map routines, share data, and check execution of the proposed strategies. The same author designed both routes. This is an exhaustive comparison within supplied assumptions, without independent scientific qualification, inferred real-world frequencies or a claim that the solver invented H2. No VM, HOST-0, LAB-0, model access, paid compute or CI dispatch.
