# Evidence for decision inquiry

## Provenance

The [baseline](https://github.com/etblink/relational-intelligence/tree/1f3f57e7fb7cb7bac43efc7afdd2fbe756886293/research/distinction_induction) includes a known pair of policies and their mathematical descriptions. We used that result to design a challenge. The learner receives no prior policy files, role counts, parent witnesses, held-out answers or permission labels. It can enumerate hypothetical tables internally. The synthetic environment supplies only actual outcomes on the fixed project. There are no recording errors or policy changes within a project.

| Stage | Recorded before execution | Evidence |
|---|---|---|
| Initial comparison | [Plan](https://github.com/etblink/relational-intelligence/commit/73323f80ad397c6187ad0bac57dee22647cb2ac4) and [programs](https://github.com/etblink/relational-intelligence/commit/c0b1ada9c43095ba53080534fecf02003e810904) | [Archive, tree, scores and paths](https://github.com/etblink/relational-intelligence/commit/369ad42d0d0fcfc24239e287941bf3682dafcdd9) |
| Separate calculation | [First check](https://github.com/etblink/relational-intelligence/commit/e60a1c305a05fc522c2748ba7a7338ba2df0cc55) and [revised check](https://github.com/etblink/relational-intelligence/commit/447c6e6e6072f172ae85c7355eeb730f93831636) | [First timeout](first_check.txt) and [completed check](check.txt) |
| What can be retained | [Follow-up plan](https://github.com/etblink/relational-intelligence/commit/e56a1466b89916f1614e978e7cf990890974103c) and [program](https://github.com/etblink/relational-intelligence/commit/aa1ad7e022f73b0102d0464f8ae5bfb05612eda1) | [Outcomes](https://github.com/etblink/relational-intelligence/commit/6b87397da76320c8c0e7b81d4c55f6a3b3ef858a) |
| Direct placement search | [Repair plan](https://github.com/etblink/relational-intelligence/commit/6b87397da76320c8c0e7b81d4c55f6a3b3ef858a) and [program](https://github.com/etblink/relational-intelligence/commit/b81d8ab196e794e11c854f926cc85433caf4faac) | [Comparison](https://github.com/etblink/relational-intelligence/commit/4cb596c9523a2066ff9fa8ee65f5be4cf459fcb1) |

The last two stages are prospective follow-ups informed by the preceding results. These are same-author exploratory studies under [minimum sufficient rigor](../L1_ACTIVATION.md#minimum-sufficient-rigor). No independent human review or scientific qualification. L1 remains open. No formal LAB-0, HOST-0, VM, model, deployment, CI dispatch or paid compute.

## Constructing hypotheses from observed actions

[Study](study.py) creates [the archive](archive.csv) with 128 alternating two-by-three and three-by-two projects and seed 20261212. A pass is 1 and a failure is 0. The bit index is row times width plus column, starting at zero. Four-by-four table and mask IDs use an `m` followed by four hexadecimal digits. The hidden position 00 is bit zero. Questions about 01 through 33 use bit indices 1 through 15. The archive contains 768 outcomes. The 10 and 15 costs refer only to new questions per test project, with the same prior history.

The least licensed family P is the union of all images obtained by selecting row and column indices from one historical project at a time, with repetition allowed. Composing two selections gives another selection. Thus the family is closed and any closed family containing the archive must contain it. [Learning code](learn.py) explicitly generates these images. Pure lookup or unrestricted selection **without** repetition produces no four-by-four table from a six-entry history. A learner expecting the archive to cover all possible types would be making an additional assumption.

The archive happens to cover all 13 reduced classes possible at those dimensions. A separate computation checks every prefix by reducing the literal subpanels of each archive item, then matching them to the reduced forms of four-by-four tables. Withholding **all** occurrences of each class in turn costs zero tables for seven classes, 252 for each of four and 504 for each of two. Final coverage is specific to the sampled archive. Every six-entry outcome at either shape is compatible with both hypotheses. No new observation at those sizes could force a choice between them.

### Why the rival is maximal

Let $B$ consist of the tables outside P at Hamming distance one from P. Any such addition changes a possible answer set on a record with one missing entry. No other addition can change one of those sets. There are 18,192 tables in $B$. Without closure 47,344 tables could coexist while preserving the old answers.

To impose closure remove $B$ and every table from which a member of $B$ can be obtained by independent row and column maps. The remainder Q contains P, is closed, and includes every feasible extension. On four indices a map can be implemented by permuting one copy of each distinct input into place and overwriting all remaining indices by copies. The initial forbidden set is invariant under permutations. Undoing every possible copy preserves that invariance. Consequently it suffices to trace inverse copies, replacing either duplicate row or column by every possible value. Smaller panels can be padded by repetition, so working at four by four loses no such obstruction.

The [separate check](check.py) enumerates all binary tables. It identifies P by at most two distinct profiles on the smaller side and three on the larger, and the extra tables by three distinct profiles per side with a reduced matrix having equal row and column sums. These are precisely the two classes from the [previous paired test](../distinction_induction/EVIDENCE.md#why-two-hidden-entries-are-necessary-and-sufficient). Both sets agree table for table with the generated hypotheses. P and Q share the same possible answers on all 2,264 distinct single-entry records from P. Q has 432 additional visible records. Position 00 suffices for reporting by permutation symmetry.

## Choosing observations

For a queried subset $M$ of the fifteen visible positions, an extra table $x$ is still compatible with P if some $y$ in P agrees with $x$ on $M$. [Planner](inquire.py) initially marks each such pair's full agreement mask and propagates compatibility to all subsets. [Budgets](budgets.csv) records, at each size, how many extras are exposed by the first positions in row order, the best fixed subset, and some subset chosen separately for each extra. Masks in this file are full table masks with bit zero cleared.

- All 32,768 masks are covered. No five positions suffice for even one exception. Of the 432 extras, 396 have a shortest witness of six and the remaining 36 require seven. For any fixed fourteen positions at least four extra cases still fit P.
- With $M$ observed and a set of surviving extras, stop if no extra remains or no P table remains. Otherwise a depth-$d$ strategy exists exactly when some unobserved position has a depth-$(d-1)$ strategy for both replies. A reply impossible under one side ends the comparison. The surviving extras all agree on $M$, so if one matches a P table there, all do.
- A branch fails early if even one surviving extra has no individually distinguishing extension within the remaining budget. This is a necessary condition only. The planner still checks both branches of each proposed question. It orders questions by remaining overlap, larger branch size and position. It tries depths seven through ten. The first successful [tree](tree.csv) has 540 leaves with depths six to ten. It minimizes worst-case depth for this task. It was not optimized for average cost, each earlier budget or conditional target accuracy.

The separate check starts from all visible P records as a bit vector. Hiding a coordinate duplicates each surviving record across both values. Traversing all subsets in this way verifies every row of the fixed comparison and obtains the exposed extras for every nine-position mask. For each prefix mask, union those extras over all nine-position supersets. A surviving extra absent from this union is a witness against every continuation along that extra. Otherwise an adversary wins only if **every** next question has at least one reply that still defeats the strategy. At depth nine the mask itself decides. This proves within the enumerated domain that nine cannot guarantee detection. Any shorter successful strategy could be padded to nine.

The first adversary implementation reached the time limit after checking the tables, tree and fixed masks. It did not complete the lower bound. The replacement grouped all witnesses by mask using the 512 submasks of each of 5,005 endings. It completed under the original limit. The [first attempt](first_check.txt) remains available. No score, budget or hypothesis changed.

## Interpreting the tree and its failures

The [case records](cases.csv) give the observed mask, passed bits, terminal branch and possible hidden values under Q. All 2,968 in-scope tables are included. The [full scores](scores.csv) count every one of the 65,536 tables by group, branch, number of replies and target result. [Run output](results.txt) includes example keys. The separate checker partitions the full universe by the serialized tree and verifies every terminal set and prediction. It also checks that no target or repeated question was asked.

| True group | Routed inside P | Routed outside P | Definite correct under Q | Definite wrong under Q | Uncertain under Q |
|---|---:|---:|---:|---:|---:|
| P | 2,536 | 0 | 552 | 0 | 1,984 |
| Q additions | 0 | 432 | 300 | 0 | 132 |
| Outside Q | 34,584 | 27,984 | 13,356 | 14,208 | 35,004 |

The first two columns count terminal branches. The remaining columns score the same tables again for a different question. The label `inside` means some P explanation still fits the answers. The label `outside` means no P table fits. Neither label identifies a governing policy. Under the Q promise the hidden answer is definite when all Q tables in the leaf agree. Without that promise the universal policy remains consistent with the historical evidence. It admits both values of the withheld entry on every record. For example, `m002f` and `m002e` give identical visible answers. Only the former belongs to Q. Predicting A for both fails on the latter.

The six-question path on `m2429` reads 01 S, 02 S, 11 A, 12 S, 03 A and 22 A. These replies force three distinct reviewer profiles and three distinct topic profiles by pairwise disagreements, which eliminates P. Both hidden answers are still possible in Q. The position chosen after the first two answers changes with the evidence. After 01 S and 02 A it asks about 03 instead of 11.

## Retaining a pattern without trusting the rival

[First continuation](revise.py) regenerates the two hypotheses and reduces the proposed extras by dropping duplicate rows and columns and canonically ordering profiles. This yields two templates, three by three with one or two passes per row and column. Because their rows and columns are distinct, generating either from a table requires a literal placement in it up to reordering.

Consider all binary completions consistent with the answers so far. A new template is licensed under the prior alone exactly when **every** completion contains it. Sufficiency follows from closure. For necessity choose a completion missing it. The closure of that completion together with the history, taking images of each project separately, is an explanation omitting the template. This argument assumes all projects obey a common closed family. It makes no cross-project independence or frequency claim.

A separate subpanel count checks all sixteen three-by-three cuts of every full table, then intersects the resulting facts over completions. At the original stopping time no individual template is forced on any outside leaf. With fifteen positions known, only the two completions differing at 00 need comparison. On 324 of the 432 extras this forces a template. On the other 108 neither template is guaranteed. On `m112c` the three distinct rows with one pass per row can be seen by selecting rows 0, 1, 2 and columns 0, 1, 2. Flipping 00 gives `m112d`, which contains neither template.

The [first results](revision.txt) and [costs](revision.csv) use a continuation restricted to still compatible extra tables. It asks for one missing decision at a time in the easiest surviving placement, prioritizing fewer missing cells, lower numeric mask, lower pass bits and lower position. It retains only fully observed occurrences. The original row-order control continues until a witness or exhaustion. It uses 2,138 additional replies on the 432 extras and 181,830 on the detected cases beyond Q.

After seeing the misses, the [second continuation](local.py) considers each possible placement separately, regardless of evidence outside the placement. Its row-order control now also stops as soon as no placement is possible. All methods use the same original tree and exclude 00. Both programs check every retained pattern against compatible full completions. The second reproduces the guided distribution before comparing the alternatives.

| Projects routed outside P | Method | Retained a witnessed pattern | Additional replies | Mean per project |
|---|---|---:|---:|---:|
| 432 extras | Guided by Q | 324 | 1,054 | 2.44 |
| 432 extras | Direct placement | 324 | 1,196 | 2.77 |
| 432 extras | Row order, early stop | 324 | 1,838 | 4.25 |
| 27,984 beyond Q | Guided by Q | 3,124 | 45,298 | 1.62 |
| 27,984 beyond Q | Direct placement | 6,040 | 109,332 | 3.91 |
| 27,984 beyond Q | Row order, early stop | 6,040 | 136,602 | 4.88 |

Means include projects on which nothing was retained. A stop after no placement remains is justified only for this literal-witness procedure. The agreement with the all-fifteen ceiling is a result on these cases. We make no general claim that literal witnesses are necessary for logical implication from incomplete data. [Comparison counts](local.csv) and [example](local.txt) preserve the extra costs and recovered cases. The initial search still overlooks 34,584 out-of-family tables. No policy is identified merely by confirming one pattern.

## Reproduction

Copy the six Python files in this directory into a new empty directory and run the following there under Bash. The programs regenerate the seven CSVs and four text results. The archived first timeout is separate.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import study; study.run()') > results.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u check.py) > check.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import revise; revise.run()') > revision.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import local; local.run()') > local.txt
```

Local CPython 3.12.16, standard library only, one process at a time and 256 MiB address space per invocation. All eleven current output files reproduced byte for byte in a clean directory. The checker shares the task assumptions and authorship. The follow-ups reuse the original tree, the same generated hypotheses and the three-by-three reference counter. The evidence supports only the stated finite comparisons.
