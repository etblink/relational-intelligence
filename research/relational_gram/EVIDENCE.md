# Evidence and arguments

**13 December 2026 · exploratory L1.** [Overview](README.md) · [Original plan](PLAN.md) · [Baseline](https://github.com/etblink/relational-intelligence/tree/4fe0463ed6768c84a24e29af4cffcf8cef428f9a/research/assumption_inquiry)

These are internal derivations and exact finite computations. The checks use separate ways of obtaining the answers under the same authorship. They confer no independent qualification. We make no priority claim. The [ATG-05 calculation](https://github.com/etblink/math/blob/1e6ea81fdd58747ce344c538d9abedc1685a9ada/research/hopf-persistence/arithmetic-tensor-geometry/ATG-01-06_EVIDENCE.md) motivates the sum of products over a common index. Nothing here depends on a theorem about spinors, arithmetic or physical geometry.

## What counts as evidence

Each of $m$ types assigns every report exactly one identity. Identities can be reused without limit. Thus each type independently defines an equivalence relation. We know which report pairs are exposed. For an exposed pair $e$, write $v_t(e)=1$ for equality under type $t$ and zero otherwise. A profile is the column of these bits for a type. A panel is a multiset of profiles, so identical columns are allowed. Renaming the types means one permutation applied to all rows. Hidden rows are absent from the record.

For a set $S$ of exposed pairs define

$$
M(S)=\sum_{t=1}^m \prod_{e\in S} v_t(e),\qquad M(\varnothing)=m.
$$

The order is $|S|$. Write $D(e)=M(\{e\})$ and $K(e,f)=M(\{e,f\})$. This Gram matrix has diagonal $D$. The order counts report pairs in one statistic. The number of assumptions that must be reconsidered together is a separate question.

We use three distinct targets.

- **Exposed structure** is the panel up to renaming. The original names may still be unknown.
- **Complete structure** includes the hidden pairs. Multiple completions can have the same exposed structure.
- **Decision** is the set of answers across compatible completions. Give a definite answer only for a singleton set. An unavailable measurement leaves the union of the possibilities.

## What two types retain

Take author and source. Only reports 1 through 4 count as support, even when report 5 is present. Joint support requires a common triple distinct on both axes. Separately we test each axis for three distinct identities anywhere among the four. We record the number of successful axes and the ordered pair of their outcomes.

A row with $D=0$ or $2$ is fixed. For two rows with $D=1$, their dot product is one exactly when they match on the same axis. Choose the first such row as pivot and group the others by agreement with it. All other entries of $K$ follow. One named bit on the pivot recovers the visible labels. Without such rows no bit is needed. Conversely, swapping both names leaves every entry unchanged. For example, a constant author and four different sources give the same Gram matrix as four different authors with a constant source, with opposite named outcomes.

For $p$ exposed pairs and $h$ rows of count one, the compact store uses $p$ ternary counts and $\max(0,h-1)$ orientation bits. The symmetric matrix has $p(p+1)/2$ ternary slots. The original takes $2p$ bits. These are logical fields excluding the common mask. There is no universal storage advantage over named data. Reading the two original bits per pair also costs the same before either summary.

### Missing comparisons

Five reports admit 52 partitions per axis and 2,704 ordered assignments. Combine each with all 1,024 masks of ten pairs. The entries below count **unresolved assignment and mask combinations**. These are correlated exhaustive cases. The four-report control has 225 assignments and 64 masks.

| Target on five reports | Counts only | Gram or grouping | Named |
|---|---:|---:|---:|
| Joint support | 1,760,533 | 1,515,041 | 1,515,041 |
| Number of separate rules that pass | 2,271,177 | 2,083,789 | 2,083,789 |
| Outcomes by name | 2,487,553 | 2,407,265 | 2,083,789 |
| Complete structure up to exchange | 2,644,700 | 2,562,650 | 2,562,650 |

The grouping settles 1,253,855 joint decisions, up from 1,008,363. A smallest example exposes only 12 and 13, both of count one. If their matches are of the same kind, 1, 2 and 3 all share an identity. Every active triple contains two of them, preventing support. Counts alone also allow 12 to share an author and 13 a source with all other identities fresh. Then 234 qualifies. No off-diagonal information is available with fewer than two rows.

With **all ten pairs visible**, counts alone decide joint support. A qualifying triple has three edges of count zero. Counts still leave the separate-rule total open on 132 assignments and the complete structure on 340. The Gram matrix resolves both, reproducing the preliminary observation recorded in the plan. It leaves 1,334 named outcomes uncertain.

[Direct calculation](encode.py) · [Counts by observation size](coverage.csv) · [First gains](examples.csv) · [Output](encode.txt). A [second implementation](labelled.py) enumerates arbitrary identity assignments, deduplicates their equality patterns, constructs literal Gram products, tests equivalence with unordered projections and a named anchor, and recomputes every aggregate. It checks type exchange on the products and all 24 active-report permutations per full assignment. Restricting to a correspondingly permuted mask commutes with this action. [Check output](labelled.txt).

## The cost of another question

Now inherit only $D$. A relative question checks if two count-one rows match in the same way. A named question reads the author bit of one count-one row. Compare the minimum worst-case number of binary questions needed to recover a target that $K$ determines. For decisions the target includes the possibility of continued uncertainty.

| Maximum depth over five-report records | Relative | Named |
|---|---:|---:|
| Entire exposed Gram matrix | 4 | 5 |
| Joint answer set | 2 | 4 |
| Separate-rule total answer set | 3 | 5 |

For a constant target stop. Otherwise minimize, over informative questions, one plus the larger of the two remaining depths. With depths $r$ and $b$ for relative and named questions on a nonconstant target, $r+1\le b\le 2r$. Every relative comparison costs at most two named reads. Conversely, orient the first named reply arbitrarily by global swap. Simulate each further named reply by comparing with that first row. The target is invariant under this swap. The savings require a source that can answer relative questions directly.

### A sharp case

Expose 13, 14, 15 and 25 with count one each. All 16 named orientations are possible. If 13 and 14 agree in kind, reports 1, 3 and 4 share an identity. If they disagree but 15 and 25 agree, then 1 and 2 share a kind also shared with 3 or 4. Either event rules out support. With both comparisons unequal, both outcomes remain possible. For example, with matches author, source, author, source, take source classes 14, 25, 3. Author classes 135, 2, 4 allow 234. Combining 2 and 4 blocks it. Type exchange and swapping 3 with 4 cover the other orientations.

The four uncertain orientations form a set that no single comparison can isolate, since a comparison splits the 16 evenly. On each such input changing any one bit can force loss. Hence two relative or four named queries are necessary in the worst case.

### Complete counts

When every pair is exposed, adjacent count-one edges match in the same way exactly when their closing edge has positive count. This determines orientations within each connected component of the graph of count-one edges. Double matches identify duplicate endpoints with identical comparisons to all others. Any duplicate of a vertex with a count-one neighbour belongs to that same component. Distinct nontrivial components therefore have only zero counts between them and can be swapped independently.

With $c>0$ such components there are $2^{c-1}$ possible Gram matrices. One comparison per remaining component against an anchor attains the information bound $c-1$. The named cost is $c$ if $c>1$ and zero otherwise. With no components both costs vanish. On the full five-report panel, 85 of 1,293 count records need one relative or two named questions for the matrix. Only 33 need them for the separate-rule total. None need them for joint support.

[Depth calculation](cost.py) · [Distribution and witnesses](cost.csv) · [Output](cost.txt). The [second calculation](replay_cost.py) uses iterative feasibility by depth on labelled projections, reproduces every distribution and checks the [16 orientations](two_checks.csv). [Check output](replay_cost.txt).

## How many pairs must be compared together?

[Order plan](ORDER.md). For known $m\ge1$ and unrestricted report count, the minimum worst-case order sufficient to recover the **exposed panel** is

$$
k_\ast=\lfloor\log_2 m\rfloor+1.
$$

**Sufficiency.** Work on the remaining columns. Pick a row whose bit splits them into two nonempty groups and retain a smaller group, breaking ties arbitrarily. A positive restriction multiplies by that bit. A negative restriction multiplies by one minus the bit, evaluated by subtraction. After $j$ restrictions, the count in another row therefore uses moments of order at most $j+1$. If some row still splits the group, repeat. At most $\lfloor\log_2 m\rfloor$ splits can occur because each at least halves the size. With no split, all surviving columns are identical. Read their common bits, recover that profile with its multiplicity and subtract its contribution from all subsequent counts. Restart on the remainder. This works for arbitrary binary data. It bounds the order of a question, not how many questions must be answered.

**Necessity.** For order $k$ with $2^k\le m$, choose $k+1$ disjoint report pairs. In one panel take all even parity bit strings of length $k+1$ as columns. In the other take all odd strings. Each column identifies exactly its selected disjoint pairs and uses fresh identities otherwise. Both are legal equality panels. Every proper subset of bits has the same distribution by flipping an omitted bit. The all-one pattern occurs in only one panel. Pad both with identical extra types as needed. This also covers $k=0$.

On these $2(k+1)$ active reports ask how many types separately offer at least $k+2$ different identities. Only a type matching all $k+1$ pairs fails. This is a different decision from joint support.

### Four types on six reports

Let the three bits indicate matches on 12, 34 and 56. All other rows are zero.

| Panel | Type profiles on these pairs | Distinct identities per type | Types with at least four |
|---|---|---|---:|
| Even | 000, 011, 101, 110 | 6, 4, 4, 4 | 4 |
| Odd | 001, 010, 100, 111 | 5, 5, 5, 3 | 3 |

Each row has two matches. Each two rows have one match in common. No function of the Gram matrix distinguishes the two answers. Their three-way counts are zero and one.

[Enumeration](order.py) · [Full and partial tables](panels.csv) · [Collisions](collisions.csv) · [Six-report assignments](six_reports.csv) · [Parity checks through 32 types](parity.csv) · [Output](order.txt). There was no full collision through five reports, including 341,055 four-type multisets at size five. The [adaptive decoder](decode.py) passed 35,861 multiset tests including parity controls. It requests only exposed counts, memoizes them and verifies the order bound. The controls also reverse the type order. [Query totals](decode.csv) · [Output](decode.txt).

## Which observation graphs admit ambiguity?

[Graph plan](MASKS.md). Suppose $m=2^k$ and $k\ge1$. The exposed pairs form a graph on reports. A collision through order $k$ is possible **exactly when** one can select $k+1$ exposed edges forming a forest with no further exposed edge inside any of its connected components. Edges between components are allowed. This is an existence test over panels on that graph.

**Necessity.** If two panels differ, the order bound gives a distinguishing set of $k+1$ edges. On their bits every proper marginal agrees by inclusion and exclusion. The differences in multiplicities of neighbouring patterns sum to zero. They must therefore alternate in sign with a common nonzero integer magnitude. Each panel has only $2^k$ columns, so the magnitude is one. The two panels exhaust opposite parity halves, with every pattern appearing once in their union.

A cycle cannot realize the pattern matching every edge but one. Thus the chosen edges form a forest. Suppose there is an extra exposed edge joining the ends of a path in a tree. Fix all chosen edges to one except two on this path. As those two bits vary, equality on the extra edge is forced at 11 and forbidden at 10 and 01. Its value at 00 is nonnegative. The alternating sum is nonzero. But it is the difference of the moment of the extra edge times the $k-1$ fixed bits, which has order $k$. This contradicts agreement.

**Sufficiency.** Assign opposite parity halves on the selected edges. For each column identify vertices joined by paths of selected positive edges. A selected zero cannot be bypassed in a tree. All other exposed edges join distinct components and are zero. This realizes the collision. A partial graph needs at least $k+2$ reports, attained by a tree. A complete graph requires disjoint edges and hence $2(k+1)$ reports.

[Graph check](graphs.py) enumerated labelled assignments for a representative of each graph isomorphism class and checked the criterion on every mask through five reports at $k=1,2$. For four types, 16 of 64 four-report masks and 822 of 1,024 five-report masks allowed a collision. In 210 of the latter, observing one further appropriately chosen pair with its Gram entries eliminates the possibility for that graph. [Per class](graphs.csv) · [Totals](risks.csv) · [Output](graphs.txt).

**A different measurement.** On the star 12, 13, 14 with diagonal two and off-diagonal one, either parity is possible. If newly permitted to observe 23, its count alone can be one or two under either alternative. But $K(23,14)>0$ exactly when the triple count is positive. With a common match, equality is transitive. Without it, each type matching 14 matches exactly one of 12 and 13, precluding 23. This held across [all 13 unordered full completions](star.csv). This added edge is unavailable to the original learner.

## Why one more count suffices at the threshold

[Selective query plan](SELECT.md). At $m=2^k$, $k\ge2$, **at most two** different exposed panels share any valid order-$k$ record. If there are two, one suitable order-$(k+1)$ question separates them.

To see this, use the distinguishing cube just constructed. Each other exposed row defines a Boolean function on the whole cube, since the union of the two panels has one column per pattern. Fix any $k-1$ of the cube bits to arbitrary values. The alternating sum of the function on the remaining two-dimensional face is zero. It equals the difference of a count using that row and the fixed bits, with zeros handled by subtraction. Thus every mixed second difference vanishes. Each first difference is constant in all other coordinates, so the function is affine over the reals. A Boolean affine function on the full cube is constant, a single coordinate or its complement. Two nonzero coefficients would give a range of width at least two.

Every third candidate must respect exactly the same relations. The diagonal fixes constant rows. For rows $e,f$ their Hamming distance is $D(e)+D(f)-2K(e,f)$, so equality and complementation are already fixed. Only the cube distribution can vary. The alternating multiplicity argument permits only the two parity choices. One count tests the all-one cell. At $k=1$ the distance argument is unavailable. Three disjoint pairs of count one on two types already give four orientations up to exchange.

### Direct procedure for four types

A row of size one gives a whole column by reading its Gram row. Size three gives the omitted column by subtraction from the diagonal. Remove it and repeat, since with at most three remaining types every nonconstant row isolates a type or its complement.

Otherwise ignore constant rows. Each balanced row divides the four types into two pairs. Two rows coincide, are complementary or give different divisions depending on whether their dot product is two, zero or one. There are only three divisions. One division has two copies of each bit. Two different divisions give all four two-bit patterns once. With three divisions, choose one row per division. Their patterns must fill one parity half, since the third division pairs opposite corners of the first two. All other rows follow.

Check each candidate column by joining endpoints of observed matches. Reject if an observed mismatch lies within a joined component. Fresh identities for different components prove sufficiency. If both alternatives survive, ask the triple count of the chosen rows. The even candidate answers zero and the odd candidate one.

[Procedure](selective.py) · [Test harness](test_selective.py) · [Per graph](selective.csv) · [Output](test_selective.txt). The harness supplies the diagonal and Gram rows, plus a callback for one triple. It checked every multiset of exposed profiles on one representative per observation graph class for two through five reports. The 1,420,240 inputs all reconstructed correctly. There were 600 requests. Every ambiguous signature has two inputs with identical behaviour before the query. The query total equals twice the independently counted collision excess for every class, leaving no redundant requests. Weighting by the number of masks in each class gives 27,358,364 inputs and 20,292 requests. These weighted totals are projections by symmetry. Both additional six-report examples required one question each.

## When the decision needs a question

[Decision plan](DECISIONS.md). The target is now the exact set of possible answers to joint support across **four** axes. Use four active reports. At size five, report 5 is withdrawn. The learner can skip the extra question if both panels imply the same answer set. If they differ, the common Gram record cannot tell us which set to return. A single distinguishing count suffices and is necessary to reproduce the exposed panel's answer set. This compares only the number of extra counts after the Gram data are available.

For each candidate, find all sets of active triples allowed by each completion of each type. Start with all four triples. Intersect with each possible set for the next type, retaining every distinct result. At the end an empty set witnesses a loss and a nonempty set witnesses support. The computation preserves which triples work together. A separate test checked the result by directly enumerating every combination of compatible full partitions and testing all active triples.

| Ambiguous Gram records | Both rule out support | One rules it out, one leaves it open | Other combinations | Total |
|---|---:|---:|---:|---:|
| Four reports, all active | 16 | 0 | 0 | 16 |
| Five reports, first four active | 9,746 | 384 | 0 | 10,130 |

The 600 representative inputs above are 300 pairs. Two pairs have four reports and 298 have five. At size five we tested all five choices of the withdrawn report per pair. Of 1,490 such tests, 40 required a question. To represent all labelled masks with report 5 withdrawn, multiply each class's counts by its mask multiplicity and divide by five. This is exact because a uniformly permuted report label maps report 5 equally often to each vertex. At size four just multiply by mask multiplicity. The totals satisfy $2(16+10{,}130)=20{,}292$.

Thus among ambiguous five-report **records**, requesting full reconstruction would require 10,130 extra counts, while obtaining the same decision information requires 384. Among the corresponding 20,260 **input panels**, those 384 records cover 768 panels. In 384 of those panels the reply proves loss. In the other 384 it leaves both outcomes possible. No previously ambiguous decision became definite support. The [example](README.md#a-question-that-matters) uses the path in mask 21 relabelled from 4–1–2–3 to 1–2–5–3. In the even case close only positive paths to allow 134, or also identify 1 with 4 in the all-zero column to prevent it.

[Decision calculation](decisions.py) · [Counts by representative](decisions.csv) · [Example records](transitions.csv) · [Output](decisions.txt). The experiment concerns the need for a measurement given an explicit hypothesis class. It does not measure search time, the cost of producing a count from raw evidence, the reliability of a noisy source or a learned policy. For the six-report example the question changes the number of successful individual rules. The five-report result concerns a different, joint rule.

## Reproduction and provenance

The study proceeded in stages. Later plans use earlier outcomes. Each link below pins a commit before or after the indicated calculation. The first plan records the previously known full two-type check.

| Stage | Plan | Source and checks | Outcomes |
|---|---|---|---|
| Two types and costs | [Initial plan](https://github.com/etblink/relational-intelligence/commit/1d9bf4823b48c34d4161b0e5db670e049e397444) | [Encoding](https://github.com/etblink/relational-intelligence/commit/ae745ceb21350249078e2bad7e0c3d3277135cbd), [labels](https://github.com/etblink/relational-intelligence/commit/3891a1bd78b4530c57e722b00a6b2c1803fea5be), [depth](https://github.com/etblink/relational-intelligence/commit/d9f2d8a476e65144a47800e609d4890fef50b158), [second depth calculation](https://github.com/etblink/relational-intelligence/commit/0886464f72eef89492bb97720bd5196089cac1f5) | [Coverage](https://github.com/etblink/relational-intelligence/commit/3891a1bd78b4530c57e722b00a6b2c1803fea5be), [label check](https://github.com/etblink/relational-intelligence/commit/d9f2d8a476e65144a47800e609d4890fef50b158), [costs](https://github.com/etblink/relational-intelligence/commit/0886464f72eef89492bb97720bd5196089cac1f5), [replay](https://github.com/etblink/relational-intelligence/commit/dd75338449ed6678ddf309545732c67189c5d2cd) |
| Order | [General bound](https://github.com/etblink/relational-intelligence/commit/dd75338449ed6678ddf309545732c67189c5d2cd) | [Parity](https://github.com/etblink/relational-intelligence/commit/a022bdb343534b1d515eb3e466e8af4c5b016a20), [decoder](https://github.com/etblink/relational-intelligence/commit/a7f8f325328951762a26ac88368b44678814bb30), [output wording](https://github.com/etblink/relational-intelligence/commit/e0a02827d5809a71f36d89fcca5551ea5c946d46) | [Panels](https://github.com/etblink/relational-intelligence/commit/d395825f138af522bad659bec594635b9b855ad0), [decoder](https://github.com/etblink/relational-intelligence/commit/1dc0a44baf7c26eed7b92e490458c1a2836de683) |
| Graph | [Forest test](https://github.com/etblink/relational-intelligence/commit/d395825f138af522bad659bec594635b9b855ad0) | [Graph enumeration](https://github.com/etblink/relational-intelligence/commit/e0a02827d5809a71f36d89fcca5551ea5c946d46) | [Graph counts](https://github.com/etblink/relational-intelligence/commit/1dc0a44baf7c26eed7b92e490458c1a2836de683) |
| Extra count | [Selective test](https://github.com/etblink/relational-intelligence/commit/1dc0a44baf7c26eed7b92e490458c1a2836de683) | [Procedure and harness](https://github.com/etblink/relational-intelligence/commit/9e4eeb05fc286594e7c6fc35ccefe733220a196a) | [Recovery](https://github.com/etblink/relational-intelligence/commit/ff0b4e338d1df3cb247da974516e2d5bfc54633d) |
| Decision | [Decision test](https://github.com/etblink/relational-intelligence/commit/3d83199f876ddca018bc0126898000b9ceddac53) | [Two calculations](https://github.com/etblink/relational-intelligence/commit/44031cfb659b042a7af22506598df1c787e6d666) | [Outcomes](https://github.com/etblink/relational-intelligence/commit/83bc55c432b592a78f3bda2dce8af0242e408239) |

In the CSV files, pairs are in lexicographic order, with the first pair at the low bit. For five reports the order is 12, 13, 14, 15, 23, 24, 25, 34, 35, 45. Interpret profile masks only on exposed positions. In the two-type examples, task 1 is joint support and task 2 is the number of successful axes. Answer sets use bit $j$ for outcome $j$, so a joint code of 1 rules out support and 3 allows both outcomes. In the costs table the full flag is one for complete masks and zero for incomplete masks. In the decision table each representative row counts pairs of panels across all choices of four active reports. The query in the transition table is a mask over report pairs.

Standard-library CPython 3.12.16, deterministic, one process at a time, 256 MiB address space and 30 seconds per invocation. From the repository root run this in Bash on a system with GNU timeout. The fresh-directory replay matched all nine text files and fifteen CSV files byte for byte. The explicit directory addition allows local imports under isolated mode.

```bash
set -e
orig=$PWD/research/relational_gram/
copy=$(mktemp -d)
cp "$orig"*.py "$copy"/
cd "$copy"
for module in encode labelled cost replay_cost order decode graphs test_selective decisions; do
  (ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c \
    'import sys; sys.path.insert(0, "."); import importlib; importlib.import_module(sys.argv[1]).run()' \
    "$module") > "$module.txt"
done
for out in *.txt *.csv; do cmp "$out" "$orig$out"; printf 'matched %s\n' "$out"; done
for out in "$orig"*.txt "$orig"*.csv; do test -f "$(basename "$out")"; done
```

All calculations are synthetic, bounded and separate from formal LAB-0. No VM work, model, paid compute, CI dispatch, other repository change or qualification. The next research question is [what to retain before the future task is known](README.md#research-decision).
