# Evidence for continuing an inquiry

## Questions and scope

The [report](README.md) covers three successive questions. The original test asks when another observation can expose an incompatibility with the archive. The first follow-up asks whether the learner can turn a relationship into a useful question. The second removes the earlier question schedule altogether.

| Stage | Before the test | Implementation and observations |
|---|---|---|
| Continuation | [Initial plan](https://github.com/etblink/relational-intelligence/commit/5e99ed0d538efdf3f6f62d03fa25ad4fde1f3b77) | [Source](https://github.com/etblink/relational-intelligence/commit/7548922d80d588efdb2312abe572a1de2981e004) · [Results](https://github.com/etblink/relational-intelligence/commit/3b2582908c80db63ea6af137acff1d60730e105c) · [Revised reference](https://github.com/etblink/relational-intelligence/commit/25c309460565627501b3d57216b0bfbd0477eb67) |
| Relationships | [Follow-up plan](https://github.com/etblink/relational-intelligence/commit/1051acfc5bfd175cf397c181d439f086e663aaa5) | [Source](https://github.com/etblink/relational-intelligence/commit/156107a1507a847ad8876f272af4dd35b8b6d3b4) · [Results](https://github.com/etblink/relational-intelligence/commit/53b29284edc573c85fb43620967de2bbfec5f658) |
| Fresh project | [Fresh plan](https://github.com/etblink/relational-intelligence/commit/53b29284edc573c85fb43620967de2bbfec5f658) | [Source](https://github.com/etblink/relational-intelligence/commit/c757398d4935197b2596109425f3f8cdf5fa14b1) · [Results](https://github.com/etblink/relational-intelligence/commit/19fa2d4669e7a7ddfc880306e5c2b76ab4a6bbd1) · [Full enumeration and set check](https://github.com/etblink/relational-intelligence/commit/1eb01b605db3f19b7a68ebf9cc4ec992192b20b9) |

The later designs used earlier findings. The relationship example was selected after the first run. This is an exhaustive calculation on a finite synthetic domain. All programs, checks and analysis are by the same author. No external qualification, model, paid compute, VM, CI dispatch, HOST-0, formal LAB-0 or gate change. See the [L1 boundary](../L1_ACTIVATION.md#minimum-sufficient-rigor).

## Inputs and accounting

The [pinned prior study](https://github.com/etblink/relational-intelligence/tree/249837d7653eb6927f1f87a465ddaf2d7ebce417/research/decision_inquiry) supplies [archive.csv](../decision_inquiry/archive.csv), [tree.csv](../decision_inquiry/tree.csv) and [cases.csv](../decision_inquiry/cases.csv). The learner receives historical pass/fail decisions and the structural assumption. The prior tree supplies the initial replies for the continuation experiments. The prior case file is for checks and scoring the 432 selected exceptions. The new fresh strategies are constructed before reading that file or the prior tree.

A 16-bit table has A at a 1 bit and S at a 0 bit. Cell $ij$ is bit $4i+j$. Table and mask codes are hexadecimal with an `m` prefix. Each prefix consists of an observed mask and its pass bits. The learner can request an unobserved bit other than 0. The fixed actual table supplies the answer. The target remains withheld. Masks in [stops.csv](stops.csv) use the original 16-bit positions. Its `first` column gives the next numerical bit index for complete continuation.

[Study](study.py) generates P from all row and column selections with repetition in each historical project. [Reference](reference.py) instead computes P by its [earlier characterization](../distinction_induction/EVIDENCE.md#area-bounds). Of the counts of distinct rows and columns, the smaller must be at most two and the larger at most three. The reference checks full table identities and the previous compatible prefixes. The earlier tree partition is exhaustive and disjoint.

### What is identifiable?

Let $V$ be the distinct visible records obtained from P by deleting bit 0. For any record outside $V$, neither completion fits. For any record in $V$, at least one P table would give every permitted answer exactly as observed. Every adaptive strategy gets the same replies for two tables differing only at 00, by induction on the questions asked. Therefore **visible incompatibility** is the strongest sound refutation of P available here. A fit leaves open the possibility that the hidden entry violates P.

| Whole universe | Tables | Reason |
|---|---:|---|
| In P | 2,536 | 544 have a partner in P, 1,992 do not |
| Outside P with identical visible evidence to a P member | 1,992 | Toggle bit 0 on each unpaired P member |
| Observable incompatibilities | 61,008 | Twice the 32,768 visible records minus twice the 2,264 in V |

The old tree already refuted P on 28,416 tables, including all 432 selected exceptions. It stopped with a fit on 37,120 tables at 328 distinct prefixes. This includes 2,536 members of P, 1,992 indistinguishable outsiders and 32,592 refutable outsiders. The earlier count of 34,584 outsiders was accurate. My inference that inquiry had stopped prematurely on all of them was mistaken.

The target in this experiment is a diagnostic label. Conditional predictions in the earlier report can lose their justification without resolving which hidden value is correct. Under an unrestricted policy both hidden values remain possible. Among the 5,952 wrong predictions at the 328 prefixes, 5,400 have refutable premises and 552 have indistinguishable partners in P. No exposure metric counts a corrected target.

## Continuing while P is still possible

There are $r$ remaining observable cells at a prefix. Let $s$ count distinct suffixes among the compatible P tables. There are $2^r$ visible suffixes and $2^{r+1}$ full tables at that prefix.

- $s=0$ warrants refutation.
- $s=2^r$ means even a complete visible continuation could never refute P.
- Otherwise some suffixes fit and some do not. Stopping would leave at least one resolvable conflict undetected. Reading every remaining cell suffices. Either conclusion can sometimes be reached earlier.

[Continuation](continuation.py) retains the compatible projected suffixes. A suffix's multiplicity is the number of hidden values compatible with P. At mixed states, the minimum total number of new replies under equal full-table weights satisfies

$$
C(S)=|S|+\min_j\left(C(S_{j,A})+C(S_{j,S})\right).
$$

Here $S$ consists of all possible full tables at this prefix. The children are the partitions by one remaining question. A terminal has zero cost. Every strategy must start with one of these questions, and the two resulting branches can be optimized separately. This proves the recurrence by induction. A randomized choice cannot lower the minimum of the deterministic costs. The sum is over the whole finite domain, with no distribution estimated from real projects.

[Effort](effort.csv) includes cost on P and wrong predictions whose support was withdrawn. These are **additional** questions after the old tree. Reading all remaining entries costs 223,488 replies. Early stopping in row order costs 132,288. Maximum disagreement costs 164,384, and testing strongest consensus costs 111,392. The computed minimum is 105,120, or 2.832 per project. All five expose 32,592 and have a worst case of eight new replies. The disagreement scores use the smaller of the two counts of distinct visible P records after a proposed question. Lower position breaks a tie.

If only initially ambiguous target predictions trigger the optimal follow-up, 21,792 conflicts are exposed at a cost of 77,568 replies. None of the earlier wrong definite predictions is challenged. Investigating only definite targets exposes 10,800 at a cost of 27,552. This includes all 5,400 refutable wrong predictions and their 5,400 visible twins with a correct prediction. The matched pairs explain why detecting a flaw in the reasoning does not tell the learner to reverse the answer.

## Cost-sensitive stopping

The complete policy is appropriate when missing any observable conflict is unacceptable. For a different objective, award $b$ reply units per newly exposed conflict and charge one unit per observation. Give every table in P weight $w$ and every outsider weight one. At each state let $W(S)=|S|+(w-1)|S\cap P|$. At a refutation the value is $b|S|$. If every suffix fits, the value is zero. At mixed states use

$$
F(S)=\max\left(0,\max_j\left(F(S_{j,A})+F(S_{j,S})-W(S)\right)\right).
$$

Ties favor lower weighted cost and then lower position. In particular a zero net gain favors stopping. A one-step policy repeats only if the immediate benefit exceeds the cost, ignoring all future questions. A single reply can refute P at a mixed state exactly when all compatible P records agree on some unread position. In that case half the full tables at this state yield an immediate refutation.

For $w=1$, the break-even benefit at an original stop is the least ratio of total further replies to newly exposed tables among all policies making at least one discovery. Start at the complete policy's ratio. If the optimal net gain at this ratio is positive, the maximizing policy strictly lowers the ratio. Iterate until there is no gain. The finite number of possible policies makes this exact with rational arithmetic. The separate reference favors **more** discoveries in ties at each proposed ratio. A maximum of zero attained with at least one exposure establishes both bounds on the ratio.

All [328 thresholds](stops.csv) were checked, from 2 through $160/21$. In 214 states a single question could reveal a contradiction. The other 114 include 13,544 detectable tables. At benefit four with equal weights, full lookahead starts at 68 of those 114 states and exposes 6,500 there. Across all stops it exposes 23,780 for 63,304 replies, a net gain of 31,816. Repeated single-step reasoning exposes 13,196 for 26,392 replies, a net gain of 26,392.

| P weight at benefit four | P share of weighted starting cases | Starts out of 328 | Exposed | Weighted cost | Net |
|---|---:|---:|---:|---:|---:|
| 1 | 6.8% | 282 | 23,780 | 63,304 | 31,816 |
| 16 | 54.0% | 186 | 10,640 | 34,960 | 7,600 |
| 128 | 90.4% | 0 | 0 | 0 | 0 |
| 128, applying the weight-one policy unchanged | 90.4% | 282 | 23,780 | 735,134 | −640,014 |

Net scores are totals within the specified weighting. Compare policies at the same weights. [All 31 runs](prices.csv) include benefits 2, 3, 4, 8 and 16. These scenarios illustrate the dependence on costs and frequencies. They do not measure how common exceptions would be outside the constructed task.

## Looking for relationships

[Relationship search](relations.py) enumerates subsets of remaining positions in increasing size. A group of size $k$ is restricted if its projection from the surviving visible P records contains fewer than $2^k$ strings. At the first such size, choose the fewest distinct strings, then the lexicographically earliest position list. Ask about its first entry only. Repeat after conditioning on the answer. The procedure requires the full surviving records. It uses no score of future branches.

At the 328 stops, the minimum restricted group sizes were one at 214, two at 98, three at 14 and four at two. Across all 88,248 compatible extensions **including those stops**, none required more than four. In [widths.csv](widths.csv) zero means every remaining visible string fits. An extension is a subset of additional positions and their values, counted once regardless of the order of acquisition.

For an actual visible violation, a fixed certificate is a subset of replies disagreeing with every surviving P record somewhere. Equivalently it intersects every difference set between that violation and a surviving record. Exactly 13,196 cases have a shortest certificate of length one, 15,564 of length two, 3,160 of length three and 672 of length four. [Comparison](relations.csv) scores these fixed catalogs against the updating procedure. A two-position procedure can find a three-position conflict because it carries prior replies forward. Two is the size of the next proposed relationship, not a limit on how many observations it can remember.

### An explicit pair

At mask `m46fe` with passes `m0298`, write the five remaining positions in order 20, 23, 30, 31, 33. The compatible full tables and their suffixes are

| Table | 20 | 23 | 30 | 31 | 33 |
|---|---|---|---|---|---|
| `m2299` | S | S | S | A | S |
| `m9299` | S | S | A | S | A |
| `m9b99` | A | A | A | S | A |
| `mbb99` | A | A | A | A | A |

Each column admits both values. The first two must agree. On `m0a98` the learner receives S and A, so it has a contradiction after two new replies. The same visible history arises on `m0a99` with the opposite target. This stop's break-even ratio is $78/23$. At benefit four the optimal plan spends 192 replies across 64 full tables and exposes all 56 observable violations. [Traces](relations.txt) also include the first recorded misses and gains for the capped procedures.

## Starting without the prior tree

[Fresh comparison](fresh.py) asks questions from the archive alone. The first chosen group is 01, 02, 03, 11, 12, 21. Its two missing strings are `AASASS` and `SSASAA`. For the first string, rows 0 and 1 disagree on column 2 and row 2 differs from both on column 1. Columns 1 and 2 disagree on row 1 and column 3 differs from both on row 0. This forces at least three distinct rows and three distinct columns. Swapping A and S gives the other string.

**Why five replies can never suffice at the start.** If at most two columns occur, repeat columns to fill unused positions. Of the four possible binary row profiles on two columns, at most two can have both entries specified. Omit an unused profile. Each partially specified row has at least two choices before omission, so one still works. One column is easier.

If at least three columns occur, connect rows that disagree on an observed column. Five entries distributed over at least three columns give at most two distinct conflict edges. The largest distributions are 3+1+1 or 2+2+1. Thus the rows can be partitioned into two groups without conflicting entries inside either group. Treat each group as a row profile. On two groups at most two columns have both values specified. Again omit an unused binary profile and complete the remaining columns. This gives at most two row profiles and three column profiles. These constructions apply before the learner has any project-specific evidence. The group sizes at later steps are conditional on that evidence.

[Fresh costs](fresh.csv) and [question counts](fresh.txt) cover all 65,536 tables. Both the six-position limit and the unrestricted search use 597,536 replies and expose 61,008 violations. The maximum chosen width is six at the root. The previous tree alone used 568,320 replies for 28,416 exposures. Continuing it to full coverage with optimal suffixes uses 673,440. Exhaustive optimal planning from the start uses 583,792. Ties in the global optimum are broken by the representative's position order, so the effort on P can differ from a continuation breaking ties by original position. No optimum is claimed for the subgroup costs.

### Two calculations of the global minimum

[Symmetry calculation](optimum.py) deletes 00, counts each visible record once, then doubles the final cost. The 72 relabelings permute the three nonzero rows and columns independently and optionally transpose. Each fixes 00. The code verifies that all preserve V. Relabeling the questions and replies transports every plan between equivalent masks at exactly the same cost. Use one representative per mask orbit, retaining every assignment within that representative. The recurrence evaluates 452,133 states across 756 representative masks.

[Unreduced check](ternary.py) independently addresses all $3^{15}=14{,}348{,}907$ assignments of unanswered, pass or fail to the available positions. It uses direct profile counts. Both implementations mark all-fit and all-refuted states separately, charge zero at either terminal and minimize over every possible question otherwise. They agree on the [global minimum and all 328 suffix optima](ternary.txt). These are minima in total replies at equal weights, not worst-case guarantees on a chosen subset. The 432 selected cases require at most ten replies under the earlier specialist tree and up to fifteen under the new group procedure.

## Checks and reproduction

[Reference](reference.py) works with vectors of the number of compatible hidden bits per visible suffix, splitting alternating blocks. The [first check](first_check.txt) compared the same answer set in different string orders. The [second](second_check.txt) counted records in a single slice instead of the concatenated child. Both errors were confined to the checker. We corrected them and preserved both failures. The primary implementation, outputs and objectives were unchanged. [Final checks](reference.txt) cover all nine controls, the 328 break-even values and 31 cost scenarios. [Raw results](results.txt) include the exposure split.

[Relationship checker](check_relations.py) computes the shortest path to contradiction over all compatible extensions, verifies static certificate sizes by intersecting differences, and replays the strategies using sets of records and answer intersections. [Results](relation_check.txt) agree. All checks share the domain assumptions. These are distinct computational routes within the same project, not independent authorship.

Use a disposable copy of `research/continued_inquiry` with its eight Python files and the three baseline CSVs in the sibling `decision_inquiry` directory. From the copy run the following under Bash with CPython 3.12.16, standard library only.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import study; study.run()') > results.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u reference.py) > reference.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import relations; relations.run()') > relations.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import fresh; fresh.run()') > fresh.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import check_relations; check_relations.run()') > relation_check.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import ternary; ternary.run()') > ternary.txt
```

Each invocation used one local process, a 256 MiB address-space limit and a 30-second timeout. The first clean replay invoked the relationship checker before generating its fresh comparison input and stopped with a missing file. The order above fixes that dependency. A new clean replay reproduced all six current CSVs and six text outputs byte for byte. The first two failed check records remain separate historical files.
