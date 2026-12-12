# Evidence and reproduction

## Scope and provenance

The [study](README.md) uses two synthetic validity predicates. For a nonempty binary panel let $r$ and $c$ count distinct whole rows and columns. The original teacher permits $r,c\leq 2$. The expanded teacher permits $\min(r,c)\leq 2$ and $\max(r,c)\leq 3$. Both predicates are closed under independently choosing an ordered list of row indices and an ordered list of column indices, allowing repetitions. These predicates are visible to the evaluator. The [learner](induce.py) only receives the callback's answer on each submitted example.

The [baseline](https://github.com/etblink/relational-intelligence/tree/f08307fa0eb37f2fc0b1b99b8dd62899552081e5/research) supplies the clean zero-error rows of [observations](../structure_discovery/observations.csv), the [2,016 split tables](../explanation_repair/splits.csv) and the [96 collision keys](../explanation_repair/collisions.csv). The first two files determine the reference sets without querying the teacher about full test tables. The evaluator reads them separately from induction. The labels describe the same policy by construction. This is a test of reconstruction and transfer to larger panels under that policy.

- [Initial plan](https://github.com/etblink/relational-intelligence/commit/8a58471f10adce6525b24e47e63c429442969782) → [learner and evaluator](https://github.com/etblink/relational-intelligence/commit/9ef80d3405d3555b2557f75f222c5866f72bd41c) → [results](https://github.com/etblink/relational-intelligence/commit/b2c47b8b06d39aa9e87f00d4a4524e709db2034b).
- [Deletion plan](https://github.com/etblink/relational-intelligence/commit/eb735060e9a56324e7fc4576097b8d4ddb8535f2) → [direct check](https://github.com/etblink/relational-intelligence/commit/682a467d2456aff27c4e495ba666302efc891ec1) → [results and two-entry plan](https://github.com/etblink/relational-intelligence/commit/865086091dd3fdd4405d2ffa7ce9f0acc4074d00).
- [Paired test](https://github.com/etblink/relational-intelligence/commit/e23a0083b90aef953cee1b553c88a09f0f49ae61) → [results](https://github.com/etblink/relational-intelligence/commit/93093f1d46587ddea08a755b6e3c5372ef887fe4).

The follow-ups used earlier findings. Only the initial study was planned before the first run. These are same-author calculations and reviews. Each uses local synthetic data within [L1](../L1_ACTIVATION.md#minimum-sufficient-rigor). No VM, LAB-0, model, paid compute, new CI, external qualification or gate change.

## Why the examples suffice

Write $Q\preceq P$ if $Q$ can be obtained by selecting, repeating and permuting rows and columns of $P$. Permitted panels form a downward closed set. Rejection therefore propagates upward. Both implications are exact under this prior. For consistent evidence the positive closure is the smallest compatible policy. The complement of the negative closure is the largest. An unsettled table is in one and absent from the other.

Deleting duplicate rows and columns gives a reduced panel, unique up to permutations. Two panels are equivalent under mutual reachability exactly when these reductions agree up to permutations. Indeed, an image cannot have more distinct profiles on either side. Equality on both sides requires retaining every distinct profile and merging none. A direct image can always be built by deleting unneeded indices first, then permuting and duplicating. This keeps all intermediate sizes within the larger endpoint area. The search uses swaps and rotations on each axis, deletions and copies, reversing those steps for a forbidden example.

There are 1,226 labeled panels of sides 1 through 4 with area at most nine, in 27 equivalence classes. The learner asks about a remaining class maximizing the smaller number of unresolved classes settled by either reply. Ties favor larger combined reach and then smaller area, height and row-major string with A before S. The comparison scan uses just this final ordering. Each area limit starts with fresh queries. Propagation reuses smaller limits only after checking identical implied labels.

In this finite order, the maximal permitted classes and minimal rejected classes suffice. Each is individually necessary for classifying every small example under the prior. If its label is withheld it can be flipped alone in the quotient without violating closure. The two full closures then also differ on a four-by-four table obtained by repeating its rows and columns.

| Teacher at area nine | Maximal permitted | Minimal rejected | Adaptive queries | Ordered queries | Minimum for full classification |
|---|---:|---:|---:|---:|---:|
| Original | 3 | 6 | 9 | 13 | 9 |
| Expanded | 6 | 14 | 20 | 27 | 20 |

These are realized costs for these two teachers. The same heuristic asks nine questions where six examples suffice for the expanded teacher at area six. A minimal sufficient set is a retrospective teaching cost. Finding one without knowing the labels can cost more.

### Area bounds

Every permitted panel can be generated by repeating its reduced panel, of area at most four or six respectively. The reduced panel has the fewest possible cells for that image.

Three distinct binary rows can be distinguished with two columns. Choose a nonconstant column among the three, then a column separating the tied pair. This gives a three-by-two obstruction whenever the original row limit fails. Transposition handles a column failure. Smaller binary panels are permitted. For example, `AAS/ASA` is the first changed representative in the recorded ordering. All six changed classes are the old minimal rejections and the new maximal permissions.

For the expanded rule there are two cases.

1. If one side has at most two profiles and the other exceeds three, exactly two profiles on the smaller side distinguish all four possibilities on the other. Representatives give a four-by-two obstruction or its transpose.
2. Suppose both sides have at least three profiles. Choose three rows distinguished by two columns as above. Take a third column globally distinct from both. If its restriction is distinct from both, we are done. Otherwise call the column it matches on these rows the first column. Keep two of the three rows, including one where the first two columns differ. Add a row where the third column differs from the first. The retained rows have distinct pairs of initial entries. The new row breaks the equality of columns one and three, which holds in both retained rows. Thus all three rows and all three columns are distinct.

These arguments apply to finite nonempty binary panels. The actual enumeration ends at four by four. A three-by-three identity pattern has no forbidden image of area below nine under the expanded policy. Its four-by-four repetition can therefore remain open at area eight. The nine-cell bound is sharp under the stated prior.

## Controls and verification

[Experiment](experiment.py) checks each table's sign and first conclusive area against direct profile counts for permitted templates and literal subpanels for rejection. It checks both final policies against all 32,768 possible fifteen-entry records, including those with no legal completion. [Audit](audit.py) separately reduces the small examples, tests all column permutations with sorted rows, builds literal subpanel sets, checks each boundary, and reconstructs the tables by index maps and direct placements of forbidden examples. It checks signs, counts and the prediction scores at all nine sizes. It imports neither original module.

- **Positive evidence alone.** The policy allowing every table is consistent with every positive example. No hidden answer is forced. A rule rejecting every unseen pattern already gets the expanded membership list right at six cells by coincidence with the teacher. The same rule at four cells would exclude all 2,016 novel tables.
- **Without repetition.** Give all signed examples up to the cap, allowing selection and permutation only. No training panel contains a four-by-four panel. Positive coverage falls to zero. Every minimal forbidden representative has distinct rows and columns and so must occur at distinct indices in any source. Every forbidden example reduces to such a witness by taking a subpanel. Literal rejection therefore gives exactly the same 63,000 exclusions at nine cells for the expanded teacher and 65,016 for the original. The audit counts literal occurrences. With the membership promise, all withheld answers are unchanged. The comparison uses the complete small-example evidence at each cap. Query savings under the weaker assumption remain unmeasured.
- **Original evidence retained.** At area nine this yields 456 correct decisions and 64 ambiguities on the original 520 tables. Applied outside its domain to the 2,016 novel tables, it gives 96 wrong predictions and 1,920 records with neither completion. The prior collision file matches the exact keys that lose certainty. We never mix contradictory teacher labels into a single run.

The predictor is given fifteen entries and a promise that at least one completion is permitted. An answer is possible when its completion lies outside the rejection set, since the largest compatible policy contains it. The comparison to [explicit repair](../explanation_repair/README.md) uses clean records and full information. Counts here are per true table. The 544 ambiguous tables on the expanded task comprise 272 pairs sharing a visible record. The remaining 1,992 tables each have a unique record. This gives 2,264 distinct records in all.

## Which evidence matters to a prediction?

For each unambiguous record, take its wrong completion and list all the minimal forbidden patterns it contains. A sufficient set of exclusions must intersect every such list. Positive data alone cannot rule out a completion. Any larger forbidden query can be replaced by a minimal forbidden image, which rules out at least the same completions. This reduces the retrospective minimum to a finite subset search. Here the test domain is fixed and every presented record is promised to have a permitted completion. We do not require the selected evidence to certify that promise.

All 64 subsets were tried for the original teacher and all 16,384 for the expanded teacher. The first requires all six exclusions. Four subsets suffice for the second, with a unique smallest subset of twelve among the fourteen representatives. Each of these twelve has at least one wrong completion covered by no other exclusion. The other two cover no wrong completion at all. Each alone is needed to reject 216 private tables. [Deletion counts](deletions.csv) include example IDs and count every such witness.

The full and relaxed policies agree on every one-entry prediction from the expanded test domain. Globally they differ. The relaxed policy admits 432 extra tables, giving **432 new visible records**, each outside the original test domain. [Two-entry code](two_cells.py) checks the entire difference against an independent description. Choose two surjections from the four rows and four columns respectively onto three labels. Mark A on equality, or on inequality. Each choice of sign yields $36^2/6=216$ tables after dividing out the simultaneous relabelings. Row and column patterns recover both partitions and their matching, so those are the only duplicates. The two signs give disjoint reduced patterns.

### Why two hidden entries are necessary and sufficient

Each extra table contains a three-by-three permutation matrix or its complement. Even changing a single entry in that subpanel leaves three distinct rows and columns, since their initial pairwise distances are two. One edit anywhere cannot make the table permitted. For the reverse bound, two labels occur just once among the rows and two just once among the columns. At least one label is a singleton on both axes. Change its unique row to match the row of the other singleton column label. Exactly two entries change. The result has two row patterns and at most three column patterns, hence is permitted. The observed distances all equal two.

More generally, suppose $P$ is a nonempty strict subset of a finite family $Q$ of binary tables. Let $d$ be the least Hamming distance from any member of $Q\setminus P$ to $P$. Hiding fewer than $d$ entries cannot bring an extra completion into any record from $P$. Take a closest pair and hide its $d$ differing entries. No completion in $P$ can agree with the extra table on even one of those entries, since that would reduce the distance. Thus every one of the hidden bits is forced under $P$ and ambiguous under $Q$ on that record. This is an existence result for a mask and record. It does not assert that every mask at that size detects a difference.

Here [all fifteen masks](two_cells.csv) with target 00 did detect differences. At each mask the denominator is distinct fourteen-entry records generated by the 2,536 permitted tables. We enumerate completions under both policies but score only those records. All observed changes of joint possibilities changed the target as well. The tests ask which predictions the two policies justify. They do not by themselves establish which policy governs a real system.

## Reading the files and reproducing the work

- [Questions](queries.csv) lists adaptive submissions and newly settled classes. [Certificates](certificates.csv) lists the necessary small examples for each size. Slashes separate rows.
- [Curves](curve.csv) and [raw text](summary.txt) include the ordered scan, complete classifications and both test groups. The [prediction file](predictions.csv) keeps one row per compatible visible record at area nine. `AS` there means either answer. [Paired results](two_cells.csv) instead use `AS` for one ordered pair, with a vertical bar separating alternatives.
- Table IDs encode A as 1 and S as 0, with row-major cell $4i+j$ at bit $4i+j$ and hidden bits cleared in visible IDs. [Audit output](audit.txt) and [paired output](two_cells.txt) include exact totals.

Use a disposable copy of the research directory at this revision, retaining its three baseline CSV inputs. From `research/distinction_induction` run these commands under Bash. They overwrite the generated CSV and text files in that copy.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -c 'import sys; sys.path.insert(0, "."); import experiment; experiment.run()') > summary.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B audit.py) > audit.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -c 'import sys; sys.path.insert(0, "."); import two_cells; two_cells.run()') > two_cells.txt
```

CPython 3.12.16, standard library, one process at a time, 256 MiB address-space limit and 30 seconds per command. A clean replay with only the four programs and three prior input files reproduced all six CSVs and three text outputs byte for byte. A separate same-author spot check of the paired method enumerated binary tuples, inserted all four possible pairs into each visible record and agreed on all fifteen rows including example IDs. No independent human review is claimed.
