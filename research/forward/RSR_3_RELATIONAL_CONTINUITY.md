# RSR-3 — Stateful relational identification and continuity

2026-12-09 Pacific. FORWARD_RESEARCH / ANALYTICAL_PROPOSAL / NOT_RUN / NOT_QUALIFIED.
Parent [RSR-2](RSR_2_FUNCTIONAL_SELF_MODEL.md), [exact commit e3ad98cc301838de8784b00578b9d78326d5c4ae](https://github.com/etblink/relational-intelligence/commit/e3ad98cc301838de8784b00578b9d78326d5c4ae).
Main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. Owner directed continuation as Project Lead on isolated RSR branch. This document is analytical exploration only, outside L1 work queue. No laboratory execution, model access, paid resources, workflow dispatch, operational changes or integration authorized.

## 1. Motivation and prior art

RSR-1 assumed resettable probes on an unchanged mechanism. RSR-2 distinguished identity from task-relative predictive sufficiency. Neither resolves continuity when the acquisition of evidence itself changes a system. We now separate a current causal role, a historical role, and a justified correspondence between them. A system may correctly identify a present role without recovering the preceding role or the history connecting them. The question is operational, not a claim of personhood, subjective experience or continuity of the assistant.

Literature intake (bibliographic/abstract and survey excerpts only, not full methodological review): Lee and Yannakakis, *Principles and Methods of Testing Finite State Machines—A Survey*, Proc. IEEE 84 (1996), [DOI](https://doi.org/10.1109/5.533956), distinguishes state-identification questions including initial-state distinguishing and final-state homing. See also their [1994 state identification and verification paper](https://doi.org/10.1109/12.272431). Bertoli, Cimatti, Roveri and Traverso, *Strong planning under partial observability*, Artificial Intelligence (2006), [publication](https://www.sciencedirect.com/science/article/pii/S0004370206000075), develops conditional plans with guarantees under incomplete state knowledge and nondeterministic actions, using belief-space AND/OR search. The finite construction below is elementary belief-state reachability, not a claim of novel planning theory or a transfer of those papers' full algorithms or bounds. Its application to the RSR questions and precise negative controls is our present design focus.

Related: [F1](../../specifications/RELATIONAL_SEMANTICS.md), [F2](../../specifications/EPISTEMIC_SEMANTICS.md), [F5](../../specifications/STRUCTURAL_COUNTERFACTUALS.md), [SCC and continuity transfer](../../knowledge_network/SCC_CONTINUITY_TRANSFER.md), [RSR-0](RSR_0_RELATIONAL_SELF_RECOGNITION.md). All are scoped to the pinned baseline, not proof of any physical hypothesis or a qualified implementation. RSR remains a separate forward record.

## 2. RSR-P6 — Exact stateful evidence update

Let X be a finite nonempty state carrier containing every variable necessary to specify the model's possible future transitions and target. A state may include a fixed hidden mechanism, current causal role, current relations, and a lineage tag if that tag is part of the declared target. Let Q be a finite set of synthetic inquiry actions. For each q, specify a relation K_q subset X x O_q x X with finite typed response domain O_q. At x, action q is applicable exactly when some triple (x,o,x') is in K_q. All outcomes allowed by K are possible; no probability or fairness law is assumed. Actions can change the state. An action is admissible for a nonempty belief S subset X only if applicable at every x in S; uncertainty is not a license to execute a partially applicable action. Operational authorization is an additional independent requirement, not inferred by this model.

For q admissible at S and observed o, define

    U(S,q,o) = { x' : there exists x in S with (x,o,x') in K_q }.

Use nonempty successors for possible responses; an empty update after an actual response indicates incompatibility with the admitted model/evidence, not identification. Initially S0 contains exactly the allowed initial states. A transcript consists of actions and responses (and any initial observations already encoded in S0). Inductively, S_t equals exactly the set of terminal states of K-compatible paths starting in S0 and matching the transcript: the base is the length-zero path, and each extension is exactly the existential update above. This remains true for an adaptive policy whose chosen action depends only on the transcript. Do not silently remove unobserved transitions, stochastic alternatives or uncertain applicability.

For an operational target T:X -> Y, knowledge of its exact current value within the specified model is warranted iff T(S_t) is a singleton. This is set-valued logical inference, not a probability distribution, learned ability, or guarantee of true model specification.

