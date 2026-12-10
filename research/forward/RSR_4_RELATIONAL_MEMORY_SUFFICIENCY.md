# RSR-4 — Dynamic relational memory sufficiency and epistemic revision

2026-12-09 Pacific. FORWARD_RESEARCH / ANALYTICAL_PROPOSAL / NOT_RUN / NOT_QUALIFIED.
Parent: [RSR-3](RSR_3_RELATIONAL_CONTINUITY.md), [exact revision fe2bed34b020ddb1b5a1a2c6da0ff4ab7d0a21f1](https://github.com/etblink/relational-intelligence/commit/fe2bed34b020ddb1b5a1a2c6da0ff4ab7d0a21f1).
Canonical main baseline: 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. Owner authorized continuing isolated forward inquiry. This record does not activate a gate, change the canonical memory/retention contract, authorize experimental execution, model access, host changes, paid resources or CI.

## 1. Motivation and evidence limits

RSR-2 identifies minimal representations for a fixed family of predictions. RSR-3 shows that a current-state estimate can be correct yet lose historical continuity. A memory sufficient for today's questions may not be sufficient for tomorrow's interactions, evidence withdrawals or revised interpretations. Separate:

- Predictive sufficiency: recover declared future observations and task outcomes.
- Historical sufficiency: recover specified past distinctions and their joint lineage relations.
- Revision sufficiency: correctly update those conclusions when a specified evidence or context event changes their justification.

These are finite operational requirements, not a theory of phenomenal memory or personal identity. No requirement to retain all bytes follows. [F2](../../specifications/EPISTEMIC_SEMANTICS.md) and [F4](../../charter/GOVERNANCE.md) govern retention, authorized deletion, required record access, and admissible evidence. This note is related_to F1/F2/F5, not an amendment to their scope or an L1 prerequisite.

Prior-art intake, limited to publication abstracts and teaching summaries: Kaelbling, Littman and Cassandra, *Planning and acting in partially observable stochastic domains*, Artificial Intelligence 101 (1998), 99–134, [DOI 10.1016/S0004-3702(98)00023-X](https://doi.org/10.1016/S0004-3702(98)00023-X), [Brown technical report](https://cs.brown.edu/research/pubs/techreports/reports/CS-96-08.html); [MIT Underactuated Robotics, Planning Under Uncertainty](https://underactuated.csail.mit.edu/belief.html). A belief state is a sufficient statistic for the fixed probabilistic POMDP model; this is not a guarantee of recovery of old evidence, external provenance or revised model semantics. Our finite set-valued setting is different. The quotient below is classical deterministic finite-state minimization (future-output equivalence/partition refinement), applied to a declared RSR contract. No novelty in automata theory or probabilistic planning is claimed. A broader comparative literature review remains open.

## 2. RSR-P9 — Exact dynamic memory contract

Use a finite nonempty carrier B of admissible epistemic states; for RSR-3 this could be all nonempty beliefs over the finite augmented state X. If revision or provenance matters, B must include the relevant history/ledger variables, not just the current belief. It must be closed under the declared accepted transitions, or explicitly restricted to a transition-closed reachable domain. A finite B is a simplifying assumption; unbounded provenance cannot generally be represented by this finite construction.

Fix a finite typed event alphabet E. For each e in E, specify a partial deterministic update u_e:B -> B (partiality denotes inapplicability) and a finite set of rejection/status codes where relevant. The event may represent a query/response pair from RSR-3, a separately admitted evidence update, a modeled context change, or an authorized historical lookup; no event may create operational authority by inference. Define a total transition delta on B+ = B union D, where D contains separate absorbing error/status states for the declared distinction between invalid input, inapplicable event and incompatible evidence. In B, each accepted event maps to its exact updated state and each rejected event to its declared status state. These absorbing states describe terminal error in a single hypothetical trace, not a policy that a live system can never recover; recovery/retry must be modeled explicitly in an alternative contract. An event whose result is nonterminal (e.g. a rejected withdrawal that leaves the accepted ledger unchanged) can instead be modeled using a state carrying both unchanged ledger and rejection receipt. Do not silently change the declared status semantics.

Let k:B+ -> Z be the required immediate signature, including disjoint status tags for D and whatever declared role, joint-lineage, prediction, query-applicability and evidence outputs are required. For any finite word w of events, delta_w denotes successive application, with delta_empty=id. Define

    b equiv b' iff for every w in E*, k(delta_w(b)) = k(delta_w(b')).

