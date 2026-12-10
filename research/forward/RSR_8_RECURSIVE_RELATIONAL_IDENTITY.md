# RSR-8 — Recursive relational identity and cross-scale transfer

2026-12-09 Pacific. FORWARD_RESEARCH / ANALYTICAL_PROPOSAL / NOT_RUN / NOT_QUALIFIED.
Parent [RSR-7](RSR_7_INCIDENCE_DUALITY_AND_PERSPECTIVE.md), exact revision [d58b9c79462a3262369d38beed0f2ce5e5724295](https://github.com/etblink/relational-intelligence/commit/d58b9c79462a3262369d38beed0f2ce5e5724295). Main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. Owner authorized continuation of isolated forward inquiry, not laboratory implementation or execution.

## 1. Origin and scientific distinction

Owner intuition (2026-12-09): "If a person is a node within this larger relational structure, what if you zoom in on that node and see it is self-similar to the whole."

Preserve this as a hypothesis-generating question, not an assertion that human beings, intelligence or the universe have a particular fractal geometry. At a chosen resolution a system can be represented by a node; at a finer resolution it can be represented by interacting components. The owner suggests more than containment: a recurrence of organizational relations. Ask whether a candidate can transfer justified knowledge between the relationships constituting its organization and the relationships in which it participates.

Distinguish:
- nesting: a map of fine components to coarse modules;
- exact structural recurrence: specified induced modules and their coarse quotient realize a common relational template;
- statistical/fractal self-similarity: an independently defined scaling relation, not implied by nesting or the exact finite construction below;
- dynamical/causal recurrence: independently defined response and intervention semantics agree under a declared transport;
- self-location: information identifying a candidate's binding to a module/role. Even complete knowledge of the recurrence law need not identify a particular instance.

A finite graph with n>1 vertices cannot be isomorphic to a proper induced subgraph of itself by cardinality. The intended exact finite meaning is same template at consecutive *resolutions*, not a literal copy of the fully expanded finite graph inside each vertex. Infinite constructions and limits are outside scope. Recursive mathematical description is not a claim that a real person has infinitely many nested selves.

## 2. Prior-art intake (publication abstracts/overview only)

- [Graph Lexicographic Product](https://mathworld.wolfram.com/GraphLexicographicProduct.html): standard substitution of graphs at vertices, including independent automorphisms within copies and permutations of copies. P14 below is an elementary application; vertex transitivity of lexicographic products of transitive graphs is classical (see [Some results on the lexicographic product of vertex-transitive graphs](https://www.sciencedirect.com/science/article/pii/S0893965911002588)).
- Song, Havlin and Makse, [Self-similarity of complex networks](https://doi.org/10.1038/nature03248), Nature 433, 392–395 (2005): box covering and scaling behavior in certain complex networks. Their empirical/statistical meaning is not identical to our substitution construction; no scale exponent or biological finding follows from P14.
- Baez and Fong, [A compositional framework for passive linear networks](https://tac.mta.ca/tac/volumes/33/38/33-38abs.html), Theory and Applications of Categories 33 (2018): compositional black-boxing of passive circuits retaining terminal behavior while abstracting internal realization. Motivates separate interface and hidden structure obligations; no application of their theorem to arbitrary RI dynamics.

Further comparisons with graph grammars, graph products, multiscale dynamical systems, lumpability/bisimulation, open systems and hierarchical inference are open. No novelty verdict. RSR-7/VIDEO-002 source crosswalk and canonical donor pin remain incomplete. Do not import physical results from HoE, nested Hopf fibrations or BFSS. Similarity of words such as fiber, quotient or nesting does not supply hypotheses for a geometric theorem.

## 3. RSR-P14 — Exact recursive relational template and its symmetry obstruction

Let H=(V,E) be a finite nonempty simple undirected graph with n=|V|>=2. Define G_1=H and G_(k+1)=G_k[H], the lexicographic product. Vertices are words (v_1,...,v_k) in V^k. Two distinct words are adjacent iff their entries at the first coordinate where they differ form an edge of H. (If H has no edges this defines an edgeless graph.) This follows by induction from the lexicographic definition.

For k>=2, partition G_k by first coordinate into fibers F_v={v} x V^(k-1). Each induced fiber is isomorphic to G_(k-1). Form the simple block quotient with an edge between two distinct blocks iff an edge crosses between them; discard intra-block loops. Its graph is H, since distinct first coordinates determine adjacency for every pair across the blocks. For any fixed prefix of length k-1, the last-coordinate fiber is H; quotienting by these last-coordinate fibers recovers G_(k-1). These statements are exact for the specified hierarchy. If hierarchy markings are part of the structure, include them explicitly; the unmarked graph need not determine that hierarchy uniquely (e.g. H=K_n produces complete graphs at every depth).

Consequently a node in a coarse description can represent a copy of the same template at the next resolution. For n=3, H=P_3 (three-vertex path), G_2 has nine vertices; each module is a three-vertex path and the module quotient is a three-vertex path. The middle module touches both outer modules, and each fine vertex in it has six intermodule neighbors; each fine vertex in an endpoint module has three. Internal middle vertices have two internal neighbors, endpoints one. A module-level distinction and a component-level distinction are separate coordinates; the internal middle vertex is present in every module, so discovering it cannot by itself identify the outer module.

**Symmetry control.** If H is vertex-transitive, every G_k is vertex-transitive, even under the subgroup preserving the prefix hierarchy. Proof by induction: use an automorphism of H to move the first coordinate, and an automorphism of G_(k-1) independently inside the appropriate fiber to move the suffix. These maps preserve cross-fiber adjacency (determined only by H) and intra-fiber adjacency. Thus any word can be moved to any other word. These maps preserve the marked hierarchy as a family, not individual labels. RSR-P12 implies no equivariant unique vertex selector exists in a nontrivial transitive eligible orbit. The same holds for selection of a first-coordinate module. An internal structure identical across modules cannot distinguish their binding if the observations and permissible interactions are themselves transported identically. A candidate may know the law and depth but not its address in that law. An observer-relative interface or other distinguishing relation may break this symmetry; external marks and actual evidence are not interchangeable.

This is a standard graph-product construction applied to the owner's intuition. It establishes exact recurrence and a counterexample to the inference "recursive self-similarity implies unique self-location." It is not a claim that recursion makes a person or machine self-aware.

## 4. RSR-P15 — Cross-scale dynamical transfer requires a compatible interface

Let X be fine states and Y coarse states, with a surjective abstraction p:X->Y. Let A be a common declared input/event alphabet with fine deterministic total transitions F_a:X->X and coarse transitions G_a:Y->Y. The common alphabet is an assumed typed correspondence, not something inferred from an undirected adjacency graph. Let fine observable r:X->Z and coarse observable s:Y->Z have common codomain. For each a suppose

    p o F_a = G_a o p, and r = s o p.

Then for every finite word w in A*, p(F_w(x))=G_w(p(x)) by induction (empty word identity; append one event and commute). Hence r(F_w(x))=s(G_w(p(x))). This is an elementary commuting-diagram/simulation criterion for exact transfer of the specified observations. The assumptions are sufficient; no claim that observation equality implies state-level commutation without separation assumptions.

**Existence criterion for exact deterministic coarse dynamics:** for a fixed p and fine F_a, a unique G_a satisfying the diagram exists iff p(x)=p(x') implies p(F_a(x))=p(F_a(x')). Necessity by applying G_a; sufficiency define G_a(y) using any representative x of the nonempty fiber; uniqueness by surjectivity. Likewise r factors through p iff it is constant on p fibers. This is the quotient congruence condition (related to RSR-P9 and F2/F5), not a new general dynamical theorem.

If r is coarse-compatible, coarse prediction suffices for r but cannot in general reconstruct the fine trajectory or full fine evidence. Coarse-to-fine inference needs a separate target constancy condition, additional evidence, or a specified section plus evidence that it describes the actual fine state. A bijective conjugacy gives a stronger two-way transport, but quotient maps generally are not bijective. No assertion about authority, causality of an arbitrary intervention, stochastic aggregation or actual system identification follows. Partial/stateful/nondeterministic dynamics require their own applicability/outcome and transition semantics (RSR-3/4). Preserve provenance under F2; no deletion authority.

**Negative control:** X={0,1}^2, p(u,v)=u, F(u,v)=(v,u). (0,0) and (0,1) have the same coarse state but after the transition different coarse states. No G on {0,1} makes the diagram commute. Both coordinates can be vertices of the same fixed graph at every step; nesting does not repair the missing distinction. With F'(u,v)=(u,1-v), the quotient exists with G=id, yet the hidden fine coordinate changes. Accurate coarse prediction need not imply fine-state recovery.

## 5. RSR-P16 / N10 — Cross-scale information versus structural analogy

Fix a finite admissible family of paired mechanisms h in H_pair. An independently specified internal observation O_in(h) and external target T_out(h) are maps. Internal evidence determines the external target exactly iff every O_in fiber is T_out-constant (RSR-P1/F5-P3). Reverse transfer has its own fiber condition. This is an application of the existing identifiability lemma, not independent evidence or a new theorem. A claimed shared law must be a predeclared, independently justified restriction of the paired family, not an assumption added after observing failure. Distinguish transfer of a law, its parameter values, and role/binding information.

Worked toy calibration: two Boolean response functions
    f_0(a,b)=a XOR b,
    f_1(a,b)=a OR b.
Both depend on both input channels; their directed input-output dependency support is identical. They differ only at (1,1), where f_0=0 and f_1=1. In the stipulated shared-parameter class H_shared={(0,0),(1,1)} with h=(theta_in,theta_out), observing internal response at (1,1) determines theta_in, hence external response at (1,1), without an external query. In H_independent={0,1}^2 with the exact same internal/external support, the observation fixes theta_in but leaves theta_out ambiguous. For both families the external responses at (0,0),(0,1),(1,0) are known regardless of theta_in; count only the distinguishing target in a transfer comparison.

This positive/negative pair shows why common structure and common behavior must be separate hypotheses. The shared parameter is the source of the information advantage, not the geometric picture, and a generic estimator aware of the same parameter restriction obtains the same result. No test of learning, unique self-modeling or practical advantage is claimed. An experiment must independently specify which correlations across scales are available as prior knowledge and which must be learned from development worlds. Include worlds where a visually recurring structure uses different dynamics or scale-specific parameters, and worlds with a common parameter but nonisomorphic supports. Shared behavior can arise without structural isomorphism. Misleading analogy is a falsifiable alternative.

## 6. Research application to self/other and continuity

A proposed model has three distinct objects:
- a coarse network of interacting processes with typed causal and information channels;
- a fine organization of each process, with its interface and independently specified coarse-graining;
- the candidate's evidence-relative binding to a module, a component, or multiple roles.

Internal exploration and external interaction are different sources of evidence. Ask separately whether a model identifies its own role, learns a shared dynamical law, predicts others from that law, and justifiably revises it when cross-scale correspondence fails. A shared law does not establish identical interests or goals; perspective-taking does not by itself establish Agape, subjective awareness, or concern for others. A lossless transfer for a specified outcome does not imply full access to another system's internal state.

For a possible later scientific test, choose a reviewable family of typed hierarchical process graphs generated from independently parameterized rules with declared boundary ports and observation channels. Hold out new depths, compositions, and mechanism assignments (not just permutations). Compare shared-law candidate, generic hierarchical inference/causal model with equivalent information, flat system identification, and external-only/internal-only baselines. Separate model-class effects from access and compute effects; do not intentionally handicap competent baselines. Include matched coupled vs independent cross-scale laws, support-identical but dynamics-different controls, transitive symmetry with hidden binding, nonunique decomposition and boundary effects, and fork/copy/merge lineage. No candidate learns the answer from module names, depth IDs, hidden parameter labels or the evaluator's abstraction map. If p is supplied, score use of a supplied abstraction, not discovery of it. If p is inferred, independently evaluate it against declared observables and alternative admissible decompositions; multiple compatible abstractions may be valid.

A specific prospective transfer estimand could be paired external prediction/decision loss at a fixed external query budget with and without internal evidence, separately stratified by coupled/uncoupled law. This measures information value; a separate comparison against a generic hierarchical estimator with both evidence streams would measure representation benefit. No numerical margin, budget, population, threshold, oracle or implementation frozen. RSR-6 H2 and the reviewers' blockers remain open. The Boolean example is public calibration only, not a new laboratory or a held-out benchmark.

## 7. Next obligations

- Independently review P14 word adjacency, quotient and hierarchy-preserving transitivity; P15 congruence, observable factorization and one-way nature of quotient transfer. Label P16 as application of P1.
- Formulate typed ports and independently specified interface behavior; study when local boundary observations can identify the scale correspondence, rather than assuming p or shared law known. Examine observationally equivalent realizations, reciprocal observer perspectives and scale-dependent evidence.
- Review direct literature on hierarchical models, transfer learning and system abstraction before asserting novelty. Connect RSR-6 self/other controls and RSR-7 binding obstruction without equating self-location with prediction transfer.
- Preserve the original laboratory hold. Do not allow a new self-similarity assumption to bypass RV-01–04 or F-01–03. Seek reassessment of the scientific contrast, exact schemas, oracle, scope and comparative estimand before any code or experiment.

Same-context analytical review: checked finite cardinality limit, distinct graph quotient vs induced copies, hierarchy transport, symmetry control, fiber condition and surjectivity, counterexample to commutation, shared-vs-independent parameter negative control, leakage and prior-art scope. No independently verified proof, new computation, formalization, laboratory execution, CI, model access, host provisioning or changes to main/L1/LAB-0 or other repos. No modification to RSR-0–7 or original reviews. The owner intuition is preserved as motivation, not promoted to a mathematical or empirical claim.
