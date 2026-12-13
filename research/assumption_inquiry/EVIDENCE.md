# Evidence for checking assumptions before answering

[Study](README.md) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Baseline](https://github.com/etblink/relational-intelligence/tree/3af939e3f6646e074e2a9dacb4d57f838e25fa47/research/repair_search) · [F5](../../specifications/STRUCTURAL_COUNTERFACTUALS.md)

## What the program sees

The [withdrawal problem](../review_rule/README.md) motivates the task. Each of five reports has one author and one primary source. Report 5 is unavailable as support. Its comparisons remain valid metadata. Support requires a triple among reports 1–4 with no repeated author or source. No initial approval is assumed. The two equality relations are independent in the sense that any author partition and any source partition may coexist. No statistical independence is claimed.

A string such as `01120` assigns identities to reports 1 through 5 in order. Labels are local to each relation. The equalities are what matter. There are 52 partitions, so $52^2=2,704$ different worlds. Each counts once per layout. A check returns 1 for equality and 0 for difference. A decision is 1 for support, 0 for loss and `?` for uncertainty.

| Author comparisons | Pairs in order |
|---|---|
| Initially observed | 12, 13, 23, 34, 45 |
| Available to ask | 15, 24, 25, 35 |
| Always unavailable | 14 |

For sources substitute the five digits of the layout for 12345 in this table. Take all 24 permutations of the first four digits, keeping 5 fixed. Each layout has 20 possible initial reply strings on each relation. The first three bits describe a partition of three reports and the last two independently concern a new report at each step. This gives $24\times20^2=9,600$ visible histories and $24\times2,704=64,896$ cases. These counts measure a declared finite population with repeated worlds across layouts. They do not estimate real prevalence.

## How the program finds an assumption

The [solver](audit.py) generates partitions by either reusing an existing identity or introducing the next one. It rejects violations of observed comparisons. For each relation it prefers the fewest identities compatible with those comparisons, retaining all ties. An explanation carries two bits recording which preferences would exclude it. Thresholds are frozen at this point. A provisional decision requires agreement of all explanations with zero exclusion bits.

The monitor reads the exclusions and the conclusions of feasible alternatives. For each opposite conclusion it retrieves the set of exclusions that would need to be lifted. Remove supersets and retain a witness for every minimal set. If any required exclusion is an external fact, that alternative is unavailable. The test does not need to know which world is actual.

**Why this is exact.** An alternative returns if and only if every choice responsible for discarding it is withdrawn. Thus the minimal recorded sets are precisely the minimal withdrawals that undermine the tentative decision. An initially undecided set remains undecided under expansion. No surviving counterexample means exactly that hard evidence alone forces the answer, within this finite domain. The procedure presumes access to a complete exclusion record or a way to regenerate it.

| No external limits | Histories | Cases | Cases actually supported |
|---|---:|---:|---:|
| Forced loss | 7,456 | 32,740 | 0 |
| Forced support | 248 | 3,674 | 3,674 |
| Author preference alone responsible | 528 | 8,232 | 4,320 |
| Source preference alone responsible | 528 | 8,232 | 4,320 |
| Both preferences must be withdrawn | 720 | 8,820 | 2,880 |
| Open even under both preferences | 120 | 3,198 | 2,686 |

In the three preference-dependent rows the provisional decision was always loss. The 720 jointly dependent histories include 5,940 cases in which the provisional decision happened to be true. Detecting dependence justifies withholding judgment. It does not itself justify reversal.

The control supplies the initial minima as reliable upper bounds, first on authors, then on sources, then on both. This changes which worlds can be scored. It cannot be used as a like-for-like accuracy improvement. The provisional selection is unchanged. With both bounds guaranteed, only 15,000 cases are admissible. Among those the preference rule is correct in 14,208 and open in 792. With either single bound guaranteed, 31,200 cases remain and one-at-a-time testing is sufficient.

[Results](audit.csv) · [Dependence](dependence.csv) · [Witnesses](examples.csv) · [Breakdown](layouts.csv) · [Run](audit.txt). Hard flags are 0 for neither, 1 for author, 2 for source and 3 for both. A and S in the evidence files name the author and source relations. AS means both withdrawals are needed. An unanswered case is never counted as correct.

### A rejection repaired through the withdrawn report

In layout 12345 both initial strings are `00100`. Reports 2 and 3 coincide on both relations. Either two-identity limit alone rules out support. On each relation the preferred assignment is `01101`. The contrary assignment `01120` on both relations gives a qualifying triple 1, 2, 4.

The [trace](trace.csv) asks whether reports 1 and 5 have the same author, then, on yes, whether they share a source. The observed differences 45 then imply report 1 differs from 4 on both relations. Reports 1 and 4 already differ from 2 on both. Two affirmative replies prove support. The first negative reply leaves no possible one-question follow-up that would force a conclusion in this history. The planner can stop and remain uncertain. Report 5 supplies comparisons but never enters the supporting triple.

## What the questions bought

The [planner](inquire.py) considers all feasible assignments for the visible history. Its question chooser receives no actual-world index or hidden reply. A separate callback supplies only the requested bit. At a leaf answer only when all remaining possibilities agree. The score is the number of definite cases, then fewer comparisons summed across cases, then menu order. A branch with no way to improve coverage can stop.

For a budget $b$, the optimal value compares stopping against every legal split into different and same branches. Add the two child coverage counts at $b-1$. Add the two child costs and the number of cases at the current node. Choose the highest coverage and then the lowest cost. Each question has unit cost, and the two subproblems are independent after that reply. This proves the recurrence by induction. The fixed strategy chooses an ordered subset of length at most two **for each initial history**. It cannot vary the second question with the first reply. It can skip a constant test or stop after certainty. The balanced baseline splits the remaining worlds as evenly as possible. The full menu uses the given order with early stopping.

| Strategy | Correct and definite | Confirmed tentative decisions | Corrected errors | Settled initially open decisions | Comparisons |
|---|---:|---:|---:|---:|---:|
| Evidence alone | 36,414 | 36,414 | 0 | 0 | 0 |
| Balanced, at most two | 54,332 | 45,886 | 6,504 | 1,942 | 45,550 |
| Best fixed, at most two | 58,740 | 47,362 | 8,880 | 2,498 | 37,560 |
| Best adaptive, at most two | 58,768 | 47,362 | 8,880 | 2,526 | 36,840 |
| All available | 58,944 | 47,362 | 8,960 | 2,622 | 89,458 |

The 28-case adaptive gain came from six histories, all initially open under the preferences. On jointly dependent predictions, either optimized method settled 6,900 of 8,820, including 2,000 corrections. More questions supplied no further resolution there.

[Totals](strategies.csv) · [By reason](by_reason.csv) · [Where planning helped](advantage.csv) · [Run](inquire.txt). The [labelled check](reference.py) collapses all 3,125 assignments of five names by pairwise equality. It evaluates triples from the report pairs, applies the four bounds directly, and checks every history and witness. It finds both optima by building a two-row table of second-question scores for each first question. A fixed choice shares the second column across replies. Adaptive choices optimize each row separately. [Check result](reference.txt).

### What even all the comparisons miss

In layout 12345 with initial strings `00000` and `00100`, worlds `01201 / 01101` and `01231 / 01121` give the same eight available replies `00100011`. The first has only two active sources. The second supports the triple 1, 2, 4. Even adaptive questions must follow the same path in these worlds. [Collision](collision.csv). There are 5,952 cases with an opposite answer indistinguishable by the complete menu.

## Why four checks can be necessary

For a particular world, compare its eight replies with each contrary world in the same history. A proof must hit at least one differing position for every rival, which also suffices. A zero difference forbids a proof. The [calculation](budget.py) finds a shortest such set per world. This is a retrospective bound. The planner never receives that world's identity.

| Shortest proof | Cases |
|---|---:|
| No additional check | 36,414 |
| One | 19,013 |
| Two | 3,517 |
| Impossible under this menu | 5,952 |

The 176 cases missed by the two-question optimum all have short proofs. In 172, settling the missed case would reduce the total count settled in its history. Four can be settled by a different tie break at the same coverage and cost. Giving corrections first priority over other resolutions left the totals unchanged. **In 77 histories no deterministic two-question plan captures every case some plan could settle.** A plan covering the union is best under every strictly positive weighting. Otherwise, for any proposed plan, put more weight on a missed attainable case than on all other cases combined. A plan settling that case wins. This is sensitivity to how we value resolutions, with no change to the warranted answer at a leaf.

An example is the first [tradeoff](tradeoffs.csv). Of 50 worlds, four can be settled. The selected tree asks S15 and on yes asks A24. It settles three. Asking A15 and on yes S15 settles two, including the otherwise missed `01230 / 01120`. Neither tree can settle all four. Across all histories, a budget of three suffices for preference-dependent cases. Four is the worst-case minimum overall for both fixed and adaptive policies.

### A lower bound one can check by hand

Use source layout 21435 with all ten initial comparisons different. Write $p$ for A15, $u$ for A24, $q$ for S25 and $v$ for S13. Each is one if the pair matches. Among active reports, only 14 or 24 can share an author. Only 23 or 13 can share a source. A loss needs two disjoint matching pairs. A14 and S23 are never directly available.

- If $u=v=1$, the disjoint equalities A24 and S13 rule out support.
- Otherwise, if any of $p,u,q,v$ is one, support is forced. Either 24 or 13 rules out the alternative match within that relation. A15 rules out A14 through the known difference A45. S25 rules out S23 through S35.
- If all four are zero, both outcomes fit, even given the remaining replies. The [full table](four.csv) verifies this for all 100 worlds.

On the all-zero eight-reply path, `01203 / 01123` fails while `01234 / 01234` passes. For each of the four indicated questions there is a feasible neighbor differing only at that bit and forcing support. Starting from `01234 / 01234`, substitute author labels `01230` or `01213`, or source labels `01231` or `01023`, respectively for $p,u,q,v$. To reproduce the full-menu verdict on every world, the learner must distinguish all four neighbors from the unresolved center. That requires reading all four on this path.

[Certificate lengths](certificates.csv) · [Missed cases](misses.csv) · [Alternative priorities](priorities.csv) · [Depths and trees](depth.csv) · [Run](budget.txt). A fixed subset must separate all pairs with different full-menu verdicts, including uncertainty. Adaptive depth minimizes one plus the larger child depth until the full verdict is constant. A tree entry gives the zero-based question index with difference and equality continuations in parentheses. A dot denotes stopping. The subset integer uses bit $j$ for question $j$. The [second computation](project.py) groups literal replies under projections and tests whether enough depth remains to reproduce all full-menu labels. [Result](project.txt).

## The smallest false approval

The [new search](synthesis.py) asks whether support could be provisional, survive each single challenge, yet fail when both preferences are lifted. Here we change the available comparisons beyond the original layouts. We had reasoned out a 14-comparison example before running this directed search. The solver found 13.

Each axis has a partition into equality classes and a graph of required differences between them. If there are $n$ reports and $c$ equality classes, the minimum observation cost is $n-c$ comparisons to connect each class plus one comparison per required difference. Distinct classes can still share an identity unless there is an edge. No further difference follows without a cap because any nonadjacent pair may be merged while keeping every other class separate.

For each record retain which sets of active triples can be distinct under all feasible assignments and which under the preferred assignments. The program represents each assignment's triples as a four-bit set. An author and source assignment support the claim exactly when their sets intersect. Grouping records by their two collections of sets preserves every comparison in the search.

| Visible records resulting in provisional approval | Four reports | Five reports |
|---|---:|---:|
| Approval forced | 505 | 159,070 |
| Only the author preference must be lifted | 0 | 3,396 |
| Only the source preference must be lifted | 0 | 3,396 |
| Either one suffices | 0 | 96 |
| Both together required | 0 | 120 |

The search includes 127 records per relation on four reports and 1,895 per relation on five. Of the 120 joint cases, 48 cost 13 and 72 cost 14. A second [search](reverse.py) intersects possible labelled assignments with each pairwise observation in turn, keeping the least cost to reach each feasible set. It matches the approval counts by kind and cost over all 16,129 and 3,591,025 pairs. [Counts](approvals.csv) · [All minima](minimum.csv) · [Search output](synthesis.txt) · [Verification](reverse.txt).

### Why twelve comparisons cannot suffice

Consider a failing world hidden from both individual tests. Each relation separately must admit an active triple in this world. Otherwise relaxing just that relation already makes support fail. Each must also have an equal pair among active reports. If one had all four distinct, the other relation's triple would give support. Hence there are three distinct active identities in each relation. The two duplicated pairs must be disjoint, since one could omit a shared endpoint and keep a triple.

With four reports, any such assignment already satisfies every preference compatible with approval. With five, both failing assignments must be excluded by their respective preferences, else one relaxation suffices. Consequently both minima are three and both failing assignments use four identities, with report 5 separate. An observed equality could only be the failing duplicated pair itself. That would preserve the pair under the preference and let a single relaxation expose the failure. Thus the observations consist entirely of differences.

On either axis, identify the endpoints of the failing pair. The resulting four vertices must all differ pairwise. Without some edge two vertices could merge, keeping that pair equal with only three identities. Thus at least six differences per relation are needed.

Suppose there are exactly six on each side. On the author side call the failing pair 1 and 2. Reports 3, 4, 5 form a triangle of differences. Each of them differs by observation from exactly one of 1 and 2, so its identity is available to the other. If the identities of 3 and 4 are available to opposite endpoints, use both, leaving just two active authors. This contradicts provisional approval. Therefore both 3 and 4 are available to a single common endpoint. Either can match it in a preferred assignment because the other endpoint has an available identity as well.

The same reasoning on the source side gives one endpoint of 3 and 4 able to match either 1 or 2. On each side match the common endpoint to the other side's **noncommon** endpoint. These two preferred pairs are disjoint. This again contradicts provisional approval. At least 13 comparisons are necessary.

### Why thirteen suffice

The first row of [minimum.csv](minimum.csv) gives the [worked case](README.md). Active author differences force 1, 2, 3 to be distinct. Only 24 or 34 could match. Active source differences force 1, 3, 4 to be distinct. Only 12, 23 or 24 could match. The only disjoint pair of matches is A34 with S12. Each preference forbids one of them, as shown in the study. Both matches together force the feasible assignment `01223 / 00123`.

Each minimum record has 35 compatible worlds, one of which fails. Up to two queries settle all 1,680 cases. In the first example the coverage planner asks S12 before A34. This order needs a second check in just five of the 35 worlds. The direct procedure finds the same set. Exchanging relation names and permuting active reports generates exactly the 48 records.

Now hide one previously unobserved comparison on each axis, in every possible way. Of 576 record and menu combinations, 288 still allow both critical questions. All 10,080 corresponding worlds can be decided with two checks. In the other 288 menus, even the entire legal menu corrects none of the wrong approvals. Splitting the unavailable duplicated pair into two fresh identities can change the answer without changing any accessible comparison. [Witnesses](wrong_approvals.csv) · [Menu results](recovery.csv) · [Wrong-case traces](reverse_trace.csv).

## Support without a named triple

The [direct procedure](direct.py) receives observed comparisons and legal questions. It never sees actual or candidate partitions. It contracts verified equalities on each relation, propagates inequalities between the resulting components, and discards branches requiring a component to differ from itself. The following test assumes unrestricted identities, consistency and independent choices for the two relations.

1. **Possible approval.** Some triple has three separate components on each side. Assign every component a fresh identity to witness this.
2. **Possible loss.** Either side can use at most two active identities, or one allowed author equality and one allowed source equality concern disjoint pairs of active reports. For the first test, the graph of required differences on active components admits two colors precisely when it has no triangle. On at most four vertices a triangle is the only possible odd cycle. Inactive components can always take fresh identities. For the second test merge the chosen pair on each axis. No existing difference forbids either merger. Conversely, with at least three active identities per relation, a failure requires two disjoint duplicates as above.
3. If both are possible, leave the decision open. Otherwise report the unique conclusion. A named triple is guaranteed only when all its pairs are forced different on both axes. Without a hard cap, an unforced pair can always be merged.

For each candidate set of up to two questions, the chooser checks these conditions under every feasible reply. It takes the first shortest set with a definite decision on every branch. Its objective is a guarantee. The earlier planner could still pursue partial coverage when no guarantee existed.

| Minimum number of fixed checks for a guarantee | Initial histories |
|---|---:|
| Zero | 7,704 |
| One | 768 |
| Two | 647 |
| No guarantee within two | 481 |

Example from [unnamed.csv](unnamed.csv). In layout 14325 both initial strings are `00001`. On the author side only 14 and 24 could coincide among active reports. On the source side only 12 and 24 could coincide. No disjoint pair is available, so approval is certain. But each pair among 1, 2, 4 can coincide on at least one side. Every specific triple contains such a pair and can therefore fail. The program finds this distinction in 48 of the 248 initially certain approvals. This parallels the [earlier result on unnamed relationships](../report_checks/README.md) in a different problem.

The [comparison](check_direct.py) checks every projection onto up to two legal questions across the initial and reverse designs. It agrees on 660,360 feasible branches, including which triples are guaranteed, and on the shortest guaranteed sets. These branches overlap. The chooser has access to the rule and type of evidence. It cannot automatically transfer the triangle test to five active reports, where a five-cycle is possible. [Branch counts](direct.csv) · [Guarantees](guarantee.csv) · [First reverse case](chosen.csv) · [Check result](check_direct.txt).

## Sequence and replay

These are successive exploratory questions. Each follow-up was motivated by earlier results. The solver was never given an actual-world index for planning. We chose the task family, the two preferences and their removal, the objective and the allowable observations. The three follow-ups challenge the weighting, the direction of error in the initial layouts, and the use of full assignment lists.

| Stage | Plan before that stage | Implementation and outcomes |
|---|---|---|
| [Initial problem](PLAN.md) | [Plan](https://github.com/etblink/relational-intelligence/commit/ad92f030400c959e73b2ee42cc8d21fc12bcd4cc) | [Audit](https://github.com/etblink/relational-intelligence/commit/07e590a072262ea5346849e5f39132d5cdcab09c) · [Decisions and planner](https://github.com/etblink/relational-intelligence/commit/f19ef4b7323c03e98df0e0b327cb179205cf5916) · [Plans and labelled calculation](https://github.com/etblink/relational-intelligence/commit/4ee6c9d19aa5eb70aa95af60178dc35275ed46aa) · [Check](https://github.com/etblink/relational-intelligence/commit/7c7671bad36d69eb877f6b600f2b32f716e0a89d) |
| [Question costs](QUESTION_CHOICE.md) | [Plan](https://github.com/etblink/relational-intelligence/commit/7c7671bad36d69eb877f6b600f2b32f716e0a89d) | [Search](https://github.com/etblink/relational-intelligence/commit/c384fbb8a1eeedc7a4f0b5dd40bcb9cc01629c1a) · [Tradeoffs and projection](https://github.com/etblink/relational-intelligence/commit/d4d31f469530124ba826060a301258c5b8fd623a) · [Check](https://github.com/etblink/relational-intelligence/commit/bbf1c313ed227563a6d336f9ffdc8f1ab22e66b6) |
| [Reverse error](REVERSE.md) | [Plan](https://github.com/etblink/relational-intelligence/commit/bbf1c313ed227563a6d336f9ffdc8f1ab22e66b6) | [Synthesis](https://github.com/etblink/relational-intelligence/commit/ed2849c3b22eb8a501d51f81e2def484809fb59c) · [Minima and verification](https://github.com/etblink/relational-intelligence/commit/d36c484ca59a844395f8deca070d306d37ac83ae) · [Recovery](https://github.com/etblink/relational-intelligence/commit/4fd0f38b8a90b5842bd9d28331fe46db9e98435f) |
| [Direct inference](DIRECT.md) | [Plan](https://github.com/etblink/relational-intelligence/commit/4fd0f38b8a90b5842bd9d28331fe46db9e98435f) | [Procedure and comparison](https://github.com/etblink/relational-intelligence/commit/7de8b5377248b8f2fd6157e110baad2c92e897ae) · [Results](https://github.com/etblink/relational-intelligence/commit/f7cf9bc421a913569880b141d5b9a77713c5b5e5) |

For reproduction, copy the nine Python files in this directory to an empty working directory. All inputs are generated from the stated finite definitions. There are no other runtime dependencies beyond Bash, GNU timeout and the CPython 3.12 standard library. From that copy run these commands in order. Existing outputs in the copy will be overwritten.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import audit; audit.run()') > audit.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import inquire; inquire.run()') > inquire.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import reference; reference.run()') > reference.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import budget; budget.run()') > budget.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import project; project.run()') > project.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import synthesis; synthesis.run()') > synthesis.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import reverse; reverse.run()') > reverse.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import check_direct; check_direct.run()') > check_direct.txt
```

An isolated fresh run on CPython 3.12.16 matched all eight text and 24 CSV outputs byte for byte. Each command uses a single process for the calculation, 256 MiB address-space limit and 30-second timeout. The separate routes share authorship and some input, formatting and replay routines. The checks establish finite agreement. Independent scientific qualification remains open. No VM, HOST-0, formal LAB-0, model, paid compute, CI dispatch or gate change.
