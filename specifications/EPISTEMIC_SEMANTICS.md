# F2 — Contextual epistemic semantics (revision 0.4)

Status: L0 specification proposal, 2026-12-08; not GREEN_QUALIFIED. Work: [F2 #4](https://github.com/etblink/relational-intelligence/issues/4).
Depends on the bounded contract in [F1](RELATIONAL_SEMANTICS.md). Motivated by PCR-COMP, PCR-CCP0, PCR-DEF, TFP-ORIENT, FCP-RULES and RSKA in the [source register](../knowledge_network/INHERITANCE.md); no donor proof or theological conclusion imported.

## 1. Distinct semantic layers

A proposition identifier p is an immutable reference to a versioned expression and interpretation, not merely its text. A context key c identifies a frozen domain, assumptions, interpretation, evidence standard and relevant version or temporal scope. A claim key q=(p,c) identifies a scoped proposition. Two identical strings in different contexts are not automatically the same claim. An explicitly qualified context bridge is required to transfer evidence; none is admitted in the initial fragment.

Distinguish:
- proposition and (possibly unknown) truth in its declared interpretation;
- observation/source artifact and its identity;
- candidate evidence assertion and its scope;
- adjudicated admission under a specified standard;
- derivability from admitted evidence and rules;
- workflow status, confidence, uncertainty and authorization.

None substitutes for another. Confidence is separate optional, method-qualified metadata, not encoded by evidence bits, number of witnesses or proof rank. A conjecture is not evidence for itself. A conditional proof supports only its conditional claim or scoped assumptions, not the unconditioned conclusion. A failed method, timeout, blocked gate or unavailable observation does not refute the target. An independently established counterexample to a universal claim may be evidence against it under the proper standard.

## 2. Immutable records and admitted snapshots

The initial model is a finite append-only sequence L of accepted administrative events and separately referenced immutable payload records, with immutable unique event IDs, strictly ordered sequence positions, an initially empty admission state (or explicitly pinned authorized initial state), and fixed policy identity. Replay uses the exact accepted prefix. This is a semantic design, not a security claim or a decision to build an event-sourced production system.

A candidate evidence record contains its immutable ID, exact claim key q, polarity (+ support or - refutation), evidence kind, source artifact identity (repository/commit/path/hash or equivalent immutable locator), relevant excerpt or location, declared assumptions and limitations, method and dependency references. An ID cannot be rebound to different payload bytes or a different semantic target. Different records may cite the same artifact; duplication does not confer independence. Missing source verification must be explicit, not treated as confirmation.

An admission decision names the evidence or rule ID, context, standard, authority source, adjudication rationale and evidence for admission. Use disjoint typed evidence/rule IDs. Each starts inactive unless included in the authorized initial state. ADMIT changes inactive to active (including re-admission); WITHDRAW changes active to inactive. Other administrative events do not change flags. Reject unknown targets, repeated event IDs, inconsistent sequence positions, wrong contexts or policy identities, and invalid flag transitions. Unauthorized purported events do not enter the accepted ledger. A new policy requires a separately identified context/policy and migration decision, not reinterpretation of old prefixes. The active projection consists of exactly the IDs active after replay. Only independently authorized adjudication can change the projection. Candidate assertions and worker reports do not by themselves become admissions. A withdrawn support record is not a new refutation record. Supersession changes only the specifically named scope; unaffected claims and earlier snapshots remain intact.

A usable snapshot must satisfy the external policy's dependency-validity condition for every active admission. If a withdrawal invalidates a downstream admission, the authorized revision must also withdraw it or independently justify a replacement; an intermediate invalid prefix is not a usable inference snapshot. Cached closure tokens and F1 certificates never automatically become seeds. If separately admitted, they obey the same dependency condition. Without that condition a stale downstream record can remain a seed even after recomputation. No automated dependency adjudication is established.

The admission policy is an external input: L0 does not establish general evidence authenticity, entailment, institutional authority or correct normative policy. A valid locator alone does not prove the claim. F4 must specify how adjudication authority and evidence are checked; a candidate model cannot certify its own records. Distinguish source revision freshness from truth freshness.

## 3. Signed evidence tokens and F1 interface

For a fixed finite set Q_c of claim keys in one context, define the fact carrier as V_f(c) = { (q,+),(q,-) : q in Q_c }. These are tokens of support/refutation, not object-language truth literals. Provenance records, source artifacts, decisions and ordinary relation edges are outside V_f. Include both token vertices even if neither is reached.

At a fixed snapshot t, let S_t be the set of signed tokens having at least one active admitted evidence record. Let R_t be the finite set of active admitted positive rules with premises and target in V_f(c). Rule admission includes a scoped rationale justifying that the signed-evidence inference is appropriate; no generic logical rule is inferred from the polarity labels. An empty-premise rule is an explicitly admitted source of support/refutation, not a spontaneous fact.

Compute C_t = C_(R_t)(S_t) using F1 least closure. Define:
- direct evidence signature d_t(q)=(1[(q,+) in S_t],1[(q,-) in S_t]);
- derived evidence signature e_t(q)=(1[(q,+) in C_t],1[(q,-) in C_t]).

The derived signature includes direct evidence. Both signatures are indexed by the context, snapshot and admission standard; do not silently mix them. The associated F1 witness projection and the complete underlying evidence/rule graph are retained. Reachability is conditional on the supplied admissions, not a claim that admissions were correct.

| Bits (s,r) | Meaning relative to the admitted snapshot |
|---|---|
| (0,0) | Undetermined — neither channel established |
| (1,0) | Supported only |
| (0,1) | Refuted only |
| (1,1) | Conflicting — both channels established |

"Refuted" here means admitted evidence against the claim, not proof of actual falsity in every interpretation. "Supported only" does not mean certainly true. "Undetermined" may reflect limited coverage, not equal probabilities. The four states encode availability of evidence, not a four-valued metaphysics, probability, or adoption of a full paraconsistent logic.

No automatic explosion: having both signs for q does not generate an unrelated signed token z unless the admitted rule structure or seeds derive it. A rule containing both signs could explicitly derive z if justified and admitted; the closure engine does not independently prevent that. Conflict handling, priority, defeat, probabilistic aggregation, classical negation and cross-context inference require later specifications. In the initial fragment a rule tests presence, never absence, of tokens. A negative evidence token is not negation-as-failure.

## 4. Snapshot mathematics and revision

**F2-P1 — monotonicity under admission extension.** Fix c, its policy/standard and V_f; compare valid snapshots. If S_a subset S_b and R_a subset R_b (same immutable rule instances), each synchronous stage for a is included in the corresponding stage for b, by induction. Thus C_a subset C_b and the evidence signatures are coordinatewise monotone in the information order (s,r) <= (s',r') iff s<=s' and r<=r'. This is not a truth or confidence ordering.

**F2-P2 — revision is not monotone inference.** A withdrawal can shrink S or R and hence C; recompute from the current admitted seed and rule sets, never use the prior closure as the new seed. If one of several direct support records is withdrawn, the seed remains while another admitted record supports it. If every justification is removed, the corresponding token may disappear without introducing the opposite sign. Historical snapshots and withdrawal reasons remain recoverable under the record-access contract in Section 5. A removed rule may break a whole derivation chain even if no direct evidence record changed.

The revision argument concerns the admitted sets after external validation, not automatic discovery of every invalid dependency. The monotonic result is only for inclusion of the admitted sets, not arbitrary append-only log growth, policy changes, contexts or projections. Negative knowledge means retaining scoped failed methods, refutations, invalid assumptions, unresolved questions and their reasons/reopen conditions as different record kinds. Reopening is a new adjudication or investigation event; it does not erase the earlier outcome. F1's closure never authorizes reopening or operational action by itself.

## 5. Epistemic conservation as a declared transport contract

Let X denote admissible snapshots with record identities, context, evidence and historical provenance. Let Y be a representation or encoding, E:X->Y an encoding, and K:X->Z the declared required epistemic projection. For the initial lossless-on-contract case, K retains claim/context/policy keys, snapshot identity, direct and derived bits, exact seed-to-active-evidence and rule-to-admission associations, required immutable payloads and source identities, active/withdrawn flags and scoped adjudication reasons, negative-knowledge records and reopen predicates, initial state and ordered accepted event history, and the F1 witness projection or exact reconstruction inputs. The versioned record-access contract must supply immutable referents sufficient to recover previous admissible snapshots and inspect required evidence. Required data may reside in an explicitly linked external store; if so its accessible pinned content is part of Y available to the decoder. A locator alone is insufficient: inaccessible referents violate an access precondition; a proven E collision with unequal K certifies loss. Changed referents cannot substitute.

**F2-P3 — recoverability condition.** A decoder D on E(X) with D(E(x))=K(x) exists iff E(x)=E(x') implies K(x)=K(x') for every admissible x,x'. Necessity follows by applying D. For sufficiency define D(y) as the common K-value of the nonempty fiber of y. This is a set-theoretic existence argument, not a computable decoder or a bound on storage or runtime.

For example, two snapshots each have supported-only p but differ in source identity or admission history. Encoding only e_t(p) maps them together and cannot recover the required provenance. A representation may preserve bits while losing required evidence distinctions. Such a projection may still be useful if declared narrower; it must not be labeled lossless epistemic conservation.

Separate transport of an unchanged snapshot from a deliberate evidence-producing or revising operation. The latter must specify the accepted event and resulting scoped change. Conservation does not freeze false beliefs: it preserves traceable evidence and revision history, while permitting justified correction. No result for learned weights has been established. An approximate encoding requires a separately specified metric, error contract and treatment of discrete identity/provenance loss under F3; exact required source identity is not satisfied by approximate similarity.

### Retention, garbage collection and authorized deletion

Owner clarification (2026-12-08): preservation of evidence does not entail a prohibition on garbage collection or deletion. The append-only ledger describes accepted semantic history under the stated initial contract, not an obligation to retain every physical copy, raw intermediate, cache or storage layout. Deduplication, lossless compaction, migration, and garbage collection are compatible with that contract when required identities, distinctions and recovery remain available.

Retention is scoped, purposeful and subject to authorization, privacy, safety, licensing and applicable deletion obligations. An authorized narrower retention contract may permit intentional loss, including removal of records when required. Distinguish such a revision from a lossless transport: record the changed scope and limits where lawful, and do not assert recovery of deleted content, substitute a tombstone for evidence, or retain prohibited copies merely to preserve an audit. Prior results that depended on now-unavailable evidence retain their historical status with a clearly marked current verification limitation; reassess any current claim that requires the missing evidence. Exact replay is conditional on the applicable retention contract. Mandatory deletion may supersede recovery guarantees without advance notice; record the changed guarantee as soon as lawful, without retaining prohibited copies. No deletion is authorized or executed by this clarification. F4 will specify authority and retention disposition; [F3](COMPILATION_SEMANTICS.md) formulates the transport criterion.

## 6. Reference cases (design only)

| Case | Required outcome |
|---|---|
| No admitted evidence | d=e=(0,0) for isolated q |
| One admitted support | d=e=(1,0) |
| Admitted refutation as well | d=e=(1,1); no arbitrary choice; independence credit assessed separately |
| Candidate refutation not adjudicated | no change in either signature |
| Same source duplicated | may record provenance, no claim of independent replication |
| Identical proposition in different contexts | distinct keys; no automatic transfer |
| Failed proof attempt | method record updated; no refutation bit by default |
| Two admitted support records, withdraw one | direct support remains |
| Withdraw sole seed in a chain | recompute; dependent conclusions lost if no other path |
| Withdraw sole admitted rule | target lost if no other derivation |
| Conflicting signs and isolated unrelated z | z remains undetermined |
| Derived support, no direct evidence | d=(0,0), e=(1,0) |
| Source revision unchanged but claim challenged | freshness identity alone does not decide truth |
| Bits-only compression of different provenance | recoverability fails for full K |
| Historical replay after correction | older snapshot unchanged, current admission may differ |
| ADMIT, WITHDRAW, ADMIT same ID | active, inactive, active in successive valid snapshots |
| Repeated event ID or invalid flag transition | reject attempted prefix |
| Unauthorized purported event | accepted state unchanged |
| Cached closure after sole seed withdrawn | cache not admitted as seed; conclusion lost if no alternative |
| Stale downstream admission | invalid until adjudicated under dependency-validity condition; replay alone cannot verify |
| Unavailable external provenance referent | access precondition unmet; no lossless claim |

Expected results only. No tests executed. Exact fixture payloads, oracle and coverage bounds are LAB-0/L1-L2 obligations.

## 7. Handoff and limits

F3 must distinguish compiling fixed-context positive closure from compiling admission, revision and provenance retention; a closure-only circuit is not a full epistemic system. F4 must define evidence standards, authorized transitions, independent evaluation, and retraction/reopen policy. F5 must distinguish changes to evidence, admitted inference rules, observation capacity and policy; each experiment declares the affected layer and preserves baseline histories.

Open for later gates: concrete serialization, independent evidence verification, precise admissible transition algebra, scoped supersession schema, conflict adjudication, confidence calibration, context bridges, security/concurrency/storage and general inference. No model choice, paid compute, experiment execution or donor modification authorized here. L0 disposition proposed: a reviewable finite semantics candidate, not independent qualification.

## Review history

Revision 0.3 addresses [F2-RV1](https://github.com/etblink/relational-intelligence/pull/17#pullrequestreview-6248448281): deterministic typed admission replay, external dependency-validity condition and cached-derivation separation, exact history and record-access requirements. Six further adversarial reference cases retained. No tests, independent review or formal qualification claimed.
