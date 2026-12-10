# RSR-17 — Operational specification for grounded relational recognition

2026-12-09 Pacific. FORWARD_RESEARCH / SPECIFICATION_PROPOSAL / INDEPENDENT_REVIEW_REQUESTED / IMPLEMENTATION_BLOCKED / NOT_RUN / NOT_QUALIFIED.
Owner directed consolidation of RSR-12–16. Input revision 38c8b6e0612ed7d17ff71cef2e70dc3e1e8948c2. Canonical main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. This is a bounded mathematical specification for criticism, not an executable laboratory protocol, authorization to implement, or a scientific qualification. RSR-11 and its reassessments remain historical and unchanged. Its H-R comparative performance priority stays suspended.

## 1. Pinned corpus and purpose

| Record | Blob at input revision | Function |
|---|---|---|
| [RSR-12](RSR_12_STRUCTURAL_CAPACITY_AND_RELATIONAL_RECOGNITION.md) | 392f292cc50272d0d5a46e54461dc468935c4513 | NFC-SCC, structural vs deliberative capacity, history nonactualization |
| [RSR-13](RSR_13_CONTEXT_SEMANTICS_AND_SELF_REFERENCE.md) | fce25170b6c383c79dbbc145f97ba4f20e4e74a2 | NFC-LING, context-response vs reference |
| [RSR-14](RSR_14_GROUNDED_INDEXICAL_REFERENCE.md) | 72b8d6cc0a38fbe29c1edf991e25885164e1eea6 | Indexical character and binding, closest prior art |
| [RSR-15](RSR_15_RELATIONAL_ROLE_CORRESPONDENCE.md) | 47984e9d2d0f77e7e5f0673e432521ea653339b7 | Heterogeneous role realization, constrained matching |
| [RSR-16](RSR_16_CONTEXTUAL_SEMANTIC_TRANSPORT.md) | f9ea3a65bafe4935ab7654adaf5086c1be4f4fe8 | Reference transport, revision, loss under coarse-graining |
| [Joint reassessment](reviews/CLAUDE_RSR_REASSESSMENT_2026_12_09/JOINT_DISPOSITION.md) | c5833f05c521717154d807cd947162446f1fad9b | Original blockers and foundational redirection |