A historical target needs an augmented state, e.g. (origin,current) with transitions that preserve the origin variable. More complex targets may need a sufficient finite history summary, or the entire history when no such summary is justified. A stored lineage tag is a modeled bookkeeping device; its existence, authenticity and accessibility in a real implementation require separate evidence. Candidate does not receive evaluator-only tags.

## 3. RSR-P7 — Guaranteed finite identification with state-changing inquiry

Let B be the finite set of nonempty subsets of X. Define the identification goal G = {S in B : |T(S)|=1}. Define W_0=G and

    W_(k+1) = W_k union {
      S in B : exists q admissible at S,
      for every o with U(S,q,o) nonempty, U(S,q,o) in W_k
    }.

At an admissible belief there is at least one possible response. No vacuous success for impossible actions. This is a bounded strong (all-outcomes) reachability game over beliefs.

Proposition: S is in W_k iff there exists a deterministic observation-based policy guaranteeing that a belief in G is reached in at most k further queries for all paths starting in S. Proof by induction: at k=0 the condition is exactly G. A policy with bound k+1 either already satisfies G, or chooses an admissible first action followed by a policy with bound k for each possible response; induction yields the displayed predecessor condition. Conversely the recorded witness action and each successor policy provide the guarantee. If S already has a shorter policy, W_k inclusion preserves the guarantee.

