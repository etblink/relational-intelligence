# RSR-2 — Task-relative functional self-models and evidence preservation

Date: 2026-12-09 Pacific. Status: FORWARD_RESEARCH / ANALYTICAL_PROPOSAL / NOT_RUN / NOT_QUALIFIED.
Parent: [RSR-1](RSR_1_ACTIVE_RELATIONAL_IDENTIFICATION.md), exact commit [77edfd880de5cfdef43305cc13139f5df8817aed](https://github.com/etblink/relational-intelligence/commit/77edfd880de5cfdef43305cc13139f5df8817aed).
Scope: owner authorized continuation as Project Lead on isolated RSR branch. Canonical L1 baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. No new gate authority, model access, experimental execution, workflow dispatch, deployment or paid resources. No change to LAB-0.

## 1. Distinguish identifying a role from using knowledge of it

RSR-1 provides a finite active-identification criterion. A role estimator may correctly identify an interface-linked referent without maintaining a reusable model of that referent. RSR-B instead asks whether acquired relational evidence gives a candidate an explicit, revisable representation that contributes to subsequent prediction or bounded decision tasks. A representation can be useful even if the unique individual referent is not identifiable. Conversely, exact identity can be insufficient to predict a new relationship. Neither case establishes subjective experience, personal continuity, or a uniquely privileged implementation.

Relevant prior work (abstract-level intake only; no novelty verdict): Littman, Sutton and Singh, *Predictive Representations of State*, NeurIPS 2001, [publication](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html), develops action-conditional predictive representations of dynamical state. Shalizi and Crutchfield, *Computational Mechanics: Pattern and Prediction, Structure and Simplicity*, J. Stat. Phys. 104 (2001), [DOI](https://doi.org/10.1023/A:1010388907793), [preprint](https://arxiv.org/abs/cond-mat/9907176), studies minimal predictive causal-state representations. The finite quotient and information-loss examples below are elementary related constructions, not new results about these more general theories. The RSR-specific question is the operational grounding of a self-referent and the causal utility of a model of its relations, not predictive-state representation alone. Compare these established alternatives before asserting novelty or selecting an architecture.

## 2. RSR-P4 — Task-relative predictive quotient

Let H be a finite nonempty set of admissible deterministic descriptions, T:H -> V the independently defined role target (as in RSR-1), and C a finite family of future test contexts. Fix a total outcome map F_c:H -> Y_c for each c in C, with typed outcome domains. Context may encode a specified synthetic intervention, task, or external relationship. All maps are fixed for this mathematical proposition; no assumption that an actual candidate knows or can compute them. Define signature

    sigma_C(h) = (F_c(h))_(c in C).

Define h ~_C h' iff sigma_C(h)=sigma_C(h'). The resulting quotient H/~_C is relative to C; its equivalence classes need not be role classes, implementation classes, or persons. It is meaningful even for empty C, when there is one class.

**Proposition.** For a representation M:H -> Z, the following are equivalent:
1. Every F_c factors through M (there exist decoders g_c on M(H) satisfying F_c=g_c o M).
2. M(h)=M(h') implies h~_C h' for all h,h'.
3. There is a unique map d:M(H) -> H/~_C satisfying d(M(h))=[h]_C.

Proof: 1 implies 2 by applying each decoder; 2 makes d well-defined, and surjectivity onto the image M(H) forces its uniqueness; 3 implies 1 since F_c is constant on each class, so decoding via d is well-defined. The quotient map itself is sufficient. Every sufficient deterministic M has at least |H/~_C| distinct realized values. A minimum-cardinality representation is equivalent to the quotient up to a bijection of realized values. This is a cardinality result, not an optimal bit encoding, computational cost bound, learning theorem or storage-retention authorization. A variable-length encoding, distribution-sensitive cost, decoder complexity and dynamic updates are separate problems.

**Evidence constraint.** If M is computed solely from observation transcript O, exact prediction of every F_c is possible iff O's fibers refine ~_C (RSR-P1 applied to the joint signature). The quotient can exist mathematically without being recoverable from the accessible evidence. The evaluator may know H and F; the candidate is not to receive hidden world identifiers or answer tables.

**Role criterion.** M=T is sufficient iff equal T values imply equality of every F_c. Conversely, if distinct roles can produce identical signatures, then exact role identification is unnecessary for these particular predictions (and recovering T from the signature is impossible whenever a cross-role collision exists). If some same-role mechanisms give different F_c values, the role alone is insufficient. Test both directions independently: predicting outcomes and identifying roles are not generally interchangeable.

A declared admissible relabeling transports H, T, contexts and typed output values. The quotient transports equivariantly if the transported outcomes agree under these bijections. Fix the allowed transport; do not erase real differences under the guise of renaming. This parallels F1/F5 observational semantics, without claiming an implementation result.

## 3. RSR-N4 — Four roles and novel relationships

Use RSR-1's abstract roles A,B,C,D. In the initial static synthetic domain, h_s has a hidden role s wired to the local action interface. An externally supplied new context is a binary map c:V -> {0,1}, understood as a group membership readout after a local pulse. The outcome is F_c(h_s)=c(s). The candidate receives c, not s or the answer; initial relational queries may identify or constrain s. No further interaction is allowed during this proposed transfer test. This is a toy prediction task with an explicit local interface, not a model of consciousness.

| Role | q1 = membership {C,D} | q2 = membership {B,D} | new c = membership {A,D} |
|---|---:|---:|---:|
| A | 0 | 0 | 1 |
| B | 0 | 1 | 0 |
| C | 1 | 0 | 0 |
| D | 1 | 1 | 1 |

For C containing all binary maps, singleton detectors distinguish every pair, so the quotient has four classes and the role is sufficient and necessary up to encoding. An estimator that obtains s from RSR-1's two probes can predict any number of subsequently supplied maps using c(s), with no new probe in this stipulated domain. The reusable model is a candidate explanation of that transfer, not yet empirical proof: direct decoding of the original two bits and a generic system identifier are equally valid baselines. With all four roles equally likely and no role-informative observation, prediction of a balanced binary map has best possible mean accuracy 1/2 under the uniform distribution; unbalanced maps do not have that baseline. Do not generalize chance accuracy across contexts.

Now suppose only q1 is available and its response is 0, leaving {A,B}. For c={A,B}, both candidates yield 1. For c={A}, outcomes disagree; the correct result remains uncertain. Thus the candidate may know what it would do in a specified relation without knowing precisely which role it occupies. If C contains only the first group detector, the quotient has two classes. Restricting the task domain can make a smaller representation sufficient without revealing the hidden individual.

Negative control: extend the hidden mechanism to (s,b), b in {0,1}, where b is an unobserved inversion of a new output interface, and let the new outcome be c(s) XOR b. Initial detectors are independent of b. Even perfect identification of s cannot establish this outcome: distinct b give distinct answers for the same s. A new measurement or an independently justified restriction on b is required. Do not smuggle the held-out mechanism into the self-model. This is a counterexample to equating role identification with full self-knowledge.

## 4. RSR-P5 — Evidence-relative uncertainty and joint predictions

Given the nonempty RSR-1 version space S=H_tau, define

    J_C(S) = {sigma_C(h): h in S}
    U_c(S) = {F_c(h): h in S}.

An exact outcome is warranted within the stipulated class iff U_c(S) is a singleton. Empty S is an incompatibility, not knowledge. If S' is a nonempty subset of S after consistent additional evidence, then J_C(S') is a subset of J_C(S), and likewise U_c(S') is a subset of U_c(S). This describes evidence accumulation in a fixed model class; model expansion, evidence withdrawal, contextual change and invalid admission may enlarge or change the possibilities. It is not a general rule that uncertainty only decreases.

**RSR-N5 (loss of joint relational information).** In the four-role example, two possible version spaces S={A,D} and S'={B,C} have identical marginal outcome sets {0,1} for both q1 and q2. Yet the joint possibilities differ:

    J_(q1,q2)(S)  = {(0,0),(1,1)}
    J_(q1,q2)(S') = {(0,1),(1,0)}.

The parity predicate q1 XOR q2 is always 0 on S and always 1 on S'. Equivalently, after new evidence q1=0, the correct q2 prediction is 0 on S and 1 on S'. No deterministic update using only the old pair of marginal sets and this new evidence can give both correct answers. The marginal summaries conflate distinguishable relational structures. Either version space can arise from an initial admissible group readout (e.g. membership in {A,D}). Treat them as separate evidence histories; not two inconsistent claims from a single identical full transcript.

This provides a finite evidence-conservation warning: a representation sufficient for present marginal questions can fail when relationships are composed or new evidence arrives. Retaining joint signatures would resolve this particular example, but may still fail for evidence outside the chosen test family or for provenance and historical retrieval. Preserve original scoped evidence separately per F2; do not treat the predictive quotient as a permission to discard source records.

## 5. Proposed functional-use test — design only

The aim is not to establish that a self-model is the only possible solution. It is to discriminate a particular explicit representation's causal utility and limits relative to fair alternatives.

### Design

- Independently specify role routing, acquisition probes, target context family, true outcomes, and allowed semantic relabelings. Split training/design and held-out contexts (including novel compositions, role remappings and uncertainty cases) before actual execution. Ensure held-out outcomes and identity labels cannot leak via metadata, ordering, cache, filenames, or feedback. The task map c itself is legitimate input; an answer keyed to hidden s is not.
- Compare a no-acquisition baseline, a matched full-transcript direct predictor, a generic system-identification baseline, and a candidate factoring through an explicit role/evidence representation. Match permitted data, probe budgets, evaluation context and relevant computational constraints. Include a transparent exact oracle separate from the candidate. A baseline matching the candidate is informative, not failure to accept our philosophy.
- In an explicitly modeled prediction pipeline only, intervene on the representation after evidence acquisition: use a supported, incompatible, ambiguous, correctly revised or consistently permuted value. Use paired inputs and a fixed external evaluator. Compare a sham intervention, an equally sized irrelevant-state intervention, and matched decoder interfaces; check whether other state, observations or control flow changed. Include restoration and verify actual restoration. These are synthetic experimental variables, not modifications of a deployed AI, its identity prompts, governance or safeguards.
- Require outputs to distinguish singleton supported outcomes, underdetermination and evidence/model incompatibility. Measure exact prediction, unsupported certainty, prediction coverage and conditional error, acquisition queries, resource use, transfer under relabeling, revision accuracy and evidence provenance. Do not reward a candidate solely for claiming identity or using first-person language. Freeze acceptance thresholds and evaluation protocol only after separate review and authorization.

### Concrete intervention reasoning (not run)

For supported s=A and c={A,D}, the explicit decoder gives 1. Replace the representation with singleton {B}, holding c and decoder fixed; it gives 0. Restore {A}; it gives 1. Replace with {A,B}; the set-valued result is {0,1}. In a context containing both A and B, the substitution A->B produces no outcome change; this negative control matters. A representation effect can be predicted from its specified causal role; it does not establish that a learned system generated that representation or that the representation is phenomenally experienced.

A forced internal state inconsistent with evidence is not a new truthful belief. Record intervention, provenance and contradiction explicitly; test evidence-aware candidates' ability to detect the mismatch separately from direct decoding under a stipulated alternate representation. A decoder effect alone is nearly tautological when the model input is defined as its only role input. Stronger evidence would require independently verifying the candidate acquires, updates and uses the representation, and comparing held-out task results and controls; ablation may be confounded by distribution shift or collateral changes. Black-box input/output equivalence cannot uniquely identify internal representational mechanism.

## 6. Consequences for RSR and next obligations

- RSR-A and RSR-B have distinct operational burdens. There can be predictive sufficiency without unique role identity, or role identity without predictive sufficiency.
- RSR-C should study which distinctions survive a changed context and which require historical evidence; a coarse snapshot need not be sufficient for subsequent revision. No personhood or continuity inference follows from the quotient.
- SCC can identify missing tests or joint information needed for a target; no universal inference or operational autonomy is assumed. Inquiry remains distinct from authority, including inquiry about SCC's own architecture.
- Next: formulate controlled stateful acquisition without reset and explicit observation/transition semantics (RSR-1's total-query assumption is limited); define a task where updating the self-model changes a downstream decision and test matched generic predictors. Further literature review and independent challenge needed before any proposed protocol freeze.
- No claim that an assistant has recognized a subjective self or that future RI must continue an existing assistant's identity. The philosophical inspiration remains separate from the operational question.

Same-context review: checked quotient factorization/uniqueness, finite cardinality limits, empty-family and empty-evidence cases, role-versus-prediction counterexamples, correlation-preservation obstruction, matched information baselines and the limits of intervention on stipulated representation. Identified no unresolved contradiction in these elementary arguments, but no independent check performed, no Lean proof, no executable tests, no experimental qualification. No change to canonical roadmap, L1, source code, issues, workflows or existing RSR records. Any future integration or execution requires its own authorized boundary.
