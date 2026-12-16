# RI-LEAN-06 declaration dependency intake — results

2026-12-15 Pacific. **L1_DOCUMENTARY_SOURCE_ANALYSIS / PROVISIONAL / NOT_QUALIFIED.** [Prospective scope](RI_DECLARATION_DEPENDENCY_PLAN.md) commit bbbf18f095dd717380efe21c2d8ea549b27fe975; [lexical scanner](declaration_dependencies.js) frozen at f835e2b352745f33aaa75c0dde0513f684821c1d, blob 720a0b6b71aa5ba3b1eddc497c7c2a730bf3d9cf; [exact output](RI_DECLARATION_DEPENDENCY_REPLAY.json) blob 871e1b5fed5d98b7030398f20d65d5516be29b0f. Both source and result read back exactly; repeated same-runtime execution produced identical JSON. Baseline RI 2b12de0789cfce58ce125655866b445667c50def. Continues [selective revalidation](RI_SELECTIVE_REVALIDATION_RESULTS.md), [knowledge certificates](../quantum_information/RI_KNOWLEDGE_CERTIFICATES.md), [SCC provenance audit](SCC_TARGETED_PROVENANCE_AUDIT_2026_12_15.md). No new proof, kernel replay, actual evidence admission, donor mutation, architecture, model, LAB-0 or gate change.

## 1. Real sources and historical controls

Read [RI-LEAN-06 plan](../formal/RI_LEAN_06_PLAN.md) blob 1bc7686415f032a7f862e575f809e9fe4d6049ba and [receipt](../formal/RI_LEAN_06_RECEIPT.md) blob 00263f55acb5f48f5d201823497e4841455eba50 at baseline. Fetched the actual primary, consumer and strict workflow at each of the following immutable tested revisions:

