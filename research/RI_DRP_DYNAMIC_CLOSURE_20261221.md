# Dynamic closure of distributed relational representations
2026-12-21. Exploratory; elementary mathematics, no novelty or Lean qualification.

For total t:X→X, E:X→Y, a unique induced map on im(E) exists iff E(x)=E(x') implies E(t(x))=E(t(x')). Proof: define the induced map by E(x)↦E(t(x)); condition is exactly well-definedness.

For generators G and questions Q, let P_h identify states with identical answers after all words of length at most h in G (including empty word). Then P_{h+1} refines P_h; equivalently x~_{h+1}x' iff x~_h x' and g(x)~_h g(x') for all g∈G. If P_{h+1}=P_h, P_h is transition-stable and all later partitions coincide. For finite nonempty X of size n and initial k classes, at most n-k strict refinements occur. The stable partition is the coarsest query-preserving transition-stable partition, since any such partition refines every P_h by induction.

Negative control: X=Z/8Z, g(x)=x+1 mod 8, q(x)=1 iff x=0. At horizon h=0,...,7 the class counts are 2,3,4,5,6,7,8,8. Direct JS enumeration of answer signatures through horizon 8 returned [2,3,4,5,6,7,8,8,8]. Current-answer compression to two classes is not dynamically closed. At horizon 6 all states are distinguished. General n-cycle with n≥2 reaches n classes at h=n-2. This is a known style of deterministic automaton partition refinement, not a new theorem.

Implication: stable compressed dynamics may require retaining the entire state even for a single binary question and a reversible generator. No universal nontrivial compression guarantee. Query scope and allowed transformations must be explicit. IPFS content integrity does not imply this property; it is a separate semantic contract. No claim of BFSS equivalence.

Next: investigate bounded horizon, adaptive acquisition of missing distinctions, and cost of retaining versus reacquiring evidence. No Lean, external compute, or repository-wide reuse audit performed.
