# When a context distinction is necessary

[Overview](README.md) · [Plan recorded before execution](https://github.com/etblink/relational-intelligence/blob/97dea4f27d92f1690611cc5cb53321fc0dc669a3/research/aster_context/PLAN.md) · [Parent revision](https://github.com/etblink/relational-intelligence/tree/161404bc801c7ee318df07018051ec58384b6cab/research/aster_meaning)

## The observation model

Keep the earlier Aster observations. On a specimen without either property, both terms fail. On a specimen with both properties, both pass. These endpoints are supplied as exact. Only the mixed inputs remain.

| Specimen | Selvedge | Pleat |
|---|---|---|
| Even alone | X | Q |
| Mirror alone | Y | Z |

A profile is a string QXYZ. All 16 are available. A given context uses one profile across both terms. A candidate explanation is an unordered pair of profiles, possibly identical, with an unspecified assignment of one member to each context. Either profile can first appear in the target. There is at most one incorrect observed cell in the entire transcript. Neither an unread cell nor the withheld Q is a correction. A shared copying error across multiple cells would be outside the model.

Only one of the old decisions is needed. In [Aster](../aster_meaning/README.md) take packet `...+`, withdraw the old scan, and evaluate Fold. The count supplies even. The positive pleat report supplies mirror exactly when Q = 0. This identity holds for all 512 original readings. The new experiment asks which Q values remain possible. A gap is an evidence status. An open answer means both a gap and support remain possible.

[The solver](infer.py) carries two sets of profile pairs after each row. One set fits every cell and the other can spend at most one correction. To extend the latter, either the new row fits exactly or the earlier rows fit exactly and the new row consumes at most one correction. At the target the candidate profile must also have the proposed Q value. That condition cannot be paid for with an error. If neither value survives, the model is inconsistent. Singleton historical fits are counted separately. No assignment labels, profile distances or group frequencies are provided to the solver.

## Four cells are necessary and sufficient for a refutation

A single profile minimizes disagreements separately in each column by choosing the majority. Its error count is the sum of the four minority counts. Two errors are necessary to rule it out. Each unit of minority count gives a disjoint pair of cells with opposite values in the same column. Conversely each disjoint disagreement costs at least one error. Thus every rejection contains a four-cell witness, and no three observed cells can reject the model. This is a bound on the size of the evidence once found. It does not guarantee that four preselected observations will find a disagreement.

The conclusion is limited to the observed behavior under this error bound. The witness alone cannot distinguish an omitted variable from changes of convention, more extensive recording errors or nondeterministic behavior. When a two-profile fit also survives, a binary distinction is sufficient to explain these rows. Many different assignments or causes can do so.

## What can be predicted

Only the evaluator generates three historical copies of each distinct profile, in all 20 placements, with either profile used by the target. Of the 27 visible cells in the full experiment, any one can be flipped. Include the clean case as a 28th possibility. Thus 120 profile pairs give 134,400 cases. The one-profile controls use 16 profiles and 28 corruption choices, for 448 cases.

**Historical identification with full records.** Compare any admissible explanation with the generator. At most one cell is wrong in each account. Among the three copies of each original profile at least one row is unchanged in both. Hence each original profile must occur in every fit. This forces a unique pair under the two-profile cap. It is a property of the generated histories, never a multiplicity constraint in the decoder. On constant controls no split was forced. Both target values remained possible in all 448 controls because the second profile could first appear at the target.

**Transfer.** If Q agrees across the recovered profiles, either assignment gives the same decision. Otherwise let d count the differing X, Y, Z entries. A target consistent with two profiles under one possible bad cell must be within one bit of both companion strings. This is impossible when d = 3. For d at most 2, the [collision witnesses](results/collisions.csv) exhibit a common received string, with the historical observations unchanged. When a historical flip has already used the allowance, a differing companion bit alone can suffice.

| Q across profiles | d | Full cases | Definite | Open |
|---|---:|---:|---:|---:|
| Same | 1–3 | 62,720 | 62,720 | 0 |
| Opposite | 0 | 8,960 | 0 | 8,960 |
| Opposite | 1 | 26,880 | 24,960 | 1,920 |
| Opposite | 2 | 26,880 | 24,960 | 1,920 |
| Opposite | 3 | 8,960 | 8,960 | 0 |

The equal totals at distances 1 and 2 conceal different failures. At distance 1, a clean target or a flip on the differing coordinate admits both assignments. At distance 2, only a flip on one of the two differing coordinates does. Each contributes two ambiguous error placements out of 28 per layout and target.

## How much history is needed?

Restrict the guarantee to Q opposite and d = 3. All six historical Q cells and the three target companions are already in the budget. Every other historical selection must finish before any target observation. The generator uses opposite profiles in two groups of three. The decoder still tests all pairs. These bounds are for sound inference under that broader model. They do not apply if the learner is promised that the group sizes and complementary profiles are known.

**Lower bounds.** Consider any clean historical selection path. Each companion column must be observed at least once in each true group. Suppose one column is missing throughout group B. Keep A and change just that unobserved bit of profile B. The historical replies and all choices leading to them remain identical. The changed B is two companion bits from A. A target string exists one flip from both. The original generator with target A and the admissible alternative with target B give opposite answers on that same transcript. A decoder cannot certify this original case. The argument also applies to selections responding to earlier historical readings.

That proves a lower bound of six additional cells, two for each column. A fixed schedule must cover every possible group of three in every column. Leaving three histories unchecked in a column lets those histories form the missing group. At least four readings per column are necessary, hence twelve in total.

**A useful sufficient condition.** Suppose we can select three disjoint pairs of historical rows, one pair per companion. Each pair has one true A row and one true B row, both with that companion observed. For each companion form a five-cell block using those two Q values, those two companion values and the corresponding target reading. The three blocks share no cells. Across the generator and a rival fit at most two cells can have errors. At least one block must be intact in both. It records opposite Q values paired with opposite companion values. Under the two-profile cap the target companion in that block forces the same Q in both accounts. The decoder need not know which block was intact.

**Fixed schedule.** Omit X in histories 1 and 2, Y in 3 and 4, Z in 5 and 6. Each three-row group covers all three columns and every row covers two. Assign a distinct observed column to each row within a group. If two rows omit the same column, assign that column to the third and split the remaining two between the first pair. Otherwise all three omissions differ and a cyclic shift works. Pairing by column gives the sufficient condition above with twelve cells.

**Guided schedule.** When recorded Q splits three and three, assign X, Y, Z once each in context order within each recorded group. The true split is three and three, so no Q reply could have flipped. The sufficient condition applies with six additional cells.

When recorded Q splits four and two, one Q must have flipped and all companion readings are clean. Assign the first two majority contexts X and the next two Y. Assign one minority context to each of X and Y. In one of these triples, the two majority rows differ on their observed companion despite having the same recorded Q. Every rival must use both Q values since even the minority occurs twice. Under the two-profile cap there can be only one profile per Q. The discrepant triple therefore costs that rival its one correction. The other triple remains intact, with both Q values and opposite companion readings. Its target companion forces the correct answer. No decision in this proof requires identifying the bad cell.

In all 8,960 guided cases, the historical pair alone remained nonunique. Nevertheless the target answer was forced. Counts for the reduced schedules include flips in unread cells for comparability with the full design.

## A direct challenge to the cap

Take three copies of 0000, three copies of 1111 and observed target ?000. Under two shared profiles Q must be 0. If a third profile 1000 can first occur in the target, Q can instead be 1 without any erroneous reply. In fact a fresh profile can copy the observed companions and choose either Q whenever the history already fits two profiles. Even separate two-version assignments for each term can break the guarantee. Combine selvedge 00 with pleat 11 to form 1001. Only the observed Z then needs a correction. The recovered distinction does not establish its cause, a universal two-profile cap or a single common cause across both terms.

## Reproduction

[Study](study.py) · [Separate audit](audit.py) · [Offline examples](demo.py) · [Commands](README.md#explore-and-reproduce)

- [Case file](results/cases.csv) has one row per profile pair, layout and true target. Each sequence begins with the clean decision, followed by flips in historical QXYZ order for rows 1 through 6 and then target XYZ. S means support, G gap, U unresolved. Uppercase indicates that history alone ruled out one profile. Lowercase retains that possibility. Empty schedule columns were outside the planned comparison.
- [Counts](results/totals.csv) include all historical refutations, unique historical fits and classifications. Every definite answer matched its generated Q. Each true answer remained feasible.
- The literal evaluator reconstructs the layouts and flips, minimizes per-row mismatch counts for all 136 pairs and verifies the raw outcomes, analytical ambiguity conditions, summary counts and earlier Aster bridge. It also checks the smallest refutation and column coverage bounds. The [reader](results/Aster-context.html) uses 140 precomputed example states, with a separate literal check of each displayed fit. The cap switch illustrates the explicit third-profile construction.

Runs used CPython 3.12.16, standard library, 256 MiB address space and 60 seconds per Python invocation. The solver and audit share authorship and stated assumptions. This is a finite exploratory L1 result. No real archive, model, laboratory qualification or gate change.
