# Evidence for checking unreliable reports

## Scope and sequence

The [study](README.md) follows [continued inquiry at the baseline](https://github.com/etblink/relational-intelligence/tree/c74a3eecf00d5fefcd806ec0fe207edd64248c6f/research/continued_inquiry). It keeps the prior diagnostic semantics and withholds 00. The earlier [correction experiment](../explanation_repair/README.md#a-contradiction-can-have-more-than-one-cause) provides a comparison of aims. Its smaller role family and alternative causes give different counts.

| Stage | Plan before that stage | Source and results |
|---|---|---|
| Diagnosis | [Initial plan](https://github.com/etblink/relational-intelligence/commit/5edc6e24db4acde2e16b0a52f7b38d3627169984) | [Panel generation](https://github.com/etblink/relational-intelligence/commit/43c4666f9c7f0ca197695a6f2f27dad199a4d6d3) · [Census](https://github.com/etblink/relational-intelligence/commit/0e2fd358a03fd032389391454765bc26a4109752) · [Planning](https://github.com/etblink/relational-intelligence/commit/b482ed31c6fc8b5c0e23850387d65a856c6925c5) · [Costs](https://github.com/etblink/relational-intelligence/commit/6f0940ab613be0f866f04ef11295dc7846f64e39) |
| Execution and reference | Initial plan | [Replay](https://github.com/etblink/relational-intelligence/commit/352d5dc32abeecc17634f6acba9f749fc3d60cfc) · [Separate calculation](https://github.com/etblink/relational-intelligence/commit/e44c3826846796fa37c57c3b884446bb00722f79) · [Reference result](https://github.com/etblink/relational-intelligence/commit/cff0776bd72bd8488ad8934f4864f8e6b3d64927) |
| Relative frequency | [Weight plan](https://github.com/etblink/relational-intelligence/commit/cff0776bd72bd8488ad8934f4864f8e6b3d64927) | [Weighted solver](https://github.com/etblink/relational-intelligence/commit/e69131d15c5b107bc8712612a4be553ff41a7a4f) · [Bounded rerun](https://github.com/etblink/relational-intelligence/commit/f1657b3be2a68dcdb061d3c3758bee10faeda83f) · [Results](https://github.com/etblink/relational-intelligence/commit/650611387f221e092f12186367764bfceed3348e) |
| Learning a pattern | [Retention plan](https://github.com/etblink/relational-intelligence/commit/650611387f221e092f12186367764bfceed3348e) | [Pattern search](https://github.com/etblink/relational-intelligence/commit/1598dd4ae4d15a05767bcc8c446917c3516cf240) · [Results](https://github.com/etblink/relational-intelligence/commit/c246cabf82372cfe000c30b4363670d11740f23e) · [Cross-check](https://github.com/etblink/relational-intelligence/commit/01a43cf724a4e6666271dfb2f02d8334f61a1b3e) |
| Uncertain participants | [Witness plan](https://github.com/etblink/relational-intelligence/commit/c246cabf82372cfe000c30b4363670d11740f23e) | [Disturbances](https://github.com/etblink/relational-intelligence/commit/e51f90c94b1c1ddc7bbc7b096dccada243ae7619) · [Results](https://github.com/etblink/relational-intelligence/commit/35ae8dda3b1953b45e4191d0999813ecda4425a0) |
| Reviewer count | [Transfer plan](https://github.com/etblink/relational-intelligence/commit/35ae8dda3b1953b45e4191d0999813ecda4425a0) | [Counting rule](https://github.com/etblink/relational-intelligence/commit/b4e9271e1eed48b99744c4f391381d1326abe419) · [Direct comparison](transfer.txt) |

The follow-ups used earlier results. The general argument below was motivated by the first robust example. These are same-author, finite synthetic calculations under [L1](../L1_ACTIVATION.md#minimum-sufficient-rigor). No scientific qualification, formal LAB-0, HOST-0, VM, model, paid compute, CI dispatch, gate change or operational revision to P.

## Evidence available to the learner

[Panel generation](panels.py) reconstructs P from the [128-project archive](../decision_inquiry/archive.csv) by taking all independent ordered row and column selections with repetition from each project. The 2,536 complete tables give 2,264 distinct visible records V when 00 is removed. Every table in P has at most three distinct profiles on either axis and at most two on one. [Replay](replay.py) and the [reference](reference.py) compute membership from this profile criterion separately from the archive.

Each 16-bit table uses bit $4i+j$ for reviewer $i$ and topic $j$. A is 1 and S is 0. The code `m` followed by four hex digits identifies a table or mask. On visible records bit zero is cleared as a placeholder. The learner has fifteen recorded replies before it begins checking. It never asks for the missing one. Costs from [the previous acquisition task](../continued_inquiry/README.md) cannot be compared directly to these extra checks.

For recorded panel $y$, let $R_c$ reverse the visible bits of a single reviewer and $E_e$ reverse one visible entry. Each family also has an empty mask at index zero. In the code, calibration index 1 denotes reviewer 0, and copy indices 1 through 15 denote table bits. The possible corrected visible records are

$$
x(c,e)=y\mathbin{\oplus} R_c\mathbin{\oplus} E_e.
$$

Both changes may affect the same coordinate. Every setting is possible before checks since the underlying project can be arbitrary. Checking a source asks whether its raw bit was copied incorrectly. Calibrating a reviewer asks whether their convention was reversed on a known example. Each test is reliable and costs one. Neither test directly reveals membership in P. These capabilities and the two error bounds are supplied. A shared unreliable source, an incorrect calibration or more extensive damage may defeat the guarantee.

There are 32,768 recorded panels and 80 settings per panel. Each setting allows two true tables distinguished only at 00. The decision is **whether the corrected visible record is outside V**. This is equivalent to neither hidden value being compatible with P. No procedure using these tests can identify a violation confined to the hidden value when the visible record is in V. No particular true cause can be inferred from the frequency of hypothetical alternatives alone.

## Choosing what to check

For each $y$ the learner constructs a five-by-sixteen matrix with a 1 exactly when $x(c,e)$ fits V. [Alternatives](alternatives.csv) reports which single or joint changes reverse the recorded verdict. The two nondefault changes in a joint alternative are both present. A positive entry in this category need not exclude single-error alternatives.

For `m027c`, the visible rows are `?SAA / AAAS / SASS / SSSS`. Neither a single copied bit nor a reversed convention by itself can restore a fit. Direct enumeration gives exactly five repairs.

| Entry copied incorrectly | Reversed convention could be |
|---|---|
| 13 | Reviewer 0, 1, 2 or 3 |
| 31 | Reviewer 0 |

If both sources are accurate, none of the five survives. If 31 was miscopied, check the convention of reviewer 0. If 13 was miscopied, any reversed convention could explain the conflict. For example, correcting 13 and reversing reviewer 0 gives `m02f2`, which fits V. The program's [chosen path](benchmark.txt) tests 31 first. It assumes nothing about the truth of these alternatives until a check returns.

[Trusting all recorded values](trust.csv) gives 135,360 false refutations and 135,360 missed visible conflicts across the full comparison. Even perfect knowledge of just the copy location leaves both visible verdicts possible in 278,400 settings. Perfect knowledge of just the convention leaves both possible in 1,205,440. These are world counts including repeated unresolved transcripts. [Census](census.txt) also records 16 observed fits that remain fits and 10,632 observed conflicts that remain conflicts under every allowed correction.

### Exactly how many checks are needed on a clean record?

Call a correction adverse when its verdict differs from the uncorrected verdict. To certify the uncorrected verdict on a path with no detected fault, the questions asked must meet every adverse correction. Otherwise an untested correction would produce exactly the same replies. Conversely, meeting them all suffices. If a check detects a fault, the procedure can switch to resolving the remaining channel.

Every adverse single change forces a check of its location. Discard all joint alternatives already covered by those checks. The rest form a bipartite graph between reviewer calibrations and source entries. The learner tries each of the 16 subsets of reviewers, adding the remaining mandatory entry checks, and chooses the smallest cover. A separately computed set of disjoint edges requires at least one distinct check per edge. [Replay](replay.txt) checked that this lower bound plus the mandatory singles equals the constructed cover on every panel.

Across 32,768 no-error paths the minimum totals 81,110 checks. On 15,190 panels, considering only single changes misses necessary tests. The joint alternatives require 23,582 extra checks in total. [Histogram](minimum.csv) includes no-error paths requiring all 19 checks. These are per-record lower bounds under uncertainty, even though the record is in fact correct.

### Exact adaptive strategy

The [planner](decide.py) works with the remaining rows and columns. A constant rectangle needs no test. Otherwise a query singles out a nondefault row or column, with two possible successors. Minimize the current rectangle's weight plus both successors' costs. Necessity follows because every sound tree has a first check. Sufficiency follows by concatenating the two optimal continuations under that check.

When a fault is found, one coordinate is known. In the remaining line, test the $k$ locations whose verdict differs from that line's no-fault value. Each is necessary on the path with no further match. All have equal nondefault weight. With total line weight $N$, the sum over replies is $kN-k(k-1)/2$. This also covers nonunit weight on the no-fault choice. After a negative check remove the tested possibility and recurse. The implementation shares states differing only by permutation of equivalent query locations. The default option remains distinct in both directions.

The [comparison](benchmark.py) minimizes total checks, then clean-path checks. The [701 matrix forms](shapes.csv) represent sorted nondefault columns of verdict changes relative to the observed verdict. Each row's effort is a total over 80 settings for one panel, with a separate multiplicity. The best fixed set has to test each nondefault row differing from the default row and each nondefault column differing from the default column. Skipping one leaves opposite verdicts indistinguishable for some value of the other coordinate. The staged controls resolve a specified channel completely before asking only relevant questions in the other. They can therefore be unnecessarily costly on constant matrices.

Under equal setting weights, out of 32,768 panels the minimum-total objective requires beginning with a source comparison on 14,526 and a calibration on 6,802. Either can begin an optimum on 792. The other 10,648 need no check. The [exact costs](costs.csv) include 5,838,992 checks across 2,621,440 settings. A full replay via the two callbacks checked all verdicts, legal locations and costs. On 135,600 settings the chosen paths determined both locations or established their absence. The rest settled the visible verdict while some uncertainty about faults remained. This count describes the chosen optimum. It is not a minimum number of full diagnoses.

The separate reference retains fixed groups of comparable columns and computes both positive and negative successor states explicitly. It derives the visible family by string slicing and groups equivalent matrices under nondefault row permutations. It [matched](reference.txt) costs and optimal opening types across 701 forms in 181 orbits.

## Sensitivity to fault frequencies

[Sensitivity code](sensitivity.py) uses weights $R$ for no convention fault and $T$ for no copy error. Specific nondefault values each weigh one. Multiplying these independent channel weights gives fault rates $4/(R+4)$ and $15/(T+15)$. Each recorded panel receives equal total weight. Every fixed correction is a permutation on the visible universe, so the implied corrected panels are also uniform. These scenarios test sensitivity to assumed error rates. We have no measurements of prevalence. All policies must remain correct on all 80 settings.

| Convention fault | Copy error | Optimized for scenario | Use original policy | Minimize clean effort first |
|---:|---:|---:|---:|---:|
| 80% | 93.75% | 2.2274 | 2.2274 | 2.2392 |
| 10% | 10% | 2.4538 | 2.5620 | 2.4545 |
| 10% | 1% | 2.4755 | 2.5915 | 2.4765 |
| 1% | 10% | 2.4446 | 2.5710 | 2.4517 |
| 1% | 1% | 2.4732 | 2.6007 | 2.4733 |

The policy in the last column minimizes clean-path checks, breaking ties by unweighted total. The original policy accepts a longer clean path on 1,490 panels to improve the total across settings. On clean records, it uses 85,360 checks in total compared with the clean-path minimum of 81,110. On `m03ce` it takes 19 checks if all reports are clean. With 1% errors in each channel the optimizer calibrates the four reviewers and checks entry 01 on the clean path. Over all settings of that panel this changes the weighted mean from 18.8752 to 5.1144. All four rare-fault scenarios attain the clean-path minimum on every panel. The results do not imply that one ordering works best across arbitrary fault processes.

[Exact weights and totals](sensitivity.csv) · [Run output](sensitivity.txt) · [Portable policy costs](portable.csv). The four numbered columns per portable policy give total checks on no fault, copy only, convention only and both, respectively, before applying weights. Solver values were checked against the separate recurrence and by reweighting executed checks.

## What may be retained?

For a complete corrected table, take all patterns obtainable by independently selecting and repeating rows and columns. A new minimal pattern lies outside the historical family but deleting any row or column gives a historical pattern. It has no duplicate profile, so it must occur on distinct indices in any source. [Pattern discovery](retain.py) enumerates rectangular reductions of P, tests minimality and identifies reorderings. This recovers [fourteen templates](templates.csv). [The checker](check_retention.py) takes the older [independent input catalog](../distinction_induction/certificates.csv) from the expanded, area-nine boundary and directly enumerates placements and unrestricted remaining bits. The two routes agree on the entire visible domain. The previous catalog was withheld from the learner.

For each setting, intersect the patterns of its two hidden completions. At a check transcript, intersect those sets over every setting still consistent with the answers. Under the closure rule a template belongs to every compatible policy exactly when it survives this intersection. To see necessity, take a completion that omits it. The union of the historical family and the images of that completion is closed and omits the template. Sufficiency follows from closure. Every new pattern contains a minimal new one by repeated deletion. Consequently an empty intersection rules out committing to a particular new positive pattern under this rule. It can still leave a justified disjunction.

| First point where a specific new pattern can be identified | Conflict settings |
|---|---:|
| Before checking | 30,720 |
| After the equal-setting diagnostic policy, excluding the preceding row | 96,018 |
| More information required, possible with full correction | 2,250,222 |
| Impossible even after full correction with 00 hidden | 63,360 |
| Total | 2,440,320 |

We measure the second row at the end of the chosen decision tree. An earlier question along that path might already have sufficed. The classification depends on the selected tie breaking. The [transcript check](check_retention.txt) reconstructs the alternatives from observed matches. [Totals](retention.csv) and [examples](retain.txt) preserve all four outcomes.

For each clean conflict, the learner can choose a proposed template shared by both hidden completions. For that template, mark every correction that could remove it. The same covering argument gives the minimum clean-path verification cost. Minimize across templates. A separate disjoint-edge calculation verifies the resulting [cost histogram](clean_proofs.csv), where −1 means no specific template can be established. Among 29,712 panels where a specific addition is possible, the minimum totals are 48,132 checks for a conflict and 238,236 for a template. On 29,184 of those panels, naming a template strictly costs more.

### Three ways the evidence can differ

- On `m002c`, suppose reviewer 2 used the reversed convention and all four entries on topic 1 were copied correctly. The five checks leave twelve possible copying settings, including no copying mistake. After calibration topic 1 reads S, A, A, S down the rows. Topics 2 and 3 both read A, S, A, S before any copy correction. At least one of those two columns is accurate. Pairing it with topic 1 establishes `AA/AS/SA/SS` regardless of 00. Here the pair consists of topics, with the four combinations occurring across reviewers.
- On a clean `m0024`, checking the four copies at 02, 03, 11 and 13 suffices to establish the conflict. Proving the particular pattern `ASS/SAS/SSS` takes ten checks at minimum. One proof calibrates every reviewer and verifies the six copies at 01, 02, 03, 11, 12 and 13.
- On `m0002`, suppose the copy of entry 10 is wrong and every convention is correct. Even if the learner knows both facts, the two complete tables `m0012` and `m0013` are indistinguishable. Their sole minimal patterns are `ASS/SAS/SSS` and `AAS/ASS/SSS`, respectively. Both refute P. Choosing either particular pattern could still be wrong.

## Why the counting rule works

Consider exactly four binary topics and any finite number of reviewers. Call a pair a witness if its four joint answers comprise AA, AS, SA and SS. Treat incomplete entries as free to take either value. A robust conclusion must hold for every completion. The following calculation concerns this specific pattern.

1. Each row of a witness must have two As and two Ss. Otherwise one answer cannot occur twice in that row. An incomplete row can always be completed to an unbalanced row by choosing a count other than two. All incomplete rows can be made unbalanced simultaneously.
2. Each fully observed balanced row picks one of three partitions according to which other topic has the same response as topic 0. Complementing an entire row preserves the partition. Two balanced rows witness all four joint answers exactly when their partitions differ. Indeed their sets of two A positions are then neither equal nor complementary, so they intersect in one position.
3. Let $n$ count the fully observed balanced rows and let $m$ be the largest of the three partition counts, zero if there are none. If fewer than $n-m$ distinct reviewers are damaged, more than $m$ original balanced rows survive. At least two have distinct partitions. This survives even arbitrary changes on the damaged rows and arbitrary whole-row reversals on all rows.
4. Conversely, keep a largest partition. For each fully observed balanced reviewer outside it, flip one entry. Those $n-m$ rows become unbalanced. Complete any partial rows to be unbalanced. No witness remains. The bound is tight even if only one entry per damaged row can change.

Thus a witness is guaranteed for damage to at most $t$ reviewers exactly if $n-m>t$. This is an existence statement. With one allowed copied error no fixed pair is guaranteed, since changing one bit of one of its balanced rows destroys the witness.

For the original masked four-by-four panels, surviving one damaged reviewer requires that the three fully observed reviewers realize three distinct partitions. There are $3!$ assignments of partitions, $2^3$ orientations and $2^3$ possibilities for the visible part of reviewer 0. The product is 384. Exhaustive checking also establishes that no other minimal template is guaranteed before checks under the original fault model. That last statement requires enumeration in addition to the counting argument.

[Witness test](witness.py) · [Results](witness.txt). The stronger test covered 384 panels, 16 combinations of row conventions, 53 distinct within-row error masks including no error and two hidden values, for 651,264 settings. Every setting retained a witness. With one visible bit changed on each of two different rows the guarantee can fail on every panel. Without convention reversals, 228 of 384 can even return to P. With at most one reversal, all 384 can.

For example, take `m3560` from the report. Change entries 22 and 31 and complete 00 with A. The result is `m1161`, whose rows are ASSS, SAAS, ASSS and ASSS. It has two distinct rows and three distinct columns, so it fits P. Changing 10 and 20 instead with 00 set to S yields `m3470`. The four-combination pattern disappears, but this second table still lies outside P.

[Counting implementation](transfer.py) · [Comparison results](transfer.txt). The general argument does not depend on the number of reviewers. The direct search used every multiset of up to eight rows drawn from eight binary profiles modulo complement. It searched actual reviewer deletions, checked that single-bit changes suffice on the removed rows, and matched 12,870 cases. A twelve-reviewer example with partition counts 3, 3, 3, two unbalanced rows and one incomplete row requires six damaged reviewers to erase the guarantee. The proof assumes four topics and freely completable unknowns. It does not extend automatically to other numbers of topics or other fault models.

## Reproduction and limitations

Use a disposable copy of the Python files in this directory with the two baseline CSVs in sibling directories as linked above. Run the following from the copy under Bash and CPython 3.12.16. Outputs in that copy are overwritten.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import census; census.run()') > census.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import benchmark; benchmark.run()') > benchmark.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import replay; replay.run()') > replay.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import reference; reference.run()') > reference.txt
for batch in 0 1 2; do
  (ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import sensitivity; sensitivity.run(int(sys.argv[1]))' "$batch") || exit $?
done > sensitivity.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import retain; retain.run()') > retain.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import check_retention; check_retention.run()') > check_retention.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import witness; witness.run()') > witness.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import transfer; transfer.run()') > transfer.txt
```

The first combined weight run reached the time limit. [Partial output](weight_timeout.txt) is preserved. The rerun used three batches with the same settings and 30-second limit per invocation. Each command used the standard library, one local process and a 256 MiB address-space ceiling. Clean copies reproduced the ten CSVs and nine current text results byte for byte. The historical timeout is separate. Same-author checks use different calculations and shared data. The learner is given the fault types, reliable check channels and closure assumption. The counting rule was derived by the investigator after observing the pattern. No claim follows that a system independently invented that theorem or that real reviewers obey the assumed model.
