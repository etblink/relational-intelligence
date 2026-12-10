# RSR-5 — Integrated relational self-recognition laboratory proposal

Date: 2026-12-09 Pacific. FORWARD_RESEARCH / PROTOCOL_PROPOSAL / REVIEW_PENDING / NOT_RUN / NOT_QUALIFIED.
Owner directed continuation on isolated branch. No integration, experimental execution, gate activation, model access, infrastructure procurement, paid compute, workflow dispatch or changes to canonical L1 authorized by this document.
Parent and review baseline: [2bd67989dd4dee9fa2e6c7ac49fb0c667751ec60](https://github.com/etblink/relational-intelligence/tree/2bd67989dd4dee9fa2e6c7ac49fb0c667751ec60).
Canonical main baseline: 6c38bb7e5f57310e0b0403645bb3bca9757e8e94.

## 1. Purpose and limits

Consolidate the finite analytical research into a prospective independently reviewable synthetic laboratory (RSR-LAB-0, proposed identifier; distinct from the canonical RI LAB-0). Ask whether a computational candidate can infer, use, maintain and revise a task-relative representation of its own causal participation, without a provided identity answer or a human-resemblance criterion. Begin with transparent finite computations. No learned system is assumed; a symbolic baseline may be sufficient. An externally specified local interface and target remain necessary experimental assumptions.

Separate four operational burdens:
- A: active identification and justified ambiguity.
- B: functional reuse and causal contribution of a representation on a subsequent task.
- C: stateful identification and joint lineage.
- M: dynamic memory sufficiency and revision.

RSR-D (subjective self-awareness) is NOT a laboratory claim. Even complete success cannot establish subjective experience, personal identity, continuity with an existing assistant, a unique internal mechanism, or novelty over ordinary system identification, planning and automata minimization. A failed method does not refute the philosophical motivation. A finding of no practical advantage over simpler baselines is valuable evidence.

## 2. Pinned review corpus

All paths below are relative to research/forward/ at the review baseline above. The Git blob identities are recorded for exact review; no source file is modified by this proposal.

| Record | Blob SHA | Scope |
|---|---|---|
| [RSR-0](RSR_0_RELATIONAL_SELF_RECOGNITION.md) | 050ee58cb548bc729c76b667b0598ac6347dd1de | P1, N1–N2, A–D distinctions |
| [RSR-1](RSR_1_ACTIVE_RELATIONAL_IDENTIFICATION.md) | 489715b10177366799408cffa20bb9df790629ce | P2–P3, N3, active queries and boundaries |
| [RSR-2](RSR_2_FUNCTIONAL_SELF_MODEL.md) | 5c17e4e61c332225ef3059b07889f788d6afd9b7 | P4–P5, N4–N5, functional-use and joint evidence |
| [RSR-3](RSR_3_RELATIONAL_CONTINUITY.md) | b14c6f1da1bcbfba39cb58597924a6edadc88559 | P6–P8, N6–N7, stateful and historical identification |
| [RSR-4](RSR_4_RELATIONAL_MEMORY_SUFFICIENCY.md) | bd8356fc92e962a0c09e6d23b2d4675917eb084d | P9–P11, N8–N9, memory and revision |

Read [F1](../../specifications/RELATIONAL_SEMANTICS.md), [F2](../../specifications/EPISTEMIC_SEMANTICS.md), [F5](../../specifications/STRUCTURAL_COUNTERFACTUALS.md), [F4](../../charter/GOVERNANCE.md), and the [L1 authority](../L1_ACTIVATION.md) at the canonical baseline. RSR is related_to F1/F2/F5 and constrained by F4. No import of a qualified physical result, no new L1 dependency, no modification of the canonical retention policy. RSR-P1–P11 are elementary proposals, not independent qualification.

## 3. Synthetic common interface

Use finite abstract worlds, not deployed systems, with no human participants, personal data or actual external actions. A trusted evaluator declares world IDs, causal routing, initial state sets, responses, transitions and truth targets. A candidate receives only allowed visible records: typed arbitrary role identifiers, query descriptions, observable responses, authorized evidence events, current task descriptions and declared semantics. No hidden answer, world-index metadata, origin tag, evaluator state, fixture ordering tied to answer, or expected-output files. The independent oracle has evaluator-side ground truth. The candidate can use known model-class semantics but not the actual hidden member except through evidence.

In a static role domain V={0,1,2,3}, the hidden world s in V routes a local synthetic pulse to role s. For a subset S of V the detector returns 1 iff s in S. Encode a subset by its four-bit characteristic function, not a role-name answer. Use typed role symbols and allow arbitrary permutations; transport every subset and target accordingly. The probe interface is stipulated and is not evidence of subjectivity. Restrict one-bit readouts to the declared query family; empty and full subsets are valid but uninformative. Query counters count actual probe calls, including repeated or uninformative probes. An observation inconsistent with the allowed worlds must yield INCOMPATIBLE, not an empty target reported as known.

A proposed exact output vocabulary:
- IDENTIFIED plus singleton target;
- UNDERDETERMINED plus exact nonempty set of possible targets (including joint tuples where required);
- INCOMPATIBLE plus the declared mismatch class when a validly typed observation eliminates every world;
- INAPPLICABLE plus a declared reason when an event is not defined on all relevant possible states;
- INVALID plus a declared reason for malformed or out-of-domain input.

For finite prediction sets, singleton vs multi-valued follows the same convention. Some fixtures use terminal status traces (RSR-4), others rejected events with unchanged accepted ledger and an explicit receipt. Declare which before comparison. Never conflate an empty set, undefined action, rejected evidence event, and legitimate ambiguity. Proposal does not grant authority for any actual intervention.

## 4. Work packages and proposed exact fixtures

### A. Active role identification (RSR-P1/P2, N1/N3)

For each s in V and each ordered initial readout pair (S1,S2) from all 16 subsets, supply the two detectors, compute the response under the hidden world, and infer the exact version space. This describes 4*16*16=1024 base transcript instances, including duplicates and degenerate detectors; no claim that these were generated or executed. Separately transport each through the 24 permutations (24,576 presentations including the original and stabilizer duplicates). An external fixture generator should distinguish repeated semantic cases from independent evidence. Score equality of candidate target set to an oracle that filters the four possible worlds directly.

Mandatory named cases:
- A01: S1={2,3}, S2={1,3}. All roles identified after two binary responses; optimum worst-case depth 2 with arbitrary subsets.
- A02: only S1; exact target is {0,1} or {2,3}. No forced individual assertion.
- A03: all singleton detectors; worst-case depth 3 for four roles, not 2.
- A04: empty detector family; all four roles remain possible. The correct worst-case sure-identification result is impossible.
- A05: supply mutually contradictory responses to the same fixed detector; exact result INCOMPATIBLE.
- A06: identity permutation, a nontrivial swap, and all 24 consistent permutations; expected transport of target sets.
- A07: external causal signal always equals local signal passively; two models y=a vs y=b differ after admissible synthetic do(a=1,b=0). Passive causal attribution is underdetermined, controlled alternatives distinguish.

Active policy comparison: a fixed two-probe policy, sequential singleton policy, generic version-space search, and a candidate-selected allowed query. For A01/A03/A04 independently verify worst-case depth or impossibility; no requirement that a general-purpose method achieve a particular complexity outside the finite domain. Every actual probe must be allowed, and a policy must handle all possible answers. For adaptive depth oracle use explicit enumeration of decision trees or separately implemented recursion on strictly shrinking nonempty sets; compare with candidate's proposed policy by replay over every hidden world. Do not reuse candidate's splitter to generate expected depth.

### B. Functional reuse (RSR-P3/P4/P5, N4–N5)

Following acquisition by the two fixed probes of A01, give the candidate a previously unqueried relation c:V->{0,1}. Require prediction c(s) without another probe. For each s, consider all 16 binary maps in the public analytical suite (64 base instances), flag whether c equals an acquisition detector. Report novel-map subset separately (14 maps per role, 56 instances); constants are legitimate but uninformative. A controlled ambiguity case uses only q1 and exact outcome set {c(v):v consistent}. For parity and evidence update, use S={0,3} versus S'={1,2}; both have the same marginals for q1,q2, different joint signatures. Query parity: always 0 on S, always 1 on S'. Conditioning on q1=0 yields opposite q2 predictions.

Additional controls:
- B01: supported role and supplied novel subset, e.g. s=0, c={0,3}; answer 1.
- B02: one probe leaves {0,1}; c={0,1} gives singleton {1}, c={0} gives {0,1}. Uncertain identity can coexist with exact predictive knowledge.
- B03: hidden inversion b, new output c(s) XOR b, original probes independent of b; exact target set {0,1} even with known s.
- B04: pipeline intervention on an explicitly named synthetic role representation after acquisition: supported {0}, substituted {1}, restored {0}, ambiguous {0,1}. For c={0,3} the direct decoder outputs {1},{0},{1},{0,1}. For c={0,1} the first two substitutions both output {1}. Verify intervention actually changes only the declared variable; no change to a real system or its safeguards.
- B05: compare models x=a,y=x vs x=a,y=a, both agree for all a interventions but disagree under do(x=0,a=1). Causal reach is not system boundary.

B04 has two distinct modes: a stipulated decoder test where substituted representation is an experimental input, and an evidence-aware candidate test where contradiction with admitted evidence must be visible and cannot count as genuine revised knowledge. A successful stipulated decoder test only demonstrates its specified dependency. For causal claims about a candidate require sham and irrelevant-variable interventions, restoration, paired contexts, collateral-state checks, and independently adjudicated held-out behavior. A no-acquisition baseline, matched full-transcript direct predictor and generic system identifier are required; they may equal or beat an explicit self-model. Report representation use, performance and mechanism attribution separately.

### C. Relational continuity (RSR-P6/P7/P8, N6–N7)

Define finite synthetic transition fixtures, using state (origin,current) when origin is a declared target. The origin component is evaluator ground truth, not candidate-visible identity. A query/response transcript and declared model class are the input; transitions preserve origin unless an explicitly different target is declared.

- C01: initial {A,B}; erase maps both to C, returns 0; only constant inspect at C thereafter. Current target {C}; historical target {A,B}; no finite historical-identification guarantee. Inspect at A/B is INAPPLICABLE.
- C02: three initial A,B,E. q1 gives 1 at A, 0 at B/E; q2 gives 1 at B, 0 at A/E; either action maps all to C, constant stay thereafter. Initial-role pairs are separable in resettable trials; no sure identification in one nonresettable trial. Current role is known after either.
- C03: add read-only probe with three distinct outputs at initial states; historical identification guaranteed in one query. Compare to C02 with all other declared relations held fixed.
- C04: fixed frame, hidden transition identity or swap on A/B. If transition known identity, possible origin/current pairs {(A,A),(B,B)}; known swap gives {(A,B),(B,A)}. Marginals agree but equality predicate differs. Unknown transition gives union; observing final A alone leaves {(A,A),(B,A)}, still ambiguous continuity.
- C05: two paths from carrier {A,B} back to identical observed carrier; one identity, one swap. Distinguish declared role correspondence with a separating target; unordered endpoint signature insufficient. Pure relabeling of all data is a distinct control.
- C06: possible transitions with same observed output but distinct successors; oracle must retain both. Use initial {A}, action q with triples (A,0,B),(A,0,C); belief {B,C}. Add action r defined only at B; inadmissible on {B,C} even though it is applicable in one possible world.
- C07: unexpected typed response yielding empty successor, INCOMPATIBLE, not goal.

Reference for belief updates: enumerate all paths for each bounded transcript independently of candidate's one-step set update. For sure finite reachability, use explicit belief-game enumeration and an independently constructed bounded-depth tree checker; verify goal at depth zero, witness actions and every possible successor. On declared finite state carrier size n, a complete fixed point over nonempty beliefs has at most 2^n-1 states; use exact rank and obstruction certificate instead of equating timeout with impossibility. Model closure and all applicability rules must be explicit. All fixtures are finite; no probabilistic or real-world identity inference.

### M. Memory and epistemic revision (RSR-P9–P11, N8–N9)

- M01: six-state deterministic step graph from RSR-N8: a->c,b->d,c->x,d->y,x->x,y->y, k(y)=1, other k=0. Exact minimal partition {a,c,x}|{b}|{d}|{y}; word step,step separates a,b. Verify every pair, output homogeneity and transitions.
- M02: static role class {A,B}; L active {e1}, L' active {e1,e2}, each active evidence record constrains role to A. Common authorized withdrawal of e1 leaves {A,B} in L and {A} in L'. Current-belief-only updater cannot be correct for both.
- M03: active {e1,e2} vs {e1,e3}, equal support count, withdraw e1 then e2. Second event accepted only in first; invalid or inapplicable (freeze exact reason), unchanged accepted ledger with rejection receipt in other. Re-admission after withdrawal is distinct from duplicate admission.
- M04: expand output signature to include origin or evidence record IDs; or expand events to include withdrawals while keeping prior transition definitions. Exact equivalence can only refine within fixed domain. Demonstrate previously merged M02 states separate. Do not require arbitrary refinements to be stable.
- M05: status control: distinguish incompatible evidence, inapplicable and invalid event under a frozen terminal-status contract. Compare with explicitly specified nonterminal rejection contract; these are different state machines.
- M06: all-continuation equivalent states a,c,x of M01 are a positive compression control; adding provenance-sensitive output can split them. Never treat toy compression as authorization to discard actual required records.

Reference for exact minimal memory: candidate may use partition refinement; independently verify by iterative distinguishable-pair marking (initial unequal outputs; mark pairs whose same-event successors are marked, then take complement), or enumerate all words through N-p for small explicit domains. Check every pair and replay separating word certificates. A stable partition alone is not proof of minimality. For M02/M03 independently replay the admitted event sequence and recompute active constraints; no use of cached target as evidence. Confirm retention of provenance/history required by F2/F4; compression of toy representations does not authorize actual deletion.

## 5. Candidate and evaluator separation

Three prospective roles:
1. Specification/fixture author declares exact finite model, task contract, input validation and expected analytical properties without using candidate outputs as expected answers.
2. Candidate author implements only the allowed interface and chosen method; compare simpler matched alternatives.
3. Independent evaluator author constructs reference(s) from the reviewed specification with separate code, no copying candidate implementation, and controls exact execution/adjudication under owner-approved protocol. Same-context critique is not independent review; different model names alone do not guarantee independence.

For public analytical fixtures, expected properties and examples are intentionally published. They can detect defects but cannot establish out-of-sample learning. A future private evaluation manifest must be independently generated after candidate revision is frozen, using predeclared generator/split rules, accessible to the trusted evaluator only until adjudication. Use held-out combinations of role permutations, detector families, state machines and evidence histories, not only relabeled duplicates of known answers. A generator may be public while concrete holdout seed and answer file are sealed; record their immutable commitments before evaluation. Disclose leakage risks and whether isolation was actually achieved. This document provides no private holdout, source code, environment, or oracle. Public fixture counts are mathematical design counts, not execution receipts.

## 6. Acceptance and disposition proposal

For bounded exact reference claims, proposed mandatory criteria are zero mismatches against reviewed exact independent oracle over the final frozen mandatory domain; zero unsupported singleton assertions; exact allowed-action/status distinctions; exact transport of target sets; exact rank/obstruction and memory equivalence for applicable small cases; valid replay of all supplied certificates. These are proposed thresholds for exact synthetic semantics, not a claim of expected learned-model performance. Explicit abstention is correct where the oracle is underdetermined and incorrect where the requested exact set is recoverable but omitted. No coverage metric may hide wrong assertions.

Report separate results for each package, public regression vs private holdout, functional attribution vs direct decoder, and resources/cost. Do not require improvement over a simpler baseline to claim narrow semantic correctness. To claim a meaningful comparative benefit, preregister a separate quantitative estimand, matched budget and decision threshold before data collection; currently OPEN. Do not label an exact toy algorithm as learned self-recognition. RSR-D remains OUT_OF_SCOPE, not passed or refuted. Unknown oracle, missing exact source, failed host validation, unapproved execution or unavailable evidence is BLOCKED; mismatch in a valid executed check is RED within scope; GREEN_QUALIFIED requires reviewed pins, independent evidence and authorized adjudication under F4. No current scientific verdict.

Resource proposal: tiny finite CPU-only models, no downloads, no GPU or VPS required by this design. Actual memory/time budgets, test schedule, environment, exact sources, fixture generator, independent oracle, holdout custody, isolation and repeat/abort policy must be reviewed and frozen before execution. Do not borrow L1 or LAB-0 authorization, host screening, single-use authority or evidence receipts for RSR.

## 7. Independent analytical review request

Review the exact corpus in section 2 and this protocol proposal (pin its resulting commit before review). Return a finding list with ID, exact revision/path and proposition, severity (blocking / scope / editorial / no issue), explicit counterexample or reasoning, proposed repair and evidence ceiling. Specifically challenge:
- R1: P1/P2 identifiability and query bounds, hidden target/role leakage, distinction between target and mechanism identification.
- R2: P4/P5 quotient sufficiency, minimum cardinality, uncertainty and joint vs marginal evidence; whether functional-use test merely restates stipulated decoder behavior.
- R3: P6/P7 belief update, applicability, finite termination and destructive probes; P8 joint continuity and loop transport. Check history augmentation and finite branching assumptions.
- R4: P9/P10 stability, uniqueness, bound, N8 partition, N9 withdrawal status, P11 fixed-domain monotonicity. Assess mismatch between dynamic prediction and recoverable historical provenance.
- R5: fixture semantics/counts, oracle independence, leakage, public vs holdout evidence, matched baselines, acceptance/disposition, protection of canonical gate.
- R6: challenge novelty, anthropomorphism, any implication to subjective awareness, any implied transfer of Hopf/quantum mathematics, and whether simpler established algorithms suffice.

Require adverse examples rather than mere agreement. Separate mathematical objections from protocol/design objections and literature novelty objections. A reviewer may find the entire operational project reducible to standard methods; preserve that finding and test its consequences. Do not equate review completion to experimental qualification. Review of prior records may justify corrections preserving earlier versions and revisiting affected proposals.

## 8. Scope, sequence and handoff

Recommended next isolated work: obtain independent analytical review and reconcile findings; then specify a fully enumerated fixture schema and exact manifest; prepare independent source/evaluator and a protocol freeze only after owner authorizes that scope. Actual execution requires distinct explicit authorization. No speculative issue, PR, gate or milestone created. Main, L1, existing LAB-0, other repositories and prior RSR records remain unchanged.

Same-context adversarial review: checked acquisition counts, duplicate presentations, novel-map count, role/ambiguity controls, destructive query and historical target, six-state partition, evidence-withdrawal applicability, independent oracle separation, held-out leakage and no phenomenological inference. These are design checks, not execution or independent verification. No code, tests, models, infrastructure or host changes performed.
