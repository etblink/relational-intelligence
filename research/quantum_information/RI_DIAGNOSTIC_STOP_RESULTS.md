# Costed diagnostic inquiry and stopping — R1 results

2026-12-15 Pacific. Provisional L1 synthetic GF(2) study. [Prospective protocol](RI_DIAGNOSTIC_STOP_PROTOCOL.md), [executed source](ri_diagnostic_stop.py) Git blob d61e9367bf3dd183501ff3978f0021c7fbeb76ca, verified identical to frozen local source. Continues [affine model-family audit](RI_FAMILY_AUDIT_RESULTS.md), [EBMM transfer](RI_EBMM_RESEARCH_TRANSFER.md), [bounded regret](RI_ROBUST_REGRET_RESULTS.md). No model, actual evidence deletion, LAB-0, architecture, physical claim or gate change.

## Exact cost-aware stopping formulation

For a finite ambient state set, let C be the coefficients compatible with acquired replies, I the remaining probe indices, b the remaining integer acquisition budget, and m(C)=sum of fixed unnormalized prior weights over C. A terminal action has two independent decision components: use the family H (loss 12 if actual outside), withhold (loss 8 if actual inside), or defer (loss 4); predict a given binary target (loss 8 if wrong) or abstain (loss 3). The two losses add. These are stipulated decision utilities, not statements of warranted certainty. In particular choosing to use H is not a claim that membership in H has been proved. The terminal cost G(C) is the minimum weighted sum of losses over all nine action pairs. For probe i with cost c_i and response partition C=C_0 disjoint union C_1, set

F(C,I,b)=min{G(C), min_i[c_i m(C)+F(C_0,I\{i},b-c_i)+F(C_1,I\{i},b-c_i)]},

where i belongs to I, c_i<=b, both children nonempty. Deterministic ties prefer stopping, then smaller index. Uninformative positive-cost probes can be skipped since they do not change C or expand access. Induction on remaining probes establishes exact optimality among deterministic decision trees under this supplied fixed prior, access, additive loss and cost contract. Randomized mixtures of actions cannot improve the minimum expectation. The recurrence charges inquiry acquisition, NOT its planning computation. A stop decision means no affordable policy continuation improves the stipulated conditional expected loss; it does not mean all relevant information is known. A contradiction certificate is exactly C intersect H empty, distinct from a probabilistic decision to withhold. The mathematical formulation is not newly Lean-qualified.

## Replay

80 fresh cases, seeds 20270113/20270114, 40 each. Ambient GF(2)^5, all 32 possible true coefficients checked per policy and case, 15,360 case/state/policy trajectories; 7 distinct nonzero probe rows, costs 1–3, budgets 3–6, affine family rank 2/3, single nonzero target query. Prior probability outside H=1/4, conditional uniform within and outside; stress law probability outside=3/4, same conditional distributions. All choices, including terminal decisions, fixed to original prior during stress evaluation. Four controls passed (empty library, complementary contradiction, useful direct target measurement, unaffordable probe). Direct enumeration of compatible candidates verifies masks and optimal terminal actions; trajectory sums agree with fixed objective and adaptive recurrence, all constraints verified. Same author, not independent implementation. Fixed family and audit objectives reproduce prior study's rank priorities; fixed optimal uses expected total cost; myopic continues only with positive immediate expected net benefit; adaptive exact uses all future feasible branches. All share terminal policy and priors. Realized costs differ under common caps.

| Policy | Prior combined loss | Prior acquisition | Prior terminal loss | Prior query count | Shift combined loss |
|---|---:|---:|---:|---:|---:|
| Stop | 5.726190 | 0 | 5.726190 | 0 | 12.078571 |
| Family-fit | 7.375000 | 3.012500 | 4.362500 | 2.287500 | 15.275000 |
| Audit-first | 6.754464 | 4.225000 | 2.529464 | 3.062500 | 9.113393 |
| Best fixed subset | 5.020536 | 1.087500 | 3.933036 | 0.937500 | 10.186607 |
| Myopic | 5.052083 | 1.029464 | 4.022619 | 0.847321 | 10.356250 |
| Exact adaptive | 4.972321 | 1.426786 | 3.545536 | 1.191667 | 9.791964 |