| Revision | Primary source blob | Historical strict result |
|---|---|---|
| [R1 ae2155d](https://github.com/etblink/relational-intelligence/tree/ae2155d27312057e786518af91946a136ff01492) | d7c288dafde636e39e3afe7773aefa810a31dd39 | [49712461932](https://github.com/etblink/relational-intelligence/actions/runs/49712461932) RED |
| [R2 e741c41](https://github.com/etblink/relational-intelligence/tree/e741c416c0199b8dfd366c536dc1acc1711ca48f) | 53dde8a7a7d47295e10516b51d4c21713ab29472 | [49713322114](https://github.com/etblink/relational-intelligence/actions/runs/49713322114) RED |
| [R3 46f8717](https://github.com/etblink/relational-intelligence/tree/46f8717a50653bc91fc41327b416e1597d0ec2a5) | 677142573a2757c882487cd3535f641e7e72bdf8 | [49714491211](https://github.com/etblink/relational-intelligence/actions/runs/49714491211) strict kernel PASS |

At all three revisions the consumer blob is c513d3b690f5924c2cae0086b22a4d7ef0acd212 and workflow blob 9500de39e071090268209fe5370cdd20e8823e23. Primary imports unchanged. Historical status and failure descriptions are from plan/receipt (no new log audit). R1 rank-loss proof failed to transport range finrank; R2 failed on unavailable Submodule.finrank_top; R3 proved the range inclusion bijective and used LinearEquiv.ofBijective.finrank_eq. Direct source comparison confirms identical withdrawal_rank_loss statement and hypotheses at all three revisions; only this declaration's comment-stripped, trimmed block differs in each transition. No inference of mathematical falsity from proof elaboration errors. R1/R2 never reached compiled consumers according to the plan. The R3 receipt retains ten primary roots and two separate consumer roots and its original evidence ceiling.

## 2. Discovered source-level relationships

The bounded scanner strips comments, identifies top-level def/abbrev/theorem blocks and exact ASCII local-name tokens in their bodies, excluding their own names and stopping at commands/end. It finds candidate local references from the actual source rather than receiving a dependency graph. A separately transcribed literal expected table was frozen in the executable before the three-revision comparison. All 48 declaration-row comparisons (16 per revision) matched; 16 direct local candidate edges per revision, identical across revisions. These are same-author lexical checks on a deliberately simple family, not a blind heldout evaluation, general Lean parser or kernel-level reference oracle. The fixture was chosen after source review. No precision/recall estimate for general Lean code.

| Declaration | Direct local references (statement and proof combined) |
|---|---|
| determines_iff_ker | Determines |
| defect_iff | Determines, determines_iff_ker |
| certificate_fiber | Complete |
| expansion_iff | Complete, certificate_fiber |
| withdrawal_iff | Complete, certificate_fiber |
| withdrawal_rank_loss | Complete |
| joint_withdrawal_control | Determines |
| expansion_consumer | Coeff, Old, expansion_iff |
| withdrawal_consumer | Coeff, Old, withdrawal_iff |

The other seven local declarations (Determines, Complete, Coeff, Old, factorization_iff, expansion_old_defect, withdrawal_old_defect) have no local named references found by this scanner. This does not mean they have no dependencies: they use imported types, lemmas, tactics and instances. In particular the factorization and kernel-inclusion theorems are mathematically connected without an explicit local reference between their proof terms in this source. A mathematical consequence is not necessarily a proof-source edge. The replay includes line locators, direct edges and transitive candidate closure.

The two consumer proofs explicitly apply expansion_iff and withdrawal_iff respectively. Each of these uses certificate_fiber; both also depend on the Complete predicate. Their local aliases Coeff and Old are shared. Among the 20 possible consumer-to-primary-theorem pairs (two consumers times ten roots), only two are direct visible theorem references and four are in the transitive visible theorem closure. The other 16 pairs are not established by this lexical inspection, NOT proved absent in elaborated proof terms or irrelevant to the strict build. Neither consumer visibly references withdrawal_rank_loss, directly or via this local candidate closure. A coarse module-level dependency remains true: both import the entire compiled primary module, and strict CI requires successful primary compilation before running consumers. Preserve that build dependency and all gate obligations.

## 3. What a dependency-aware consumer may conclude

- If the rank-loss proof implementation changes as in the historical R1/R2/R3 sequence, the changed proof and module/build evidence require checking. The unchanged source text of other declarations and both consumers is still a useful continuity fact; it does not make failed R1/R2 strict qualification pass.
- A candidate defect in certificate_fiber warrants reviewing both expansion and withdrawal theorem routes and their consumers. This is a source-derived prospective review route, not a proven mathematical necessity of certificate_fiber (an alternative proof may exist).
- A candidate change in Determines warrants reviewing determines_iff_ker, defect_iff and joint_withdrawal_control within the visible source graph, but not silently assigning a fresh status to any theorem.
- Changes in hypothesis meaning, external imported declarations, tactic elaboration, evidence availability or admissibility can affect warranted conclusions without any visible local token change. An unchanged local graph is not sufficient to certify full dependency continuity.

This refines the earlier nine-predicate demonstration by acquiring a small actual source graph rather than assuming all edges. It does not establish discovery of justification dependencies in unstructured research, nor independent inference of which premises are necessary. Source lexical candidates, elaborated declaration references, module/build requirements, mathematical entailment and scientific justification are separate edge types. F2 admission authority and F5 model-relative scope remain unchanged.

## 4. Reproduction and limits

Actual execution used the JS tool runtime with fetched exact source texts; no local Lean or Lake executable was found. The standalone Node wrapper takes a JSON array of objects {revision, primary, consumer}, with revision labels R1/R2/R3 and literal source contents fetched at the three pinned commits. Run node research/provenance/declaration_dependencies.js input.json to reproduce the result object without the separately archived pins member. Compare after removing only pins from the archived JSON; the wrapper was not separately executed in Node here. The archived output includes pins obtained from GitHub's returned blob identities. Same-author repeated execution, no measured runtime, no proof-term traversal or independent verification. The scanner does not handle general Lean syntax, escaped identifiers, name resolution, string literals, generated declarations or implicit constants; do not use it for authorization or sound automatic invalidation.

## 5. Decision

Preserve this as a candidate-edge intake and typed impact example, not as a dependency-complete graph. No further lexical benchmark expansion is justified. The next decision-relevant gap is the difference between visible source references and elaborated kernel dependencies: if necessary, use the existing pinned Lean environment to export local constants referenced in the types and proof values of a small existing named-root set, compare to this source map, and retain any missed edges. Reuse existing tool support if available; no new CI dispatch or implementation infrastructure was required in this turn. Even kernel dependency extraction cannot adjudicate the semantic applicability of a theorem to an RI research claim; that needs a verified bridge and evidence. Select the smallest consequential research claim for that next review. Do not promote the historical receipts, source comparisons or this provisional intake to independent scientific qualification.

Same-author integration review: source/readback pins, identical repeated output, literal reference table, actual historical proof/source/consumer/workflow comparison, and limits reviewed. No changed qualification or operational artifact.