This is an equivalence relation and is stable under every delta_e: if b equiv b', prepend e to each test suffix. The quotient therefore has a well-defined deterministic update [b] --e--> [delta_e(b)] and a well-defined decoder for k. It is sufficient for every declared finite continuation, by induction on word length.

A memory encoding m:B+ -> M is called dynamically sufficient if (i) k factors through m, and (ii) each delta_e factors in the sense that an update v_e on m(B+) satisfies v_e(m(b))=m(delta_e(b)). This exact commutation requirement means the representation after each event is the encoding of the updated reference state, not merely an output that happens to agree once. For a fixed m these two conditions hold iff its equality relation refines both the immediate output relation and is stable under delta_e for all e. Necessity is applying the respective decoders/updaters; sufficiency is defining them on each nonempty fiber using the common result.

**Minimality.** Every dynamically sufficient encoding refines equiv: induction shows identical encodings remain identical under all words, and hence have identical required outputs. Conversely the equiv quotient is dynamically sufficient. It has the minimum number of distinct realized memory values among encodings with the above exact contract, unique up to bijection at minimum cardinality. This does not imply every finer encoding is dynamically sufficient: arbitrary refinements may not be stable under updates. Nor does it establish an optimal bit encoding, cost, learned implementation, or minimum memory outside the frozen domain and event set.

For RSR-3, query applicability and response possibility can be declared in k or encoded in distinct transition status outcomes; preserving all finite event-trace outputs then preserves those distinctions and the target singleton predicate. In that case winning-set rank of RSR-P7 is constant on quotient classes, by induction on rank using equal admissibility and corresponding nonempty successors for each response. Only the relevant query events participate in the RSR-P7 game; arbitrary revision events are not actions the candidate is permitted to choose. Do not infer a policy if these extra conditions are absent.

## 3. RSR-P10 — Finite refinement and distinguishing certificates

Let P_0 be the partition of B+ into fibers of k. Inductively define P_(i+1) by keeping two states together iff they are in the same P_i block and all their one-event successors are in the same P_i block respectively.

Induction gives: two states are in the same P_i block iff their output signatures agree after every word of length at most i. Base i=0 is immediate output; step uses the empty word and first event plus suffix. Each strict refinement increases the number of blocks by at least one. For N=|B+| and p=|P_0|, there are at most N-p strict refinements; once a step is unchanged, the partition is stable and the quotient is exactly equiv. Thus if two states are inequivalent, some word of length at most N-p distinguishes them. This bound applies to this finite explicit model, not to the efficiency of generating B, all evidence histories, or the transition relation.

A split certificate can be built recursively: at depth zero show unequal k; at a later first split, record a distinguishing event e and a successor pair separated at the previous depth, prepend e to the successor certificate. An independent verifier can replay the word on both states and compare their declared outputs. A stable partition certificate needs separate coverage of all states/events and output homogeneity and transition stability; a stable partition alone need not be coarsest. The refinement construction or independently checked cross-block distinguishing words establishes coarseness. These are design-level algorithms and proof sketches, not executed code.

## 4. RSR-N8 — Identical present and one-step predictions can conceal different futures

Consider six states a,b,c,d,x,y. One accepted event step maps a->c, b->d, c->x, d->y, x->x, y->y. All states have k=0 except y with k=1. No other events or hidden error cases. The states a,b have equal immediate output and equal output after one step; after step,step their outputs are 0 and 1. A memory that identifies a and b merely because their present and one-step predictions match loses a distinction necessary for subsequent interaction.

Manual partition refinement:
- P0 = {a,b,c,d,x} | {y}.
- P1 = {a,b,c,x} | {d} | {y}.
- P2 = {a,c,x} | {b} | {d} | {y}.
- P3 = P2 (stable).

The minimal quotient has four classes. The length-two word is a witness distinguishing a from b. The states a,c,x genuinely have identical outputs for every finite continuation in this domain. They need not be physically identical or have the same provenance; adding a history/provenance output can distinguish them. This illustrates why short-horizon success is not an all-continuation guarantee.

## 5. RSR-N9 — Identical self-knowledge can conceal different justifications

Finite static role class H={A,B}, no physical transition. Two independent record identities e1 and e2 both constrain the role to A when admitted (identity does not itself establish empirical independence). In snapshot L, only e1 is active. In snapshot L', both e1 and e2 are active. Both have the exact current belief {A}; no current prediction under this static role model distinguishes them. Suppose an externally adjudicated event withdraw(e1) is valid in both snapshots. No other active records constrain the role.

