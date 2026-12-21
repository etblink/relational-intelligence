# RI-ME-06 · Which interventions discriminate?

21 December 2026 · Exploratory L1 · [Frozen plan](https://github.com/etblink/relational-intelligence/commit/43ce511907fc2ce513df0711074cc4bf4721cb16) · [Result data](results.json) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

Two questions from the owner motivate this extension. Can a learner distinguish hidden incidences when passive calibration fails? Could game theory, especially the prisoner's dilemma and Nash equilibrium, lead intelligence toward Agape?

## 1. Recover dependencies by intervening

[RI-ME-05](../hidden_incidence/README.md) found that two latent layouts D can have equal Gaussian outputs Y = Dz in distribution. Covariance G = DDᵀ carries all passive information under that distributional premise, yet different layouts may have different effects when one cause fails. We kept all 29,388 layouts, 101 teacher rules, 486 archival reports, six diagnostic reports and the original one-fault contract.

Consider an apparatus which can double the variance of a cause, then return the complete exact covariance matrix. After each query restore all variances to one.

### The access assumption matters

Uniformly double the variance of every cause. The result 2G cannot distinguish any members of an equal-G class. Replacing one visible output Y_i by zero while leaving all other outputs unchanged also gives no new information: the covariance is P_i G P_iᵀ for the coordinate projection P_i. These controls involve no upstream source selection.

With stronger access, the apparatus accepts a report index i and doubles the variance of both sources on which it depends. The learner need not know their names or supports. With m causes, define the diagonal m×m matrix E_i with entries D_is on its diagonal. The changed covariance differs by

$$
G^{(i)}-G = D E_i D^T,\qquad (G^{(i)}-G)_{jk}=\sum_s D_{is}D_{js}D_{ks}.
$$

The mixed triple overlap is now observable even for Gaussian inputs. It comes from a new preparation, not a higher moment of the original passive law.

A narrower apparatus instead doubles the variance of one of the two anonymous causes touching i. Which one is chosen on each use may be adversarial. With the selected column d_s, the full covariance change is d_s d_sᵀ. Its diagonal reveals that support. This is a smaller set of sources acted upon, but still a strong measurement and localization premise.

### Exact example

These are two compatible layouts from RI-ME-05.

| Layout | Four fault supports | Possible support after selecting report 0 and changing just one incident cause |
|---|---|---|
| A | 012, 134, 035, 245 | 012 or 035 |
| B | 013, 124, 025, 345 | 013 or 025 |

Both have the same passive Gaussian law. Under one allowable fault in either layout, each layout alone distinguishes the named teachers from all rivals. Pooling the explanations across layouts breaks that guarantee. The single variance change at report 0 distinguishes A from B regardless of which one of the two possible causes is affected. If changing both instead, the change in covariance between reports 1 and 2 is one in A and zero in B.

### Enumeration

A policy can choose any of the six rows from the currently compatible set. For each row, enumerate all possible responses and keep all layouts admitting each response. For the one-cause apparatus, these sets may overlap. If a possible outcome leaves the set unchanged, repeating that action offers no guaranteed progress. For each strict refinement compute its minimum remaining worst-case depth, then minimize over the available rows. A branch containing an unresolvable successor has no finite guarantee. Stop for the teacher decision when either pooled safety holds or every candidate layout fails individually; stop for reconstruction only at a single layout.

| Task | Neither upstream apparatus available | Double both causes touching a chosen row | Double one anonymous cause touching a chosen row |
|---|---:|---:|---:|
| Decision resolved from G alone | 26,675 | 26,675 | 26,675 |
| Decision needs one more intervention | — | 533 | 533 |
| Decision needs two more interventions | — | 10 | 10 |
| Decision unresolved indefinitely under access contract | 543 | 0 | 0 |
| Reconstruction resolved from G alone | 25,068 | 25,068 | 25,068 |
| Reconstruction needs one intervention | — | 2,140 | 2,140 |
| Reconstruction needs two interventions | — | 10 | 10 |
| Reconstruction unresolved indefinitely under access contract | 2,150 | 0 | 0 |

The negative column assumes only passive, uniform and visible-output manipulations described above. Among 27,218 covariance classes, every ambiguous class is identifiable with one or two row-addressed interventions in this domain. No advantage in intervention count was observed for doubling both rather than one. Within this menu, the enumeration establishes optimal worst-case counts; it does not compare experimental burden, measurement precision, preparation or physical feasibility. Each intervention returns 21 upper-triangular covariance entries, whereas ME-05 counted exact scalar moment queries. We cannot infer cost parity from intervention counts. A device's ability to locate a source from a report requires its own evidence.

The result extends the finite witness inquiry by requiring an explicit causal access contract. An intervention that depends solely on the observed law cannot distinguish equal observed laws. An upstream action can create genuinely new evidence. This is a continuation of the manuscript comparison in ME-05, with no additional inference about its physical hypothesis.

## 2. Game theory as a control for Agape

The [origin and purpose of RI](../../../charter/FOUNDATIONS.md) distinguishes concern for others from advantage to the system. [Prior work on pneuma and actuality](../../agape/LAP_6_PNEUMA_AND_ACTUALITY.md) records Vervaeke's distinction between reciprocity and care that cultivates another's agency. [AGAPE-0](../../agape/AGAPE_0_PERSISTENCE_GENERATIVITY.md) leaves open a source-native connection and explicitly warns against identifying growth alone with love.

For background, see the [Stanford Encyclopedia of Philosophy, Prisoner's Dilemma](https://plato.stanford.edu/entries/prisoner-dilemma/) and [Aumann's 2005 Nobel lecture on repeated games](https://www.nobelprize.org/uploads/2018/06/aumann-lecture.pdf). Repeated interaction can sustain cooperation through future consequences even for players pursuing their own interests. The finite calculations below use chosen toy payoffs, derived directly.

### A cooperative outcome and a stable outcome can differ

| A's action / B's action | Cooperate | Defect |
|---|---|---|
| Cooperate | (3, 3) | (0, 5) |
| Defect | (5, 0) | (1, 1) |

For either player with only own payoff, D strictly dominates C. DD is the unique Nash equilibrium and CC gives both a higher payoff. An equilibrium is a profile in which no single agent can improve its objective by changing its strategy alone. It does not assert goodness, fairness or convergence.

Now repeat the same public-action game indefinitely, with discount factor δ in [0,1). A grim-trigger strategy cooperates until the first defection, then defects permanently. Mutual grim trigger is sustainable when staying at CC is at least as valuable as defecting once and receiving DD thereafter:

$$
\frac{3}{1-\delta}\ge5+\frac{\delta}{1-\delta}
\quad\Longleftrightarrow\quad\delta\ge\frac12.
$$

After defection DD is itself credible because D dominates. Thus under perfect public monitoring these strategies are a subgame-perfect equilibrium for the stipulated range. Permanent mutual defection is also an equilibrium for every δ. Finite known repetition has a last round where only DD is the stage equilibrium; backwards induction eliminates cooperation for this own-payoff complete-information game. Uncertain type, continuation, sanctions or incomplete information can change the analysis.

At δ = 0 the reason for this particular selfish cooperative strategy disappears. The strategic account explains how relationships change incentives. It cannot establish that the counterpart's good has value apart from the player's future returns.

### Change whose consequences enter the objective

For illustration only, evaluate a material payoff pair (x,y) as x + λy for the focal player, using the same rule for both. λ is dimensionless here because both payoffs have the same units. This is a stipulated preference, not a measure or reward definition of Agape. The underlying material outcomes stay fixed; the game in utility terms changes.

| λ | Pure Nash equilibria |
|---:|---|
| 0 | DD |
| 1/4 | DD, CD, DC |
| 1/3 | CD, DC |
| 2/3 | CC, CD, DC |
| 1 | CC |

Against C, choose C when 3+3λ ≥ 5. Against D, choose C when 5λ ≥ 1+λ. Ties allow either. Between the two thresholds the pure equilibria are asymmetric. Mixed equilibria are outside this table. An increase in the other-payoff weight can lead through asymmetric equilibria before mutual cooperation becomes the unique pure equilibrium. The equilibrium conditions provide no convergence guarantee. Even CC can be harmful if the model omits affected persons. For example, associate a third party's payoff of −10 with CC and zero otherwise. The original local incentives and their equilibrium conditions are unchanged for λ=1, while total material payoff including the third party at CC is −4 versus +2 at DD.

### A minimal experiment about the reason for helping

Observe a skilled teacher help someone. Suppose helping costs c>0, benefits the recipient by b≥0, yields known private return r≥0 and an external bonus k≥0. The no-help action has zero payoffs. Three declared deterministic rules are selfish (help iff r+k−c>0), other-payoff-sensitive (help iff r+k+b−c>0), and unconditional helping. Exclude questions at ties for either payoff-dependent rule.

| Intervention (c,b,r,k) | Selfish | Other-payoff-sensitive | Unconditional |
|---|---|---|---|
| Baseline (1,3,2,0) | Help | Help | Help |
| Remove known return and bonus (1,3,0,0) | Decline | Help | Help |
| Also remove recipient benefit (1,0,0,0) | Decline | Decline | Help |
| Bonus control (1,3,0,2) | Help | Help | Help |

The last control restores a private reason to help even without repayment from the recipient. All three fit the original observation. One binary question cannot identify three rules in every outcome; the first two interventions suffice. Of the 128 questions in the plan, 104 have no ties. Five give signatures (decline, decline, help), seven (decline, help, help), and 92 unanimous help. Exactly 35 unordered pairs separate the three declared rules. There are no frequencies or probabilities attached to these counts.

There is a stronger negative control. Give a fourth synthetic agent a private score equal to r+k+b−c and let it maximize that score. The score is mechanically tied to the specified beneficiary benefit, but the behavioral rule is identical to the other-payoff-sensitive rule on the entire menu. Every possible transcript, including every controlled perturbation in this experiment, is identical for those two rules. Adding such a rival defeats identification of their distinct proposed reasons. No finite behavioral fit warrants a claim about experience, love or inward motivation.

## 3. Relation to RI and the owner's question

Game theory offers a route from studying isolated incentives to studying reciprocal and interdependent outcomes. It also offers tests in which cooperation has instrumental explanations. For Agape, a meaningful further question is what happens when another's flourishing reduces their dependence on the learner, including whether they may decline the relationship or its offered benefits without penalty. A bounded example of assistance can test positive concern, noncoercion and cost but may leave alternatives observationally identical. Helping does not automatically respect autonomy. Refusal can protect others, and unbounded unconditional cooperation can invite exploitation. A person's worth does not depend on achieving independence or measurable improvement.

The upstream perturbation and the helping example share a limited methodological lesson. Relational incidence, observable behavior and the consequences of changing a relation are distinct objects. Which distinctions are needed depends on the target judgment. Both toy examples support this method. Neither selects an architecture or captures the theological meaning of Agape. No qualified donor theorem about an intelligence or physical model is assumed, and no new utility objective is adopted. Concern for the other's good continues to be the charter's normative inspiration.

**Next question.** Can a learner distinguish support that genuinely increases a recipient's options, including their option to decline assistance, from assistance that produces benefit while increasing dependence on the helper? Require explicit costs, external effects and alternative explanations. The question arises from this study and the retained AGAPE-0 obligation, not from an assumption that a larger action set proves Agape.

## Replay and limitations

Python 3.10+ standard library. The main script reuses the pinned ME-05 finite family. The second script builds layouts independently by finishing one row's column incidence at a time, computes changed covariance by direct matrix products, and tests every smaller compatible subset in ascending size. It also checks the game comparisons from explicit action payoffs. Both scripts are same-author calculations. The first draft used the filename study.py, which collided with ME-04's module of that name when imported interactively. Renamed to intervene.py; the standalone calculation and result are unchanged. No independent qualification or gate change.

~~~sh
set -eu
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B intervene.py > "$out"
cmp results.json "$out"
python3 -B check.py
~~~
