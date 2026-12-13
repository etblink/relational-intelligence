# Evidence for constructing and testing repairs

[Study](README.md) · [Previous case at the baseline](https://github.com/etblink/relational-intelligence/tree/8459d38d58545f78d661e89f3d7913b5ad2a4043/research/source_inquiry) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

## One table, two answers

All indices start at zero. S is zero and A is one. Entry $(i,j)$ is bit $iw+j$ at width $w$. The 3 by 3 codes are decimal. Four-by-four codes use hexadecimal after an m. `m12de` and `m12df` are the S and A completions of the visible target. We calculate possibilities under both completions without observing a true answer.

The parent in the [study](README.md) is `AAAA/AAAS/AASS/ASSA/SSAS/SSSA`. Each digit below selects an entire row or column. These maps can coexist. The last two rows of the table are alternatives.

| Project | Rows | Columns | Result |
|---|---|---|---|
| B | 435 | 021 | SAS / ASS / SSS |
| C | 542 | 023 | SSA / SAS / ASS |
| D | 031 | 013 | AAA / ASA / AAS |
| Source sample | 5253 | 3012 | ASSS / SAAS / ASSS / AASS |
| Follow-up | 0123 | 0123 | AAAA / AAAS / AASS / ASSA |
| Y under S | 3154 | 2300 | SAAA / ASAA / SASS / ASSS |
| Y under A | 0154 | 2300 | AAAA / ASAA / SASS / ASSS |

The source sample is catalog item 21. It differs from the original visible report only at bit 10. The follow-up has the form `AAAA/AAAS/AASS/ASSA` in [patterns.csv](patterns.csv). It has no support from the original pairs or the sources minimal for A. The same table supplies both Y assignments. Any number of future projects generated independently of this assignment can be identical in these two worlds. Their likelihood is unspecified.

[All maps](all_maps.csv) · [External samples](sample.csv) · [Matched selections](alignments.csv). The last file gives one witness per qualifying table, not a count of assignments.

## Constructing repairs

Each group of projects may draw on the [128 historical projects](../decision_inquiry/archive.csv) and one extra parent. Initially all projects share the same extra parent. A historical image places no restriction on the extra parent. B, C and D as copied and both completions of Y are outside the archive. B and Y's visible cells are trusted. The separate report `?SSS/SAAS/ASAS/AASS` allows no reversal or one whole reviewer reversal, no visible error or one visible error, and either hidden bit. These $5 \times 16 \times 2$ choices form the [catalog](../linked_projects/EVIDENCE.md#what-the-source-permits). Its fault allowance is separate from the 18 fallible entries in C and D.

For each project take the union of supporting parents over completions of its untrusted entries. Within each group intersect those sets. A nonempty intersection is necessary and sufficient because projects may select different rows and columns. A pairwise test can miss an obstruction. For example, each pair of B, C and visible Y admits a common parent. B and Y require S together, while C and Y require A together.

A repair records separated project pairs and withdrawn cell assumptions. No numerical exchange rate between them is imposed. The [search](repairs.py) shrinks a failing group by dropping projects and freeing cells while the conflict persists. A feasible refinement must split that smaller group or release at least one of its remaining implicated cells. Any multiway split separating members of the conflict refines some binary cut in the search. Branching over those cuts and implicated cells therefore preserves a path to every minimal solution. Relaxation is monotone, so a superset of a known solution need not be searched. Every released bit in a minimal solution must actually flip. Keeping it unchanged would give a solution with fewer withdrawals.

The [separate enumeration](enumerate_repairs.py) generates ordered selections directly, then tests all 15 partitions, both target values and all $512^2$ pairs of corrected reports. It marks strict supersets of feasible masks and refinements of coarser feasible partitions. The remaining minima, answer sets, parent witnesses and minimum costs agreed in every scope. The methods share inputs and authorship.

| Scope | Search states visited | Minimal repairs | Fewest changed copies with at most 1 / 2 / 3 / 4 parents |
|---|---:|---:|---|
| Accurate, answer hidden | 7 | 3 | impossible / 0 / 0 / 0 |
| Fallible, answer hidden | 729 | 176 | 2 / 0 / 0 / 0 |
| Require S | 434 | 177 | 2 / 1 / 0 / 0 |
| Require A | 423 | 59 | impossible / 0 / 0 / 0 |

These are four separate searches. Minimality after fixing an answer can differ from minimality before doing so. [Repairs](repairs.csv) give one ordered parent list per supported answer. [Conflicts](conflicts.csv) count branches using each obstruction. [Minimum costs](frontier.csv) use −1 for impossibility. [Search totals](repairs.txt) · [Labelled check](enumerate_repairs.txt).

On accurate copies the minimal partitions are BC/DY (parents 64 and 54, A), BD/CY (8 and 125, A), and BY/C/D (17, 6 and 8, S). D and C cannot share a catalog parent and neither shares one with the S completion. Restricting to two parents supplies the previous study's A. If C's top left entry changes, B/CDY becomes possible with parents 0 and 54 and answer A. If C00 and D01 both change, a single parent 17 supports S. Counting explanations does not supply probabilities.

## Choosing a check

A check compares one copy with its authoritative value. The verdict asks whether the corrected projects still require a split within the catalog. It does not identify how many sources actually existed. Of 262,144 original pairs, 153,664 admit a single parent. Of the other 108,480 pairs, 108,479 involve actual copying errors. Every single-error case still requires a split. Of 153 two-error cases, 54 restore a fit. [Outcomes by error count](copies.csv).

The initially minimal list contains only 133 distinct exact correction patterns. Mask 1029 changes C00, C02 and D01, yielding C = 81 and D = 237. It permits one parent but is absent from the list because C00 and D01 alone restore a fit. The [adaptive trace](trace.csv) settles the structural question after 11 checks without inspecting C02. On 150,056 of the 153,664 fitting pairs, no initial minimal single-parent mask matches even the replies seen when this strategy stops. This measures a frozen list's loss of coverage. It is not an error count for the adaptive procedure.

### Minimum proof of incompatibility

B and the visible target permit parents 17 and 25. Their sets of 392 possible small projects, including history, are identical. Thus a single parent fits exactly when both corrected reports belong to this set. Every minimal way to restore a fit changes one of the nine cells of C and either one of D01, D02, D10, D11, D20, D22 or two of D00, D12, D21. This gives $9(6+3)=81$ choices. Both selection routines checked the factorization.

To rule out a fit when checked entries agree, a fixed set must meet every one of those 81 masks. If it misses one, that correction is still possible. Any actual correction restoring a fit contains a minimal one, so this condition also suffices. To succeed with up to one checked discrepancy while keeping unchecked cells unrestricted, the fixed set must meet each mask twice. The three smallest sets for the two objectives use eight and seventeen checks respectively.

An adaptive strategy asks the six individual D positions first. A discrepancy there makes it sufficient to check all of C on paths without further discrepancies. Otherwise ask two of the three remaining D positions, adding the last if either differs. With two discrepancies one can always continue to a full audit. This gives eight checks on the clean path and at most fifteen with one discrepancy.

For the lower bound, follow the clean path. It must eventually cover all of C or all six individual D positions. Change the last reply of whichever set it completes first. If C completes first, C now fits and eight D checks are necessary, costing at least seventeen in all. If the six D positions complete first, D now fits and all nine C positions are necessary, costing at least fifteen. Soundness on arbitrary unchecked cells is essential to this argument. [Dynamic calculation](proofs.py) · [Fixed sets](proofs.csv) · [Adaptive paths](paths.csv) · [Optima](proofs.txt).

### Effort across all pairs

The [adaptive heuristic](recheck.py) assumes unchecked copies tentatively agree, then recomputes the minimal changes that could reverse the current verdict. If both projects fit, either one can break the fit. If either fails, every failing project must be repaired. The program checks the most frequent cell in these alternatives, breaking ties in row order. It stops once no completion can change the verdict. The joint task also requires finding a discrepancy or certifying that none exists.

| Strategy | Mean for structure | Clean | Worst with one error | Worst overall | Mean for structure and any error |
|---|---:|---:|---:|---:|---:|
| Full audit | 18 | 18 | 18 | 18 | 18 |
| Row order with early stopping | 14.68 | 9 | 18 | 18 | 14.68 |
| First minimum clean proof, then row order | 15.79 | 8 | 17 | 18 | 15.80 |
| Recompute after every reply | 13.58 | 8 | 17 | 18 | 13.58 |

The three middle cost columns refer to structure alone. Uniform weighting of error masks is artificial. The clean proof first was worse on average than row order. Recomputing also lost to row order with all 18 entries wrong, 12 checks versus 9. It misses the 15-check optimum on one-error paths. A second calculation [replayed the choices](verify_checks.py) and verified every completion at every leaf against labelled maps, with no repeated queries or incorrect decisions. It shares the choice function. [Totals](strategies.csv) · [By number of errors](effort.csv) · [Replay](verify_checks.txt).

## Constructing a source outside the catalog

Here both copies are accurate. First drop the external source report entirely. Both Y completions have four distinct rows and three distinct columns. Up to relabelling, that rectangle must occur in every fitting table. The [first search](construct.py) fills in extra rows and columns through five by five and tests all small project patterns. Even a freely chosen four-by-four table fails, so no relabelling or additional errors in the external report at that size could suffice. The distance fields in [tables.csv](tables.csv) are therefore inapplicable. [Selections](selections.csv) · [Search counts](construct.txt).

The [second search](dimensions.py) enumerates sets of binary rows at a fixed width and extends each requested row over unused columns. It also transposes the problem. Repeated profiles can be dropped without losing any project because selection allows repetition. At width $w$, at most $2^w$ distinct rows are necessary. Five by five works for both answers. Consequently any other minimal dimensions have width three or four, or height four. The second search covers all these cases and checks the entire bounded list. A dimension pair is minimal for an answer when no fitting pair is at least as small on both axes and strictly smaller on one.

| Answer | Rows × columns | Tables up to separate row and column permutations | Also fit the external report as a sample |
|---|---|---:|---:|
| A | 4 × 5 | 2 | 2 |
| A | 5 × 4 | 3 | 3 |
| A | 7 × 3 | 1 | 0 |
| S | 4 × 6 | 25 | 25 |
| S | 5 × 5 | 172 | 169 |
| S | 6 × 4 | 58 | 48 |
| S | 7 × 3 | 1 | 0 |

The seven-by-three source is the same for both answers. The report rules it out because each of the 160 possible reported tables has four distinct columns. Treating this report as a selection from a larger source is a new assumption. The filter asks whether at least one of the 160 can be selected, with the original bounds intact. The retained tables still attain each listed minimum except the eliminated width three. [All minima](minimal.csv) · [Dimension check](dimensions.txt) · [Sample choices](sample.csv).

## What another project can establish

For each retained parent take the union of its images and historical images. For each of the [64 compatible pairs](pairs.csv) use both parents and history. Each additional project still selects just one parent. Unions across explanations answer an existential question about **one** additional project. For a sequence, the same choice of parent or pair must survive all projects.

[Predictions](predictions.py) compare the original pairs, the five area-20 A sources, the two answer-specific families, each family after the sample requirement, and the shared seven-by-three source. [Patterns](patterns.csv) record the least labelled code and count for each reduced form. [Directed contrasts](contrasts.csv) give counts and example codes in the first family only. The program tests all partial three-by-three masks, with bit one for a checked cell. In particular, the pairs permit all 512 small projects. The five A tables permit 506. Code 238 is one of the six exceptions. Every single-bit change of each exception is compatible, so all nine entries are needed for this distinction. In the other direction, four-by-four code 303 is possible for the five A sources and absent from the pairs. [Actual comparisons](predictions.txt).

After requiring a sample, 207 of 242 S tables can generate A as well. The S assignments remain valid. Allowing the 207 tables also to supply A increases the A set from five to 212, plus the original pairs. All 512 small projects then support both answers, as they also did when each table was used only for the answer making its dimensions minimal. For four-by-four observations, 27,336 conclusions about S disappear, as the [answer counts](answers.csv) show. Minimality here is a search criterion. A rule explicitly requiring answer-specific minimality would be an additional scientific assumption.

The [labelled calculation](identity.py) generates the pairs and outcomes again, checks the stored maps, sample counts, examples and contrasts, and looks for assignments that differ only at the first target reviewer. It finds 29 tables of size six by four and 43 of size five by five. No four-by-six table in the search supports that stronger match. Size 24 is minimal because a sample needs width at least four and every S solution with that width or greater needs at least 24 cells. [Results](identity.txt).

## When two matches suffice

Assume the first reviewer of Y is both B's third reviewer and D's first. These are matches of underlying rows. B and D have three distinct columns each, so the shared reviewer needs three S topics and three A topics, all different. Y requires at least four rows. Together the lower bounds give 24 cells.

With fewer than 28 cells only four by six is possible. If the missing entry were A, Y would use three distinct A topics in the shared row. It has exactly three distinct columns since all four parent rows occur and no column differences are hidden. Those A topics must be D's three topics. Restricted to these topics, Y has exactly **one** row with two As, since its reduced rows are AAA, ASA, SAS, ASS. D requires **two** such rows, ASA and AAS. No other parent row is available. Thus A is impossible.

| Answer | Source rows | Y rows | Y columns |
|---|---|---|---|
| S | AAAASS / AASSAS / ASASSA / ASSSAA | 3120 | 1544 |
| A | AAAASSA / AASSASA / ASASSAS / ASSSAAA | 3120 | 6544 |

Both use the same maps for B (213, 123), C (012, 543), D (312, 054) and sample 21 (1213, 4523). The added topic copies topic 1 and changes only source row 3. These two matches alone place no constraint on the identity of the target topic. **The minima are therefore 24 and 28 for any single table**, even beyond the enumerated list. The two original four-by-four parents cannot share a row across their distinct identities. These bounds were derived after inspecting the relationship results. [Checked examples](verify_relations.txt).

### All matches in this inquiry

For each of B, C and D, the target row can coincide with row 0, 1, 2 or none. The same applies to the target column. Different parents have disjoint identities. The [enumeration](relations.py) fixes the parent, target row and target column for each possible Y selection. It groups the selections of each project by the matches they imply. Taking the product of those three menus is exact because no other inter-project alignments are prescribed. Each [witness](matches.csv) lists three row matches followed by three column matches, with a dash for no match. The final field contains four selections in B, C, D, Y order, each giving parent index, rows and columns separated by slashes.

| Replies available | S only | A only | Either |
|---|---:|---:|---:|
| All three row matches | 8 | 0 | 56 |
| All three column matches | 0 | 0 | 64 |
| Joint, with the missing cell repeated in another project | 979 | 445 | 0 |
| Joint, without such a repetition | 8 | 1 | 154 |

These counts refer to distinct possible replies under the 247 retained parents and 64 pairs. [Each single question](questions.csv) admits both answers on either reply. [Grouped counts](relations.csv) · [Totals](relations.txt). The two-match conclusion above concerns a particular pair of affirmative replies. There is no guarantee that a case will provide them.

### Removing the size limit

Give Y four rows and columns. For each other project, reuse its stipulated target coordinates and give all other coordinates fresh indices. Use fresh indices for a valid source sample too. The only possible conflict is at the missing cell, precisely when a project shares both coordinates. Fill the rest freely. To distinguish all profiles, append one marker column per original row and one marker row per original column, with identity matrices against the originals and ones where the new rows meet new columns. This preserves every requested selection.

The [construction](verify_relations.py) checks both values for all $4^6$ signatures. Of 4,096 signatures, 1,541 contain contradictory direct matches. A repeated decision forces S in 1,295 and A in 917. All 343 signatures without a repetition admit both answers. This argument is limited to these comparisons with the target. Additional relations, restrictions on how maps are chosen or negative evidence about permitted projects could change the result.

## Sequence and replay

The later tests respond to earlier results. The [repair search](PLAN.md), [choice of checks](CHECKS.md), [source construction](AMALGAMATION.md), [dimension search](DIMENSIONS.md), [assignment test](IDENTITY.md) and [relationship study](RELATIONS.md) each have a prospective plan. The illustrative examples and the size argument for two matches emerged during analysis.

| Stage | Plan | Implementation and outcomes |
|---|---|---|
| Repair search | [Plan](https://github.com/etblink/relational-intelligence/commit/5926236a07e44d9fd611655cbf49bfacce572424) | [Search](https://github.com/etblink/relational-intelligence/commit/50e8343db46d2b2b3d17df666c8e3a4444ed8223) · [Repairs and enumeration](https://github.com/etblink/relational-intelligence/commit/8f2280432036af49b54b347039f3df4fed2654e6) · [Check](https://github.com/etblink/relational-intelligence/commit/6a5dfe65305aa3e0298a4c07a7ef6918015aa610) |
| Choosing checks | [Comparison](https://github.com/etblink/relational-intelligence/commit/6a5dfe65305aa3e0298a4c07a7ef6918015aa610) | [Proofs](https://github.com/etblink/relational-intelligence/commit/11bd21c14424dd3bac03cb35002c03c707fb6b0c) · [Costs and strategy](https://github.com/etblink/relational-intelligence/commit/6911213f767cc7c962867822a916f20c7f19dce9) · [Results](https://github.com/etblink/relational-intelligence/commit/726e721238a66aa3a7ca5fa7134ba3c92516d188) · [Replay](https://github.com/etblink/relational-intelligence/commit/77872c5c06892cda6f11656fa3ed9470176edb3e) · [Check](https://github.com/etblink/relational-intelligence/commit/c4cd31d0869c528d0bfd25da06bee6ee7205f25d) |
| New parent | [Construction](https://github.com/etblink/relational-intelligence/commit/726e721238a66aa3a7ca5fa7134ba3c92516d188) | [Extension](https://github.com/etblink/relational-intelligence/commit/c4cd31d0869c528d0bfd25da06bee6ee7205f25d) · [Bounded results](https://github.com/etblink/relational-intelligence/commit/2e94d2cdd432fb9ca3a29938437cbb435655c0c4) |
| Dimensions and predictions | [Size limit](https://github.com/etblink/relational-intelligence/commit/2e94d2cdd432fb9ca3a29938437cbb435655c0c4) | [Row sets](https://github.com/etblink/relational-intelligence/commit/e2d22f2fb50b7d69420f339e4981b015fe8a2a0e) · [Sizes and predictions](https://github.com/etblink/relational-intelligence/commit/e732840603c060b75c8874965b0d019e761a9a1b) · [Contrasts](https://github.com/etblink/relational-intelligence/commit/22f5808cf665c497113574ce98741361701a637b) |
| Same source | [Identity](https://github.com/etblink/relational-intelligence/commit/22f5808cf665c497113574ce98741361701a637b) | [Labelled selections](https://github.com/etblink/relational-intelligence/commit/877444e12d9f3bebd80162ca5f09897057533d0f) · [Matched cases](https://github.com/etblink/relational-intelligence/commit/b832519502fd29982918f0d1b052174bc703fa25) |
| Relationships | [Match questions](https://github.com/etblink/relational-intelligence/commit/b832519502fd29982918f0d1b052174bc703fa25) | [Enumeration](https://github.com/etblink/relational-intelligence/commit/589044405fdfc183e91b9db4d119729ff80821f8) · [Matches and first checker](https://github.com/etblink/relational-intelligence/commit/c474dc63115adc104888058456ca2fbc95d3d88f) · [Import repair](https://github.com/etblink/relational-intelligence/commit/6b74e493de3886e4577431980dd7fbabbb0c7b04) · [Check](https://github.com/etblink/relational-intelligence/commit/2d27cc2bde6e10bec26d0c24afdc43bae48ed743) |

The first invocation of the last checker failed before testing the examples. It tried to import `render` from `enumerate_repairs`, which does not export it. Importing from `reference` fixed the error. The failed revision is retained above.

Use a fresh copy of this directory's eleven Python files with [images.py](../linked_projects/images.py) and [reference.py](../linked_projects/reference.py) in the sibling linked_projects directory and [archive.csv](../decision_inquiry/archive.csv) in decision_inquiry. These three inputs match the [baseline](https://github.com/etblink/relational-intelligence/tree/8459d38d58545f78d661e89f3d7913b5ad2a4043/research). Run from the copy of repair_search with Bash, GNU timeout and CPython 3.12.16. Each command overwrites outputs in the copy.

```bash
set -e
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import repairs; repairs.run()') > repairs.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import enumerate_repairs; enumerate_repairs.run()') > enumerate_repairs.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import proofs; proofs.run()') > proofs.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import recheck; recheck.run()') > recheck.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import verify_checks; verify_checks.run()') > verify_checks.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import construct; construct.run()') > construct.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import dimensions; dimensions.run()') > dimensions.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import predictions; predictions.run()') > predictions.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import identity; identity.run()') > identity.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import relations; relations.run()') > relations.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c 'import sys; sys.path.insert(0, "."); import verify_relations; verify_relations.run()') > verify_relations.txt
```

A fresh run matched all eleven text and twenty-two CSV outputs byte for byte. No random inputs. Each invocation used one standard-library Python process, a 256 MiB address-space limit and a 30-second timeout. Direct selection checks reuse the labelled reference routines. The unrestricted construction and size proof test implications of the relation search. They do not independently derive every bounded count. All routes share authorship. This is exploratory evidence only. No VM, HOST-0, formal LAB-0, model, paid compute, CI dispatch or change to the active gate.
