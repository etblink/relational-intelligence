# F2 — Epistemic semantics (draft)

A claim record includes identifier, proposition, context (assumptions, domain, version), status, evidence references, dependencies, scope and history. Support and refutation are independently recorded in a given context: e(p)=(s,r) in {0,1}^2. Interpret (0,0) as undetermined, (1,0) supported, (0,1) refuted, (1,1) conflicting. These bits report qualified evidence, not omniscient truth or confidence. The representation resembles four-valued evidence logic; no inference calculus is adopted by implication.

Conjectures, conditional results, failed methods, blocked obligations, and independent replications are distinct metadata, not interchangeable truth values. A failed proof attempt updates method history, not r(p). Conflicting claims are not collapsed across incompatible assumptions.

Proposed epistemic conservation: a declared semantic transport preserves the claim's context, evidence status and traceable provenance unless a documented evidence-producing operation justifies an update. A compression or neural encoding that cannot recover required metadata must report the loss. A model output alone is not qualification.

Open: evidence admissibility, context compatibility, inference rules, conflict handling, confidence and provenance representation. No claim of epistemic conservation for a learned system has been established.