| Snapshot | Current belief | Accepted active support | After withdraw(e1) |
|---|---|---|---|
| L | {A} | e1 | {A,B} |
| L' | {A} | e1,e2 | {A} |

The event and pre-event belief are identical, but the correct post-event beliefs differ. Hence no deterministic updater using only current belief and the event can be correct on both. Merely recording support counts is not a general repair: compare active sets {e1,e2} and {e1,e3}, all constrain A, followed by withdraw(e1) then withdraw(e2). The second event is applicable only in the first history. Even equal counts and equal initial beliefs can obscure applicability and provenance. If the second event is not accepted, retain the unchanged ledger and a rejection receipt as required by the chosen contract.

This is a direct finite instance of F2's provenance/withdrawal obligations, not a new evidence logic. It also explains why a belief state sufficient for forward prediction under a fixed model cannot automatically be treated as sufficient for reinterpretation of previously admitted evidence. A self-model may need recoverable evidence associations even when the present answer is certain.

Possible repair: retain the independently admitted record-to-constraint mapping and active flags (plus required history, scope and provenance per F2), reconstruct the version space by intersecting all current active constraints in the static toy domain. This intersection rule does not handle general stateful historical revisions, causal transitions, dependency adjudication or model replacement. For those, replay from appropriate authorized checkpoints or derive a separately verified sufficient state. A pointer without recoverable pinned content is not sufficient.

## 6. RSR-P11 — Widening a contract can only refine exact equivalence (fixed transitions)

For fixed B+, E and delta, let k_2=(k_1,k_extra). If b equiv_(k2) b', all continuation outputs for k_1 agree, so b equiv_(k1) b'. Adding required immediate outputs can split but never merge the old equivalence classes. Similarly adding permitted events without changing old transition semantics can only refine equivalence when the state carrier and output signatures stay fixed. New semantics, changed state carrier, event deletion or authorized retention changes require separate comparison; do not claim monotonicity under arbitrary changes.

A representation proved sufficient for one contract may fail for a widened one. Example N9 adds a withdrawal event to otherwise fixed role prediction; the old output-equivalent snapshots split. The minimum number of realized classes may increase. Therefore a narrow minimal predictive memory is not a universally safe epistemic retention policy. Future unknown inquiries cannot be assumed covered. Keep original required evidence recoverable subject to F2/F4 and lawful retention; no requirement to preserve everything, no promise to reconstruct lawfully deleted material, no authorization of deletion by a minimization result.

## 7. Proposed RSR-4 reference design and next boundary

Prepare an integrated review-only protocol linking RSR-A (active identification), RSR-B (functional use), RSR-C (continuity), and RSR-4 (dynamic memory and revision). Candidate options for later comparison: full-history replay oracle; exact augmented belief/ledger reference; quotient representation with independently replayable split certificates; deliberately lossy one-step/current-only baselines. Do not assume a neural network, dedicated infrastructure, or that the quotient architecture wins on practical cost.

Proposed mandatory controls: N8 length-two separator; N9 common withdrawal with divergent outcome; differing admissibility; consistent renaming with transported events/targets; distinct terminal status codes; widened output/event contract; joint lineage collapse; empty belief/incompatible response; destructive query and matched read-only query; two output-identical states that really are equivalent within the declared domain. Compare identical information budgets and fixed external evaluator. Include correctness of memory updates, certificate replay, target sets and status distinctions; report class count and actual computational cost separately. Predeclare exact domain, fixtures, output contracts, history scope, oracle independence, holdouts, metrics and thresholds before execution. Neither the candidate nor this memorandum can self-certify results.

Next recommended boundary: an integrated RSR-A/B/C/4 protocol and independent analytical-review request pinned to RSR-0 through RSR-4, with explicit evidence ceilings. Do not add to canonical gate queue or execute it without separate authority. Subjective self-awareness remains RSR-D, outside the operational qualification of these tasks. No Hopf structure, physical persistence theorem or consciousness result is established.

Same-context adversarial pass: checked totalized status distinction, transition closure, stability of encoding fibers, minimum cardinality vs arbitrary refinement, finite stabilization bound, N8 hand partition, N9 shared-event admissibility and provenance, retention scope and fixed-transition monotonicity. No independent check, formal Lean proof, executable test or empirical qualification. No code, workflows, main, active L1 documents, issues or prior research records changed.
