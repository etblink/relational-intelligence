# F1 — Finite typed relational semantics (revision 0.4)

Status: L0 specification proposal, 2026-12-08; not GREEN_QUALIFIED. Work: [F1 #3](https://github.com/etblink/relational-intelligence/issues/3).
This is an architecture-independent bounded mathematical contract. It does not claim a universal model of intelligence or a new theorem in BFSS. [Foundations](../charter/FOUNDATIONS.md); [source inheritance](../knowledge_network/INHERITANCE.md).

## 1. Objects, context and admissibility

Fix type sets T_V,T_E, a context key c (including assumptions, scope and version), and an explicitly chosen schema. A finite record graph G consists of finite vertex and edge-instance sets V,E, vertex and edge type maps, incidence maps e -> (U_e,v_e) with U_e a subset of V and v_e in V, typed attributes and provenance for each record. Keep parallel edge instances distinct. A vertex may encode a scoped proposition, a resource or another typed object. Its semantic attributes, including context, are not arbitrary vertex identifiers.

Define the fact carrier V_f(c) subset V to contain exactly the vertices eligible as scoped fact tokens under the declared schema and context c. Eligibility is not acceptance or truth. A rule instance is an edge whose type is positive inference and whose premises and target belong to V_f(c). Supply a distinguished subset R of admitted rule instances, external to graph reachability. An ordinary citation, dependency, challenges or related_to edge is not automatically a rule. Supply an externally accepted seed set S0 subset V_f(c). Neither R nor S0 is certified by this graph algorithm. Rule admission requires an independent F2/F4 standard. Invalid references, types or context mismatches are rejected rather than silently dropped.

The initial fragment uses finite, unordered, set-valued premises, one target per rule, and a single context. Empty premises are allowed only for an admitted rule. Ordered premises, multiplicities, quantifiers, cross-context inference, defeasibility and negation are excluded. Disjoint contexts may be processed separately. Negative or conflicting evidence can be represented as separate scoped positive tokens only after F2 supplies their semantics. Non-reachability does not imply falsehood.

## 2. Admissible relabeling

An admissible isomorphism from (G,R,S0) to (G',R',S0') is a pair of bijections phi_V,phi_E preserving incidence, vertex/edge types, context, the predeclared semantic-attribute signature and provenance under a specified transport. Before a qualification, freeze the attribute fields, their types and transformations (including those invariant under relabeling), the identifier associations and admissible map domain; do not reclassify fields after failures. Closure equivariance itself uses only the explicit carrier, incidence, admission and seed preservation premises. In particular phi_V(V_f(c))=V'_f(c), phi_E(R)=R', phi_V(S0)=S0', phi_V(U_e)=U'_{phi_E(e)} and phi_V(v_e)=v'_{phi_E(e)}. Provenance references to vertices and edges must be transported consistently; immutable external artifact identities remain unchanged. Require the admissible transports to compose and have inverses on this domain. Pure presentation identifiers may change; source identities and meanings may not.

For graph-indexed inputs and outputs, write equivariance with these specified transports rather than assuming all graphs inhabit one fixed vector space. A scalar output with no transported identifiers may be invariant. Non-isomorphic graphs need not be distinguishable by a particular evaluator; see Section 5.

## 3. Positive closure and proof obligations

Define the inflationary synchronous operator T_R:P(V_f(c))->P(V_f(c)) on subsets S of the fact carrier:
```
T_R(S) = S union { v_e | e in R and U_e subset S }
S_(k+1) = T_R(S_k)
```
The operator is closed on the fact carrier because every admitted target lies in V_f(c). Fix n=|V_f(c)| and s=|S0|. The full record graph may also contain resources and other non-fact vertices, but they never enter this closure. Empty seeds, isolated vertices, parallel rules, self-loops, and admitted empty-premise rules are included.

**F1-P1 (least closed superset).** T_R is monotone by subset inclusion of enabled premise sets, and inflationary by the explicit union. Each nonstationary iteration adds at least one vertex, so at most n-s strict growth rounds occur. Equality at any round persists; S_(n-s) is fixed (if all n-s rounds grow, the result is V_f(c)). Any T_R-fixed subset Q of V_f(c) containing S0 contains each S_k by induction. Thus C_R(S0)=S_(n-s) is the least fixed set containing S0. In particular closure is extensive, monotone and idempotent for fixed R and context.

**F1-P2 (equivariance).** For any admissible relabeling, phi_V(T_R(S))=T_R'(phi_V(S)), since enabled premise inclusion is equivalent under a bijection and rule images have the matching targets. Induction on k gives phi_V(S_k)=S'_k and hence transport of the least closure.

**F1-P3 (derivation versus truth).** For each reached vertex define r(v)=min{k:v in S_k}; for unreached vertices leave r undefined. Seeds have rank zero. For a reached nonseed of rank k>=1, at least one rule targets it with all premises in S_(k-1), hence with defined ranks <k. Conversely a rule with all premises already reached at ranks <k yields its target by round k. Induction on rank yields a finite proof tree terminating in seeds or admitted empty-premise rules. Conversely induction on tree height shows every finite derivation reaches its root. This is derivability from admitted rules and seeds, not external truth or permission to act.

Unsupported cycles (including self-loops) cannot bootstrap themselves. A cycle with an independent seed or an admitted zero-premise entry can propagate. Cyclic incidence is allowed; it is not equivalent to circular justification.

## 4. Evidence witness output and symmetry

Return all reached vertices, their earliest ranks, seed markers, and, for each reached nonseed v, the set W(v) of all admitted edge instances e with target v, U_e subset C_R(S0), and r(u)<r(v) for every u in U_e. Rank comparisons are performed only after membership in the reached set is established; undefined ranks are never compared. This rank-decreasing witness graph is finite and acyclic when following premise dependencies. Every reached nonseed has at least one such witness by F1-P3. It preserves every rank-compatible justification, not all possible proof trees or all later redundant/cyclic derivations. A rule and seed remain linked to their original provenance. An empty premise edge is a terminal justification, not an unreferenced fact.

Keep the complete input record graph and its provenance available separately from this derived witness projection. An omitted rule is not thereby invalid or refuted. For example, with seed a and admitted a=>b, a=>c, c=>b, both b and c have rank 1. The later-enabled c=>b is a valid additional derivation but is not in W(b); its input record must remain accessible. The witness output is an earliest-rank derivation certificate, not complete provenance.

**F1-P4 (witness transport).** By F1-P2, ranks and seed markers are preserved under an admissible isomorphism. Each witness edge condition is a predicate on incidence, rank and admission preserved by the bijection; therefore the entire witness family transports equivariantly. Preserve parallel witnesses even if they have identical premise sets and targets. No arbitrary lexicographic tie-break is part of the semantics.

Negative control: take two distinct parallel rules with identical premises and target, and identical semantic attributes and provenance, distinguished only by edge IDs. The automorphism swapping these edge IDs fixes the rest. A function choosing exactly one of the two rules cannot be equivariant under this swap. Returning the whole witness family avoids this artificial identity choice; it does not prove provenance authenticity or minimal certificate uniqueness. If a later implementation compresses the witness family, define the retained equivalence and disclose any loss.

## 5. Observational semantics

Following the [SCC/continuity transfer note](../knowledge_network/SCC_CONTINUITY_TRANSFER.md), for a nonempty finite set B of admissible records and a finite family W of total typed tests w:B->Y_w, set b ~_W c iff all tests agree. This is an equivalence relation (including the empty-family case, where all records are equivalent). Do not identify observational equivalence with literal graph identity or isomorphism. State the purpose of the witness family.

For f:B->B' and W', the induced quotient map [b] -> [f(b)] is well-defined iff b ~_W c implies f(b) ~_W' f(c). This is exactly the representative-independence condition. Pullback membership w' o f in W for each w' is sufficient, not necessary. Once well-defined, the quotient map is injective iff f(b) ~_W' f(c) implies b ~_W c. Equivalence in both directions preserves and reflects every declared distinction; surjectivity onto the entire target quotient requires the additional condition that each target class has an image representative.

These statements are elementary finite semantics, not a quantum transfer theorem or a guarantee of learned deliberation. Structural SCC asks about the distinguishability and transport contract; F5 will separately investigate a candidate's ability to reason about these alternatives. Counterfactuals may reveal additional distinctions deliberately: the contract must say which direction of preservation is required rather than forbid new information universally.

## 6. Reference cases and expected outcomes (design only)

| Case | Seed and admitted rules | Required closure and witness behavior |
|---|---|---|
| Empty | none; no rules | empty |
| Empty premise | none; {}=>a | a at rank 1, empty-premise witness |
| Chain | a; a=>b, b=>c | a:0,b:1,c:2 |
| Joint premises | a; {a,b}=>c | a only |
| Joint enabled | a,b; {a,b}=>c | c:1 |
| Unseeded cycle | none; a=>b,b=>a | empty |
| Seeded cycle | a; a=>b,b=>a | a:0,b:1; seed has no required incoming proof |
| Parallel edges | a; two a=>b instances | b:1; both witnesses |
| Ordinary citation | a; non-rule a->b | a only |
| Context mismatch | admitted rule outside c | input rejected |
| Non-fact seed | seed is a resource outside V_f(c) | input rejected |
| Non-fact target | admitted a=>resource outside V_f(c) | input rejected |
| Non-fact premise | admitted {resource}=>a outside V_f(c) | input rejected |
| Unreachable alternative premise | a; a=>b, z=>b, z never reached | b:1, only a=>b in W(b); z has no rank |
| Later-enabled alternative | a; a=>b, a=>c, c=>b | b:1,c:1; W(b) contains a=>b only; c=>b retained in input |
| Empty fact carrier with resources | V nonempty, V_f empty, no seeds or admitted rules | empty closure, input resources preserved |

Additionally test arbitrary isomorphic relabelings; isolated vertices; non-rule edges; self-loops; stable ranks; idempotence; witness coverage and provenance binding. Observational controls include an input-hidden bit becoming visible after coordinate swap and an input distinction erased by projection. No tests executed here; these are expected outcomes for LAB-0/F5 preregistration.

## 7. Boundaries and handoff

- F2 must specify truth/evidence tokens, context compatibility, negative knowledge, provenance authenticity, and admissibility; F1 cannot silently solve them.
- F3 must specify finite encodings, numeric correctness, decoding, invalid input behavior and which outputs (closure, rank, witness graph) its contract actually preserves.
- F5 must specify admissible interventions, witness selection, causal identification and deliberative evaluation. Observer-relative signatures do not establish policy correctness or action authorization.
- LAB-0 must choose explicit finite size bounds, independent oracle and held-out controls before execution. Complexity, formal Lean proof, and exhaustive machine validation remain open for a separately authorized gate.
- No donor proof imported. IBI-17, QIT-DIST, QIT-WIT and RSKA inspire the relational, witness and invariance distinctions; their original evidence ceilings remain in [NET-0](../knowledge_network/INHERITANCE.md). This fragment needs no physics premise, neural substrate or quantum hardware.

L0 disposition proposed: freeze this bounded fragment as a candidate for L1 review, defer the excluded extensions explicitly, and do not advance the scientific gate before ratification and independent qualification as appropriate.

## Review history

Revision 0.3 addresses [F1-RV1](https://github.com/etblink/relational-intelligence/pull/16#pullrequestreview-6248273429): explicit fact carrier and domain, defined ranks before comparison, and separation of the derived witness projection from complete input provenance. Six additional reference cases preserve the negative and boundary findings. This is a correction of the proposed specification, not a new qualified theorem or experimental result.

Revision 0.4 clarifies the predeclared attribute/transport contract in response to [XR-04](../research/L0_EXTERNAL_REVIEW_DISPOSITION.md). Concrete schema/transport signature remains an L1 obligation, not a newly checked property.
