# Independent adversarial review of RSR-26 through RSR-30

Review date: 2026-12-09 (Pacific). Reviewer: Claude Sonnet 5.5, a same-vendor AI reviewer (see §9).
Repository: `etblink/relational-intelligence`. Pinned revision reviewed: `975f77d8a66e6d8e8f092878294ce699694a5f1f`.
Supplement (contextual only): `65e7b1f7b051796de76f7e31087aa4d43f027016`.
Disposition: **ACCEPT_SCOPED_ANALYTICAL_RESULTS_ONLY; REVISE_ANALYTICAL_RECORDS (wording and scope, no result changes); STOP_AT_ANALYTICAL_BOUNDARY; RECOMMEND_GATE_ALIGNED_TARGET_RESEARCH (forward recommendation only).**
No native qualification is awarded. No implementation, candidate, experiment or geometry verdict is authorized or given. The Hopf conjecture is not presumed established and is not rejected. No repository was modified.

---

## 1. Bottom line

1. **Mathematics.** I found no analytical defect that changes a stated result in RSR-26 to RSR-29. Every finite calculation reproduces. Every cited source locus I checked says what is claimed (§6).
2. **Corrections.** There are seven findings (§3). None is blocking. The most consequential is RV-03: the "acquisition–application–revision cycle" framing is stronger than what was computed, because the three stages use three different stipulated example families. The others are precision and citation fixes.
3. **Ordinary inference.** RSR-27 to RSR-29 do not do more than apply ordinary finite inference inside stipulated families, and they say so. Their value is bookkeeping: which things must be kept separate, and which negative controls prevent conflations. That is a legitimate result, but it is not evidence of a capability.
4. **Boundary.** I agree that the abstract-example phase has reached a natural boundary. Every remaining open item is a missing empirical or governance prerequisite, not a gap that another stipulated example could fill. Returning operational priority to L1-FREEZE is within F4 and the L1 activation (§5.4).
5. **Application domain.** The research-network review/revision history is a motivated *source domain*. It is not yet an *evaluation domain*, and no inspected law licenses cross-context transfer there (§5.3, §7).

---

## 2. Scope, provenance and method

- I checked out `975f77d`. I confirmed the blob IDs in RSR-30 §1 and in every source table of RSR-26 to RSR-29 against that revision and against each record's own parent. All match: 0 mismatches over about 75 table entries.
- RSR-26 to RSR-29 are byte-identical at `cdf61f2` (the corpus pin named in RSR-30) and at `975f77d`. The RSR-30 commit changes only RSR-30 itself (+79 lines).
- Canonical README, roadmap, open obligations, L1 activation, knowledge index and charter are unchanged between main baseline `6c38bb7` and the pin. RSR-30 §6's claim of "no changes to tracker, roadmap, …" holds for the repository files I could inspect. I did not inspect issue state.
- Line loci checked: LING_TRANSFER 13–19; F1 8–18, 31, 39–53; F5 20–34, 42, 48; F2 8, 24–28, 34, 59, 65; RSR-3 60–70; RSR-7 23–43, 60–62; RSR-10 21–27, 59–63 (and line 61 for the hidden γ term); RSR-21 §§2–5. All say what the citing record says.
- Donor material read at its pinned commit (anonymous read-only fetch): the SCC3A qualification record in `etblink/math` at `7e4d9a5`.
- I independently re-derived and re-ran every finite claim in RSR-26 to RSR-29 (§6) by exhaustive enumeration, not by transcription.

---

## 3. Findings

Severity scale. **S1** is an analytical defect that invalidates a stated result. **S2** needs a record correction before the result or framing is cited or reused. **S3** is a precision or scope clarification. **S4** is informational or editorial. "Class" separates an analytical defect from a missing empirical bridge.

