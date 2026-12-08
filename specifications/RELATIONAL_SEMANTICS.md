# F1 — Relational semantics (draft)

Use a finite typed directed hypergraph G = (V,E,tau,a,p), where vertices and edge instances are finite sets; an edge e has a finite source set U_e and a target v_e; tau assigns vertex and edge types; a carries relevant attributes; p records provenance. Distinguish parallel edge instances. Ordered or multiplicity-sensitive premises require an explicit extension, not silent set conversion.

An admissible isomorphism phi consists of bijections on vertices and edges preserving incidence, types and relevant attributes, with an explicit corresponding transport of provenance. Labels used only as presentation identifiers may change. Semantic names, scope and evidence may not be discarded.

For input and output representations with specified actions rho_X and rho_Y, require F(rho_X(phi)x) = rho_Y(phi)F(x) whenever F is declared equivariant. Scalar invariant outputs use the trivial action. This is a requirement to prove or test, not a universal property of intelligence.

## Initial constructive target

For finite V and admitted positive rules U => v, define T(S) = S union {v : U subset S and (U => v) in E}. From a seed S0, iterate until stable. T is monotone and inflationary; at most |V|-|S0| strict expansions are possible. The result is the least T-fixed point containing S0. Unsupported cycles cannot seed themselves; zero-premise admitted rules can. This statement concerns finite positive rules, not arbitrary logic, defeasible reasoning or inconsistent contexts.

Prove equivariance of closure by induction on iterations under admissible relabeling. Define reference semantics and validate that rule and premise contexts match. Track derivation witnesses separately from truth status; multiple proofs and cyclic provenance require explicit representation.

Open: typed attributes, ordered premises, context transport, bounded input encoding, provenance witness format and treatment of infinite structures.
