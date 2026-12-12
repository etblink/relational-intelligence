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