| ID | Sev | Class | Locus | Finding | Correction |
|---|---|---|---|---|---|
| RV-01 | S3 | Scope/precision | RSR-27 §5; RSR-30 A3 ("reopens some attribution targets while another remains fixed") | After withdrawing the y10 record, the compatible set is {(0,0,0),(1,0,1)} in (α,β,γ), as claimed. The record names D_A(1)=0 as the unaffected quantity. But D_A(1) is a *conditional* contrast. The RSR-10 P22 attribution targets are the *global existential* d_A and d_B, and **both reopen**: d=(0,0) in world (0,0,0) and (1,1) in world (1,0,1). Also reopened: α, γ, D_A(0), D_B(1). Fixed: β, D_A(1), D_B(0). Table in §6. | State the full reopened/fixed set. Do not describe D_A(1) as an "attribution target" that survives. RSR-27 §5's own wording is consistent with this; RSR-30 A3's compression is not. |
| RV-02 | S3 | Scope/precision | RSR-26 §3 (also §5 table row "Nontrivial allowable semantic covering class"); RSR-30 A1 | The trivial-cohomology result is exact for the *frame groupoid* (two centers, mutually inverse ρ_AB, ρ_BA): contractible nerve, H¹(Z)=H¹(Z/2)=H²(Z)=0, β trivial. Verified. It is not a statement about every presentation of P22. The coordinate swap also acts on the four-element *report-value* carrier D={0,1}² with orbits {(1,0),(0,1)}, {(0,0)}, {(1,1)}. The action groupoid D//C₂ has isotropy C₂ at "shared" and "neither", so those two components are BC₂, with H¹(;Z/2)≠0 and β≠0. RSR-26 notes only that shared/neither are fixed. | Add one sentence scoping "no nonzero binary class survives" to the frame groupoid. Record that the report-value action groupoid exists and is *not* licensed as a cognitive carrier either. Its isotropy comes from value coincidence, not from a world symmetry. Any C₂-set with a fixed point would produce it, which is the R4 nonselectivity problem. This does not rescue the Hopf conjecture; it keeps the negative knowledge exact. |
| RV-03 | S2 | Framing/overclaim | RSR-30 §1 ("analytical acquisition–application–revision cycle"), §6; RSR-29 §6 ("completes a coherent analytical cycle") | The three stages use three different stipulated families: RSR-27 uses the RSR-10 Boolean outcome law, RSR-28 uses the RSR-15 transducers plus RSR-8/RSR-18, and RSR-29 uses the RSR-18 signaling model. The one quantity actually *learned* in RSR-27 (γ) is declared non-transferable in RSR-28 §4. The quantity *transferred* in RSR-28 §3 (the bit x₀) is directly measured or supplied, and the law and alignment are supplied. The only acquire-then-transfer instance is the H_shared case from RSR-8, where the bridge is stipulated. RSR-30 §4 itself demands a single coherent interaction contract; the cycle is not one. | Replace "cycle" with "three separately stipulated analytical calibrations that share a vocabulary". State that no single example is carried through acquisition, application and revision. No result in RSR-26 to RSR-29 changes. |
| RV-04 | S3 | Citation | RSR-30 §5, first sentence ("the work RI was founded to assist (F0, roadmap L5/L7)") | F0 (`charter/FOUNDATIONS.md`) contains no statement that RI was founded to assist research-network review/revision. Its aim is to investigate relational organization of intelligence, preserve semantic and epistemic structure, and reason about structural alternatives. The support is roadmap L5 ("Research-network application") and L7 ("useful research capability"). The roadmap states that L2–L7 "remain proposed and require review and authorization". | Cite roadmap L5/L7 as *proposed* gates. Drop the F0 attribution or cite only F0's provenance and negative-knowledge principles. Say that application priority is an owner decision. |
| RV-05 | S4 | Framing | RSR-27 title and §3; RSR-30 A2 | The only participation advantage established is protocol *inclusion* (W^P_k ⊆ W^A_k). In the worked example, "participation" means that one more input row, (1,1), is selectable. A passive observer given that row knows the same thing, which RSR-27 acknowledges. No result separates participation from richer passive data. There is no positive state-changing example; N6 is a negative control. | Say once in RSR-30 A2/A3 that the advantage is access-relative only, and that no state-changing positive case exists. |
| RV-06 | S4 | Editorial | RSR-30 §3 A6 row ("failure fiber k⊕b⊕e=1") | The fiber holds at (m,a)=(0,0). RSR-30 §3's trailing note covers this; the row itself omits it. I also checked the RSR-29 caveat that the normal-law table differs from RSR-18's fixed-request delivered-message intervention. The distinction is correct. In this deterministic family the conclusion is unchanged under either semantics, because success depends on the delivered message only through the request and the destination. The correction is bookkeeping and does not weaken the nonidentifiability. | Add "at (m,a)=(0,0)" to the row. Optionally note robustness under both intervention semantics, within the stipulated family. |
| RV-07 | S4 | Wording | RSR-30 §4 ("These are necessary selection criteria") | Necessity is asserted, not derived. The six items read as sensible proposed criteria, not consequences of RSR-26 to RSR-29. | Say "proposed selection criteria" or justify necessity item by item. |