These are exact finite expectations averaged over 80 cases, rounded for display. Adaptive beats stop strictly in 49 cases, family-fit in 80, audit in 78, fixed in 20, myopic in 19. Ties otherwise under prior. Adaptive 13.17% below stop, only 0.960% below best fixed; additional planning cost could outweigh advantage. Adaptive worse than fixed under shifted law in 5/80 cases; audit-first has lowest shifted average loss, but costs more than stopping under prior. All prior optimized decisions are reused, not optimized for shift. No general ranking, statistically representative regime claim or advantage in computation.

| Policy | Prior false use | Prior contradiction certificate | Prior target abstention | Prior incorrect target prediction | Shift false use | Shift contradiction certificate |
|---|---:|---:|---:|---:|---:|---:|
| Stop | .250000 | 0 | .850000 | .022024 | .750000 | 0 |
| Family-fit | .250000 | 0 | .137500 | .118750 | .750000 | 0 |
| Audit-first | .065923 | .184077 | .509226 | .026339 | .197768 | .552232 |
| Best fixed | .179167 | .070833 | .474107 | .045089 | .537500 | .212500 |
| Myopic | .182440 | .067560 | .482143 | .048363 | .547321 | .202679 |
| Exact adaptive | .165030 | .084970 | .399107 | .045982 | .495089 | .254911 |

Rates unconditional under stipulated distributions, averaged across cases; false use means use decision while actual outside, not false certainty assertion. Defer family action never selected in this replay: posterior mass outside given compatibility cannot exceed its prior 1/4 because full ambient linear measurement cells have equal size and nonempty in-family cells have equal size; within compatible cells inside likelihood is at least the outside likelihood. Thus under prior and chosen losses use is cheaper than defer/withhold in compatible cells, and withhold has zero loss for empty-family cells. This is a limitation of the chosen loss/prior design, not evidence that deferral is never useful. Target prediction is scored under uncertainty, not a guarantee of correct answers.

Bellman memo states 7292 and 8392 (15684 total), not a complete count of planning work, runtime, FLOPs or bytes. Full exact aggregate output preserved separately in RI_DIAGNOSTIC_STOP_REPLAY.json. No timing, independent qualification, empirical data or real model.

## Decision

Stop the current repeated synthetic optimizer comparisons at this boundary: under the declared contract exact adaptive improvement over the simpler fixed plan is small, and prior misspecification changes the preferred policy. Additional retrospective tuning without a new decision-relevant question is not justified. Preserve explicit separation between family falsification, probability of a useful decision and cost of acquiring information. Next consider a genuinely new inquiry target, e.g. the quantum-channel observable sufficiency/defect question from the Hameroff intake, after checking existing witness mathematics to avoid duplication. No automatic transition to biological consciousness, architecture or higher gate.

## Provisional integration review

Reviewed PR #116 at head 987255a7d5f9231a10e15d4144fc660425b1bb11 against base 38876a942ff54aba557386328565ea1b78d3969b. Five changed paths: index, prospective protocol, results, executable and complete rational replay. Source blob d61e9367bf3dd183501ff3978f0021c7fbeb76ca and output blob 2e621f02c3fd8bfd292c9d59627c0f9ed8ff75e0 match local executed bytes. The reviewed [earlier cost-aware inquiry study](../cost_inquiry/README.md) already establishes finite stopping recursion, immediate-gain failure and policy transfer sensitivity. This study specializes those ideas to the affine family and adds a combined target prediction/model-use loss. It does not claim novelty for Bellman stopping. The earlier burden-constrained study remains distinct; this replay has no external participant burden or calibrated real-world utility. Integrate the record provisionally with the stop decision and all negative results retained. Same-author review only, no independent scientific qualification or gate change.
