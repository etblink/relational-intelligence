# Independent mathematical review of L1-PROOF dossier revision 0.2

Review request: `L1_PROOF_REVIEW.md` revision 0.2.
Dossier reviewed: `research/L1_PROOF_DOSSIER.md` revision 0.2 at `57ff9e89a9edced8ec2e48a4801edebef3133077`.
Reviewer: Grok Build (xAI), April 2026 release. No finer build identifier is known to this session.
Date: 2026-12-08.
Status of this note: mathematical comparison only. LAB-0 was not run. No implementation was qualified. This note is not an F4 adjudication and does not close L1-PROOF.

## Phase separation

Phase A was derived from the pinned sources and written down before the dossier was fetched. The dossier was not in context during that derivation. `research/L1_ACTIVATION.md` was read only to identify which files are F1, F2, F3, and F5. The archived L0 Grok review was not read and is not evidence here. Historical sentences in the dossier about that review were therefore not checked.

## Source access

Baseline `fbe46c7477e8eb1f22639b68f08194057325fa59`, raw file bytes:

| Document | Revision | SHA-256 |
|---|---|---|
| specifications/RELATIONAL_SEMANTICS.md | F1 0.4 | `f2acc8a32cb11c003a04d2f559e9623dc7a750e5d8105774b72bf87a0aa61d40` |
| specifications/EPISTEMIC_SEMANTICS.md | F2 0.4 | `cb3a9fc38e4c9624e42e5060a3de9873571b5c0ea51b97e34a8a132eaa714acd` |
| specifications/COMPILATION_SEMANTICS.md | F3 0.4 | `59b6be1d68b4b08c9120a374310965292e9d012709ea80c40320caa0e5edcde8` |
| specifications/STRUCTURAL_COUNTERFACTUALS.md | F5 0.3 | `b765a558e00bd464ab6dad881c7d2a497e003a09b737cdfbcaa1be389f85372c` |
| research/LAB_0_PROTOCOL.md | design 0.3, not run | `47674edcd2ad676dbc7468cb2cbabc1216dcbc334cd75d90eb842b9f4d7596d8` |
| research/L1_PROOF_DOSSIER.md at `57ff9e89` | 0.2 | `d015ff8fad3abe07cf04be8009c57366b81863c46b3db7491fb7f6b5a365ce21` |

No portion of these six files was unavailable. Charter/F4, inheritance notes, and referee supplements were not used as premises.

Separate reviewer calculation, this session, not LAB-0, no external laboratory receipt: Boolean gate tables and the integer range [−1, 2]; closure iteration against nonempty-family intersection and the pending-count worklist on all 1033 rule-subset/seed pairs for n≤2, plus 500 random n=3 instances with duplicate shapes, empty premises, and cycles; equivalence of the dossier witness formula with the strict-earlier predicate on 900 further random instances; the LAB-0 slice arithmetic 562 / 3441 / 16505 / 66020. Those checks constrain the written equalities only.

## Phase A derivations

Notation. Finite fact carrier F, n=|F|, seed S, s=|S|, admitted instances R, m=|R|. Premises are sets. U_e⊆F, one target v_e∈F. Parallel instances stay distinct. T(A)=A∪{v_e: U_e⊆A}, S_0=S, S_{k+1}=T(S_k). Closed means T(Q)=Q.

### 1. Closure

T is inflationary and monotone, so (S_k) is nondecreasing and a repeated value persists. At most n−s steps are strict, so C=S_{n−s} is fixed. Since n≥n−s, also C=S_n. For n=0 the only set is ∅ and it is already fixed.

F is always closed, so the family of closed supersets of S is nonempty. Its intersection I equals C: C sits in every member, and I itself is closed and contains S. The intersection may be empty (n=0, or S=∅ with no empty-premise rule). Nonempty family and empty intersection are different. The empty-family intersection is not used.

C is extensive, idempotent, and monotone under S⊆S′ and R⊆R′ jointly, for the same immutable incidences. Replacement is not inclusion. Withdrawal is not monotone.

Tight empty-premise chain, n≥1, S=∅, rules ∅⇒v_1, v_1⇒v_2, …, v_{n−1}⇒v_n: S_k={v_1,…,v_k} for k≤n, so n−1 rounds are not enough. A fixed program cannot unroll n−s, because s depends on the seed. Unsupported cycles do not create a first reached vertex. Empty premises do fire with no seed, so it is false that every cycle is unsupported.

### 2. Rank and witness

r(v) is the least k with v∈S_k, defined only on C. Seeds have height 0. A rule node has height 1+max(child heights), and max(∅)=0, so an empty-premise node has height 1, not 0. Then r(v) is the minimum derivation height. Unreached vertices have neither a rank nor a finite derivation. Do not replace an undefined rank by 0.

