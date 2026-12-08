# L1-PROOF Phase A — independent derivations (recorded before dossier)

Reviewer: Grok Build (xAI), acting as external mathematical reviewer.
Request revision: L1_PROOF_REVIEW.md revision 0.2.
Date: 2026-12-08 (America/Los_Angeles).
Phase status: dossier NOT opened. No LAB-0 execution. No scientific qualification.

## Source access

Pinned baseline requested: `fbe46c7477e8eb1f22639b68f08194057325fa59`.
Git tree listing and raw files were retrieved. Full texts used:

| Label | Path at that commit | Revision read |
|---|---|---|
| F1 | specifications/RELATIONAL_SEMANTICS.md | 0.4 |
| F2 | specifications/EPISTEMIC_SEMANTICS.md | 0.4 |
| F3 | specifications/COMPILATION_SEMANTICS.md | 0.4 |
| F5 | specifications/STRUCTURAL_COUNTERFACTUALS.md | 0.3 |
| LAB-0 | research/LAB_0_PROTOCOL.md | protocol design 0.3 (NOT RUN) |

Disclosure: research/L1_ACTIVATION.md was read only to map the names F1/F2/F3/F5 onto those specification files. It states administrative L1 scope and does not contain these derivations. No L1 proof dossier, and no prior Grok or Project Lead review conclusion, was used as evidence. Charter/F4, inheritance notes, and L0 referee material were not used as premises.

Separate reviewer arithmetic (not LAB-0): Boolean gate tables; closure vs nonempty-family intersection vs pending-count worklist on every rule-subset/seed pair for n≤2 (1033 cases) plus 500 random n=3 instances with duplicate shapes, empty premises, and cycles; rank/witness checks; LAB-0 suite counting arithmetic. Recorded as checks of these derivations only.

## Notation

Fact carrier F finite, n=|F|, seed S₀⊆F, s=|S₀|. Admitted rules R; each e has set-valued premises U_e⊆F and one target v_e∈F. Parallel edge instances are distinct even if (U,v) coincides. Write

T_R(S) = S ∪ {v_e | e∈R and U_e⊆S}, S_{k+1}=T_R(S_k), S_0:=S₀.

A set Q⊆F is closed when T_R(Q)=Q, i.e. U_e⊆Q implies v_e∈Q.

## 1. Finite closure

T_R maps P(F) into P(F) because every admitted target lies in F (non-fact targets are rejected inputs, not silent drops).

Inflationary: S⊆T_R(S) by construction.
Monotone in the argument: S⊆S' implies T_R(S)⊆T_R(S'), because any enabled premise set remains enabled.
Hence (S_k) is nondecreasing. A non-stationary step adds at least one vertex, so there are at most n−s strict steps. If S_{k+1}=S_k then S_{k+2}=T_R(S_{k+1})=T_R(S_k)=S_k, so equality persists. Therefore S_{n−s} is fixed and equals S_m for every m≥n−s.

n=0: F=∅, S₀=∅, n−s=0. No admitted rule can exist, because a target would have to lie in F. S_0=∅ is already fixed. Closure is ∅. Zero rounds.

Least closed superset: F itself is always closed, so the family

Q(S₀) = {Q⊆F | S₀⊆Q and T_R(Q)=Q}

is nonempty. It can have empty intersection: if S₀=∅ and R has no empty-premise rule, ∅∈Q(S₀) and the intersection is ∅. Nonempty family and empty intersection are different statements. The intersection of the empty family is not used and must not be substituted (it would be ill-defined or universal).

Any closed Q containing S₀ contains every S_k by induction, using monotonicity and T_R(Q)=Q. Thus C:=S_{n−s} is contained in every member of Q(S₀). C itself is closed and contains S₀, so

C_R(S₀) = S_{n−s} = ⋂ Q(S₀).