The increasing sequence stabilizes after at most |B|-|G| strict additions of nonempty stages; W_* is its least fixed point. In W_* choose a witness action reducing least inclusion rank until G. Any guaranteed eventually terminating policy in this finite-branching tree has a finite uniform depth: otherwise arbitrarily long prefixes of nonterminal consistent paths yield an infinite branch (König's lemma); equivalently one may require finite bounded depth explicitly. Thus W_* characterizes sure finite identification under these assumptions. Outside W_*, for every admissible action at a non-goal belief some possible response stays outside W_*; if none is admissible, the policy is stuck. This yields an adversarial obstruction to a guaranteed policy, not a claim that every realized history fails. Randomized, probabilistic, expected-cost, fairness-based, unbounded-state and approximate identification are outside scope. The bound is an elementary exponential upper bound, not efficient implementation or optimal action cost. If X has n elements, |B|=2^n-1.

For resettable deterministic queries on a fixed state, U simply filters S by the response, and RSR-P2's pair-separation criterion applies. With state changes, static pair separation is not a sufficient substitute for the belief-game test, as N6 illustrates.

## 4. RSR-N6 — Inquiry can destroy the information it seeks

Two hidden initial roles A and B. One synthetic action erase always returns 0 and sends both to a common current role C; inspect at C returns only C and leaves it fixed. Let erase be the only action applicable at A or B (inspect is not applicable there).

For S0={A,B}, erase yields {C}; current role becomes exactly identifiable. In the augmented origin/current model, however, the possible pairs become {(A,C),(B,C)}. Every subsequent response is identical and retains both origins. No allowed policy recovers the historical role. Current certainty increased because a distinction was physically collapsed in the toy model, not because the candidate discovered which previous role was actual.

Variant for action-choice obstruction: X={A,B,C,D}, initial {A,B}, goal identify original role (use augmented state). A first action qA distinguishes A from C when those are the initial alternatives, but maps both A and B to C with common observation 0; qB distinguishes B from D on those alternatives, but maps both A and B to D with common observation 0. At C or D only an uninformative stay action applies. This variant is not needed for the fixed-point proof and does not establish initial A/B pair separation. The sharper stateful obstruction is three origins A,B,E: q1 outputs 1 at A and 0 at B,E, maps all to C; q2 outputs 1 at B and 0 at A,E, maps all to C. Both applicable to all initial states; at C only a constant stay applies. Across separately reset trials q1,q2 distinguish every initial pair (codes A=10, B=01, E=00). In one nonresettable trial each possible first action leaves an ambiguous pair for at least one response and destroys any subsequent access to distinguishing evidence. No sure initial-role identification exists. The resettable condition is substantive.

Positive control: add a read-only query at initial states reporting a distinct code, or allow reset with verified original-state restoration (not merely resetting to a default), and the appropriate historical target becomes identifiable. No real-system destructive or unauthorized action is contemplated.

## 5. RSR-P8 — Relational continuity needs joint historical evidence

For a fixed transcript, let L subset V_0 x V_t be the nonempty possible initial/current role pairs derived from the augmented belief. With a declared correspondence predicate C:V_0 x V_t -> {0,1}, the possible continuity verdicts are C(L). Singleton {1} is model-relative support for the declared correspondence; {0} excludes it; {0,1} is underdetermined. The definition of C must be motivated independently. Literal label equality is meaningful only under an explicitly fixed reference frame or stipulated semantics. For changing domains use an explicit map/relation or an invariant, not string equality.

Let V_0=V_t={A,B} with a fixed semantic frame. Two candidate transitions are identity and swap, both bijections. Suppose initial role is unknown and no response distinguishes the two initial roles. If transition is certified identity, L_id={(A,A),(B,B)}. If swap, L_swap={(A,B),(B,A)}. Initial and current marginals are identical in both cases. Under the stipulated equality predicate, C(L_id)={1} and C(L_swap)={0}. If transition itself is hidden, the union contains both verdicts. No function of the two marginals alone can recover the correct verdict in both cases. Even observing the final role, without further origin evidence or transition evidence, does not resolve whether it equals the origin in the union case.

This is an exact counterpart to RSR-N5's lost correlations, now across time. It distinguishes persistent relationships from merely persistent snapshots. Neither identity transition nor swap establishes any philosophical fact about personal identity; they preserve/destroy only the declared relation. A relabeling that consistently transports both endpoints and C preserves this verdict; a frame change is not a physical swap.

## 6. RSR-N7 — Locally valid transport need not imply unique history

In a fixed two-role frame, consider two admissible paths from one observed context back to an observationally identical context. One path applies identity, the other applies a swap. Both maps are invertible and preserve the cardinality of the role set; an endpoint observer that sees only the unordered carrier {A,B} cannot distinguish them. Yet their composite role correspondences differ. If an evaluator declares a loop to be required to act trivially on a particular role target, the swap violates that requirement. A nontrivial loop transport can also be a legitimate feature of a declared model; path dependence is not automatically a defect.

More generally for path maps F_p,F_q between fixed source and target sets and a target signature sigma, path-independence of the declared observations is exactly sigma(F_p(x))=sigma(F_q(x)) for every x in the stated common domain. It does not imply equality of the maps unless sigma separates their possible outputs. This is an elementary equality criterion; no topological connection, curvature, Hopf bundle, quantum result or physical holonomy has been constructed.

Potential relation to Hopf Persistence Conjecture: RSR-N7 makes it meaningful to ask which distinctions are carried by transport even when endpoint observations coincide. This is a conceptual analogy to protected relational information and holonomy. Establishing a connection would require explicit bundle/connection, base/fiber, transport, symmetry action and observable identification, a source-pinned theorem with matching hypotheses, and independent evidence. None are supplied. No cross-repository modifications or dependency claims.

## 7. Proposed RSR-C laboratory direction (not executed)

Design a small synthetic reference with finite state/lineage, independently specified response/transition tables, fixed authority, and exact belief update and backward winning-set oracle. Compare a full-history replay baseline, a current-state-only estimator, a joint-history estimator and a generic belief-space planner, with identical permitted information and query cost. Include:
- reversible role transport and pure presentation renaming (separately);
- destructive state merge versus read-only observation;
- resettable versus one-shot pair-separating probes;
- hidden identity/swap transition with identical marginals and a later distinguishing observation;
- inconsistent observed response, partially applicable action and unreachable goal;
- two paths with identical endpoint signature but differing declared role transport.
Evaluate set accuracy, justified current/historical verdicts, false certainty, correct blocked/incompatible reporting, worst-case query count and preservation of distinct admissible histories. Test a simple baseline first and record ties or failures. An oracle can certify finite task semantics only, not model-independent personal continuity. Predeclare targets, exact cases, held-out splits, independent source/evaluator, budgets, thresholds and safety/authorization boundaries before any execution. No fixture files, code or protocol freeze created here.

Next analytical work: determine when a compressed representation is dynamically sufficient for both future prediction and evidence revision, including applicability and joint lineage targets; examine exact transition congruence/bisimulation versus mere one-step prediction equivalence. Then develop a reviewable RSR-A/B/C integrated synthetic protocol proposal, not an active gate. Seek independent review of RSR-P6/P7/P8 and counterexamples before qualification.

Same-context review: checked nonempty successors, universal applicability, path-set induction, least-fixed-point direction and termination bound, finite branching argument, resettable versus destructive probes, historical tag assumption and hidden swap frame. No independent verification, executable tests, Lean proofs or scientific qualification. No CI, main, active gate, existing records, external repositories, model or host changes.
