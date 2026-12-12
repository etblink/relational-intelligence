# QSD-0 — Sophontic external mathematics intake and transfer triage

2026-12-11 Pacific. **SOURCE_INTAKE / IN_PROGRESS / NOT_QUALIFIED; independent Lean build BLOCKED in current environment.** Owner authorized investigation on RI research branch, not an architecture decision, LAB-0 execution or activation of another gate. L1 remains sole active gate; preserve RSR-30 stop boundary. Scope: read-only upstream source inspection, source-pin and candidate transfer assessment. No upstream code vendored.

## Provenance and rights

- Donor: Sophontic Inc. (Julian D. Michels), Quantitative Symbolic Dynamics (QSD), version 0.13.0. Immutable revision [97bbd423779f41859f4a05fd47658cad5cb86269](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/tree/97bbd423779f41859f4a05fd47658cad5cb86269).
- Recipient baseline: [f2345cab9bf73d3da8bc57a0e703161693b917a3](https://github.com/etblink/relational-intelligence/tree/f2345cab9bf73d3da8bc57a0e703161693b917a3). Read README, AGENTS, charter, governance, roadmap, open obligations, knowledge index, L1 activation, contribution policy, RSR navigation, F1, F5, and L1-PROOF review request. Current active tracker #28; related existing obligations #29 and #32, not new gate prerequisites.
- [Donor license](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/LICENSE), blob 085c67d7eaca6983fec9128d8f7f39a9f4c2ddd1: Lean/docs CC BY 4.0 with patent/trademark rights not granted; Python BSD 3-Clause with explicit patent reservation. Maintain attribution, license separation and modification notices if material is reused; no patent clearance asserted. No donor implementation copied into this record.
- Donor toolchain leanprover/lean4:v4.32.2; lakefile.toml blob 8668511d6a935a4469161d370f9e036d914692dc declares QSD 0.13.0, six module roots, no external packages. Root QSD.lean imports five principal modules. README claims eight build targets and standard axioms only. These are donor reports, not independent evidence.

## Source inventory

All five principal source texts fetched at donor commit via GitHub connector. Simple count of lines beginning with top-level theorem keyword (not a complete Lean environment declaration census). Anchored scan for line-leading axiom/sorry/admit/unsafe/#print axioms yielded none; not a lexical, elaboration or transitive axiom audit.

| Module | Git blob | Theorem lines | Imports |
|---|---|---:|---|
| Carriers | 9b4214744a3ed1234e44991e51607f37e1e42e3d | 107 | no explicit import |
| EpochI | f443fae28e0163443d14304bce5edc1281c68c6f | 75 | QSD.Carriers |
| EpochII | 5325034b7366c4ab1ed020e44ab99101c7f83191 | 47 | QSD.Carriers |
| ExtensionCalculus | 6757e1f5e132bae1eaed3fafcd06c7be7fc487c8 | 56 | Std |
| Weave | 96e41aee846001faab8369b7757fc924226bcc4e | 18 | Std, Carriers, EpochI |
| Total | | 303 | |

## QSD-T1 — F1 positive closure (first candidate consumer)

[EpochI lines 44–121](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/lean/QSD/EpochI.lean#L44-L121): GroundRule, applyRulesStep, iterRuleClosure, extensivity, seed monotonicity, persistence of an already fixed point. Encode each admitted RI rule as a donor rule with list enumerating its premise set. Restrict carrier to the declared fact tokens, retain parallel instance identities externally, and encode S as characteristic Boolean function. Pointwise, list all iff every premise in set is admitted; any iff some admitted rule targets the token with all premises true. Induct on k for synchronous-round equality. Donor groundDerives_iff_exists_depth (982–991) supplies complementary derivation-depth lemma, not equality with the Boolean iteration until proved.

Limit: donor fixed-point theorem assumes a fixed point; it does not alone prove RI finite n-s stabilization, least closure, all rank-compatible edge-instance witnesses, transport of provenance, worklist complexity, exact circuit execution or external truth. RI F1 already proves elementary results analytically; prefer use as cross-check rather than dependency unless an independent consumer demonstrably reduces proof burden.

Acceptance: exact one-step and all-round transport; seed/rule admission, empty premises/carrier, unsupported cycle, duplicate shape with distinct provenance; separate native edge-instance witness reconstruction; no replacement of F1/F3 or LAB-0 protocol. No actual suite run.

## QSD-T2 — SCC finite witness separation (second candidate)

[EpochI lines 499–567](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/lean/QSD/EpochI.lean#L499-L567): transfer_separation_witness; CompletenessRelativeToClass; completenessRelativeToClass_iff_unseparated_nil; concrete_impostor_family_separated_and_minimal. Candidate transfer to F5-P2 and finite witness coverage: fix true behavior and a finite rival class, construct obligations as Boolean predicates and explicitly retain undetected rivals. Generalize to pair obligations only with proof of mapping; distinguishing fStar from each rival is not pairwise separation of all rivals.

Negative analytical check (new RI-side elementary construction, not a Lean run): donor two support/polarity obligations query three of four Boolean pairs: (true,false), (false,false), (true,true). Define g agreeing with xor on these three and differing at (false,true). g passes both obligations but is not xor. Hence success against the three named impostors is not universal truth-table identification, let alone out-of-distribution or causal understanding. Add an explicit residual counterexample class and challenge unseen cells before any transfer. Deletion-minimal is not minimum-cardinality in general; no structural -> deliberative SCC implication. Donor transfer witness already distinguishes within-region correctness from cross-region generalization.

## QSD-T3 — IBI / RSR local-to-global (forward only)

[ExtensionCalculus lines 72–99, 238–257](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/lean/QSD/ExtensionCalculus.lean#L72-L99): finite strict dependency order, downward-closed domains; categoryOfEdges_enumeration_irrelevant, categoryOfEdges_relation_invariant. The latter fixes component type and assumes equal transitive relations; does not prove arbitrary relabeling transport, identity emergence, or equivalence of typed multigraphs. General RI incidence permits cycles; use an acyclic witness subgraph or a justified condensation with explicitly recorded lost information. Parallel evidence must not collapse silently.

[ExtensionCalculus lines 282–341](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/lean/QSD/ExtensionCalculus.lean#L282-L341): RealizationFamily requires compositional restriction and identity laws; extension fiber is a preimage of a local realization. obstruction_persists proves emptiness upward along composable restrictions. Not failed search, and not preserved across changes to the family, context or base.
- theoremA (463): equivalence of endpoint extension and iterated witness along a specified insertion walk. exchange (536): equivalence of sequential extension witness spaces, not automatic independent composition.
- AttachmentPresentation (955), frontierFactorizationOfPresentation (1013), independent_inhabitation_suffices (1021): independent existence requires stable match data/transport; do not infer it solely from incomparable components.
- canonicity (1068): at-most-one extension given single-fiber subsingleton condition and walk; not existence.
- conflict_total_obstructed (1225) and no_presentation_for_sibFamily (1335): formal negative witnesses. Locally admissible branches can constrain a shared variable oppositely; restriction families need not admit the claimed sibling transport. Preserve both.

Proposed later question: under what source-grounded realization/restriction laws does a local relational observer determine a global state, or a specified invariant? Nonempty fiber = extendable; singleton = unique extension, many elements = ambiguity. These are mathematical distinctions, not evidence of actual self-recognition, fractal self-similarity or learning. RSR-30 analytical boundary and RSR-26 source-law limitation remain intact. No RSR-31 or implementation.

## QSD-T4 — multiscale and compositional candidates (deferred)

[EpochII lines 897–935](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/lean/QSD/EpochII.lean#L897-L935): rectangular matrix intertwining defect, bias/dispersion split, section independence conditional on zero dispersion and right-section law. [1198 onward](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/blob/97bbd423779f41859f4a05fd47658cad5cb86269/lean/QSD/EpochII.lean#L1198): approximate lumpability bound T eps under one-step bound and both row-norm contractions. Candidate source-law audit only: no implicit cognitive carrier, no unlimited horizon claim, no Hopf or Spin(9) link established. Weave rejoinOwner?_eq_some_iff / changed_refused and policy conflict candidates may inform F2/F5 once types/semantics are mapped. Carriers uses its own exact rational and matrix types; avoid wholesale dependency or premature Mathlib port.

## Qualification plan and evidence ceiling

1. At pinned donor revision in an authorized isolated environment, use exact upstream Lean version, build all roots with warnings-as-errors and log toolchain, commands, exit codes, hashes, and diagnostics. Inspect project config/manifest before invoking; no model access. Separate compatibility check with any recipient toolchain only if actually needed. No import of broad math CI or changes to etblink/math.
2. Independently author small consumer(s) importing EpochI / ExtensionCalculus as needed; print axioms of each donor root and consumer root, reject sorryAx, custom/unapproved axioms, missing sentinels; compare exact types and assumptions and record transitive dependencies. Scan declaration environment, not merely source text. Test adversarial counterexamples and negative controls. Require fresh independent review per F4 before GREEN.
3. Require target-side bridge, not merely compilation: T1 one-step + iteration; T2 stated rival class and residual coverage; T3/T4 deferred unless owner reopens forward investigation. Prefer native elementary proof if simpler. Keep external links typed related_to/challenges; no depends_on edges until qualified. No changes to current L1-FREEZE acceptance, no LAB-0 dispatch, no model access or architecture selection.
4. Retain failed outcomes and exact reasons; if a port fails, distinguish toolchain/representation mismatch from mathematics.

Current execution: local environment has git 2.47.3 but no lean/lake/elan on PATH or listed local elan toolchains; git ls-remote upstream failed DNS resolution. Source reads via connector succeeded. No build, axiom report, independent consumer, or qualification occurred. No CI added or launched; require an authorized suitable Lean environment, not a workaround through candidate lab host. Source triage is same-context, not independent review. Future integration through reviewed PR only. Related RI records: [F1](../specifications/RELATIONAL_SEMANTICS.md), [F5](../specifications/STRUCTURAL_COUNTERFACTUALS.md), [RSR](RSR_FORWARD.md), [L1](../research/L1_ACTIVATION.md), [governance](../charter/GOVERNANCE.md).

## QSD-T1 R1 — selective verification launch

2026-12-11 Pacific. Owner authorized continuation after QSD-0. **IN_PROGRESS; not qualified.** Source-only QSD-0 record above is retained historically. Independent execution is now attempted on a standard public GitHub-hosted runner, separate from the candidate lab and subject to the existing L1 scope. No paid compute or model access. Candidate commit [cde4e154658bad2ec5c0edcb5d7add644c46039f](https://github.com/etblink/relational-intelligence/commit/cde4e154658bad2ec5c0edcb5d7add644c46039f), [run #48923840510](https://github.com/etblink/relational-intelligence/actions/runs/48923840510) observed queued at dispatch.

- [ClosureConsumer.lean](../research/qsd/ClosureConsumer.lean): recipient-side proposition-based step and iteration, explicit admitted edge enumeration and Boolean representation bridge; seed persistence consumes donor theorem; three concrete edge controls and one out-of-class witness counterexample. This is independently authored relative to donor source, not independent F4 reviewer acceptance.
- [check.sh](../research/qsd/check.sh): pin check, strict direct compilation of six module roots, exact set of 17 selected axiom reports, standard-axiom allowlist, unique completion sentinel. Not exhaustive imported-environment axiom enumeration. Source hashes and toolchain version retained. Empty carrier follows vacuously from universal statement; no dedicated empty-carrier executable fixture. Parallel edge identity not recovered by Boolean output.
- [Branch-only workflow](../.github/workflows/qsd-t1.yml): standard runner, read-only contents permissions, pinned checkout and artifact actions, pinned donor commit, exact versioned Lean release with observed archive hash, no candidate secrets or LAB-0. Archive hash is recorded, not compared to a predeclared trusted digest; package availability and artifact retention are runtime obligations. No Lake hooks invoked. Scope limited to this branch, not an RI-wide CI dependency.
- Acceptance: exact run head, six strict build successes, 17 expected reports with allowed axioms only, consumer and negative controls, unique sentinel, log artifact. A green CI run alone is not GREEN_QUALIFIED; inspect evidence and arrange independent review. If infrastructure or elaboration fails preserve RED/BLOCKED distinction; do not weaken checks to pass. No F1 finite stabilization, full witness recovery, circuit correctness, causal capacity, architecture selection or RSR reopening follows.


### R1 execution disposition — CI_GREEN / REVIEW_PENDING

Run [48923840510](https://github.com/etblink/relational-intelligence/actions/runs/48923840510), job [150469352128](https://github.com/etblink/relational-intelligence/actions/runs/48923840510/job/150469352128), completed successfully. Inspected job steps, raw logs and artifact metadata. Six strict module builds, 17 exact selected axiom reports (10 donor + 7 recipient), zero forbidden axioms in those reports, four concrete controls, consumer and check sentinels; evidence upload succeeded. Lean proof of one_step/all_rounds/seed_persists depends only on propext and Quot.sound; four controls axiom-free. Artifact [16594033486](https://github.com/etblink/relational-intelligence/actions/runs/48923840510/artifacts/16594033486), 2521 bytes, SHA256 48bddd44ea98cc28424ccd054951fbe282f069b555e1503c6060b1ce8272ecf4, expiry 2027-03-12 UTC. Artifact bytes not independently downloaded or rehashed. Preserve selected log lines below against expiry. No Lean warnings reported; runner emitted Node action deprecation warnings, not proof failures.

```text
2026-12-12T03:13:40.8651737Z 5f2069e6f5db73780f374ccb49ce8ea649aa20a0cebf0116816744c999ce72aa  /home/runner/work/_temp/lean-4.32.2-linux.tar.zst
2026-12-12T03:13:49.3560206Z RI_HEAD=cde4e154658bad2ec5c0edcb5d7add644c46039f
2026-12-12T03:13:49.3572347Z QSD_HEAD=97bbd423779f41859f4a05fd47658cad5cb86269
2026-12-12T03:13:49.3922397Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T03:13:51.0495650Z BUILD_OK QSD/Carriers
2026-12-12T03:13:52.5959148Z BUILD_OK QSD/EpochI
2026-12-12T03:13:55.0839920Z BUILD_OK QSD/EpochII
2026-12-12T03:13:56.5007947Z BUILD_OK QSD/ExtensionCalculus
2026-12-12T03:13:57.1189278Z BUILD_OK QSD/Weave
2026-12-12T03:13:57.3749064Z BUILD_OK QSD
2026-12-12T03:13:57.7117908Z AXIOMS_OK QSD.EpochI.applyRulesStep_extensive: ['propext']
2026-12-12T03:13:57.7118712Z AXIOMS_OK QSD.EpochI.iterRuleClosure_monotone: ['propext']
2026-12-12T03:13:57.7119534Z AXIOMS_OK QSD.EpochI.iterRuleClosure_fixpoint_idempotent: ['propext']
2026-12-12T03:13:57.7120233Z AXIOMS_OK QSD.EpochI.groundDerives_iff_exists_depth: ['propext']
2026-12-12T03:13:57.7121341Z AXIOMS_OK QSD.EpochI.completenessRelativeToClass_iff_unseparated_nil: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T03:13:57.7122264Z AXIOMS_OK QSD.EpochI.transfer_separation_witness: []
2026-12-12T03:13:57.7123092Z AXIOMS_OK QSD.ExtensionCalculus.categoryOfEdges_relation_invariant: ['Quot.sound', 'propext']
2026-12-12T03:13:57.7124088Z AXIOMS_OK QSD.ExtensionCalculus.obstruction_persists: []
2026-12-12T03:13:57.7125311Z AXIOMS_OK QSD.ExtensionCalculus.Witnesses.conflict_total_obstructed: ['propext']
2026-12-12T03:13:57.7126209Z AXIOMS_OK QSD.EpochII.cgr_approximate_lumpability_linear_bound: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T03:13:57.7126963Z AXIOMS_OK RI.QSDTransfer.one_step: ['Quot.sound', 'propext']
2026-12-12T03:13:57.7127532Z AXIOMS_OK RI.QSDTransfer.all_rounds: ['Quot.sound', 'propext']
2026-12-12T03:13:57.7128225Z AXIOMS_OK RI.QSDTransfer.seed_persists: ['Quot.sound', 'propext']
2026-12-12T03:13:57.7128808Z AXIOMS_OK RI.QSDTransfer.unseen_cell_counterexample: []
2026-12-12T03:13:57.7129454Z AXIOMS_OK RI.QSDTransfer.parallel_and_empty_premise_control: []
2026-12-12T03:13:57.7130199Z AXIOMS_OK RI.QSDTransfer.unsupported_cycle_control: []
2026-12-12T03:13:57.7130938Z AXIOMS_OK RI.QSDTransfer.no_admitted_rules_control: []
2026-12-12T03:13:57.7131504Z QSD_T1_R1_CHECKS_PASSED
```

Mathematical result: for any enumerated admitted edges, premise lists, targets and pointwise-equivalent Boolean/propositional seed valuation, the donor Boolean step and RI-side positive existential rule step agree pointwise, and so do their arbitrary finite iterations. Does not prove the representation faithfully encodes a particular RI manifest, its finite stabilization bound, all witnesses, equivariance or compiled circuit behavior. Parallel rule instances are retained in enumeration but cannot be recovered from closure truth values. The outsider Boolean function p.1 && !p.2 passes both donor contrast predicates yet disagrees with xor at (false,true); relative completeness remains valid for the named donor class. No F4 independent reviewer acceptance yet, no imported proof dependency or recipient-wide qualification. Recommended next bounded mathematical target: F5 pairwise separation reduction to donor relative completeness, with explicit domain/family limits and independent review of both bridges before integration. No change to active L1-FREEZE.


## QSD-T2 R1 — finite pairwise SCC transfer

2026-12-11 Pacific. Owner authorized continuation. **IN_PROGRESS / NOT_QUALIFIED.** [WitnessConsumer.lean](../research/qsd_t2/WitnessConsumer.lean), source commit [84cd6f89408a11caf047174ceb1a9a638bc61518](https://github.com/etblink/relational-intelligence/commit/84cd6f89408a11caf047174ceb1a9a638bc61518); execution candidate [247773d4eaf3337f06c20265dee96944f9af4432](https://github.com/etblink/relational-intelligence/commit/247773d4eaf3337f06c20265dee96944f9af4432), [run #48924347241](https://github.com/etblink/relational-intelligence/actions/runs/48924347241) queued when inspected. Reuses branch-only workflow (historical T1 workflow name), retains T1 checks, adds exact ten named T2 axiom roots and a separate sentinel. No new CI infrastructure, no model access or LAB-0. No change to L1-FREEZE.

### Mapping and acceptance

Let B be the branch type, I the witness ID type, Y(i) the typed output of witness i, observe(i,b) its total deterministic observation, W an enumerated finite list of witness IDs, R an enumerated list of required branch pairs. Require decidable equality on each output type for the Boolean bridge, and on witness IDs for deletion. R encodes F5 unordered distinct pairs by chosen ordered representatives; coverage is orientation-invariant, while list residue counts may include repeated pairs. No cardinality assertion for a mathematical set follows from list lengths without deduplication. Witness identities remain distinct even when functions coincide. No need for all of B to be finite for these finite enumerated obligations.

Encode a pair as some(b,c) and introduce fresh formal reference none, not an actual branch or true mechanism. Each donor obligation always accepts none and accepts some(b,c) exactly when observe(i,b)=observe(i,c). Donor rivals list is map some R. Thus donor acceptance of an actual pair means UNRESOLVED, not correct candidate behavior. The construction uses the donor generic relative-completeness theorem rather than its particular support-polarity example.

Required roots:
- reference_sound; coverage_iff_relative_complete; coverage_iff_residue_empty; residue_pair_iff: exact correspondence and explicit unresolved pair membership.
- deletion_failure_iff_private; deletion_minimal_iff_private: F5-P2, deletion of every occurrence of the given ID, under original coverage. Not minimum cardinality, uniqueness, or storage-deletion authority.
- target_identification_iff_coverage: F5-P3 when R enumerates exactly all target-disagreeing ordered pairs (both orientations in this statement, stronger enumeration than required in practice); equal observations imply equal targets iff all target-disagreeing pairs are covered. No efficient enumeration or actual mechanism identification claimed.
- anchor_not_pairwise_control: anchor 0 distinguished from 1 and 2 but (1,2) remains unresolved; fixed-reference separation alone insufficient.
- empty_and_diagonal_control: empty witness list cannot separate a nonempty pair list; a diagonal pair is never separable; empty pair list vacuously covered. Actual F5 domain excludes diagonals.
- duplicate_witness_control: distinct witness IDs with equal behavior need not both be retained for this coverage question.

Accept only exact run head and donor pin, 6 strict builds, 17 T1 + 10 T2 axiom reports, allowed axioms only, both sentinels, artifact, independent review before GREEN_QUALIFIED. Scope: finite declared observations and pairs only; no universal SCC, actual learning or causal identification, deployment authority, or changes to RSR-30. The analytical bridge does not substitute for a frozen candidate evaluation or prove a witness family's adequacy for unenumerated alternatives.

### R1 RED — elaboration failure; R2 repair

Run [48924347241](https://github.com/etblink/relational-intelligence/actions/runs/48924347241) completed failure at exact R1 head. T1 regression sentinel passed. T2 failed at lines 108 and 147 with unknown tactic `by_contra`, leaving goals unsolved. This is a tactic availability/elaboration defect, not a mathematical counterexample. R2 replaces the tactic with explicit `apply Classical.byContradiction; intro ...`, with identical ten root names, theorem statements and controls, and a revision-specific sentinel. Execution head [29ff100e728a94e5cfde8c90758e6aefffbb4e02](https://github.com/etblink/relational-intelligence/commit/29ff100e728a94e5cfde8c90758e6aefffbb4e02). Run [48924468609](https://github.com/etblink/relational-intelligence/actions/runs/48924468609) observed in_progress. No promotion until inspected evidence and independent review.


### R2 execution disposition — CI_GREEN / REVIEW_PENDING

[Run 48924468609](https://github.com/etblink/relational-intelligence/actions/runs/48924468609), [job 150471457711](https://github.com/etblink/relational-intelligence/actions/runs/48924468609/job/150471457711): inspected actual job logs, six strict module builds and exact T1 (17) + T2 (10) axiom reports, zero forbidden axioms, both check sentinels, all four T1 and three T2 control roots passed. T2 three control roots axiom-free; other roots use only permitted standard axioms. [Evidence artifact 16594704960](https://github.com/etblink/relational-intelligence/actions/runs/48924468609/artifacts/16594704960), 3186 bytes, metadata SHA256 b1f599f90d4c73727959ea9321e42d8b67271603fb441e5bdad51735f033c4ce, expiry 2027-03-12 UTC. Artifact bytes not independently downloaded/rehashed. Selected logs retained below.

```text
2026-12-12T03:20:12.3350703Z RI_HEAD=29ff100e728a94e5cfde8c90758e6aefffbb4e02
2026-12-12T03:20:12.3367503Z QSD_HEAD=97bbd423779f41859f4a05fd47658cad5cb86269
2026-12-12T03:20:12.3864708Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T03:20:14.4768011Z BUILD_OK QSD/Carriers
2026-12-12T03:20:16.4888891Z BUILD_OK QSD/EpochI
2026-12-12T03:20:20.0092138Z BUILD_OK QSD/EpochII
2026-12-12T03:20:21.8302940Z BUILD_OK QSD/ExtensionCalculus
2026-12-12T03:20:22.5353114Z BUILD_OK QSD/Weave
2026-12-12T03:20:22.8547880Z BUILD_OK QSD
2026-12-12T03:20:23.2063157Z "QSD_T1_R1_CONSUMER_COMPLETE"
2026-12-12T03:20:23.2646147Z QSD_T1_R1_CHECKS_PASSED
2026-12-12T03:20:23.5433418Z "QSD_T2_R2_CONSUMER_COMPLETE"
2026-12-12T03:20:23.5851520Z AXIOMS_OK RI.QSDWitness.reference_sound: ['Quot.sound', 'propext']
2026-12-12T03:20:23.5852647Z AXIOMS_OK RI.QSDWitness.coverage_iff_relative_complete: ['Quot.sound', 'propext']
2026-12-12T03:20:23.5853451Z AXIOMS_OK RI.QSDWitness.coverage_iff_residue_empty: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T03:20:23.5854143Z AXIOMS_OK RI.QSDWitness.residue_pair_iff: ['Quot.sound', 'propext']
2026-12-12T03:20:23.5854818Z AXIOMS_OK RI.QSDWitness.deletion_failure_iff_private: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T03:20:23.5855635Z AXIOMS_OK RI.QSDWitness.deletion_minimal_iff_private: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T03:20:23.5856491Z AXIOMS_OK RI.QSDWitness.target_identification_iff_coverage: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T03:20:23.5857174Z AXIOMS_OK RI.QSDWitness.anchor_not_pairwise_control: []
2026-12-12T03:20:23.5857627Z AXIOMS_OK RI.QSDWitness.empty_and_diagonal_control: []
2026-12-12T03:20:23.5858101Z AXIOMS_OK RI.QSDWitness.duplicate_witness_control: []
2026-12-12T03:20:23.5858484Z QSD_T2_R2_CHECKS_PASSED
```

The bridge is proven under its exact enumerated-pair/typed-witness assumptions. Coverage is equivalent to empty unresolved residue; target identification equivalent to separating every target-disagreeing pair if the list enumerates exactly those pairs. Deletion minimality equivalent to private-pair witnesses under coverage. An anchor-only family can omit a pair of non-anchor alternatives, as proved in the axiom-free control. Empty list and diagonal cases are explicit; equal-behavior distinct witness IDs may be redundant. No behavioral or causal claim beyond the formal model, and no F4 independent reviewer acceptance. Preserve R1 failure and R2 repair. Recommend independent review of both transfers and consideration of whether the donor dependency is worth retaining versus native proofs before admitting any proof dependency or expanding scope. L1-FREEZE unaffected.

## Consolidation boundary — review pending

See [QSD boundary review request and native comparator](../research/reviews/QSD_BOUNDARY/REVIEW_REQUEST.md), pinned [ee466f67657f5bc1a52b822d31851da47e262f02](https://github.com/etblink/relational-intelligence/commit/ee466f67657f5bc1a52b822d31851da47e262f02). Four executable blobs match joint green head. Same-author bounded JS cross-check passed 1024 closure cases, 4096 round comparisons, 1024 least-closure checks, 2048 coverage cases, 7828 deletion checks and 2048 target-identification cases. This is not LAB-0, independent external review or a proof of arbitrary finite cases. Recommend retaining QSD as a pinned external research comparator, not a core RI dependency; review pending. T3 deferred, no main merge or change to L1-FREEZE or RSR-30.

## Claude individual review intake — joint disposition pending

Owner supplied Claude Sonnet 5.5 referee report dated 2026-12-11. [Verbatim report](../research/reviews/QSD_BOUNDARY/CLAUDE_2026_12_11/REPORT.md), [individual disposition and full CI log custody](../research/reviews/QSD_BOUNDARY/CLAUDE_2026_12_11/DISPOSITION.md) at [8c2678376ab698f3db5ace0e64f1759f9c4c70f9](https://github.com/etblink/relational-intelligence/commit/8c2678376ab698f3db5ace0e64f1759f9c4c70f9). Report blob verified byte-identical to upload. Reviewer reports independent reproduction and no false theorem; scoped acceptance recommended for k-round correspondence and pair coverage/finite target factorization. Partial Phase A separation and inaccessible Actions runs disclosed. Project Lead inspected all three original jobs and archived decoded log texts; ZIP artifact byte custody remains open. Native donor-free comparator recommended; F1 stabilization/rank/provenance and actual schema fidelity remain separate obligations. Individual review reconciled; second/joint review and owner disposition outstanding. No change to main, active L1-FREEZE or RSR-30 boundary; no qualification promotion.

## Joint referee boundary — independent scoped review complete

Both independent referee reports preserved and reconciled. [Grok verbatim report](../research/reviews/QSD_BOUNDARY/GROK_2026_12_11/REPORT.md), [Grok disposition](../research/reviews/QSD_BOUNDARY/GROK_2026_12_11/DISPOSITION.md), [joint disposition](../research/reviews/QSD_BOUNDARY/JOINT_DISPOSITION.md) pinned at [a216ee52a65e990cb2860f7121aed60f845b5219](https://github.com/etblink/relational-intelligence/commit/a216ee52a65e990cb2860f7121aed60f845b5219). Controlling scope: T1 k-round Boolean/propositional immediate-consequence correspondence; T2 finite required-pair coverage/unresolved residue, ID deletion-minimality and target factorization. Both reviewers accept narrow results and recommend frozen pinned comparator only; no core proof dependency, no GREEN_QUALIFIED promotion. Grok inspected original runs/artifacts, Claude independently rebuilt; Project Lead downloaded/rehashed all three ZIPs matching metadata and checked CRC. Red run emitted sentinel with three sorryAx declarations and exited 1; R2 closes that failure. Original ZIP bytes not committed; full decoded job logs preserved. Proposed bounded donor-free M1A–E work requires owner disposition, reuse audit and scope control; L1-FREEZE remains primary, T3 deferred and RSR-30 unchanged. No LAB-0, main merge or other repo changes.

## Native M1A R2 — finite closure verified, independent review pending

Owner authorized bounded continuation. [Native module and scope](../research/native_closure/README.md), [R2 receipt](../research/reviews/QSD_BOUNDARY/M1A_R2_RECEIPT.md) at [bc0136fc24cd19bcaddf1e4bc2932f863113ffc0](https://github.com/etblink/relational-intelligence/commit/bc0136fc24cd19bcaddf1e4bc2932f863113ffc0). Reuses existing RI L1 analytical P-CL proof; no QSD or Mathlib import. Exact tested head fee372a8d6c7ad0a6fa94fceebf13014d98cd0e1; [run #48933376823](https://github.com/etblink/relational-intelligence/actions/runs/48933376823) CI_GREEN, typed consumer 10/10 audited roots, zero forbidden axioms among them, digest-pinned Lean archive verified. R1 failed twice with identical elaboration error; retained without weakening contract. Native n-s stabilization, least closed Boolean superset, intersection characterization and idempotence established for an already validated finite fact carrier; no actual schema validation, depth/rank/witness transport, full-environment axiom audit or independent qualification. M1B proposed next; M1C/D open. QSD frozen comparator only. No new gate or L1-FREEZE change, no LAB-0, main merge or other repo edits.

## Native M1B R1 — bounded derivability and rank verified

Owner authorized continued work. [Native depth scope](../research/native_depth/README.md), [verification receipt](../research/reviews/QSD_BOUNDARY/M1B_R1_RECEIPT.md). Exact tested head 1d480012bf76f000e6113ab12481f0a1e6b0f0e6; [run #48934050520](https://github.com/etblink/relational-intelligence/actions/runs/48934050520) CI_GREEN / REVIEW_PENDING. All 10 M1A regression roots and 15 M1B typed roots pass, no forbidden axioms among selected roots. M1A proof, contract and checker byte-identical to prior green; no QSD or Mathlib dependency. Synchronous membership iff bounded derivability; first rank exists uniquely for each reached fact, equals minimum bounded depth, and is bounded by n-s under exhaustive duplicate-free carrier enumeration. Every nonseed first arrival admits an edge with earlier premise ranks. General unfounded-set exclusion holds under the explicit seed-disjoint/internal-premise assumptions; two-node unsupported cycle and independent entry distinguished. No recovery of all edge-indexed witnesses or equivariance yet. M1C proposed next; independent review remains pending, no qualification promotion, gate change, operational execution or main merge.

## Native M1C R1 — complete witness family and transport verified

Owner authorized resumed work. [Native witness scope](../research/native_witness/README.md), [verification receipt](../research/reviews/QSD_BOUNDARY/M1C_R1_RECEIPT.md) at [9f02b23795b3fccd35ada03293544fd9dfcf63e8](https://github.com/etblink/relational-intelligence/commit/9f02b23795b3fccd35ada03293544fd9dfcf63e8). Tested head c9725690d6527c1134e050c1195cca71eae678ee; [run #48938920159](https://github.com/etblink/relational-intelligence/actions/runs/48938920159) CI_GREEN / REVIEW_PENDING on first execution. 25 prior regression and 18 new typed roots, zero forbidden axioms among audited roots; pinned toolchain digest checked, M1A/B sources/contracts/checkers unchanged. All original admitted edge IDs with earlier premise ranks are exactly enumerated at the supplied first rank; witness family is nonempty for reached nonseeds, excludes seeds/unreached, and its dependency projection is acyclic. Under stipulated admissible bijective incidence/seed transport the entire witness family is transported, not ordered list equality. Parallel swap forbids invariant singleton selection; later edges remain input records; equal closure can have different witness family. No full provenance or actual schema mapping proved. M1D native pair coverage/factorization proposed; external native review pending. No GREEN_QUALIFIED promotion, main merge, operational execution or L1-FREEZE change.

## Native M1D R1 — coverage and identification verified; native review boundary

Owner authorized continuation. [Native SCC scope](../research/native_scc/README.md), [M1D verification receipt](../research/reviews/QSD_BOUNDARY/M1D_R1_RECEIPT.md) at [162b20d9c56adb49bbefb7b631fe62df0492a6e3](https://github.com/etblink/relational-intelligence/commit/162b20d9c56adb49bbefb7b631fe62df0492a6e3). Exact tested head a4b356b975fd9b3498fafc6ea4a2b6c69143a063; [run #48939579258](https://github.com/etblink/relational-intelligence/actions/runs/48939579258) CI_GREEN / REVIEW_PENDING on first execution. All 43 previous and 18 new typed roots pass, zero forbidden axioms among audited roots; exact archive digest verified. Native observation equivalence, unresolved residue, ID-deletion minimality/private pairs, orientation-invariant coverage, direct target separation and finite-list identification under sound/complete representation, realized-transcript factorization, prediction obstruction, query target inclusion and empty-fiber exclusion. Six controls retained. No QSD/Mathlib import; no full F5-P1, strict narrowing, causal/deliberative SCC, actual schema mapping or provenance authentication. [Independent native review request](../research/reviews/QSD_BOUNDARY/NATIVE_REVIEW_REQUEST.md) pinned at [518b85bb452821a645a72d85474f9c7a14f8f79f](https://github.com/etblink/relational-intelligence/commit/518b85bb452821a645a72d85474f9c7a14f8f79f). Freeze M1A–D at this evidence boundary pending review. Optional M1E deferred pending justification, T3/RSR-30 unchanged. No qualification promotion, main merge, LAB-0, other repo edits or L1-FREEZE changes.