For a reached nonseed, R_v^C is the set of admitted instances targeting v whose premises all lie in C. It is nonempty. With M_e=max({r(u):u∈U_e}∪{0}),

r(v)=min_{e∈R_v^C}(1+M_e),

W(v)={e∈R_v^C: 1+M_e=r(v)}.

This is exactly the set of instances whose premises are all strictly earlier than r(v). It is not a chosen proof, and it excludes later rules. Seed a with a⇒b, a⇒c, c⇒b gives r(b)=r(c)=1 and W(b)={a⇒b} only. Seed a with a⇒b and an unreached z⇒b leaves z unranked and out of W(b). Every reached nonseed has at least one witness. Witness dependencies strictly decrease rank, so that projection is acyclic. A self-loop is never a witness.

An incidence-preserving bijection transports layers, ranks, and the whole witness family, including parallel instances. The swap of two otherwise indistinguishable parallel edges admits no equivariant deterministic selector of exactly one of them.

Queue order, DFS discovery time, and path length are not r. Under a⇒b, seeds {a} and {a,b} have the same closure and different ranks and witness obligations. C0 does not emit C1.

### 3. Worklist

After validation, using set cardinalities: pending[e]=|U_e|, reached A and processed P empty. Admit and enqueue each seed once. Fire each empty-premise rule once and admit/enqueue its target if absent. Pop each queued vertex once, decrement each incident rule once, and when a positive-premise count reaches 0 mark that rule fired even if its target is already reached; enqueue a new target at most once.

At initialization and at completed vertex boundaries: P⊆A⊆C; the queue is exactly A\\P with no duplicates; pending[e]=|U_e\\P|; fired if and only if pending[e]=0; every fired target is in A. The mid-loop state after a partial incidence scan need not satisfy the count identity.

Termination is at most n pops, cycles included. At the end A contains S and is closed, so C⊆A by leastness, while soundness gives A⊆C. Final membership is independent of queue discipline. Pop order is not rank: with seed a and rules a⇒b, a⇒c, b⇒c, r(c)=1 via a⇒c, but a stack can discover c through b.

With a reverse incidence list and O(1) index arrays, time and incidence storage are O(n+m+L), L=∑|U_e|. That bound excludes validation, provenance bytes, non-rule edges, ranks, and witnesses. Duplicate shapes get duplicate counters and one membership bit.

### 4. Circuit

For x,y∈{0,1}, AND(x,y)=ReLU(x+y−1) and OR(x,y)=x+y−ReLU(x+y−1). In the evaluation order sum, then minus 1, then ReLU, every intermediate is an integer in [−1, 2], hence exact in binary64 if those operations are actually performed. A flattened k-ary AND is not in that contract: three zeros give pre-activation −2, even when the Boolean value is right. NOT is unused.

Empty AND is the constant 1. Empty OR is not inserted before the previous bit. A singleton is an identity. Constants and identity wires are not joins. OR(x,0) is an identity and is not counted.

Unrolled synchronous schedule, private binary trees, no cross-rule cancellation of parallel leaves, no constant folding, no deleted rounds: per round,

A=∑_e max(|U_e|−1, 0) AND joins, and exactly m OR joins,

because a vertex of rule-indegree d contributes d binary joins on the d rule leaves plus the previous bit, and ∑d=m. Totals nA and nm logical joins. A≤L, with equality only in trivial cases, so F3's "at most L AND and m OR" is true and is not an AND equality. Sharing or a timed loop changes the static node count; it does not change this unrolled logical-occurrence count. Arithmetic lowering uses a bounded number of scalar nodes per logical join, with coefficients in {−1,0,1}, and those nodes are not already counted by nA and nm.

Balanced trees have AND depth at most ⌈log₂(max(1,p))⌉ and OR depth at most ⌈log₂(1+d)⌉, where p=max|U_e| and d=max indegree, both taken as 0 when the maximum is over an empty set. A separated AND-then-OR schedule therefore has per-round depth at most the sum of those quantities, which is the stated big-O depth bound. The sum is not claimed as the exact critical path of an arrival-time-balanced tree. For indegree 3, one balanced tree on 4 leaves has depth 2, while OR(previous, balanced-OR of the three activations) has depth 3. Boolean associativity equates values, not depths or intermediate traces. The partition scheme changes layout inside that depth bound. n=0 contributes no rounds and no joins.

Three claims stay separate. The schedule graph, the executed program, and the membership output can each be right while another is wrong. An in-place sweep of a chain can match final membership and is not the synchronous trace. Omitting one of two parallel a⇒b OR leaves, even if both leaves alias the same wire, preserves membership and is the wrong program. A decoder that recomputes the closure is not the circuit.