**Not findings, checked and cleared:** provenance and blob pins; the R4-correction compliance notes in RSR-30 §3; SCC3A usage in RSR-29 §4 (verified in §6); RSR-26's refusal to manufacture a one-object loop (it follows the joint R4 disposition §4 item 2).

### Missing empirical or governance bridges (not analytical defects)

| ID | Missing prerequisite | Where it matters |
|---|---|---|
| MB-1 | No acquired law is transferred to a different relationship under a *justified* bridge. F2 line 8 says no cross-context evidence bridge is admitted in the initial fragment. | RSR-28 §5 table, correctly self-described |
| MB-2 | No state-changing participation with an independent distinct-policy participant. | RSR-27 §4 final paragraph (self-disclosed) |
| MB-3 | No natural transferable invariant in the research-network domain (§5.3). | RSR-30 §5 |
| MB-4 | No actual candidate, no use mechanism, no pre-reveal commitment, no independent adjudicator. | RSR-30 §4 items 2, 3, 5 |
| MB-5 | As-of leakage, rights/provenance and independence of the historical record are unresolved. | Supplement §3 (self-disclosed) |
| MB-6 | No human or formal assurance; no full prior-art audit. | RSR-30 §7 (self-disclosed) |

---

## 4. Claim-by-claim verdicts (R30-A1 to A7)