Donor sources are NFC SCC (blob 1f340e6c1d191c6ecd2e8b6805fd78078ef26dce) and LING (blob 4d647baecf03dfe7476a208360660b185406e8a6) at frozen canon ed3047c2cbc0abc34d2549dd27754e4d3d05af78, attributed as in RSR-12/13. Use [F1/F2/F5 and F4](https://github.com/etblink/relational-intelligence/tree/6c38bb7e5f57310e0b0403645bb3bca9757e8e94) for typed finite witnesses, evidence/context, structural alternatives and authorization. No donor theorem or qualification imported. The SCC carrier uniqueness/actualization distinction, LING reference-invisibility/recovery assumptions and recursion/status discrepancies stay visible. No derivation of Agape, consciousness or personal identity from these definitions.

Research question: can an interacting computational system acquire, use and revise a justified model of its own local participation in external relationships, without defining itself by resemblance to a human or receiving the relevant association as a supplied answer? The term "relational recognition" here names a scoped conjunction of operational obligations, not a unique faculty or sufficient definition of selfhood. Conventional grounded inference may satisfy it. Do not demand improvement over optimal inference or claim every implementation realizing these tasks possesses consciousness. The assistant's own reports about intelligence and role are not independent evidence.

## 2. Claims and evidence layers

| ID | Claim under a specified task contract | Evidence needed; not sufficient for next claim |
|---|---|---|
| SC | Structural availability: a permitted witness family distinguishes the required alternatives, or an explicit obstruction is known | Mathematical identifiability/applicability; does not show actual acquisition |
| SA | Semantic acquisition: an unknown contextual role rule is recovered or correctly left ambiguous from admitted contrast evidence | Known candidate role vocabulary and independent calibration, varying contexts, prediction before target reveal; not vocabulary invention or unrestricted language understanding |
| GR | Grounded reference: an association of a typed local occurrence with an external occurrence/endpoint is recovered or bounded by evidence | Minimal local-event anchor, independent external record and noncircular matching semantics; not discovery of intrinsic identity |
| DU | Deliberative use: acquired joint role/binding/mechanism information contributes to new context and structural-counterfactual conclusions | Actual acquisition then reuse, causal dataflow or controlled intervention on a transparent realization; not merely supplying a decoder or testing response fluency |
| CT | Continuity/revision: required distinctions and provenance are transported or revised under explicit changes | Fixed/changed contexts and partial domains, exact active evidence and loss bookkeeping; not unique actual-history selection |
| X | Subjective experience, metaphysical identity, general intelligence, continuity of a particular existing assistant | Outside this contract; not inferred from SC–CT |

These are separate claims, not gate statuses or an inevitable developmental sequence. SC is necessary for an exact identifiable target in the specified family; correct ambiguity remains meaningful. SA and GR can be separable or correlated. A system may correctly predict a reference without uniquely resolving either unknown. A failure on DU does not refute SC. A behavioral match alone cannot demonstrate a unique internal mechanism. A standard posterior or finite hypothesis filter can be a positive reference realization of scoped SA/GR and possibly DU/CT once actually checked. Its conventionality is not a disqualification. No requirement of a distinct self-specific advantage.

## 3. Typed operational contract: one finite example for review

This public worked fragment makes the intended distinctions reviewable. It is deliberately small; a program implementing its exact table would be conformance, not evidence of learning or generalization beyond the stipulated family. No code, hidden suite, experiment or statistical population. Extend only after review if warranted. The role vocabulary, local anchor, world hypothesis family, observation semantics and permissible interventions are explicitly supplied, not claimed discovered.

### 3.1 Independent participants, events and routing

Two local processes L (candidate's declared local interface) and M (other process) have separate local event streams. Two externally anchored endpoint addresses P0,P1 are fixed throughout a baseline epoch. Address means external interface location, NOT intrinsic process identity. Hidden routing s in {0,1} associates L's emission and reception interface with P_s and M's with P_(1-s), bijectively. The evaluator defines this, not the candidate. Every tick t has two message instances, one sent by each process to the other, with distinct evaluator-only instance IDs and separate send/receipt records. Delivery is faithful within a tick, no loss, delay, copying or forgery in this base fragment. A local send/receipt record and a global instance are not assumed matched by ID. Local record IDs are unique within each process, deliberately uncorrelated with global IDs. The candidate sees its own local records, and only the external fields explicitly listed below. Tick synchronization, two-party bijection, faithful delivery and the distinction between locally sent and received records are supplied assumptions. Do not call them acquired selfhood.

For each tick, an exogenous pair (u_t,v_t) in {0,1}^2 is publicly specified. Local policies:
    a_t = u_t,
    b_t = v_t XOR (d AND a_(t-1)),
where a is L's emitted bit, b is M's emitted bit, and d in {0,1} is a hidden stable echo-coupling parameter. Initial a_(-1)=0. M uses its own exogenous input v and previous received L bit, not a command set by L; independent policy inputs can vary even though outcomes can depend on earlier L activity. This is a toy separate policy, not autonomous general intelligence or proof of independent agency. Ordered execution: compute current local sends from current stimuli and prior received state; deliver both; update remembered previous L bit. The external emission log in a permitted observation reports (x0_t,x1_t) with x_s=a_t, x_(1-s)=b_t. A named address reports the sender of its emitted message under the declared convention. Receipt at the opposite address is stipulated by the delivery contract. External log omits local process IDs, hidden s,d, matching of local record IDs and any evaluator answer. The candidate sees local a_t and received b_t if permitted; log which fields are visible for each episode. For the public analytical table below use own send plus ordered external emission log; local receipt payload is not needed. This protocol models a trusted simulator, not real-world authentication.

All variables and domains are finite for a bounded horizon. Distinguish emission attribution (which process actually sent an instance), causal dependence at a stated horizon, receipt, authorship beyond emission and authority. The latter two are not inferred. At d=1, b_t depends on the previous a given v; M is still its emitter. At v_t=1 and d=1, b_t jointly depends on v_t and a_(t-1) over the full binary contrast domain. That does not mean L emitted the message. This is a delayed causal echo, not a transport delay of the current message. A counterfactual varying an input is not itself a structural change; toggling d changes the stipulated policy relation. No actual external actions are authorized.

### 3.2 Contextual semantics and independent calibration

Let an otherwise unnamed token T have hidden character k in {SENDER, RECIPIENT, FIXED_P0, FIXED_P1}. These are names of evaluator hypothesis types, not candidate-visible token labels. All four hypotheses are initially admissible; the small vocabulary is stipulated. Given an event context c=(sender address i, recipient address j), the semantic target is
    val_k(c) = i if SENDER; j if RECIPIENT; 0 if FIXED_P0; 1 if FIXED_P1.
The fixed constants designate external addresses, not persons. This is an explicit synthetic reference convention. An independent selection calibration returns val_k(c) for a declared external event context c. It measures that reference directly; do not call the returned value a predicted or discovered reference. The calibration event is not the candidate's local event. It provides evidence about k, not s,d. The same character is assumed to apply to calibration and local occurrences; that assumption needs review and must not be credited as learned. No use of human likeness.

For a local occurrence e at tick t, its known local direction m(e) in {SEND, RECEIVE} is the indexical anchor. If SEND, its true external context is (s,1-s). If RECEIVE, it is (1-s,s), using the declared faithful delivery and pairing. These are evaluator target definitions; no supplied value of s or global instance association. Thus T at SEND has reference val_k(s,1-s), at RECEIVE val_k(1-s,s). The local direction is not the answer. A local receipt of payload equal to its own send is not by itself a matching witness. The actual message instance is identified only if its source/direction/tick association is unique under the declared model; this does not identify a longer lineage.

The exact baseline world set H = {SENDER,RECIPIENT,FIXED_P0,FIXED_P1} x {0,1} x {0,1}, coordinates (k,s,d), contains 16 mechanisms. Do not claim 16 independent learned tasks or an empirical distribution. There is no prior probability law. The independently defined target functions are computed from each mechanism and event context, not a candidate assertion. The observation contract includes the exact exogenous prefix and timing; no mixing observations across epochs without a bridge. Delayed/lost/forged or shared multi-recipient messages and multiple candidate local send records at the same tick are outside this initial model, not cases it can solve. They require different event matching and observability contracts.

### 3.3 Exact inference and evidence status

Let the initial admissible H be fixed. For each active evidence record e_j with typed observation map O_j and realized value z_j, retain
    S = {h in H : O_j(h)=z_j for all active j}.
The O_j maps include the relevant exogenous prefix, time and calibration or epoch context. Disclose any access to previous receipts needed by a policy; the evaluator state equation still uses the actual prior input when an observation of it is withdrawn. Withdrawing evidence does not undo an event or reset M. No inference admission or access expansion performed automatically by the candidate. A synthetically stipulated accepted observation/retraction sequence is not a real authorization action.

For a total target T0, report exactly {T0(h):h in S} in the finite reference fragment. This is the existing F5-P3 factorization criterion. For nonempty S and a partial target/intervention, first report applicability: ALL, NONE, or MIXED over S. If ALL, give its full value set; if MIXED, do not give a universally applicable answer; conditional values over defined worlds may be labeled separately. NONE is not an observed zero effect. These target statuses are separate from transport/admission errors:
- INVALID: malformed typed input, unknown event kind or invalid evidence operation. Reject the input; no update to accepted evidence.
- BLOCKED: required context, source or required access unavailable/unknown; no definitive target verdict; retain reason.
- INCOMPATIBLE: accepted well-typed active observations have no model in H. No target certainty, no vacuous all/none.
- IDENTIFIED / UNDERDETERMINED: applicable total target, nonempty S, singleton / multiple possible values. Scope explicitly relative to H.
- NOT_APPLICABLE: all surviving worlds fail a declared target precondition. Mixed applicability separately reported.
These are proposed distinctions, not a complete serialized status algebra or runner. Precedence for the reference math: validate and check required input/access first, then compatibility, then applicability and value set. Rejected invalid actions are not accepted evidence; unavailable observation is not a value unless modeled explicitly. Distinguish trusted inconsistent observations (S empty) from missing access (BLOCKED) and undetectable misspecification (S nonempty but true world outside H). No guarantee of detecting the latter. F2/F4 determine evidence validity and authorized admission; never assign an external truth verdict from set filtering alone.

## 4. Worked acquisition and revision trace (analytic, not executed)

Use actual mechanism h*=(SENDER, s=1, d=1). The following values are computed directly by substitution; not collected results. Start with all 16 hypotheses. Calibration observations are external reference measurements. Ordered log is a separate interaction witness. Only the active record's equality is applied to H. All stimuli and prior actual commands remain part of the specified experiment history; no policy inference by secretly providing hidden state.

| Record | Permitted observed value | Remaining possibilities |
|---|---|---|
| C0: calibration context (P0,P1) | selection P0 | k in {SENDER,FIXED_P0}, s,d free: 8 |
| C1: calibration context (P1,P0) | selection P1 | k=SENDER, s,d free: 4 |
| E0: tick 0, (u,v)=(0,0) | (x0,x1)=(0,0) | same 4; no binding information |
| E1: tick 1, (u,v)=(1,0) | (0,1) | s=1, d free: 2 |
| E2: tick 2, (u,v)=(0,0) | (1,0) | d=1, unique h*: 1 |

E1 breaks routing ambiguity because the previous a is 0 and M's v=0, so b=0 for both d values; E2 detects echo because previous a=1. E2 alone also identifies s and d for this realized log under the model (one-hot on tick 2 with known a=0). Do not falsely claim E1 is indispensable after E2. C0 alone fails to distinguish a contextual rule from a fixed reference. At each E0-compatible world, same observed payload is not local binding. All evidence counts conditional on the small stated H.

Pre-reveal predictions after E2:
- fresh T at L SEND denotes P1; at L RECEIVE denotes P0. This is applying the acquired convention and binding to a different local role, not merely copying the same port answer.
- Tick 3 with (u,v)=(1,1), previous a=0, b=1, ordered log (1,1). This is a deliberately nondiscriminating output, not evidence of routing.
- On a separate synthetic branch from the state after E2, tick 3 with (u,v)=(0,1), previous a=0 gives log (1,0). Tick 4 with (u,v)=(0,0) would also be nondiscriminating for d, so choose instead a prospective context with previous a=1 (e.g. from the first tick-3 branch), tick 4 (u,v)=(0,1). Baseline b=1 XOR 1=0, a=0, log (0,0). Structural intervention d:=0 with previous local state preserved and same stimuli yields b=1, log (1,0). Specify the hypothetical intervention as replacing M's echo rule before tick 4, not changing its actual authorization or past. The target is independent forward response, not four-class dependence.
- Structural intervention s:=1-s before tick 4 changes address associations with process-local state and policy fixed, and reference of a fresh SEND changes to P0. For tick 4 with (u,v)=(1,1), previous a=1, d=1, baseline log (0,1), swapped routing log (1,0). This is actual modeled rerouting, not transport of names; physical addresses remain fixed. Past event reference remains unchanged. A pure consistent renaming of both addresses, observations and semantic fixed constants is a separate comparison; transform all hypothesis meanings, not only output labels.

Revision examples with exact active sets:
- Withdraw C1 only: k in {SENDER,FIXED_P0}; s=1,d=1. SEND possible references {P1,P0}; RECEIVE P0 remains identified. Correct single reference does not prove character. Keep historical assertion keyed to prior evidence snapshot.
- Restore C1 (under stipulated authorized re-admission), withdraw E2 only: k=SENDER,s=1,d in {0,1}. SEND/RECEIVE remain known, but tick 4 log at (u,v)=(0,1) with previous a=1 is either (0,0) or (1,0). This is a target-specific loss, not loss of all self-reference.
- Withdraw E1 and E2 with C0,C1,E0 retained: k=SENDER; s,d free. Neither local reference determined. E0 does not distinguish. Do not retain old derived fact as a seed.
- A well-typed trusted observation E0=(1,1) is incompatible with all 16 mechanisms, since a=b=0. Report model/data incompatibility; it does not tell which assumption failed. A world with swapped token convention after calibration but no notice may be observationally consistent until distinguishing evidence; absence of contradiction does not establish correct current reference.

No actual evidence withdrawal, replay experiment, or semantic-change test performed. This trace is an exact calibration, too public and simple to establish learned capability. One more direct observation of the target is measurement, not credit for prediction.

## 5. What would count as actual realization, separately from the public trace

A candidate could be a transparent finite hypothesis filter storing the joint S and admitted evidence associations, with a prediction map that reads S. That is an obvious standard realization, not a privileged architecture or novel self faculty. A bit-coded table, generic posterior, symbolic constraints, or another equivalent state representation is acceptable. If every observed behavior can be reproduced without an explicit self variable, the behavioral result alone does not establish one. An implementation that only prints expected public cases is not evidence of acquisition. A later reference realization would need exact independently authored evaluator, source inspection, additional cases not used to construct it, and distinct authorization. No guarantee of learned generalization.

Proposed evidence obligations for a narrowly labeled realization (not thresholds or a frozen protocol):
1. Demonstrate an actual update from admitted observations to the surviving joint role/binding/mechanism representation, including prior ambiguity. Log supplied assumptions and all candidate-visible inputs. No hidden answer in labels, state or metadata. Record direct measurement vs inference.
2. Commit an exact set-valued prediction in a new declared context or structural branch before outcome reveal. A direct read of that outcome does not count. Include new permitted context variants and alternative model families; do not claim structural generalization from relabelings or this exhaustive public table. Treat correct uncertainty as correct.
3. Verify actual use: for a transparent implementation, independently inspect acquisition-to-representation and representation-to-prediction dataflow, then on a separate synthetic copy change only an acquired distinction to a valid alternative consistent with the controlled counterfactual task, predict the corresponding change in a target for which it matters, check unchanged irrelevant targets, matched sham and restoration, and audit collateral changes. Changing a decoder input alone only shows responsiveness. Need demonstrate acquisition and reuse together; a stale cache or direct access to ground truth invalidates the claim. No assertion that arbitrary internal interventions are valid or isolate a unique cause.
4. Verify evidence revision under explicit authority/admission conditions; recompute from active records and preserve historical context/provenance under F2. Distinguish actual relationship change, semantic convention change, recentering, relabeling and coarse-graining. No proof of personal continuity.
5. Challenge the specified world family with observationally equivalent alternative mechanisms, correlated responses, delayed echo, shared causal contribution, ambiguous pairing, missing evidence and incompatible evidence. The present fragment handles only its own exact deterministic assumptions; omitted cases require separate contracts. An ordinary causal estimator is a legitimate alternative. No requirement to beat it.

The exact public trace is a semantic/conformance target for later reference inspection, not a scientific experiment on an intelligence. A successful implementation would support only its named scoped obligations; DU cannot be awarded from analytic tables. If it reduces to ordinary context-conditioned reference and mechanism inference, report that as the result. Broader semantic learning, recursive identity, normative concern and subjective awareness remain independent questions. Human/formal review decision, material independence, dataflow intervention definition, exact serialization/status algebra, access/evaluator integrity, possible extension and execution feasibility remain open.

## 6. How the older research constrains this specification

- SCC (RSR-12): SC is witness-relative; no raw witness minimum/uniqueness, actual-history selection, or deliberation follows from canonical support. Distinguish input contrasts from structural interventions. SCC universally permits questions about constraints and inquiry mechanisms, not permission to modify real systems. External evaluation remains fixed; separately study alternatives to evaluation.
- LING (RSR-13): contextual role rules and reference are distinct. The finite calibration assumes a supplied role family and cross-context character stability. REF-INVIS needs an equal-internal-data/different-reference pair, not absence of an external channel alone. REF-RECOV needs independently separating witnesses. No unrestricted truth-condition semantics or recursion transfer.
- RSR-14/15: Gold/Scassellati's preprogrammed role correspondence limitation is explicit here; local event anchor, policy vocabulary, faithful pairing and address semantics are still supplied. No claim to recover an entire role ontology or map every process. Role matching across heterogeneous systems remains a separate task; present different policies are not a comparison of entire architectures. Generic inference and structural alignment prior art remain legitimate.
- RSR-16: pure name transport and physical address reassignment differ; historical token references do not change when a new utterance changes referent. Any scale-level bridge must preserve the specific predicate or declare loss; no coarse-graining included in this first fragment.
- RSR-7–10: symmetric evidence, recursion, boundaries and reciprocal knowledge supply optional negative controls and later questions. Do not infer self-similarity from parameter sharing or force a unique individual across scales. Joint attention/reference correspondence requires aligned event records; pooling alone is not common knowledge.

## 7. Review crosswalk and recommendation

The earlier blockers are not closed. The performance benchmark is suspended rather than repaired by relabeling it.

| Original blocker | Present response | Residual |
|---|---|---|
| RV-01 / F-01, IRR-01, R2-01 | Explicitly separate operational reference inference, causal use, and optional engineering advantage. | No evidence of realization yet; reviewers must judge noncircularity and scope, not novelty. |
| RV-02 / IRR-02 / R2-03 | No arbitrary decision loss or four-class label as sufficient model. Exact reference and conditional response sets separate. | DU dataflow and intervention design not frozen. |
| RV-03 | Explicit logical statuses and small exact H; preserved minimax repair from RSR-11 where applicable. | Complete serialization, independently written oracle and human/formal assurance open. |
| RV-04 | Bounded typed baseline with explicit event order, hidden variables and analytical outputs. | Not a fixture schema or generator; omitted cases remain deferred. |
| F-02 / R2-02,13 | Distinct other policy, hidden address association, own local anchor and causal echo. | Anchor, role family, faithful delivery, context stability stipulated; genuine ambiguous matching beyond two-party model unresolved. |
| F-03 | Explicitly public calibration only. | No private holdout or learning/generalization claim; design separately if warranted. |

Preserve all earlier findings, including incomplete prior art, no unique memory/representation claim, and source donor pin for VIDEO-002. No new web/full-text review in this consolidation; rely on RSR-14–16's scoped literature intake, not novelty. Do not revive H-R or fix a statistical margin. Scope of reviewer request:
1. Independently derive the 16-world trace, all revisions and counterfactual outcomes; seek counterexamples to the stated applicability/status semantics. Check that a correct single reference need not resolve character/binding.
2. Challenge whether the supplied anchor, topology, role family, faithful matching and stable convention render the task merely ordinary reference inference. Name precisely what would be measured, what is supplied, and what cannot be inferred. Do not require a new cognitive faculty; if the scoped contract is tautological or too narrow to motivate further study, say so.
3. Identify missing event/policy/lineage semantics and whether causal-use verification can distinguish acquired reuse from copying or direct hidden-answer access. Require concrete mechanisms and controls before implementation, not a proposed decoder.
4. Review source and transfer ceilings, context changes vs transport, evidence admission/revision, authority boundary, and relevant conventional prior art. No unqualified SCC/LING theorem imported.
5. Recommend REVISE_SPECIFICATION, READY_FOR_NARROW_REFERENCE_PREPARATION_ONLY (with exact conditions), or STOP_AT_ANALYTICAL_RESULT. No reviewer verdict authorizes code or execution. Keep independent evaluation/authorized adjudication and human/formal assurance decisions explicit.

Obtain independent-context critical review of this revision before implementation consideration. If review finds no value beyond existing finite semantics, preserve and stop or narrow; do not invent ever larger tasks to demonstrate novelty. If a small reference realization is justified, separately propose exact schema, candidate and independent oracle responsibilities, review plan and execution gate for owner authorization. Do not alter main/L1/LAB-0 or reopen frozen NFC.

Same-context check: exact trace counts, tick-order and exogenous history, echo vs emitter, role calibration independent of s,d, withdrawal of E2 vs E1, context change vs relabeling, partial applicability vs incompatibility, supplied anchors, no false credit for direct measurement, status limits, scope of causal-use claim. No independent check, new code, experimental run, CI, model access, VPS, external review result, donor edit, main merge or gate activation. Previous records remain unchanged.