### 5. Epistemic and counterfactual claims

A decoder for K from E exists on the image if and only if E(x)=E(x′) implies K(x)=K(x′), including empty X. This is set existence, not an algorithm. Bits do not recover source history. Narrowing K replaces the contract. Compaction is the same test applied to the composed encoding and the actually accessible referents. F3-P1 is the necessity direction for one fixed program, not a comparison of two programs.

Active seed and rule inclusion is coordinatewise monotone for direct and derived signs. Ledger append is not, because withdrawal appends. Withdrawing the last support of a under a⇒b can delete both, and introduces no opposite token. Another remaining support keeps the seed. Conflict does not create an unrelated token. Flag replay on a valid prefix is deterministic. Dependency-validity, authenticity, and entailment are not obtained from that induction.

A partial map induces a map on the quotient of its domain exactly under representative independence, and it represents applicability on the whole quotient exactly when the domain is also saturated. Pullback of output witnesses is sufficient for preservation and not necessary. On {0,1}², with only the first coordinate observed, the domain "second coordinate = 1" is not saturated. NOT APPLICABLE is not an observed zero.

(j∘i) is defined exactly on D_i∩i⁻¹(D_j). Order matters: if i adds premise p to the only rule and j deletes rules that contain p, the two orders disagree. Reversal is not inverse.

C0-silence is not compositional. Two parallel a⇒b rules, seed {a}: deleting either leaves the closure unchanged and changes the witness set; deleting both changes the closure.

If both maps are saturated and representative-independent for the same intermediate equivalence, the composite is again in that class. Matching types are not enough. Identity on a two-element set, indiscrete equivalence into a discrete equivalence, preserves each factor's own contract and fails preservation in the composite. Applicability can fail too: keep f total and indiscrete, and let g be defined only at 0 with discrete saturation. Then 0 and 1 are indiscrete-equivalent, but only 0 lies in the composite domain.

A cover is deletion-minimal exactly when every member has a private required pair. That is not minimum cardinality. Explicitly, required pairs {(1,2),(1,3),(2,3)}, witness A={(1,2),(1,3)}, B={(1,3),(2,3)}, C=all three pairs: {A,B} and {C} are both deletion-minimal, of sizes 2 and 1. Empty requirements make the empty cover the deletion-minimal cover. Neither fact is a retention or uniqueness theorem.

T is determined by a fixed transcript O on nonempty finite H exactly when T is constant on every nonempty fiber. An empty fiber is incompatibility, not an identified value. A deterministic query partitions a fiber and can only shrink or preserve the set of target values. Splitting mechanisms that share a target value does not narrow that set. Narrowing is guaranteed for every compatible mechanism exactly when every nonempty cell's target set is a proper subset. A direct observation of the target is measurement. Nothing follows about hypotheses outside H, optimal queries, probabilities, learned deliberation, or authority.

## Phase B comparison

No blocking mathematical defect found in dossier revision 0.2, on the claims as qualified by that text.

| Claim | Result |
|---|---|
| P-CL least closure, nonempty family, possibly empty intersection, n=0, joint monotonicity, tight empty-premise chain, n rounds for a fixed program | Matches Phase A. Confirmed. |
| P-RANK height 0 / empty-premise height 1, min-height equality, W via 1+M_e, exclusion of unreached premises and later rules, parallel-witness non-selection | Matches Phase A. Formula checked against the strict predicate. Confirmed. |
| P-TRANSPORT closure and witness transport; quotient well-definedness, injectivity, saturation | Matches Phase A. Confirmed. |
| Partial-map composition when the intermediate equivalence matches, and failure when it does not | Qualified theorem confirmed. See note N1. |
| P-WORKLIST invariants, once-only firing, zero-premise initialization, termination, least-set completeness, order independence, O(n+m+L) hypothesis | Matches Phase A. Confirmed as an abstract algorithm, not as code. |
| P-CIRCUIT logical counts nA and nm, range [−1, 2], refusal of flattened gates, separation of membership from program identity, parallel-leaf omission | Matches Phase A, including the exact join formulas. Confirmed. See note N2. |
| P-EPI monotone extension, non-monotone withdrawal, factorization, replay determinism on valid prefixes | Matches Phase A. Confirmed. The replay sentence is a consequence I had not written out; it is correct and does not prove dependency-validity. |
| P-INQUIRY private-pair criterion, non-minimum cardinality, fiber identification, query images | Criterion and identification theorem confirmed. See notes N3 and N4. |

### N1. Composition prose order

Non-blocking exposition defect, not a false qualified theorem.