| Claim | Verdict | Basis |
|---|---|---|
| **A1** (RSR-26 §§2–4) | ACCEPT with RV-02 scoping | ρ_AB=c_B∘c_A⁻¹ and ρ_BA are mutually inverse on typed copies, checked on all 4 worlds. The two-object pair groupoid has |Hom(x,y)|=1 and a contractible nerve. The action groupoid of a free transitive C₂-action on two points is equivalent to the pair groupoid, not to BC₂, and I agree with that. Associativity ⇔ L_aR_b=R_bL_a is correct, and LING_TRANSFER line 15 does not require associativity. The F1 parallel-edge swap is a genuine order-2 presentation automorphism with no equivariant single selector (F1 line 45). The real-cover route stays "blocked, missing source law", not refuted. The result is also a corollary of RSR-21 §3's tree case (r=|E|−|V|+1=0) and the common-anchor no-go (RSR-21 §4), as RSR-26 §3 says. |
| **A2** (RSR-27 §§2–3) | ACCEPT | Historical-tag monotonicity holds for tag-preserving transitions: 300 random models, 0 violations. The N6 erase example shows the current-state set collapsing to {C} while the origin set stays {A,B}. Nested-protocol inclusion W^P_k ⊆ W^A_k: 0 violations in 300 models, with strict separation in 198/300. "Fixed deterministic policy identifies the target on every run ⇔ transcript sets of distinct target classes are disjoint" checked in 200 static models. RV-05 applies. |
| **A3** (RSR-27 §§4–5) | ACCEPT with RV-01 | D_A(b)=α⊕γb and D_B(a)=β⊕γa hold in all 8 worlds. The isolated contrasts (0,1,0) leave exactly γ free. The four-point table determines (α,β,γ) uniquely, and the table in RSR-27 §4 is exact. The withdrawal replay is exact. The H₀ incompatibility is exact. The all-outcomes reachability caveat (B may never play 1) is correct under the P7 semantics. |
| **A4** (RSR-28 §§2–3) | ACCEPT | p(u⊕a,v)=p(u,v)⊕a gives trace equivalence for all words up to length 8 and all four N-states. The closed form b_i=x₀⊕(⊕_{j<i}a_j), x_n=x₀⊕(⊕_{j<n}a_j) matches. The worked example (outputs (1,0), endpoints {(1,1),(0,0)}) and the unaligned case (outputs (0,1) and (1,0) both possible) are exact. A fixed N-state reaches exactly 2 of 4 states. The substitution is within the same environment only, as stated. Deriving unmeasured responses from a supplied law is different from learning the law, and RSR-28 §3 says so. RV-03 applies. |
| **A5** (RSR-28 §4) | ACCEPT | XOR/OR agree on 3 of 4 inputs and differ at (1,1). The E4 matching has exactly 2 perfect matchings with w→t forced. After restoring (u,t) there are 3 matchings. The preimages of t are {w,u} and never v. Property transfer is determinate iff q(u)=q(v) at the ambiguous slots. RSR-28 does not discuss that s also gains preimage w after restoration; this does not affect its claim about t. |
| **A6** (RSR-29 §§2–5) | ACCEPT with RV-06 | The chain q=m⊕k, r=m⊕k⊕b, t=a⊕r, f=t⊕e equals m⊕a⊕k⊕b⊕e on all 32 combinations. The fiber is the four odd-parity triples. All four have the same full response table f=m⊕a⊕1, and any (m,a) schedule gives identical report sequences. A single-fault restriction leaves 3 explanations. (B,T) is injective on the fiber. B alone and T alone each leave k ambiguous. k=b⊕t and e=1⊕t. The four-outcome map in §5 is exact. {B,T} covers all 4 k-differing pairs with 2 private pairs per witness, so it is inclusion-minimal for k. A single witness K=k would also separate them, so minimal does not mean minimum; RSR-29 says "not indispensable". Incompatibility versus error attribution is handled correctly in §§3 and 5. |
| **A7** (RSR-27–29, F2/P9) | ACCEPT | Consistent with F2 lines 28 and 59 (cached closure is not a seed; revision is not monotone) and RSR-4 N9/P11 (identical current beliefs hide different justifications; static intersection is not a stateful replay theorem). |

---

## 5. The questions RSR-30 §7 asks specifically

### 5.1 Do RSR-27 to RSR-29 do more than apply ordinary inference?

No. Their content is consistency filtering over a finite hypothesis family, quotient and factorization conditions, finite Boolean algebra, and perfect-matching edge analysis. The records say so (RSR-27 §6, RSR-28 §5, RSR-29 §6). I verified that nothing in them requires a mechanism beyond a version-space filter or a belief-state planner. Their added value is the explicit list of distinctions kept apart, and the exact negative controls (N6, N9, H_independent, the parity fiber). I did not search the literature (§9); the constructions are standard enough that I expect prior art for each.

### 5.2 Conflations of passive data, measurement, assumption, acquisition, use, change and revision

I found no uncorrected conflation in the *mathematical* records. The authors consistently flag direct measurement (T, B, x₀, and the (1,1) probe), supplied laws and alignments, and stipulated families. The residual conflations are in framing: RV-03 (three families presented as one cycle) and RV-05 (access difference presented as participation).

### 5.3 Is the proposed application independently motivated, and does any inspected law license the needed transfer?

