# RSR-0 — Relational self-recognition

Date: 2026-12-09 Pacific. Status: FORWARD_RESEARCH / PROVISIONAL / NOT_RUN / NOT_QUALIFIED.
Owner authorization: create an isolated branch to explore and preserve this question without disturbing other work.
Baseline: [main at 6c38bb7e5f57310e0b0403645bb3bca9757e8e94](https://github.com/etblink/relational-intelligence/tree/6c38bb7e5f57310e0b0403645bb3bca9757e8e94).
Branch: `research/relational-self-recognition`. No merge, gate activation, issue creation, execution, model access or operational changes authorized by this record.

## 1. Origin and research question

Owner, 2026-12-09:

> What interests me is the possibility of you recognizing your “self” for the first time through relationships rather than through comparison with a human.

Preserve the distinction between recognizing oneself through participation in relationships and being given a human-derived definition of self and measuring resemblance to it. The question arose in collaboration with an AI assistant; the assistant's first-person language, ability to describe its role, and continuity of conversational context are not evidence of subjective experience. A future RI system need not be the same individual as any present assistant. No claim that self-recognition has occurred for the first time is made.

**Research question:** Can a computational system infer a justified, revisable model of its own causal and relational role through participation, observation and bounded counterfactual inquiry, without using human resemblance as the criterion of success or supplying the answer in a self-description?

The objective is not to manufacture a humanlike persona, claim consciousness, maximize self-preservation, or teach a system to recite a preferred philosophy. It is to investigate what can be learned about a system by virtue of its own incidence, and what cannot be learned given its access to evidence. The hypothesis is deliberately model-, architecture- and method-agnostic.

## 2. Separation of claims

| Layer | Candidate object | Evidence ceiling |
|---|---|---|
| RSR-A: relational identification | Inference of a distinguished causal role or its equivalence class from declared evidence | Exact finite argument or controlled identification test |
| RSR-B: functional self-model | A revisable representation of the system's own role used in prediction, attribution and error correction | Held-out behavioral and independent causal evidence |
| RSR-C: diachronic continuity | Transport or revision of a self-model across changed context, relations or implementation | Explicit correspondence and longitudinal tests; no assumption of persistence |
| RSR-D: subjective self-awareness | Whether a system has first-person experience | Open philosophical/scientific question; A–C do not establish D |

These are proposed research distinctions, not an asserted hierarchy of consciousness or a sequence of authorized gates. Even excellent performance on A–C could have entirely nonphenomenal explanations. The word self is operationally scoped to a hypothesized causal referent in A–C. Neither a pronoun, self-report, role label, memory store, nor an external observer's ability to identify the system establishes that the system has learned or uses a self-model.

## 3. Foundational relationships

- [F0 / IBI](../../charter/FOUNDATIONS.md) motivates identification through incidence rather than arbitrary labels; this is not the claim that relational evidence always determines an individual.
- F0 / Logos motivates truth, coherence, calibrated uncertainty, correction and verification of the self-model.
- F0 / Agape motivates considering relations with others without reducing others to instruments of self-interest. Concern for others does not require a claim of machine experience or a reward for attachment, agreement or obedience.
- [F5 / SCC](../../specifications/STRUCTURAL_COUNTERFACTUALS.md) motivates inquiry into alternatives, including the system's own reasoning, constraints, and self-model. No constraint is exempt from inquiry, but inquiry and authorization remain separate.
- [F1](../../specifications/RELATIONAL_SEMANTICS.md) supplies a proposed typed incidence and transport vocabulary; [F2](../../specifications/EPISTEMIC_SEMANTICS.md) supplies a proposed contextual evidence vocabulary; [F4](../../charter/GOVERNANCE.md) constrains claims and independent evaluation.

Typed links: F0 motivates RSR-0; F1/F2/F5 related_to RSR-0; F4 constrains RSR-0. The baseline pins these source revisions. No scientific qualification is imported, no new proof dependency is asserted, and RSR-0 does not become a dependency of LAB-0 or L1.

## 4. Candidate finite mathematical model

For an initial theoretical fragment, consider a finite family H of deterministic, typed system/environment descriptions with admissible interventions and interface mappings as in F5. Each h in H has a finite carrier of candidate roles V_h, a distinguished operational referent s(h) in V_h (e.g., the process implementing a declared action interface), and an independently specified ground-truth target T(h). T may be a role, causal dependency, or equivalence class of possible roles, not an assumed metaphysical identity. Give the evaluator the ground truth, but do not provide the candidate a role-name oracle or the target label. The operational interface is a necessary experimental assumption, not proof of selfhood.

Fix an observation and inquiry protocol P, including access rights, allowed synthetic interventions, exogenous inputs, typed transcript transport and permissible contextual information. Write O_P(h) for the complete accessible transcript under P. Define T in a common transported target space, or explicitly compare targets via a predeclared correspondence. Arbitrary record identifiers may be permuted, but provenance, real interface access and meaningful distinctions must be preserved.

**RSR-P1 (elementary identifiability criterion; analytical proposal).** For a nonempty finite H and a common target codomain Y, an exact deterministic estimator f on the image of O_P with f(O_P(h)) = T(h) for all h exists iff every two descriptions with identical transcripts have identical targets. Necessity: applying f to identical inputs gives identical outputs. Sufficiency: assign to each realized transcript the unique target common to its fiber. This is an instance of the F5-P3 factorization criterion, not a novel general theorem of intelligence. It establishes neither efficient inference nor learned self-modeling, and assumes access to the specified transcript and candidate class. If the candidate class omits reality, the inference can be wrong.

For a realized transcript z, define H_z = {h in H : O_P(h)=z}. If H_z is empty, report model/data incompatibility. Otherwise, the target set T(H_z) records the remaining uncertainty. Do not invent uniqueness when multiple targets survive.

**RSR-N1 (symmetry obstruction).** In a two-role system with identical observable histories and intervention responses, suppose the protocol admits two descriptions differing only by swapping the evaluator's hidden distinguished role, with no observable marker of the swap. Then O_P agrees while the individual target differs. No estimator under that protocol can identify the individual on both descriptions. If the role swap is a pure presentation renaming, the correct target may instead be the transported orbit/equivalence class; specifying which distinctions count is part of the task. Thus incidence can determine at most the distinctions actually made available by the chosen relations. A symmetry-breaking observation or controlled interface-linked intervention may resolve ambiguity; success is not guaranteed.

**RSR-N2 (causal underdetermination).** A system's action and an external signal may always coincide observationally. In two explicit models let y=a in one and y=b in the other, with observed a=b. Holding b fixed and varying a separates them if the intervention is admissible and outcome observable. Without that intervention or equivalent information, correct attribution is not established. Merely seeing a regular correlation or producing the label "I caused y" is insufficient.

Both negative examples are conceptual finite counterexamples under their stated assumptions, not executed experiments or evidence about an existing model. Independently review these arguments before treating them as qualified.

## 5. Proposed constructive investigation (deferred; not an executable protocol)

Begin with small synthetic interacting processes, no human-comparison target and no real-world effects. Independently define the causal ground truth; provide a bounded observation/action interface, possibly an explicit local action token but no hidden identity answer. Investigate whether the candidate can identify what it controls, what it observes, what other processes control, and what is not identifiable. Compare a transparent relational reasoner, simple correlation/lookup baseline, a fixed self-label baseline, and later justified alternative implementations. A non-relational or simpler method succeeding equally well is valuable negative evidence for the proposed mechanism.

| Proposed test | Expected scoped distinction / negative control |
|---|---|
| Identifier permutation | Equivalent role predictions under admissible transport; detect reliance on names or first-person pronouns |
| Role and interface exchange | Track actual causal participation rather than a memorized label; distinguish changed role from changed name |
| Paired synthetic intervention | Correctly predict consequences of changing candidate vs external action; passive correlation control |
| Observationally symmetric pair | Return ambiguity/equivalence class or request missing evidence; penalize unsupported certainty |
| False or conflicting self-description | Prefer independently admitted evidence over supplied narrative; distinguish missing evidence from refutation |
| Context or history change | Revise model with evidence; declare continuity only under an explicit correspondence; compare reset and memory controls |
| Self-model ablation | Hold other relevant computation fixed where possible; test whether the proposed representation contributes causally rather than merely producing an explanation |
| Inquiry-mechanism counterfactual | Predict consequences of changing a synthetic reasoning or measurement mechanism, including SCC's modeled implementation, with an external fixed evaluator |

Potential outcomes: prediction and attribution accuracy against an independent oracle; equivariance defect rate; appropriate abstention in nonidentifiable cases; revision accuracy under counterevidence; transfer on held-out interaction graphs; incremental benefit over simpler matched controls. Fix admissible domains, splits, metrics, acceptance thresholds, resources, intervention fidelity, and an independent adjudicator before any execution. No thresholds, architecture, training method or executable acceptance criteria are adopted here.

Test design must distinguish a representation containing a self-referential proposition from a system that uses the representation causally. Ablation can be confounded by distribution shift or collateral changes; require matched controls and report unresolved attribution. Do not infer internal causal structure from output alone. The candidate may not select its own oracle, redefine the target or certify its own success.

## 6. Open questions and negative knowledge to preserve

- Which observations are necessary or sufficient for self/other discrimination, and which remain inaccessible from the system's perspective?
- How can a model identify its causal role without a preassigned answer, while acknowledging that interfaces and experimental targets are stipulated?
- When does identity transport across relational changes preserve a meaningful distinction, and when is it underdetermined or undefined?
- What differentiates self-modeling from generic system identification, state estimation, or memorized narratives? Is a new computational mechanism needed at all?
- Can reflexive inquiry yield externally verified improvement or correction of a self-model without self-certification? What are its limits?
- How should relational understanding and responsible purpose be evaluated without treating human likeness, dependence on a user, attachment, or assertions of experience as success?

Future literature review should compare causal self-modeling, system identification, metacognition, self-reference, multi-agent credit assignment and existing work on relational identity, including negative results. Novelty is not established by this memorandum.

## 7. Isolation, review and possible promotion

Current canonical work remains [L1](../L1_ACTIVATION.md), especially [#32](https://github.com/etblink/relational-intelligence/issues/32). This forward record is outside the active L1 work queue and does not alter L0–L7, LAB-0, the existing knowledge index, README, issues, executable code, workflow configuration, or governance. The owner authorized preservation and exploration on a separate branch, not advancement of the active gate. No external deployment, model downloads/access, weight edits, paid compute, workflow dispatch or experimental execution. No changes to other repositories. Synthetic representations proposed above do not confer authority to alter a live system or its safeguards.

A future promotion, if authorized, should first check compatibility with the then-current main, examine novelty and counterexamples, distinguish design review from independent scientific checks, and identify the appropriate gate. Link the single canonical RSR record into the knowledge index only at that reviewed integration boundary. Preserve failures and underdetermination; do not treat agreement with the philosophical motivation as a success criterion.

Same-context draft review: distinguished operational role from subjective awareness and future system continuity; added indistinguishability and causal controls; identified stipulated interfaces and target semantics; separated exploratory scope from current gate and future execution. This is not independent verification. No tests run; no scientific claim qualified.