The sentences saying that saturation of the second domain gives identical composite applicability, and that output equivalence follows from the second map's representative independence, are true when the intermediate equivalences are the same relation. They are false if those relations merely have the same carrier. The dossier states the missing hypothesis in the next clause and gives a preservation counterexample. The hypothesis has to govern the preceding sentences.

Smallest applicability counterexample, companion to the dossier's preservation example. Let the carrier be {0,1}. Let f be the total identity, with indiscrete equivalence on input and output: it is saturated and representative-independent. Let g be the identity on domain {0}, with discrete equivalence: {0} is a discrete union of classes, so g is saturated and representative-independent for that relation. The composite is defined only at 0, while 0 and 1 are equivalent in f's input relation. Applicability does not descend to that quotient.

No repair of the qualified lemma is required. Moving the match/bridge hypothesis ahead of the inference would remove the overstatement.

### N2. What the gate count is, and is not

Not a defect. Recorded because the review asked for exact counts.

Under the dossier's stated convention (balanced or otherwise binary, previous bit included, no empty inner OR, parallel instances kept as separate leaves, rounds kept, no folding), the logical occurrence counts are exactly

A=∑_e max(|U_e|−1, 0) per round, m OR joins per round, totals nA and nm.

That is the count I derived before reading the dossier. It is not a count of ReLU or affine nodes, not a dense parameter count, and not the static size of a looped schedule that reuses one round body. F3's depth sentence follows as a big-O upper bound on a separated balanced schedule. Exact leaf order, arithmetic-node totals, and the executed DAG are explicitly unfrozen.

The parallel omission control is the right separator: two a⇒b leaves, seed a, delete one leaf occurrence, keep the other even if both alias the same value. Membership agrees. A structural audit that does not count occurrences would wrongly pass. In-place chain evaluation is a second, independent separator of trace from final membership.

### N3. Cardinality example is real, but not written as a pair set

Non-blocking clarity gap. The theorem "deletion-minimal iff every member has a private required pair, and this is not minimum cardinality" is correct. The three-object sketch does not name the required pairs. An explicit witness of the same fact is the pair set {(1,2),(1,3),(2,3)} with the two partial probes and one total probe in the derivation above. Sizes 2 and 1. No change to the theorem.

### N4. Guaranteed narrowing is an equivalence

Non-blocking omission of a converse, not a false direction.

The dossier says guaranteed narrowing requires every nonempty cell to strictly shrink the target-value set. Necessity is correct. Sufficiency is also true, and F5 states the equivalence. A constant response, or a split between mechanisms with the same target value, does not shrink the set. Observing the target directly remains measurement.

### N5. Undefined rank must not be coerced

Not a defect in the written lemma. L1 implementation/validation obligation.

R_v^C is defined by membership in C before M_e is evaluated, and M_e uses the union with {0} only as the empty-maximum convention. If an implementation drops the membership test and substitutes 0 for an undefined rank, then an unreached z⇒b is treated as a rank-compatible witness whenever r(b)=1. That is the hidden equality the rank lemma has to keep shut. The same obligation covers: set rather than bag premises; process-once queues; not reporting pop order as rank; not selecting one parallel witness by identifier order.

### N6. Claims correctly not made

These do not follow from the dossier, and the dossier does not assert them. Later research, or a different contract, not repairs of revision 0.2:

- truth, authorization, authenticity, entailment, or automated dependency-validity;
- that C0 is C1 or C2, or that equal closure determines rank or witness identity;
- deliberative SCC, learned generalization, stochastic identification, or identification outside H;
- that a deletion-minimal cover is a minimum cover or preserves unrelated F2 distinctions;
- that C0-silent interventions compose, or that observational equivalence is graph identity;
- that binary64 execution of an unspecified fused or flattened kernel stays in [−1, 2];
- scientific qualification of any backend.

## What was checked, and what was not

Checked as mathematics: the six proofs named above, the join-count convention, the worklist invariants and their boundary timing, both directions of the witness-formula equivalence, saturation versus image transport, and both failure modes of unmatched partial composition.

Not checked: any executable, DAG, serializer, or structural-audit program, because none is claimed to exist here; Python, platform, or kernel numeric behavior beyond the exact integer range of the stated scalar expressions; the archived L0 review and its historical relationship to this dossier; Lean, which the dossier says was not run; LAB-0, which both documents say was not run. Agreement with this note is not by itself the independent implementation check L1-FREEZE still requires.

## Disposition requested by the dossier's own rule

I find no blocking mathematical defect in revision 0.2. N1, N3, and N4 are optional wording repairs. N2 and N5 are obligations to freeze and validate, already scoped by the dossier to L1-SCHEMA, L1-BUILD, and L1-FREEZE. I do not mark L1-PROOF GREEN, and I do not execute or qualify LAB-0.