- **Motivation.** Partly. Roadmap L5/L7 name a research-network application, but they are proposed gates (RV-04). The supplement shows the domain does contain real revision episodes with preserved scope.
- **Licensing.** No. F2 line 8 admits no cross-context bridge. RSR-28 §5 says no natural real-system law is established. The inspected laws (P15/P19 transducer bridge, E4 property transfer, H_shared) are intra-model and supplied. The supplement's "lessons", such as distinguishing target from evaluation machinery, are scoped heuristics or procedural norms. They are not transport laws in the F5/F2 sense. Making one an F2 *rule* would supply the bridge by adjudication; it would not demonstrate that a candidate *acquired* it.
- **Missing prerequisites (not a laboratory design).**
  - A stated invariant, with the justification for why it carries between two reviewed contexts.
  - An independent adjudicator for what counts as a genuine dependency or discrepancy.
  - As-of state and candidate-visible evidence with no later-resolution leakage.
  - Rights and provenance clearance for reviewer material.
  - Separation of candidate, author and adjudicator when the same AI vendors co-authored the history.
  - Enough independent event chains that a contrast is not anecdotal.

### 5.4 Is the gate recommendation within F4 and the L1 activation?

Yes.

- The recommendation is to stop new abstract examples, obtain independent review of RSR-26 to RSR-29, and return operational priority to L1-FREEZE.
- This matches the AGENTS.md instruction to work on the authorized gate. L1 is the sole active gate, and L1_ACTIVATION says "no speculative future-gate issues"; RSR-30 opens none.
- RSR-30 §6 correctly reserves gate and scope changes and actual realizations to the owner (F4 §1).
- Current state: L1-FREEZE is IN_PROGRESS and FZ-PRECHECK is BLOCKED (OPEN_QUESTIONS), as RSR-30 states.
- RSR-30 describes itself as same-context consolidation. F4 §2 requires that same-context review not be labeled independent verification, and RSR-30 respects that.
- Caveat: referring to "later L3 and L5 design" is a forward pointer to gates that are still "proposed". It is acceptable as long as it stays a pointer.

---

## 6. Reproducible calculations

- Script 1: `rsr_checks.py`, 34 assertions, pure Python standard library, deterministic (random seed 20261209).
  - Run with `python3 -I rsr_checks.py`.
  - Result: 34 pass, 0 fail.
- Script 2: `rsr26_extra.py`, run with `python3 -I rsr26_extra.py`.
  - It checks that ρ_AB and ρ_BA are inverse.
  - It lists the swap's orbits and fixed points on D.
  - It checks the frame-groupoid hom-set sizes.
  - It shows that the Bockstein class of the C₂ generator is nonzero (it is the generator of H²(C₂;Z)=Z/2).
- **Test bug disclosed.** My first run of the tag-monotonicity test failed (65 violations). The cause was my test, not RSR-27: the random models did not preserve the immutable tag, which RSR-27 §2 requires. After constraining transitions to preserve the tag, there were 0 violations. The first run is retained here so the failure is visible.

**RV-01 table (after withdrawing the y10 record; worlds (α,β,γ) ∈ {(0,0,0),(1,0,1)}).**

| Target | Values over the two worlds | Status |
|---|---|---|
| α | {0,1} | reopened |
| β | {0} | fixed |
| γ | {0,1} | reopened |
| D_A(0) | {0,1} | reopened |
| D_A(1) | {0} | fixed |
| D_B(0) | {0} | fixed |
| D_B(1) | {0,1} | reopened |
| d_A (global existential) | {0,1} | reopened |
| d_B (global existential) | {0,1} | reopened |

**SCC3A source check (RSR-29 §4).**
- The qualified record in `etblink/math` at `7e4d9a5` has blob `d6727f78…`, matching the "receipt" blob cited in RSR-21.
- Its source blob `e7e737fa…` exists at `lean/OAI/MathematicalPhysics/StandardModel/Contrib/Kotler/SMD1SCC3PrivatePairIncidence.lean`.
- The record lists five theorems, including `uniform_minimal_iff_private` and `inclusion_minimal_iff_private`, with run 44410857114.
- It states that a private pair establishes indispensable inclusion-minimality and not the fewest measurements. That is the ceiling RSR-29 uses.
- I did not re-run Lean or inspect the source file's proof.

