# Distributed relational persistence — exploratory inquiry
Date: 2026-12-21
Status: elementary derivation; not Lean-qualified, not novelty claim.

## Contract
Let X be a state space, E:X→Y retained observations, Q a family of questions (with possibly distinct codomains), and T a family of total state transformations. A question q factors through E on its image iff E(x)=E(x') implies q(x)=q(x'). Proof: necessity by substitution; sufficiency by defining the decoder on each nonempty fiber using its unique answer.

Define x~x' iff q(t(x))=q(t(x')) for every q∈Q,t∈T. The quotient X/~ is the coarsest exact representation sufficient for this query family: any sufficient E induces a surjection im(E)→X/~. If X is finite and there are k classes, a fixed-length binary representation needs and suffices with ceil(log2 k) bits, ignoring decoder and metadata costs.

## Negative control
X=F2², q(a,b)=a, T={identity,swap}. E(a,b)=a preserves the current answer but fails after swap: (0,0) and (0,1) collide yet give different transformed answers. Four classes are needed instead of two. This is an elementary counterexample to equating present-answer retention with counterfactual retention.

## Network interpretation
For observations E_S from surviving nodes S, require fiber refinement for each allowed S. Content integrity, availability, semantic equivalence and query sufficiency are separate contracts. IPFS is a candidate storage substrate, not a proof of any of these stronger properties. No claim of physical equivalence to BFSS or Hopf persistence.

## Next minimal question
When does a query-sufficient quotient also admit well-defined state transitions? If T contains identity and is closed under composition, equivalence above is stable under every t∈T by composition. For arbitrary T this need not hold. Investigate finite bounded inquiry versus unbounded closure, cost of decoder/metadata, and existing SCC/witness-completeness reuse before implementing infrastructure.

No external compute, Lean replay, IPFS deployment, or repository-wide reuse audit performed. Preserve as exploratory research only.