This is extensive, idempotent, and monotone in the seed for fixed R. It is also monotone in the rule set: R⊆R' implies T_R(S)⊆T_{R'}(S) and therefore C_R(S₀)⊆C_{R'}(S₀), for the same immutable rule instances (a replaced incidence is not an inclusion).

Tight seeded chain. F={a,b,c,d}, S₀={a}, rules a⇒b, b⇒c, c⇒d. Then |S_k|=k+1 for k=0,1,2,3 and S_3=F is the first fixed set. Strict steps = n−s = 3.

Tight empty-premise chain. S₀=∅, rules ∅⇒a, a⇒b, b⇒c, c⇒d. Then S₀=∅, S₁={a}, S₂={a,b}, S₃={a,b,c}, S₄=F. Strict steps = n−s = 4. The empty-premise target is not present at stage 0. Collapsing it into the seed changes the operator.

Unsupported cycles and self-loops do not fire from a set that does not already contain their premises. Parallel copies of a shape do not change the closure set. Non-rule edges are outside R and do not fire.

What does not follow: infinitary closure, that the intersection of an accidentally empty filtered family is meaningful, monotonicity under withdrawal or under replacement of a rule, or that membership determines which parallel instance fired.

## 2. Rank and witness

For v∈C_R(S₀) set r(v)=min{k: v∈S_k}. Leave r undefined off the closure. Seeds, and only seeds, have rank 0. Do not compare undefined ranks. In particular, do not default an unreached premise to rank 0: that equates "unreachable" with "seed" and is false.

Empty-premise convention. If v∉S₀ and some admitted e has U_e=∅ and v_e=v, then v∈S₁, so r(v)=1. An empty-premise derivation is a height-1 leaf, not a height-0 seed.

Height. A derivation is a finite tree: a seed leaf of its own vertex has height 0; an empty-premise rule leaf has height 1; a rule with nonempty premises has height 1+max of the premise-derivation heights. Then v is reached if and only if it has a derivation, and r(v) is the minimum height of any derivation of v.

Proof. A derivation of height h places its root in S_h (induction on the tree: premises lie in S_{h−1}, or the leaf conventions). Thus every derivation height is ≥ r(v). Conversely, if r(v)=k≥1 then v∈S_k\\S_{k−1}, so some rule has U_e⊆S_{k−1}. Those premises have defined ranks ≤k−1, and by induction on rank they have derivations of those heights. The resulting tree has height ≤k, hence exactly k. A seed is a height-0 derivation. Therefore minimum height equals earliest synchronous rank only under this convention. Using path length, node count, or DFS admission time as rank is not the same function.

Witness, for each reached nonseed v (seeds do not require an incoming proof):

W(v) = {e∈R | v_e=v, U_e⊆C_R(S₀), and r(u)<r(v) for every u∈U_e}.

Equivalent form: W(v)={e∈R | v_e=v and U_e⊆S_{r(v)−1}}. Every such rule becomes enabled exactly at stage r(v)−1 (if it were enabled earlier, r(v) would be smaller), so max premise rank on a witness is exactly r(v)−1 when U_e is nonempty, and the empty-premise case is the vacuous comparison, admitted only at rank 1.

This is all such edge instances, not a chosen one. It is not the set of all later derivations.

Counterexample to "every enabled rule is a witness". Seed {a}; rules a⇒b, a⇒c, c⇒b. Then r(a)=0, r(b)=r(c)=1, closure is {a,b,c}, W(b) contains only a⇒b. The rule c⇒b is a valid later derivation and must remain in the input record, but r(c)<r(b) is false. Replacing strict < by ≤ would incorrectly include it.

Unreachable premise. Seed {a}; rules a⇒b and z⇒b, with z unreached. Then b has rank 1 and W(b)={a⇒b}. The z-rule is excluded because its premise set is not contained in the closure, before any rank comparison.

Every reached nonseed has at least one witness, because the rule that accounts for membership in S_{r(v)}\\S_{r(v)−1} has all premises in S_{r(v)−1}. The witness dependency graph is acyclic because each witness edge points from strictly smaller rank to larger rank. A self-loop fails r(v)<r(v) and is never a witness. A cycle in the full rule graph is not a cycle in W.

Equivariance. An admissible relabeling (φ_V, φ_E) preserves carrier, seeds, rule set, and incidence. Then φ_V(T_R(S))=T_{R'}(φ_V(S)), so φ_V(S_k)=S'_k, ranks and seed markers transport, and e∈W(v) if and only if φ_E(e)∈W'(φ_V(v)). Parallel witnesses both transport. The automorphism that swaps two parallel edge instances with identical incidence, attributes, and provenance and fixes everything else cannot leave a singleton choice of one instance invariant. Returning the whole set is equivariant. A lexicographic tie-break is not part of the semantics and is not equivariant.

What does not follow: uniqueness of W(v), provenance authenticity, that an omitted later rule is refuted, or that equal closures have equal ranks or equal witness sets.

## 3. Worklist

Assumption used: premises are sets, so each vertex occurs at most once in U_e. Counts use set cardinality. Reverse incidence stores each pair (e,u) with u∈U_e once.

Algorithm B.

- count[e] ← |U_e|; membership M ← ∅; queue Q empty; each vertex enqueued at most once.
- For each empty-premise rule, admit and enqueue its target once.
- For each seed, admit and enqueue it once (no second copy if it was already a zero-premise target).
- Pop each queued vertex u once. For every rule that lists u as a premise, decrement count[e]. When a decrement makes count[e]=0, fire e once: admit and enqueue v_e only if it is not already in M.
- Do not fire a zero-premise rule again in the loop. Do not reprocess a vertex.

Invariants.

- I1. The set P of popped vertices is contained in M, and Q contains each element of M\\P exactly once.
- I2. After initialization and thereafter, count[e] = |U_e \\ P|. It never goes negative if each vertex is popped once and reverse incidence has no duplicate pair.
- I3. e has fired if and only if U_e⊆P.
- I4. M contains S₀ and every empty-premise target, and is closed under targets of fired rules.
- I5. Every vertex placed in M is in C_R(S₀) (induction on admission: seeds are; empty-premise targets are in T_R(∅); a fired rule has all premises already in M⊆C and C is closed).

Termination: at most n enqueues and at most n pops, regardless of cycles. A cycle cannot re-enqueue its vertices once they are marked.

Completeness: induct on earliest rank. Rank 0 is seeded at initialization. A vertex of rank k≥1 has a witness whose premises have smaller rank, hence are admitted and eventually popped. The last such pop drives that witness's count to 0 and admits the target. Zero-premise targets have rank 1 unless they are seeds, and they are admitted at initialization; they must be enqueued, not merely marked, or downstream counts never move.

Thus at termination M=C_R(S₀). Final membership does not depend on FIFO versus LIFO order. Admission order does depend on the queue discipline and is not earliest rank. Counterexample: seed a; rules a⇒b, a⇒c, b⇒c. Then r(c)=1 via a⇒c. A stack can admit c along a⇒b⇒c after b and assign discovery index 2. Reporting queue order, pop count, or firing time as r(c) is wrong. B as specified returns the membership set only.

Duplicate shapes: two instances have two counts. Processing the shared premise fires both; the target is enqueued once. Membership matches the single-shape closure. Losing either instance would still match membership and would be invisible to B.

Complexity: with reverse lists, an index bitset, and an enqueued bit, each of the n vertices, m rules, and L=∑|U_e| premise links is touched O(1) times, so the work is O(n+m+L). Scanning all rules per vertex is O(nm+L), not this bound. Comparison-based sets add a log factor. The bound excludes validation, witness materialization, and rank buckets.

n=0 and R=∅ are immediate: M=S₀, and S₀=∅ when n=0. An unsupported cycle leaves counts positive and M equal to the seeds only. A seeded cycle fires the return edge and does not re-enqueue the seed.

What does not follow: rank or witness output, equivariance of any particular queue order, linear time without indexable incidence, or correctness if a premise list repeats a vertex inside one rule.

## 4. Fixed circuit

For x,y∈{0,1} and ReLU(z)=max(0,z):

- AND(x,y)=ReLU(x+y−1) matches Boolean AND. Pre-activation ∈{−1,0,1}.
- OR(x,y)=x+y−ReLU(x+y−1) matches Boolean OR. The sum x+y lies in {0,1,2}; the ReLU input lies in {−1,0,1}; the result lies in {0,1}.
- NOT(x)=1−x is correct and unused for positive closure.

Every intermediate of these binary expressions on Boolean inputs is an integer in [−1,2]. Those integers are exactly representable in binary64, so exact real evaluation and exact binary64 evaluation of these specific expressions agree. This is not a certificate for any other lowering.

Flattened k-ary AND, ReLU(∑x_i−(k−1)), on k zeros has pre-activation 1−k. For k=3 that is −2, outside [−1,2]. The Boolean value can still be right. Output agreement does not put a flattened gate inside the numeric contract. No such gate is assumed.

Empty conjunction is the constant 1. Empty disjunction is the constant 0. A singleton reduction is an identity wire. Constants and identity wires are not AND/OR gates. OR(x,0) is identity and is not counted. OR(x,1) is the constant 1; counting it or folding it must be declared. The unoptimized count below does not fold.

Schedule. x^{(0)} is the seed indicator. For each round k=0,...,n−1,

a_e^{(k)} = AND of {x_u^{(k)} : u∈U_e},

x_v^{(k+1)} = OR( x_v^{(k)}, OR of {a_e^{(k)} : v_e=v} ),

with the empty conventions above, computed by binary trees, synchronously. In-place update of a shared vector is a different schedule.

By the gate identities, x^{(k)} is the indicator of S_k. F1 gives S_n=S_{n−s}=C_R(S₀) because n≥n−s and a fixed point persists. The compiled program cannot unroll only n−s rounds: s depends on the seed, and one program must serve every seed mask. Worst-case s=0 forces n rounds. That bound is tight: on the empty-premise chain of length n, coordinate n−1 is still 0 after n−1 rounds.

n=0: empty output, zero rounds, no gates.

Exact unoptimized binary counts, private trees, no cross-rule CSE, no constant folding, gates duplicated across the n unrolled rounds:

- Per round, AND gates = ∑_e max(|U_e|−1, 0). This equals L−m_{≥1} ≤ L, where m_{≥1} is the number of rules with nonempty premises. It is strictly less than L whenever any premise exists.
- Per round, OR gates = m. Reason: vertex v of rule-indegree d combines d activation wires with the previous bit. That is d+1 inputs when d≥1, hence d binary OR gates, and d=0 contributes an identity wire and 0 gates. Sum of indegrees is m.
- n rounds with no reuse of non-constant gates: n∑_e max(|U_e|−1, 0) AND gates and n·m OR gates.

Any binary tree on p≥1 leaves has exactly p−1 binary gates, so the AND count does not depend on association. It does depend on sharing. Common-subexpression elimination across rules with overlapping premises, or one AND tree shared by parallel copies, can only decrease the AND count. The specification's "at most L AND gates and m OR gates" per round is the right inequality under the stated separation of constants and identity wires. It is not an equality for AND. Declared sharing is part of the count; there is no single integer independent of that declaration.

Depth is not gate count. For a balanced tree, a p-input reduction has depth 0 if p≤1 and ⌈log₂ p⌉ if p≥2. Combining d activations with the previous bit in one balanced tree has depth ⌈log₂(d+1)⌉ for d≥1 and 0 for d=0. Per-round depth is the maximum, over vertices, of that OR depth plus the deepest AND tree feeding that vertex (0 if none). Total unrolled depth is n times that quantity, because round k+1 reads round k. For n=0 the product is 0; do not invent a round from the empty-max formula.

The written nesting OR(previous, OR(all a_e)), with only the inner OR balanced, is not always the same depth as one balanced tree on d+1 inputs. For d=3 the nested depth is 3 and the balanced depth is 2. Both are O(log(1+d)). The stated bound

O(1+log(1+max_e|U_e|)+log(1+max_v indegree(v))),

with empty maxima taken to be 0, is a correct big-O upper bound on balanced per-round depth. It is not an exact depth. The additive 1 and the change-of-base are slack. For |U_e|=1 the identity depth is 0 while log(1+|U_e|) is not.

Three different claims:

1. Schedule graph: the n-round synchronous binary circuit above, with the declared sharing policy.
2. Executed program identity: the artifact that actually runs has that incidence, those round inputs, that lowering, and no seed-dependent compilation or oracle call.
3. Output correctness: the n decoded bits equal the closure.

Any one can hold while another fails. An in-place left-to-right sweep of a⇒b⇒c from seed a can match final membership and is not the synchronous schedule (the chain's synchronous trace needs one new vertex per round). A closure lookup table or a decoder that recomputes the closure can match C0 and fail a structural audit. A structurally faithful but flattened arithmetic graph can match Boolean outputs and leave [−1,2]. Parallel instances may be merged in the membership circuit and still pass every C0 cell; metadata, not the membership bits, carries instance identity. C0 also cannot recover C1: under a⇒b, seeds {a} and {a,b} have the same closure {a,b}, while b has rank 1 and witness {a⇒b} in the first case and rank 0 with no nonseed witness obligation in the second.

What does not follow: a dense parameter count, end-to-end cost, transfer to a pretrained or quantized kernel, a robustness radius, or that output equality certifies program identity.

## 5. Epistemic and counterfactual claims

Recoverability. For an encoding E and a declared projection K, a decoder D on the image of E with D(E(x))=K(x) for every admissible x exists if and only if E(x)=E(x') implies K(x)=K(x'). Necessity is application of D. Sufficiency defines D(y) as the common K-value of the nonempty fiber of y. This is set existence, not an algorithm and not a storage bound. A bits-only encoding of two snapshots with the same derived signature and different source identity has no decoder for a K that contains source identity. Preserving present evidence bits does not preserve history. A declared narrower K can be useful and is not the old contract. F3-P1 is the same obstruction for a fixed program: equal complete varying inputs cannot produce unequal declared outputs. Different programs may encode the same seed vector and differ.

Monotone extension. If S_a⊆S_b and R_a⊆R_b as sets of the same immutable rule instances, then each stage of a is contained in the corresponding stage of b, so C_a⊆C_b. Direct and derived signatures are coordinatewise monotone in the information order (s,r)≤(s',r'). That order is not truth, probability, or confidence. No automatic explosion: a conflict on q does not add an unrelated token z unless some admitted rule or seed does. Isolated z stays undetermined.

Withdrawal is not monotone inference. Deleting the unique seed a from the chain a⇒b⇒c moves the closure from {a,b,c} to ∅. Reusing the old closure as the new seed is unsound. Deleting one of two direct supports of the same token need not change the seed. Deleting the unique rule a⇒b, seed a, drops b and does not create a refutation token. Append-only growth of a ledger is not inclusion of active sets, because a WITHDRAW event is an append that shrinks S or R. Policy changes, context changes, and stale cached certificates used as seeds are outside the monotone theorem.

Applicability and quotients. For a partial map f with domain D, the induced map on D/∼ is well-defined if and only if b∼c implies f(b)∼f(c) for b,c∈D, and it is injective if and only if the converse implication also holds. Pulling every output witness back into the input witness family is sufficient for well-definedness and not necessary. A partial map on the entire input quotient that represents both applicability and image class exists if and only if D is a union of equivalence classes and representative-independence holds on D. One class cannot lie partly inside and partly outside a function's domain.

Counterexample. B={0,1}², witness = first coordinate, D={(0,1),(1,1)}. Then (0,0)∼(0,1) but only the second point is in D. On D the two points are not equivalent, so a map on D/∼ can be well-defined while applicability is not a function of the observation. NOT APPLICABLE and BLOCKED are not observed zero effects. An identity intervention gives equal observations; a numerical effect is zero only when the chosen comparison sends equal arguments to zero.

Composition. (j∘i)(a) is defined exactly when a is in the domain of i and i(a) is in the domain of j. Order matters. Smallest concrete pair: one rule r with empty premises; i adds a premise p to r; j deletes every rule that contains p. Then j after i deletes r, while i after j yields r with premise p. Reversal is not inverse in general; restoration needs a baseline, not the syntactic reverse alone.

Observational silence is not compositional. Seed {a}, two parallel rules e1,e2 both a⇒b. Deleting either one leaves closure {a,b}. Deleting both leaves {a}. Each single deletion is silent for C0 membership and is not silent for the witness set, which changes from {e1,e2} to a singleton. The composite of two C0-silent interventions is not C0-silent. Zero effect is contract-relative. Under a fixed equivalence, well-defined total quotient maps do compose, and saturation plus representative-independence is preserved by composition when the image equivalence of the first map is the equivalence for which the second domain is saturated. Without saturation, equivalent branches need not agree on whether a composite is defined: the same hidden-coordinate example makes j∘i applicable to (0,1) and not to the equivalent (0,0).

Deletion-minimal cover. A finite subfamily covers a required pair set and is deletion-minimal exactly when it covers and every member has a private required pair separated by that member and by no other member of the subfamily. Deleting a member with no private pair preserves coverage; deleting a member with a private pair loses it. This does not give minimum cardinality, uniqueness, or retention of unrelated distinctions. Counterexample: required pairs {1,2},{1,3},{1,4}; three witnesses with one private pair each form a deletion-minimal cover of size 3; one witness that separates all three pairs is a deletion-minimal cover of size 1. A query or deletion that removes a witness can preserve the present question and destroy a later one.

Identifiability. For nonempty finite H, transcript O, and target T, T is determined by O on H if and only if equal transcripts imply equal targets. Otherwise no deterministic predictor of the transcript is correct on all of H. For a realized transcript z, H_z={h∈H: O(h)=z}. Empty H_z is incompatibility, not an identified value. Nonempty H_z identifies the target relative to H exactly when T(H_z) is a singleton; otherwise T(H_z) is a nonidentifiability witness. A further deterministic query partitions H_z. Every nonempty cell has target set contained in T(H_z). The query can narrow target uncertainty when some cell's target set is a proper subset. It guarantees narrowing on every compatible mechanism if and only if every nonempty cell is a proper subset. Splitting mechanisms that share one target value does not narrow T. A constant response on H_z does not refine the target set. Observing the target itself is measurement, not pre-reveal prediction. Nothing is claimed for mechanisms outside H, for misspecified measurement, or for an efficient optimal query.

Baseline non-identification. h1(x,c)=x AND c, h2(x,c)=x, baseline c=1. Both baseline outputs agree on x∈{0,1}. At c=0, x=1 the outputs are 0 and 1. Baseline behavior does not determine the intervention effect inside H={h1,h2}.

What a C0 membership pass does not provide: ranks, witnesses, admission policy, recoverability of provenance, deliberative SCC, causal identification, learning, or scientific qualification. LAB-0 as read is a proposed design and states that it has not been run. The exhaustive-slice arithmetic in that design is consistent: rule-set total 562, graph/seed cases 3441, vertex-permutation schedule 16505, and 66020 after the two binary presentation factors, counting repeated presentations rather than distinct graphs.

## Phase A close

Items 1–5 above are the independent derivations. Phase B has not started. No dossier statement has been consulted.