---

## 7. Historical supplement (contextual only)

Spot-checks I could perform at the pinned donor commits:

- The FCP operation registry parses to 92 rows and has no date field, so chronology must come from git metadata, as the supplement says.
- Every blob ID I checked matches: registry, CURRENT_STATE, EPISTEMIC_RULES, COMPARISON_PROTOCOL, and the FCP-2, FCP-18, 0.2.1 and recurrence handoffs.
- In the math repo, the E-M7-001 RED/GREEN, GM5E6 R1/R2, scoped release and network-exit records all match their cited blob IDs.
- The facts I could read agree with the supplement.
  - E-M7-001: 36 of 144 entries were syntactically nonzero but zero after expansion, and the hypothesis, battery and tolerances were unchanged.
  - GM5E6: R1 timed out at job 9,167 of 9,167 after 200,000 heartbeats, and R2 kept the theorem statement byte-identical.
  - R2 passed the 9,167-job build.
  - The zero-mode trial-sequence existence remains open.

**Assessment.** The records provide real, dated cases of failure, alternative explanations, repair with unchanged acceptance criteria, and residual obligations. These closely mirror RSR-29's "preserve valid source knowledge while reopening target inference". It is a scientifically meaningful *source of cases and negative knowledge*. As an *evaluation domain* it is not ready, for these reasons:

- **Leakage.** Later resolutions and current indexes expose the answers.
- **Independence.** The history is AI-coauthored and adjudicated inside the same program.
- **Retrospective.** There is no intervention on a candidate.
- **No transport law.** Transfer across episodes rests on shared heuristics, not a derived law.
- **Small, heterogeneous sample.** Roughly a dozen selected episodes, and most are failures of apparatus rather than of a target claim.

Not verified: git chronology (I used a shallow fetch), GitHub Actions run contents, the FCP-18/0.2.1/recurrence handoff text beyond blob identity, and the Family 270-B items.

---

## 8. Stopping boundary

I judge the boundary appropriate. Everything in RSR-26 to RSR-29 is internally closed. The listed remaining work is empirical or governance work: grounded participation with a distinct policy, a natural transferable law, independent adjudication, rights clearance, and candidate causal use. More stipulated examples cannot supply those, and RSR-30 correctly declines to build them. The geometry hold in RSR-26 is also appropriately scoped as "held until a natural source law exists", not "rejected" (but see RV-02 for scoping the negative result).

Conditions on my agreement:

1. Apply RV-03 before anyone cites the "cycle" as a result.
2. Apply RV-01, RV-02 and RV-04 as corrections or controlling notes. The records can stay immutable, as the repository practices elsewhere, with a disposition note pointing to them.
3. Independent review of RSR-26 to RSR-29 by a reviewer outside the project's model families remains outstanding. This review does not satisfy it (§9).

---

## 9. Assurance limits

- **Same vendor family.** I am a Claude model, and the project's records and earlier AI reviews are by Claude- and Grok-family assistants. Correlated errors are possible. I make no claim of vendor independence, and F4 says model names do not establish independence.
- **Not human or formal assurance.** I ran no Lean and no proof checker. All calculations are finite enumerations I wrote, which have not themselves been independently reviewed.
- **Reading earlier reviews.** I read the R4 joint disposition because RSR-26 to RSR-30 treat it as controlling. I formed the findings above from the records and my own computations, not from earlier reviewer verdicts on RSR-26 to RSR-29 (there are none).
- **Coverage.**
  - I did not fetch the frozen NFC LING TeX; I relied on the RI-side LING_TRANSFER note.
  - I did not audit all RSR-0 to RSR-25 records, only the sources cited by RSR-26 to RSR-29.
  - I did not inspect issue/tracker state.
  - I did no systematic prior-art search.
- **Supplement.** Verified only as described in §7. It remains contextual and was not used to support any of the seven mathematical review claims.
- **Scripts.** They live outside the repository. I did not modify any repository.
