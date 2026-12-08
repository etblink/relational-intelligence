# SUB-0 — Substrate selection rubric (revision 0.1)

2026-12-08. Status: L0 PROVISIONAL DESIGN; no candidate selected or qualified. [SUB-0 #10](https://github.com/etblink/relational-intelligence/issues/10).
Dependencies: [F0](../charter/FOUNDATIONS.md), [F1](../specifications/RELATIONAL_SEMANTICS.md), [F2](../specifications/EPISTEMIC_SEMANTICS.md), [F3](../specifications/COMPILATION_SEMANTICS.md), [F4](../charter/GOVERNANCE.md), [F5](../specifications/STRUCTURAL_COUNTERFACTUALS.md), [LAB-0](LAB_0_PROTOCOL.md), [LIT-0](../literature/AUDIT_2026_12_08.md). Source baseline main at `8f149114041cc31a6187993d1381b0d3e24d5b59`.

## 1. Question and unit of comparison

Which computational substrate or composition best realizes a declared target under its resource, evidence and intervention contract? No preferred answer. A pretrained language model, a directly programmed network, an ordinary algorithm, or a hybrid may win different tasks. A method that loses at C0 could be useful at C3b. No universal winner or requirement to implement every component in weights.

Compare complete, versioned candidate systems, not names or architectural families as if those names were implementations. Specify target (C0, C1, C2, C3a or C3b per F3), input domain, evaluation conditions, exact output contract, resource/access assumptions, interfaces, candidate-owned versus external components, and intended use. A model, compiler, learning/editing method, storage backend, and orchestrator are distinct choices. The experimental candidate for C0 is not a commitment to an eventual architecture.

## 2. Candidate families — hypotheses, not rankings

| Family | Candidate contribution | Required challenge |
|---|---|---|
| Symbolic rule engine / worklist | Exact closure, explicit rule IDs and inexpensive reference semantics | Complexity, revision, scalability, and whether richer deliberation is possible |
| Explicit compiled arithmetic/ReLU circuit | Program-to-weight construction with known computation | Compare with same algorithm in ordinary code; count lowering, wiring and metadata costs |
| Graph/hypergraph computation (symbolic or learned) | Natural incidence and equivariant operators | Test expressiveness, nonisomorphic collisions, direction/arity, parallel edge IDs and typed context |
| Custom transformer or other neural architecture | Flexible sequence/structured representation; learned or compiled mechanisms | Grounding, exact output recovery, mechanism attribution, numeric behavior and cost |
| Existing pretrained dense/MoE models | Possible language interface, editing and inquiry capabilities | Checkpoint-specific access, architecture/decoder confounds, matched prompting/tools, feedback and regressions |
| Hybrid composition | Exact inference and provenance store with learned proposal or inquiry components | Attribute each result, account for routing/storage/retrieval and oracle leakage; test integration failures |

These families overlap. Compare actual instantiations with shared task contracts rather than treating the table as mutually exclusive or an ordinal ranking. Geometric and quantum candidates are forward research only, requiring concrete computational relevance and independent resource accounting. All four classical Hopf fibrations remain in GEO-0; no physical hypothesis is assumed.

## 3. Noncompensatory eligibility conditions

Each candidate dossier must mark every applicable condition PASS, FAIL, UNKNOWN or N/A with scope and supporting evidence. N/A requires predeclared justification. Unknown blocks eligibility for the affected use, rather than becoming zero or a pass. A failed condition blocks that use; it does not establish global inferiority. Exploratory work to resolve unknowns may be separately authorized. Do not bypass F4 or active-gate scope.

| Condition | Required basis |
|---|---|
| Legal and access | Exact code/data/weight/model license, permitted use and modification, redistribution if contemplated, attribution, actual access to necessary artifacts |
| Reproducibility | Pinned versions and hashes or equivalent immutable identities, environment, evaluation inputs, numeric and random semantics; required artifacts accessible |
| Correctness and contract | Target-specific acceptance manifest, independent oracle or appropriate verification, input validation, required evidence/provenance recovery and clearly stated boundaries |
| Intervention and evaluation | Meaningful typed intervention interface for the intended research, independent external evaluation, no candidate control of adjudication, permitted isolation and restoration |
| Resource feasibility | Cost estimates and measured bounds as appropriate for the proposed gate, available compute/storage/time, approved budget |
| Privacy, safety and authority | Scoped authorized use, appropriate data and isolation, permissible retention/deletion, no unapproved real-world action or deployment |

Requirements are relative to intended use. For example a closed-weight system could be an output-only comparator but cannot be an eligible direct weight-editing substrate without required access. A backend producing only C0 cannot satisfy a C2 evidence contract unless additional components provide it and are included in the evaluated system. An experiment may investigate an unqualified candidate inside an authorized sandbox; eligibility to conduct the experiment is distinct from eligibility to rely on the result.

## 4. Comparative dimensions and evidence

After applicability and eligibility are resolved, report a vector rather than a default weighted score. Predeclare direction, units, domain, benchmark, measurement method and threshold if needed. Do not average over qualitatively different targets.

| Dimension | Illustrative measurement |
|---|---|
| Semantic accuracy | Exact C0/C1 agreement, required provenance recovery, applicable-case and invalid-input error rates |
| Relational fidelity | Transported output equality, distinction loss/collisions, typed hyperedge and identifier behavior |
| Programmability | Construction/edit effort, success against a declared spec, installation and causal use separately; count gradients, examples, tools, iterations and authoring time |
| Interpretability | Verified causal alignment/interventions, witness access, recoverable explanation scope; not visual plausibility or self-report |
| SCC | Held-out predictions, applicability, target-set refinement under observation budget, appropriate uncertainty, reflexivity and causal contribution; compare simpler solvers |
| Revision and retention | Correct recomputation after withdrawal, stale dependency controls, exact scoped recovery, legitimate compaction, missing evidence disclosure |
| Efficiency | Compile/setup and one-shot costs, amortized execution, latency, throughput, peak memory, total artifact/metadata storage and energy if actually measured |
| Robustness | Numeric conformance, relabeling, cue-preserving behavior changes, failure recovery, unrelated capability/safety regressions |
| Engineering burden | Dependency/implementation complexity, maintenance, portability, audit and reproduction cost |

For quantitative dimensions report uncertainty or a bounded deterministic measurement scope. Evidence labels: SPECIFIED (design only), ANALYTICAL (argument and assumptions), EXTERNAL_REPORTED (source and scope, not local result), MEASURED (actual protocol/versions), INDEPENDENTLY_CHECKED (method and scope), UNKNOWN. These are evidence types, not ordinal scores. Record conflicts and limitations. A published score on another task is not a local measurement. No synthetic numerical rankings at L0.

## 5. Decision rule and cost boundaries

Compare only candidates meeting the same applicable required contract, on matched inputs, access to labels and tools, evaluation and resource assumptions. If matching is infeasible, report the comparison as conditional or incomparable. Use target-specific hard requirements first, then report tradeoffs and Pareto-nondominated options. With complete commensurate point measurements and directions fixed, A dominates B when A is no worse on every selected dimension and strictly better on at least one. This elementary ordering is not a theorem of optimal architecture. For uncertainty or missing metrics, do not claim dominance unless the available bounds justify all inequalities; do not treat missing values as favorable. Document any preferences or tie-breaks before judging outcomes. Cost and simplicity are legitimate discriminators when semantic and safety requirements are met.

Include preprocessing, graph encoding, compilation/training/edits, inference, decoding, external stores, validation and evaluation costs in end-to-end reporting; distinguish one-time costs, marginal cost and workload-dependent amortization. Never credit a circuit or model with work done by a decoder or tool. Compare direct symbolic code and exact compiled computation using equivalent outputs. For learned methods use frozen holdouts, matched access/compute where feasible, and report training/feedback/selection budgets. Measure completion and proxy effects separately from skill gains. No single score can compensate for incorrectness, a missing mandatory control or prohibited use.

## 6. Selection record and staged application

Each candidate record contains stable ID, target and versioned component identities; gate and authority; source/access/licensing record; eligibility decisions and evidence; matched comparison manifest; dimensions with values/bounds/units and status; negative results; cost and limitations; decision and alternatives; reopen conditions and review. Keep canonical records linked, not duplicated. Record both historical verdict and current verification availability per F4.

- L0: this rubric and class-level hypotheses only; no ranking or named-checkpoint selection.
- L1: independently verify finite contracts; choose only the minimal implementation environment needed for the authorized first laboratory. Freeze LAB-0's exact manifest and resource controls.
- L2: evaluate C0 with mathematical oracle, symbolic worklist and explicit scalar ReLU candidate under LAB-0 after authorization. Qualification is not an architecture choice.
- L3: compare structural and deliberative SCC tasks with identical information/observation budgets and independent evaluator.
- L4: only after evidence supports a target, shortlist versioned substrates; evaluate actual license, access, edit/representation interface, cost and integration. A named pretrained model is optional. Qwen is a historical catalyst, not a default.
- L5–L7: later review, research-network usefulness, scaling and release under separate authority.

No new tooling, model access, experimentation, deletion, expenditure or deployment authorized. SUB-0 remains OPEN pending L0 disposition; empirical weighting, thresholds, named model access and specific integration choices are explicitly deferred. 
