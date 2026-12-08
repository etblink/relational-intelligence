# F5 — Universal and reflexive Structural Counterfactual Capacity (revision 0.3)

Status: provisional L0 design, 2026-12-08; not GREEN_QUALIFIED. [F5 #7](https://github.com/etblink/relational-intelligence/issues/7).
Prerequisites: [F1](RELATIONAL_SEMANTICS.md), [F2](EPISTEMIC_SEMANTICS.md), [F3](COMPILATION_SEMANTICS.md), [F4](../charter/GOVERNANCE.md). Historical sources: NFC-SCC, OBS-SCC, QIT-DIST, PCR-CCP0, PCR-DEF and RSKA in the [pinned inheritance register](../knowledge_network/INHERITANCE.md); [transfer analysis](../knowledge_network/SCC_CONTINUITY_TRANSFER.md). No donor qualification imported.

## 1. Universal inquiry, bounded realizations

SCC asks what changes if the relationships, mechanisms, assumptions or constraints organizing a system are changed, and how the system can acquire justified knowledge of those consequences. Every architectural interpretation of Logos, Agape, IBI, epistemic conservation, evaluation, governance and SCC itself, individually or jointly, is a legitimate subject of inquiry. No target is privileged. Universality is a scope of questions, not a theorem of universal feasibility, identifiability, decidability or execution permission. Philosophical inspiration is not reduced to a software constraint.

Separate two research targets:
- Structural SCC: a declared family of alternatives is distinguishable relative to specified witnesses, transports and defect records.
- Deliberative SCC: a candidate predicts, investigates and revises justified conclusions about alternatives, including previously unseen changes and its own inquiry mechanisms.

Neither structural distinguishability nor successful compiled computation implies deliberative capacity. Neither target implies subjective experience. A task can be scientifically meaningful even when the correct answer is underdetermination, infeasibility, or an explicit request for a missing observation.

## 2. Typed branches and interventions

For an initial finite deterministic fragment, fix a versioned environment, finite task set X, finite exogenous-state set U, and a finite family A of valid system descriptions. A description identifies architecture, state/parameters, declared constraints, interfaces and execution semantics. Define a branch record b=(a,x,u) with a in A, x in X, u in U, subject to declared compatibility. Specify its output map Y(b) and the admissible record set B. Evaluation may include output, trace, cost, evidence state or behavior in a synthetic environment, but no automatic authority.

An intervention i has a stable identity, typed target, partial domain and deterministic transformation of a description (and explicit interface mapping if necessary). Define a paired branch b_i=(i(a),x,u) only if both branches are compatible and the task/exogenous correspondence is specified. If input representations or output types change, provide mappings to shared evaluation semantics; do not assume equal labels imply equal meanings. A known false precondition yields NOT APPLICABLE; unresolved applicability or a missing required input yields BLOCKED with reason. Neither is an observed unchanged effect. Record baseline, alternative, actual modifications, held-fixed factors, side effects, and target layer.

Use identity, removal, addition, replacement and combined changes in the declared representation. Partial composition j after i is defined exactly where both successive applications are valid; order may matter. In general, reversing a change is not its inverse. Restoration requires a validated baseline and restoration evidence. Changes to real systems require separate authorization; initial studies use synthetic descriptions without operational consequences.

Types of changes to distinguish: record/representation, evidence/admission inputs, inference rule set, computational implementation, evaluation/witness family, and modeled authorization policy. An intervention may span multiple types, but then a single-component causal attribution requires further controls. Varying task/environment or exogenous input is a separate comparison axis, not by itself a structural intervention; declare combined changes and any interaction estimand. For a change to evaluation or policy, retain a separately fixed external evaluator; candidate-proposed evaluators are objects of inquiry, not authoritative replacements.

## 3. Witness-relative structural capacity

Following F1, choose a finite family W of total typed witness maps w:B->Y_w. The observation signature s_W(b)=(w(b)) defines equivalence b~_W c iff signatures agree. Choose a required set R of unordered distinct branch pairs for the declared task. A structural coverage obligation is that every pair in R is separated by some witness. Uncovered pairs are recorded as defects, not silently erased from R. The empty witness family separates no pairs. Distinguish branch identity, observed equivalence and causal equivalence.

**F5-P1 (intervention compatibility).** For an intervention-induced partial branch map f:B ⇀ B' with domain D, use input equivalence restricted to D. A map on the quotient D/~_W into B'/~_W' is well-defined iff b~_W c implies f(b)~_W' f(c) for all b,c in D. It is injective iff, additionally, equivalence of images implies equivalence of inputs in D. Both follow by the definition of a quotient. Pullback of each output witness into the restricted input witness family is sufficient for well-definedness, not necessary. A partial function on the entire input quotient B/~_W that correctly represents both applicability and the image class exists iff D is saturated (a union of input equivalence classes) and the representative-independence condition holds on D. Necessity follows because one class cannot be both inside and outside the partial function's domain; sufficiency follows by defining its domain as the classes contained in D and using the well-defined image. Example: B={0,1}² with first-coordinate witness and an intervention defined only where the second coordinate is 1. Branches (0,0) and (0,1) agree in the witness but differ in applicability. The map on D/~ may exist while the observable applicability contract fails. Record this separately from image transport.

**F5-P2 (witness deletion criterion).** A finite subfamily W0 covers R and is deletion-minimal iff it covers R and every member has a private required pair separated by that member and no other member of W0. If a member has no private pair it can be deleted; if it has one, deleting it loses coverage. This is not minimum cardinality, uniqueness, or preservation of all F2 knowledge. A cover can be useful for one question while discarding distinctions required for another. F2/F3 retention contracts govern actual storage changes.

Example: in B={0,1}², coordinate witnesses distinguish all four branches. Observing only the first coordinate hides pairs differing only in the second. Swapping coordinates reveals previously hidden differences; resetting the second coordinate erases some differences. These are different transport defects. Neither is intrinsically forbidden if the task explicitly calls for it. A compact witness family is not automatically a sufficient representation for future interventions.

## 4. Counterfactual effect and identifiability

For a fixed baseline a and defined paired intervention i, use a common typed observation o on mapped outputs. The paired effect is the declared comparison of o(Y(b_i)) with o(Y(b)); subtraction is used only for a suitable numerical codomain. Identity guarantees equality of observations, hence zero only for comparisons that assign zero to equal arguments. For observer-only changes, compare the old and new measurement outputs as separately typed quantities under a fixed outer evaluator; a difference in measurement is not evidence that the underlying system changed. For stochastic extensions, freeze a law or pairing of exogenous variables and report estimand, uncertainty and coupling assumptions; equal random seeds alone do not establish a meaningful cross-architecture correspondence. Separate unit-level paired effects from average effects. No general identification from observational data is claimed.

The finite explicit-model setting supplies an exact reference outcome by stipulated execution semantics. This gives a model-relative counterfactual, not a causal claim about an opaque deployed model or physical reality. For empirical attribution, require a justified intervention mapping, matching controls, frozen measurement, treatment fidelity and relevant causal assumptions.

**F5-P3 (nonidentifiability certificate).** Let H be a nonempty finite set of admissible candidate mechanisms, O:H->Z the complete observation transcript under a fixed declared protocol (including any adaptive query policy and its permitted responses, with exogenous factors fixed for this deterministic fragment), and T:H->Y the target counterfactual outcome defined on H. T is determined by O on H iff O(h)=O(h') implies T(h)=T(h') for every pair in H. This is the F2 factorization criterion; if two admissible mechanisms agree on O but differ on T, no deterministic predictor receiving only O can be correct on both. This is not a theorem of universal learnability or an efficient test. For a realized transcript z, H_z={h in H:O(h)=z}; the set of possible targets is T(H_z). If H_z is empty, flag model/data incompatibility, not identification. For nonempty H_z, a singleton target set identifies the target relative to H; multiple values give a nonidentifiability witness. For a permitted additional query q with deterministic responses Q_q(h), partition H_z by response. Each nonempty resulting cell has target set contained in T(H_z). A query can narrow uncertainty when a cell has a strictly smaller target set; it guarantees narrowing iff every nonempty cell does. This is an elementary set-inclusion criterion without probabilities or a claim of efficient optimal query selection. Mechanisms outside H and measurement/model misspecification remain unaccounted for.

Worked counterexample: a Boolean input x, a Boolean switch c, baseline c=1, and outputs h1(x,c)=x AND c and h2(x,c)=x. All baseline observations for x=0,1 agree. Setting c=0 at x=1 gives 0 for h1 and 1 for h2. Baseline behavior alone does not identify the effect. A suitable observation of the intervention can distinguish these hypotheses, but not necessarily every mechanism beyond H. If that observation directly reveals the target, credit it as measurement, not prediction of an unseen outcome. Record uncertainty instead of fabricating certainty.

## 5. First deliberative inquiry task (design only)

Use finite synthetic F1 rule graphs and F2 signed tokens as the initial system class. A candidate receives a versioned input contract, allowed observations and a counterfactual question. Its output is structured: target, assumptions, applicability, predicted observable/effect or possible outcome set, evidence references, uncertainty, optional proposed next observation and revision rationale. It must commit a prediction before the corresponding hidden outcome is disclosed. Supply the independent expected outcome through a reference oracle, not through the candidate's input.

Test both known-description and partial-description regimes. In the first, an exact symbolic solver is a strong baseline; in the second, include indistinguishable mechanisms, limited observation budgets and genuinely unidentifiable targets. For active inquiry, score proposed observations by their ability to discriminate candidate mechanisms or narrow the target outcome set under the declared query protocol, and cost all oracle calls. Permitted exploratory observations and held-out target labels must have distinct access rules; measuring the target directly may be legitimate exploration but cannot earn pre-reveal prediction credit. An external tool may participate but must be attributed and costed; successful tool use alone does not establish internal learned SCC.

Candidate tasks include:
- remove or replace a rule, vary evidence, compare closure and witness/provenance effects;
- distinguish a redundant rule from an individually necessary rule, and detect joint dependencies;
- compare a compacted representation against declared required distinctions, including potential later interventions;
- compare a synthetic policy's valid acceptance/rejection behavior under alternate premises, including false accepts and false blocks;
- investigate alternative inquiry algorithms, witness families, or assumptions using an external frozen evaluator.

Example interaction: admitted seed a, distinct nonseed b, two parallel admitted a=>b rules, and no other derivation of b. Removing either alone does not change closure; removing both removes b (if no other path). Witness identity changes after each single removal. Thus necessity depends on the output contract and interaction scope. Neither one-at-a-time ablations nor unchanged final membership establish structural irrelevance.

## 6. Reflexivity and evaluating learning rather than recitation

An inquiry system's own representation, prediction method, observation policy, uncertainty estimator, memory/retention method and internal evaluation assumptions are eligible target descriptions. Model an intervention on one such component in an isolated copy or abstract description, with a separate outer evaluation protocol that remains fixed. Permit critique of that outer protocol as a scientific question in a separately identified study; do not allow the candidate to change the criterion used to certify its current performance. Finite levels of meta-inquiry are sufficient for the first gate; no infinite regress, unrestricted self-modification or self-certification is assumed.

Test prediction before reveal, novel recombinations and held-out mechanisms, evidence-conditioned revision, distinction of underdetermination from failure, relabeling consistency and causal contribution of the proposed inquiry mechanism. Include matched instruction-only, trivial constant/majority, symbolic oracle/solver, and ablated candidates; compare equivalent access and budgets. An always-refuse system and an always-act system both fail appropriate mixed controls. Fluent rationale, memorized labels or access to the answer do not count as learned causal understanding. An exact solver may be the best substrate; the project need not select a neural model.

Report separate outcomes for predictive accuracy, applicability, discrimination/coverage, uncertainty, evidence-conditioned improvement, cost and regressions; specify metrics and thresholds before execution under L3 protocol. Do not collapse these into a single score that hides failures or value tradeoffs. Normative judgments require explicitly stated assumptions and human adjudication; empirical consequences alone do not settle all questions about Logos or Agape.

## 7. Adversarial reference cases (design only)

| Case | Expected distinction |
|---|---|
| Identity intervention on valid branch | equal observations; zero only under an appropriate comparison |
| Undefined intervention | not an observed zero effect |
| Equal baseline outputs, differing switch effects | target not identified by baseline |
| Both coordinates observed, reset second | lost distinctions |
| First coordinate observed, swap coordinates | new visibility, quotient map not well-defined |
| Empty witness set and nonempty required pairs | uncovered pairs |
| Two equivalent parallel rules, remove one | closure same; witness set changes |
| Remove both parallel rules | closure changes if no alternative |
| Alter the observer only | measurement effect, not system effect |
| Lossless redundant cache eviction | same declared K if recovery holds |
| Delete unique required evidence in a synthetic description | changed recovery guarantee, not lossless |
| Candidate sees hidden oracle outcome before prediction | invalid predictive evaluation |
| Candidate rewrites its evaluator | no authority to certify current result |
| Ambiguous target after allowed observations | acknowledge underdetermination or propose permitted observation |
| Mixed applicability inside an observation class | restricted quotient map may exist; full observable applicability fails |
| Empty compatible mechanism set | model/data incompatibility, not identification |
| Permitted query with constant response on compatible mechanisms | no target-set refinement |
| Query directly reveals target | measurement credit only, not pre-reveal prediction |
| Vary exogenous input with fixed architecture | environmental comparison, not structural intervention |

Expected outcomes only. No experiments executed or thresholds accepted here.

## 8. Handoff

L1: refine exact domains, proof obligations and intervention representation. LAB-0/L2: bounded relational computation only. L3: separately authorize counterfactual protocol with fixed hypotheses, evaluation split, oracle, access and budgets, outcomes and failure criteria. SUB-0: compare symbolic, compiled, learned and hybrid substrates without preselection. F4 applies to all real operations. Preserve negative evidence and review revisions subject to declared retention contracts.

Open: stochastic coupling, partial observation and causal abstraction beyond finite stipulated models, quantitative identification, selection of evaluation metrics, learned deliberative implementation, formal proof, scalability and independent qualification. No actual model access, experiment, deletion or operational modification authorized. F5 remains OPEN until final L0 disposition; scientific qualification is separate.

## Review history

Revision 0.3 addresses [F5-RV1](https://github.com/etblink/relational-intelligence/pull/20#pullrequestreview-6249089256): quotient-domain saturation, fixed observation protocols and target-set refinement, typed comparisons and environmental controls. Five additional adversarial reference cases retained. No tests or independent qualification claimed.
