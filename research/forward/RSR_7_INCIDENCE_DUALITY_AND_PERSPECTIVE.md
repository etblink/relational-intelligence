# RSR-7 — Incidence duality, symmetry and relational perspective

2026-12-09 Pacific. FORWARD_RESEARCH / ANALYTICAL_PROPOSAL / NOT_RUN / NOT_QUALIFIED.
Owner requested revisiting VIDEO-002 and investigating relevance to self/other identification. Parent [RSR-6](RSR_6_REVISED_RESEARCH_DIRECTION.md), exact revision [b2a08085be59bc83aad46dd17cc59d2d7c19dac0](https://github.com/etblink/relational-intelligence/commit/b2a08085be59bc83aad46dd17cc59d2d7c19dac0). Main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. Original integrated RSR-LAB-0 remains blocked; no implementation or experimental authority.

## 1. Source intake and limits

Reopened owner-supplied `incidence-before-identity.txt` and earlier `VIDEO_002_INCIDENCE_BEFORE_IDENTITY.md` from the research file library (VIDEO-002, 18:47). The memorandum records agreement of two normalized transcript versions, sampled visual analysis and prior finite replay. This turn inspected the complete transcript and memorandum, not original audio or frames. Repository searches for the precise video memorandum did not locate a canonical donor path; do not invent a pin or assert repository provenance. The following source-exact block table and timestamp index allow the mathematical construction to be checked without access to the video. Obtain an immutable donor link before relying on source artifact identity for qualification.

- 01:39: typed incidence structure (P,L,I), with I subset P x L.
- 03:34: Levi graph preserves incidence with its bipartition marked.
- 04:49: exchange points and lines; the matrix transposes and the projective plane join/intersection axioms exchange.
- 06:19: quotient by equality of incidence neighborhoods.
- 08:30 and 09:17: Fano plane and equivalent block-design interpretation.
- 12:47: recorded meetings and causal links, not full metric/dynamics.

Transcript (normalizing transcription's "incidents" to "incidence"): "So being a point isn't an intrinsic identity, at least as far as incidence can tell. It's a role, a place in a pattern of relationships." This is the source motivation, not a theorem about consciousness. The earlier memorandum independently distinguishes literal identity, fixed-label neighborhood equivalence and automorphism orbits. It notes that the Fano plane has seven different neighborhoods yet a single point orbit. It also warns that quotienting loses multiplicity, unweighted incidence fails to determine algebra signs/norm or dynamics, and the video’s broad HoE claim is a hypothesis. Preserve those limits.

Mathematical precedent: finite projective plane duality and GL(3,2) automorphisms are classical; see [L. Babai, Algorithms in Finite Groups, problem set 2](https://people.cs.uchicago.edu/~laci/11groups/problems2.html) and [Fano plane summary](https://en.wikipedia.org/wiki/Fano_plane). Conceptual precedent: [Self-Locating Beliefs, Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/archives/fall2024/entries/self-locating-beliefs/), centered worlds and de se belief (Perry/Lewis); literature intake limited to overview/search excerpts. This is an application of known mathematics, not a claim of original geometry, epistemology or a complete prior-art review.

## 2. Distinguish three operations

Let G=(P,L,I) be finite typed incidence. Row profile N(p)={l:(p,l) in I}. Literal equality implies equal profiles. Equal profiles imply that swapping the two points while fixing every line is an automorphism (assuming no other attributes); distinct points may have equal profiles. The converse from orbit equality to equal profiles is false since a general automorphism also permutes lines. If additional marks, weights or causal attributes exist, include them in the declared structure before defining equivalence.

The formal dual is G^d=(L,P,I^T). Dualizing twice gives G. This operation exists for every incidence structure; self-duality requires an incidence-preserving isomorphism to its dual, not automatic. For projective planes, join and intersection axioms exchange. A duality is not a proof that a point literally equals a line, or that a cause equals its effect. When a bipartite graph is connected with at least one edge, its two color classes are determined up to exchange; disconnected components can exchange independently if no markings prevent it. Even knowing the classes does not intrinsically designate which is called points.

For RI, distinguish presentation relabeling (transport everything), actual changes to causal relations (possibly different world), and change of observer perspective (recenter). These are not interchangeable. Point-line duality motivates investigating reciprocal perspectives, but is not itself a theorem about self/other or time reversal.

## 3. RSR-P12 — Structural distinguishability does not imply self-location

Fix an isomorphism class of finite typed structures G, with a declared eligible vertex set V(G) preserved by every isomorphism. An intrinsic single-valued selector F assigns a vertex F(G) in V(G) and is equivariant under every isomorphism f:G->G': F(G')=f(F(G)).

**Fixed-point criterion.** Such a selector on the isomorphism class exists iff at least one eligible vertex v is fixed by every automorphism of a representative G0. Necessity: take f in Aut(G0). Sufficiency: choose a fixed v in G0 and transport it by any isomorphism f:G0->G; two such transports differ by an automorphism of G0, so the value is well-defined and equivariant. This is a set-theoretic existence argument, not an efficient canonical labeling algorithm. Multiple fixed vertices may permit multiple selectors; existence does not identify an observer. A transitive nontrivial eligible orbit alone does not permit a selector in that orbit. Orbit-valued or set-valued outcomes may be correct.

**Second limit (binding).** Even if a structure has a unique invariantly distinguished vertex, it does not follow that this vertex is the candidate's own position. Consider two centered worlds (G,p) and (G,q), p!=q, with exactly the same uncentered observations and admissible query responses, independent of the binding. The target of locating the observer differs; no deterministic uncentered estimator can be correct on both (RSR-P1/F5-P3). This remains true even if p and q have unequal degrees or belong to different orbits, as long as both bindings are admissible and not observable. Knowing the entire network is not knowing which role one occupies. An externally grounded role-binding relation, or informative interaction, is needed. No assumption of an intrinsic metaphysical identity follows. This is closely related to classical self-locating belief and the earlier RSR-N1, not a separate novel impossibility theorem.

## 4. RSR-E1 — The Fano plane as a calibration example

Source-exact blocks from the VIDEO-002 table (09:30): ABD, BCE, ACF, AEG, BFG, CDG, DEF. Represent A=1, B=2, C=4, D=3, E=6, F=5, G=7 as the nonzero vectors of F2^3, with binary digits as coordinates. Each block is {u,v,u+v}, the nonzero points in a two-dimensional subspace. The representation is a mathematical model of the source table, not a physical geometry for RI.

Every two distinct points share exactly one line; every two distinct lines meet in exactly one point. Each point and line has degree 3, and all seven point profiles are distinct. The type-preserving group GL(3,2) has (8-1)(8-2)(8-4)=168 elements, since an invertible map is specified by the ordered independent images of a basis. It acts transitively on nonzero points and lines, and on ordered distinct point pairs (two distinct nonzero vectors over F2 are independent, extend to bases). This establishes the transitivity required here without a new computational run. The earlier VIDEO-002 memorandum reports a separate enumeration of 168 block-preserving permutations; not rerun in this turn.

For a nonzero normal vector n, identify line L_n={x!=0 : x dot n=0 over F2}. Nondegenerate symmetric dot product gives the polarity p_x <-> L_x; x dot n=0 iff n dot x=0. It exchanges the two parts while preserving incidence. Thus an untyped Levi graph has at least these part-exchanging automorphisms in addition to the type-preserving group. Connectedness implies each graph automorphism preserves or swaps both parts; composition with the polarity converts any swapping map to a preserving map. Every type-preserving automorphism is determined by a point permutation preserving lines, hence preserves sums of distinct nonzero vectors and extends linearly fixing zero. Consequently the untyped Levi graph has exactly 336 automorphisms, transitive on its 14 vertices. No unique point or line can be selected using only the symmetry-invariant untyped structure.

### Relational anchoring and orbit refinement

| Evidence structure (marks available) | Point orbits under remaining automorphisms |
|---|---|
| Typed unmarked Fano plane | 7 |
| One marked point p | 1 (p), 6 (all others) |
| One marked line l | 3 (incident), 4 (not incident) |
| One marked incident flag (p,l), p in l | 1 (p), 2 (other points on l), 4 (off l) |

These are sizes, not identities or probabilities. For the point row, transitivity on ordered distinct pairs suffices. For the line row, any nonzero vector on the plane can be mapped to any other by an invertible linear map preserving the plane; an off-plane vector extends its basis, so all four off-plane vectors are likewise interchangeable. For the flag row, choose a basis e1=p,e2 in l independent of p,e3 outside l. The flag stabilizer fixes e1, sends e2 to e2 or e2+e1, and sends e3 to e3+u for any u in l. Its 8 elements act transitively on the two remaining on-line points and the four off-line points, fixing p. The classes are distinct because equality with p and incidence with l are invariant. Dual statement holds for line orbits after swapping point/line meanings.

Important: a marked point is already a supplied distinguished point. It cannot serve as evidence that a candidate discovered its own position. A marked line produces only a 3/4 relative classification, not a unique center, even though fixed-label point profiles are all different. The flag example shows how extra relations refine symmetry, but not that an actual observer is bound to its point. An external marking is a control. For a scientific RSR test, ask what information can be acquired through interaction and whether it actually bears on the binding. Marks cannot be inserted after failure merely to encode the desired target.

Multiplicity caution: orbit quotient, neighborhood quotient, and observer-relative classification are different. Retain original cardinalities, transport and provenance as required by F2/F4. A quotient is task-relative; no ontology or deletion authority follows.

## 5. RSR-P13 — Perspective-relative predicates and covariance

For a set of possible centers C and objects X, an independently defined typed relation R subset C x X gives an incidence profile R_c={x:R(c,x)}. Given an allowed bijective transport (f_C,f_X) preserving R, f_X(R_c)=R'_(f_C(c)). Thus a predicate of the form "related to this center" is covariant under a change of presentation. Its value at a fixed object need not remain unchanged when the actual center changes. This distinction is critical: simultaneous relabeling is a representation change, recentering may change the proposition. The formal converse relation R^T exchanges the questions "which objects relate to c?" and "which centers relate to x?" but generally has different domain and target meaning; even when isomorphic, no causal reversal follows.

For example, in the Fano plane mark a line l. The predicate incident-to-l partitions points into a triple and its complement. Change l to a distinct l'; exactly one point lies on both, two are in l only and two in l' only, and two lie on neither. The same point can occupy different relative roles under different centers while the unmarked incidence structure remains unchanged. This is an elementary example of context dependence, not a self/other label. Its dual is the family of lines through a point.

More generally, an observer-event relation E between candidate local event records and possible process roles can restrict a hidden binding. Let H be a stipulated admissible family of worlds with independently defined binding b(h). With a fixed protocol (including policy/exogenous factors) and transcript t, the set {b(h):h admissible and transcript(h)=t} is the appropriate evidence-relative target (P1). A relation compatible with several bindings permits ambiguity. Do not confuse the supplied evaluator target, the event marker available to the candidate, and the acquired evidence that connects them. If the event marker itself contains the target, the test is a lookup/leak control, not self-recognition.

## 6. Consequences for revised RSR-6

Propose an additional *perspective acquisition* design stratum before scientific attribution/utility testing:

| Control | What it distinguishes |
|---|---|
| Uncentered structure, fully symmetric possible bindings | Must report ambiguity or an orbit; no arbitrary self-selection |
| Asymmetric structure, unobserved binding | Unique structural role does not imply that role is one's own |
| Externally marked center with known mapping | Supplied-index baseline, not acquired identity |
| Local event evidence with uncertain routing | Infer possible bindings from observed relations; include zero/one/many compatible roles |
| Reciprocal processes exchanging perspectives | Preserve shared causal facts under transport, correctly recenter own/other assertions |
| Same access/transcript and differing binding | Exact impossibility control; no method has an informational advantage |
| Different access histories to same graph | Compare access advantage against inference/representation advantage |

A potential concrete family is a typed process/event/interface hypergraph in which processes emit, receive, relay and jointly generate events. Local observations carry event records but no evaluator-side process binding or routing answer. Hidden world truth includes a declared binding and causal response functions; evidence may identify some relationships but not the whole process. A second process has its own observation channel. Exchange both candidate perspective and permitted observations; causal attribution may recenter while underlying causal dependence remains consistent. Include independent contrasts (RSR-6), masked routing, delayed echo, shared control, authorship vs causal dependence, and no unique center cases. Define candidate-visible input, anchors, causal intervention domain, evaluator ground truth and admissible transformations before scoring. A structure alone without relation types cannot distinguish direction, authorship, time or authority; the VIDEO-002 support-vs-dynamics negative controls warn against claiming otherwise. If event records directly encode source identity or other answer fields, treat them as explicit supplied evidence or leakage, not discovered self-knowledge.

Do not declare that this solves the review blockers. The Fano example is a public analytic calibration, not a scientific test or an out-of-sample benchmark. The scientific contrast, baseline family, loss, threshold, structured held-out generator and authority remain open. Established methods for graph symmetry, centered-world reasoning and causal identification are appropriate baselines; no guarantee of superiority. RSR-6 Path B remains proposed, not an active gate.

## 7. Review and next obligations

- Review P12 fixed-point selector on a declared isomorphism class, binding counterexample, and P13 covariance. Cross-link P1/F5-P3 rather than counting them as independent evidence.
- Independently verify Fano orbit counts, polarity and marked/unmarked distinction; explicit group calculation is analytical here, no new enumeration performed.
- Formulate an exact two-perspective causal process/event model with independently justified binding relation and allowed interface contrasts, including non-identifiable cases. Compare against generic centered hypothesis filtering and causal discovery. Investigate whether there is a nontrivial scientific contrast rather than merely renaming classical self-location.
- Preserve a separate typed source crosswalk to VIDEO-002 after locating its donor revision. Do not import unproved HoE/Hopf/quantum claims or imply physical relevance.
- Await reviewed scope, exact model/schema, comparative estimand and independent reassessment before any implementation. Neither reviewer has reviewed RSR-7. Original RSR-LAB-0 blockers remain open.

Same-context analytical review: distinguished dualization from self-duality; type-preserving from untyped group; profile from orbit; fixed-point from observer binding; marking from evidence acquisition; relabeling from recentering and causal intervention; source claims from new derivations. No executable tests, laboratory run, new model access, Lean proof, CI, VPS or other repository changes. Main, L1, LAB-0 and RSR-0–6 remain unchanged.
