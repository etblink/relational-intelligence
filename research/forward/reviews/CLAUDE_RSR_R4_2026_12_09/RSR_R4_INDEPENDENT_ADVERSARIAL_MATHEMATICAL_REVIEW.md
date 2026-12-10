# Independent adversarial mathematical review of RSR-18 through RSR-24 (RSR-25 request)

Reviewer: Claude Sonnet 5.5 (Anthropic), single reviewer, 2026-12-09. Finding IDs R4-01 onward as suggested in RSR-25 §4.
Reviewed: `etblink/relational-intelligence` at `7e4a316b8986ffcfa7e1e5e5c11ad024508c0726`; primary document `research/forward/RSR_25_MATHEMATICAL_CONSOLIDATION_AND_REVIEW.md`.
Donor sources read at the pins RSR-25 names: `etblink/math` `7e4d9a5aaf88392d597a87dc5f7cc0452a3e25b3`, `etblink/Nested-Fibrational-Cosmology` `ed3047c2cbc0abc34d2549dd27754e4d3d05af78`.

## 0. Disposition

**ACCEPT_SCOPED_ANALYTICAL_RESULTS_ONLY, combined with RECOMMEND_NARROW_SOURCE_ADAPTER_RESEARCH** (one question, §7).

- I found **no BLOCKING defect** in any mathematical claim R25-A1 to R25-A8 as stated, with its hypotheses.
- I found 18 findings, all SCOPE or EDITORIAL: overstated labels, missing context, and wording to correct before reuse. Two confirm real errors or gaps in the **donor** CRYST text, which RSR-22 already flags correctly (R4-10, R4-11).
- If the Project Lead treats the EDITORIAL and SCOPE corrections to RSR-19/20/23/24 as prerequisites for reuse, then REVISE_ANALYTICAL_RECORDS applies to exactly those lines and no more.
- The present mathematics establishes **representability and non-selectivity** of Hopf-type structure. It does **not** establish cognitive necessity (§6).
- The owner conjecture is **neither validated nor rejected**; it remains open and untestable until a source-law adapter exists.
- All four classical Hopf fibrations are preserved throughout, with their very unequal mathematical status stated explicitly (R4-05).
- This review awards **no native qualification** and **no implementation, code, CI, experiment, native-gate or laboratory authorization**.

## 1. What I did, and what I did not read

- I cloned the primary repository at the pin and read RSR-25 and RSR-18 to RSR-24 in full.
- I did **not** read the RSR-12 to RSR-17 bodies beyond the parts RSR-18 to RSR-25 quote. I did **not** read anything under `research/forward/reviews/`, or any prior reviewer's output, so this review is independent of them. I did read the file name `JOINT_DISPOSITION.md` and verified its blob hash only.
- **Blob and receipt verification (all matched).** Every blob hash I could check against a git object matched the claim:
  - the seven RSR record blobs, at both the corpus pin `ed43fca` and HEAD;
  - `LING_TRANSFER` b20197f, `SCC_CONTINUITY_TRANSFER` 405d662, `STRUCTURAL_COUNTERFACTUALS` 9cae862 and `JOINT_DISPOSITION` 4a0ffde;
  - the donor sources SCC1 b78f942, SCC2 1f3aecd, SCC3A e7e737f, SCC3B0 8417daf, P9A0 bf5eb55, W0H1B-R2 9139fba, IBI native 0b82625 and D69 db6cba9;
  - the three importing consumers d30bf2d, 6756ffc and 5b8be75, and the SCC2 consumer 24bcb7c (RSR-19 says this one was "not separately fetched"; it exists and matches the receipt);
  - the receipts SCC1 82f20e5, SCC2 68cca5e, SCC3A d6727f7, SCC3B0 b514ead, P9A0 a61c802, D69 8666aef, W0H1B-R2 69aec52 and IBI 1d49f09;
  - the atlas seed 11b1000, the NFC LING blob 4d647ba and the NFC CRYST blob 1d660cc.
- Run IDs and tested commits in the receipts match RSR-19 and RSR-24: 44403273333, 44407657796, 44410857114, 44414707214, 44464409223, 45048282121, 44164974919 and 43733883094. I did not re-run any CI.
- **Lean was not built.** I read the Lean statements and proofs as text. All numerical claims below come from my own independent brute-force Python (§9), not from Lean.
- **CRYST** was read at the loci cited below, not adjudicated as a whole. Book III (UCTI) was not read.

## 2. What the corpus actually establishes

1. **Elementary logic, formally checked** (SCC1 to SCC3A). Uniform separation equals coverage of every cross-family pair. Inclusion-minimality equals a private pair per retained witness. The statements are quantified over arbitrary `Model` and `Obs` and are correct as written.
2. **Finite identifiability tables** (A1 to A3). They are correct and independently reproduced. They are ordinary latent-parameter identifiability in supplied hypothesis classes.
3. **Standard topology and linear algebra on a supplied base** (A4, A6, A5):
   - signed-graph balance and switching;
   - 2^r cover classes;
   - rank–nullity query bounds;
   - CW cover extension;
   - the integral-lift condition;
   - the textbook homometric pair.
4. **Standard Clifford algebra on a chosen index triple** (A7, A8). It is correct and reproduced for all 504 ordered triples.
5. **Nothing links any of this to a relational-intelligence carrier.** No RI carrier, topology, transport law, observable or composition law is supplied.

## 3. Findings

Severity vocabulary follows RSR-25: BLOCKING (for claimed scope), SCOPE, EDITORIAL. There are no BLOCKING findings. "Donor" means the frozen NFC CRYST text, which RSR-22 only cites.

| ID | Severity | Where | One-line finding |
|---|---|---|---|
| R4-01 | SCOPE | RSR-18 §§4–5; RSR-19 §3; RSR-20 §3 | A1–A3 reduce to identifiability inside supplied finite hypothesis classes. Oracle and access assumptions should be listed. |
| R4-02 | SCOPE | RSR-19 §3; RSR-25 §2 | "Exact reuse" is a relabelling. Qualified status covers the generic SCC statements, not the fixture matching. |
| R4-03 | SCOPE | RSR-18 §3; RSR-19–20 | Contextual meaning, grounded reference and causal use: only causal use is exhibited, and "reference" is mislabelled. |
| R4-04 | EDITORIAL | RSR-20 §3 | "Counterexample" overstates a quotient-identifiability fact. |
| R4-05 | SCOPE | RSR-20 §4; RSR-21; RSR-24 | Only the real fibration has witness or transport mathematics. The four cases have very unequal status. |
| R4-06 | SCOPE (addition) | RSR-21 §5; RSR-23 §5 | The integral-lift criterion is vanishing of the integral Stiefel–Whitney class. The real-Hopf pullback is automatic only on base dimension ≤ 1. |
| R4-07 | EDITORIAL | RSR-23 §4; §3 | Wording error in the square table ("necessary and sufficient"). The d=0 case is vacuous in the SCC sense. |
| R4-08 | SCOPE | RSR-21 §2; RSR-23 §2 | The base graph, the reversibility and totality assumptions, and the cells are the central unmet independence obligation. |
| R4-09 | EDITORIAL | RSR-22 §4 | Homometric counts verified. Missing: B = 5A = 7A, prior art, and W separates only 14 of 23 Z12 groups. |
| R4-10 | SCOPE (donor error) | CRYST 2246–2278 | The "global sign flip" claim is false. RSR-22's caution is correct. |
| R4-11 | SCOPE (donor gap) | CRYST 2339–2368 | "t not a lattice vector" is insufficient when X has a finer translation stabilizer. |
| R4-12 | SCOPE (unresolved) | CRYST 1784–1797 | The "N bits / n < N" remark is a non sequitur against the phase-retrieval literature. |
| R4-13 | SCOPE (unresolved) | CRYST 2169–2205; 2371–2415; 1993–2030 | Positivity premise, Bijvoet genericity and the exponential bound are modelling assumptions or imported. |
| R4-14 | EDITORIAL | CRYST 65–77, 1940, 2501–2517, 2618–2652 | Stale status text coexists with later conditional theorems. |
| R4-15 | SCOPE | RSR-24 §§2, 4 | A7/A8 verified. The quaternionic structure is a choice among 84 (an 18-parameter family) and is generic Clifford algebra. |
| R4-16 | SCOPE (addition) | RSR-24 §1, §4 | Sharp relation to D69: donor bivectors commute; exactly one of the 84 structures is compatible. |
| R4-17 | SCOPE (sharpening) | RSR-24 §3 | The −I commutator is a nontrivial loop in S¹⁵/Q8, not a flat holonomy. The right comparison is H² against H¹. |
| R4-18 | SCOPE | RSR-24 §4; RSR-25 §6 | No deduction is evidence of cognitive necessity. A necessity test is specified (§6). |

### R4-01 (SCOPE). A1–A3 are identifiability inside supplied hypothesis classes

**Source.** RSR-18 §§4.1, 4.2, 5; RSR-19 §3; RSR-20 §3.

**Reproduced.**
- RSR-19's four-world table: ordinary action 0 in all four worlds; w0 = (0,1,0,0); w1 = (1,0,0,0).
- The private pairs (L1 with I0 or I1, and L0 with I0 or I1) and the "all three witnesses needed for joint recovery" claim. Each 2-subset of {w0, w1, wk} leaves a collision.
- RSR-20's (k,b) table: y = [k = b]; a* = k ⊕ b; the private pairs for b under y and r.
- All of these are in §9, S5 and S6.

**Hidden assumptions that carry the results** (each should be stated):
1. The intervention do(m) on the delivered symbol is a lawful operation that cuts r → m while leaving the receiver mechanism unchanged. This is modularity, an assumption of the causal model, not a result of it.
2. w0 and w1 are two interventions on the *same* receiver state. This needs a reset, or a receiver that does not learn from the first intervention. If the receiver updates H from w0, then w1 measures a different mechanism.
3. The family is restricted by "ordinary action equal in all worlds". Mismatched-decoder and anti-listener worlds are excluded by fiat. The minimality and indispensability results hold for that restricted family only. Adding such worlds changes the incidence table.
4. y in RSR-20 is itself an oracle for a*. The record says so ("equivalent to observing a* once"); it should appear in the hypothesis list.
5. b (the physical endpoint of the own handle) and the own/other handle semantics are stipulated.

**Conclusion.** Nothing beyond conventional signaling and latent-parameter inference is established, and the records do not claim otherwise. Every A1–A3 statement is a statement about F2-linear or permutation structure on at most four hypotheses.

**Correction.** Add a single "supplied oracles and access" block to RSR-25 §3 listing items 1–5.

### R4-02 (SCOPE). "Exact reuse" of the SCC witness mathematics

**What is verified.**
- The SCC1, SCC2 and SCC3A statements RSR-19 names exist with those names and say what RSR-19 says. These include `uniform_iff_pairwise_cover`, `uniform_minimal_iff_private`, `inclusion_minimal_iff_private` and `overlap_blocks_uniform`.
- The consumer fixture `toyPredict` is exactly as quoted. The map φ (L0→0, L1→1, I0,I1→2) satisfies `action(world, d) = toyPredict(φ(world), d)` for all eight entries.

**What is not established.**
1. The theorems are elementary: set-theoretic coverage and private pairs. The qualified receipts certify that these small statements compile under the standard axiom ceiling; they do not make the semantic application stronger. "Tier Q" should not be read as strength.
2. The map φ collapses the two ignoring worlds. The Lean fixture is a three-model table, not the four-world family. The exact instantiation is the generic theorem with `Model := World₄` and `p := toyPredict ∘ φ`. That needs a trivial pullback lemma (separation is a property of the predictions only), which RSR-19 correctly calls "unformalized application".
3. Isomorphism with the fixture is evidentially empty. Any total Boolean table in which two columns each privately own a cross-family pair is isomorphic to it. The match is a check of arithmetic, not corroboration of the semantic model.
4. In S2 of RSR-21 and in RSR-23 the observation sets are coordinates and the private pair of coordinate i is (0, e_i). That is the identity table. The donor's qualification is not what makes those statements true.

**Correction.** In RSR-25 §2 and RSR-19 §3, replace "exact reuse" with "instantiation of generic SCC statements by a map φ; the fixture isomorphism is a consistency check, not evidence". Add the pullback lemma as a one-line remark.

### R4-03 (SCOPE). Contextual meaning, grounded reference, causal use

**What is correct.** RSR-18 §4.1 (information without use) and §4.2 (use without justified reference) are valid. They are standard distinctions (Lewis, Skyrms, Shea–Godfrey-Smith–Cao, Lowe et al., all cited by RSR-18). The factorization non-identifiability A = G∘R = (G∘π⁻¹)∘(π∘R) is correct.

**What the examples do and do not exhibit.**
- Only *causal use* (and, in RSR-20, convention inference) is exercised.
- *Contextual meaning in LING's sense* is not instantiated anywhere in A1–A3. LING's equivalence is over one-hole frames (L,□,R) (NFC LING `ling-context-frame`, `ling-sem-response-equivalence`, and the scope note at `ling-SEM-scope`). The examples use interaction-role "context". RSR-18 §1 states this distinction, but RSR-19 §2 ("To connect with LING, let a world describe…") then re-introduces the link as a modelling proposal, not a derivation.
- *Grounded reference* has no mathematical definition in the corpus. In RSR-20 the witness r = k measures the sender's designated destination, i.e. the **convention**, not the receiver's referring. What gets identified is the receiver's absolute binding b, a stipulated hidden coordinate, not a reference relation.
- There is no example of contextual meaning without reference, or of reference without use. Their separability is asserted, not demonstrated.

**Correction.** Label A1–A3 "causal use and convention inference". Do not call r a reference witness. State that LING's context-response meaning is not exercised by any example. Optionally add the missing pair of examples if the separation is to be claimed.

### R4-04 (EDITORIAL). "Counterexample" in RSR-20 §3

The example shows that a* = k ⊕ b is determined by y without determining k or b individually. That is the statement "a linear functional of (k,b) is observable while its coordinates are not", i.e. T is constant on y-fibers. It is a correct small illustration. It is a counterexample only to a stated principle ("semantics and binding must always be independently identified before action") that the corpus does not formulate. Rephrase as "an illustration that action targets can be identifiable without identifying their factors".

### R4-05 (SCOPE). Unequal mathematical status of the four fibrations

| Fibration | What the corpus actually contains |
|---|---|
| Real, S⁰→S¹→S¹ | Section obstruction (degree 2); covering monodromy; graph pullback; CW extension; integral-lift criterion. Everything witness-related lives here. |
| Complex, S¹→S³→S² | Section obstruction (H₂); D69 source-quotient homeomorphism. No transport or witness analogue. |
| Quaternionic, S³→S⁷→S⁴ | Section obstruction (H₄); Clifford-module existence on a chosen H² (RSR-24). No transport or witness analogue. |
| Octonionic, S⁷→S¹⁵→S⁸ | Section obstruction (H₈) only; correctly noted as not a principal bundle and not nested. Nothing else. |

I verified the section argument for all four: p_*∘s_* = id on H_d(S^d) = ℤ is impossible when H_d(S^{2d−1}) = 0 for d = 2, 4, 8, and 2·deg s = 1 is impossible for d = 1. The argument is correct and shows non-existence of global continuous sections only. Higher-dimensional bases are simply connected, so RSR-21's monodromy witness does not extend to them. "Preserve all four" is satisfied in the text but not in the mathematics: only the real case has been computed with, and that is the case R4-06 shows is exactly non-selective for graphs.

**Correction.** Add the table above to RSR-25 §3 so no reader infers parity of treatment.

### R4-06 (SCOPE, reviewer addition). What "pullback of the real Hopf cover" really encodes

**Verified.** RSR-21's classification, and RSR-23's integral-lift criterion (N·n = 0 with n ≡ h mod 2) including the RP² failure, all reproduce (S7). This covers:
- 300 random connected graphs: balance ⇔ switching ⇔ two compatible selections ⇔ two cover components;
- 2^r switching classes;
- adaptive parity-query minima of r for r = 1, 2, 3, by exhaustive decision-tree search;
- the integral-lift examples.

**Sharpening, from standard algebraic topology.** I did not find these in the repository; the first is derived directly from RSR-23's criterion and the rest are recalled, not retrieved or source-checked here.
1. The criterion in RSR-23 §5 says exactly that the class h ∈ H¹(K;ℤ/2) is the mod-2 reduction of an integral class, i.e. its Bockstein β(h) ∈ H²(K;ℤ) vanishes. For a double cover this is the integral Stiefel–Whitney class W₁ of its line bundle (nLab: *integral Stiefel–Whitney class*). This explains why graphs always pass (H² = 0) and why RP² fails (H¹(RP²;ℤ) = 0 but H¹(RP²;ℤ/2) = ℤ/2). It states the criterion in standard vocabulary and removes any reading of it as ad hoc.
2. Each classical Hopf bundle is the lowest skeleton of a classifying-space inclusion: RP¹→RP^∞, CP¹→CP^∞, HP¹→HP^∞. [recalled, standard] Pullback from the Hopf bundle therefore represents *every* ℤ/2, U(1) or Sp(1) bundle only up to a base-dimension range (roughly dim ≤ 1, ≤ 3 and ≤ 7 respectively by connectivity of the skeleton inclusion). Representability is automatic in that range, which is exactly why "a Hopf pullback exists" is non-selective there. The real case is the first place the representation can fail: the 2-cell in RP². There is no octonionic analogue, since S⁷ is not a group and OP^∞ does not exist.
3. The RP² example in RSR-23 §5 is not as contrived as "adding an a² law" suggests. A reciprocal role-exchange operation ρ with ρ² = identity has classifying space RP^∞ (when ρ is independently justified as an involution). On that space the nontrivial ℤ/2 character is the double cover S^∞→RP^∞, which is *not* a pullback of the real Hopf cover, because H¹(RP^∞;ℤ) = 0. So *if* an involutive exchange law is independently justified, the real Hopf bundle is the wrong comparison object, and the universal double cover is the right one. This is my deduction; the corpus does not contain it. It cuts against, not for, "Hopf governs" in the real case. RSR-23's warning against engineering the relation stands: the involution must be independently justified.

**Correction.** Add items 1 and 2 to RSR-23 §5 as standard background. Mark item 3 as a reviewer observation.

### R4-07 (EDITORIAL). Wording in RSR-23 §4, and the d=0 case

- In the "outer square filled" row the allowed signatures are {00, 11}. **Each** triangular witness alone is sufficient and inclusion-minimal (S7: `[0]` and `[1]` both minimal; `[0,1]` is not). The sentence "exactly one triangular witness is necessary and sufficient" is wrong as worded: neither is individually necessary. Correct to "either one alone suffices; the pair is not minimal; which one is arbitrary".
- The d = 0 "empty witness set suffices" (RSR-21 §3, RSR-23 §3) is vacuous in the SCC sense. `empty_witnesses_blocked` requires nonempty families, and for d = 0 the nontrivial family B is empty. This is consistent with the record's own scoping, but the claim is a statement about an empty family, not a detection claim.

### R4-08 (SCOPE). The independence obligation is the unmet central one

All of RSR-21 and RSR-23 are correct conditional on: a finite connected **simple** graph of contexts; bijective, reversible, **total, stationary, history-independent** edge maps; independently justified cells; and independently supplied closed-walk comparison observations. The records state these. Two points deserve emphasis:
1. The only independence test the corpus applies is "do not choose cells after measuring parity". No source in the corpus supplies the graph (contexts and edges), the transports or the cells for any RI system. Everything beyond R4-06 item 3 is therefore existence and obstruction statements for hypothetical models.
2. RSR-23 §4's zero-coefficient example is correct and important: identical transport observations are compatible with a two-cycle base and with a disk, so transport data cannot identify the cells. The converse is also true and worth stating: odd parity on a purported cell boundary *refutes* the cell law, and that is the only direction in which observations bear on cells.
3. The RP² calibration uses a loop and a 2-cell, which is not a simple graph; the record already says so.

### R4-09 (EDITORIAL). Homometry (RSR-22 §4)

**Reproduced exactly** (S8):
- C_A = C_B = (4,1,1,1,1,1,2,1,1,1,1,1).
- Dihedral orbits of size 24 each; B is not in the orbit of A.
- Circular gap multisets {1,2,3,6} and {1,2,4,5}.
- |F_A|² = |F_B|² at all 12 frequencies (max difference 7×10⁻¹⁵).
- T_A(1,4) = 1, T_A(−1,−4) = 0, W_A = 1; T_B(1,4) = T_B(−1,−4) = 0, W_B = 0; W is constant on both orbits.

**Missing context.**
1. B = 5A = 7A (mod 12), i.e. the pair is a single orbit under the affine group of ℤ/12 with unit multipliers. The pair is homometric because the autocorrelation vector happens to be invariant under multiplication by 5 or 7. This is the standard reason Z-related pairs appear in small cardinalities, and RSR-22 should say which group is the declared gauge. With the dihedral group it is a counterexample to orbit identifiability; with the affine group it is not.
2. Prior art: this is the textbook homometric / Z-related pair (Patterson 1944, Bullough 1961, Rosenblatt 1984; enumerations by Mandereau–Ghisi–Amiot et al.). The pair {0,1,4,6}, {0,1,3,7} is explicitly cited there as the well-known Z12 example. RSR-22 correctly calls it standard.
3. The record says "not universal third-order recovery". In ℤ/12 across all subset sizes there are 23 groups of dihedral classes sharing an autocorrelation; the single coordinate W = (1,4) separates 14 of them, and the full labeled symmetrized triple function separates all 23 (a finite computation, not a theorem for general N or general groups).

### R4-10 (SCOPE, donor error). `thm:cryst-centro-PHASEINVIS`, CRYST lines 2246–2278

The proof's claim that "{F} and {−F} produce the same ρ up to reflection" is false. Fourier synthesis is linear, so F ↦ −F gives ρ ↦ −ρ, not a reflection of ρ. For a nonnegative nonzero density with F(0) > 0, −ρ violates positivity, so the global sign is **not** a quotient-invisible ambiguity once the donor's own positivity constraint (Def. at 2169) is imposed. The theorem also asserts that positivity "determines the sign up to a global sign", which is unsupported.

**Counterexample to the second assertion** (S9). In ℤ/8, X₁ = {1,2,6,7} and X₂ = {0,1,4,7} are both centrosymmetric (X = −X) and nonnegative. They have the same autocorrelation, hence equal |F|, with F real, and F(0) = 4 for both. Their sign patterns differ by a **non-global** pattern, and X₂ is not a dihedral image of X₁. So positivity plus centrosymmetry does not reduce to one global sign.

**Classification.** An actual error inside a [C]-status donor theorem. RSR-22's caution is correct and should be kept. No donor modification is proposed.

### R4-11 (SCOPE, donor gap). `thm:cryst-origin-PHASEINVIS`, CRYST lines 2339–2368

The unit-modulus factor e^{−2πi h·t} is correct. The proof's claim of "distinct phase profiles (for t not a lattice vector)" fails when X has a translation stabilizer finer than the declared lattice. Example (S9): X = {0,1,6,7} ⊂ ℤ/12 with t = 6. Then t is not zero mod the declared lattice, X + t = X, all F(k) are unchanged, and F(k) = 0 for odd k. So "not a lattice vector" must be "t not in the translation stabilizer of X". RSR-22's caution is correct; the gap is small and local.

### R4-12 (SCOPE, unresolved). Finite phase-information remark, CRYST lines 1784–1797 (text at 1790–1792)

"Recovering all N phases requires certifying N bits" and "n < N ⇒ impossible" are not valid for continuous phases or for constrained families. Positivity and support also change the count. The standard phase-retrieval results point the other way from this dichotomy: for one-dimensional signals Fourier-modulus retrieval is generally non-unique, while for dimension ≥ 2 almost all signals are determined up to trivial ambiguities (Bruck–Sodin 1979, Hayes 1982). I did not audit Book II's bound. RSR-22's caution is correct.

### R4-13 (SCOPE, unresolved). Three further CRYST assumptions

1. **Positivity premise** (def. at 2169–2181; line 2179: "scatterers cannot have negative scattering length"). It is a modelling assumption about the response, not a consequence of a no-primitive rule. For neutrons the coherent scattering length of ¹H is negative (about −0.374×10⁻¹⁴ m in standard tables).
2. **Bijvoet** (2371–2415; lines 2386–2390). The proof needs at least one nonzero Bijvoet difference for the specific inversion pair. "Generically nonzero" and "unique minimal faithful phase-sensitive extension" are asserted, not shown.
3. **Exponential decay** (≈1993–2030). The bound ε ≤ C·|∂Uₙ|/|Uₙ|·e^{−B·rₙ} is imported from "Book III UCTI". A finite collar alphabet and a positive Bragg gap alone do not give it without transition and multiplicity estimates. I did not read Book III.

These are unresolved assumptions, not shown errors.

### R4-14 (EDITORIAL). Status text inside CRYST

`prop:cryst-status` item (9), line 1940: "Neither PHASE-INVIS nor PHASE-RECOV yet proved". The capsule at lines 65–77 and the ledger at 2618–2652 ("Genuinely open obligations (3)") predate or ignore the later conditional theorems (centro, enantiomorph, origin, anomalous; ≈2108–2416) and the narrowed two-item list at 2501–2517. RSR-22 is right not to reconcile this silently. This is a historical ledger discrepancy, not a mathematical error. A single sentence in RSR-22 pointing to these four loci would suffice.

### R4-15 (SCOPE). A7/A8: verified, but the quaternionic structure is a choice and generic

**Verified for every ordered distinct triple (a,b,c) of the nine source indices: 504 triples, zero failures** (S2):
- U² = V² = W² = −I; U, V, W skew and orthogonal; UV = −VU; W = UV = −Γ_bΓ_c; VW = U; WU = V.
- Q8 has eight distinct elements.
- I, U, V, W are linearly independent.
- (tI + uU + vV + wW)ᵀ(tI + uU + vV + wW) = (t² + u² + v² + w²)I.
- R¹⁶ decomposes into 4 orthogonal H-lines; the free action of unit quaternions follows from the norm identity.
- The commutant of the H-action in M₁₆(ℝ) has dimension 64, i.e. M₄(H).

The Lean inputs RSR-24 uses are exactly the four P9A0 statements `originalGamma_sq`, `originalGamma_anticommute`, `originalGammaPair_sq_neg_one` and `originalGammaPair_skew`, with hypothesis a ≠ b. RSR-24's "Tier A, not new Lean roots" is accurate.

**What the verified facts also show.**
- The unordered triple, not the ordering, determines the algebra. There are **84** distinct quaternion subalgebras. Of the 3486 pairs of them, 840 (disjoint index triples) commute and 2646 do not.
- Any orthonormal triple in ℝ⁹ also yields a quaternionic structure (S2, tested with a random orthonormal frame). The coordinate choice is therefore one point in an 18-dimensional Spin(9)-orbit (oriented 3-planes in ℝ⁹). Choosing it breaks Spin(9); six of the Γᵢ commute with the whole chosen H.
- Selecting H² ⊂ H⁴ is a further choice (the quaternionic Grassmannian has real dimension 16). "Existence only" is accurate.
- The same H-module follows from **any** two anticommuting skew-orthogonal complex structures on an even-dimensional real space; this is generic Clifford-module (Hurwitz–Radon) theory. RSR-24's sentence that this is "a more substantial connection … than an arbitrary graph pullback" is true only in the sense that it is actual algebra, but it is not Γ9-specific.

**Correction.** Add the 84-triple count and the generic-Clifford remark to RSR-24 §4.

### R4-16 (SCOPE, reviewer addition). Precise relation to D69

The donor's selected bivectors K13, K25, K46 **pairwise commute** (verified (S4), and qualified in donor P9C0 `K13_K25_commute`, etc.). They are three commuting complex structures, not a quaternionic triple. RSR-24's triple (shared first index) does not commute. RSR-24 says only "not D69's exact quotient without proof". The following is a sharper, checkable statement:
- The donor projector P = ¼(I − K13K25)(I − K13K46) is idempotent with rank 4, and J = K13·P satisfies J² = −P (verified, S4).
- Of the 84 quaternionic structures, **exactly one**, the triple (0,7,8) formed by the indices the donor does not use, commutes with P, K13, K25, K46 and J. For it, range(P) is a single H-line and J acts as right multiplication on it.
- Hence the donor's complex Hopf map S³→S² (D69) sits inside a *fibre* S³ of the quaternionic Hopf fibration for H(0,7,8). Seven structures (those containing the index pair {1,3}) contain K13 itself.

These are index-selection facts about a chosen coordinate set. They are not evidence that RI needs them, and not a theorem about D69's complex quotient. They are the precise form of the compatibility question RSR-24 leaves open. I did not audit the other roughly 700 RHOPF donor files; D69-adjacent equivalents, if any, remain unchecked.

### R4-17 (SCOPE, sharpening). The −I commutator is not a flat holonomy

RSR-24 §3 is right not to read the commutator as a covering over a filled square. Two precise statements support it:
1. Q8 acts freely on S¹⁵, so the orbit space X = S¹⁵/Q8 = ℝP¹⁵/V₄ has π₁ = Q8. The commutator [u,v] equals −I ≠ 1 in π₁(X). It is a nontrivial loop; there is no 2-disk to fill. In RSR-23's language, the cell law "[u,v] ≃ identity" is *false* for the lifted transport, so a nonzero parity on that boundary refutes the cell contract.
2. The correct comparison is H² against H¹, not "−I as a double-cover holonomy". The extension Q8→V₄ has relator values (a², b², [a,b]) = (1,1,1) in ℤ/2 (computed in S3), a nonzero class in H²(V₄;ℤ/2) ≅ (ℤ/2)³. Choosing representatives changes none of the three values, and there are zero homomorphic sections. A double cover is a class in H¹. They are related by an obstruction/transgression pairing, not identified. RSR-24 §3 already says this in prose; the relator values and the π₁ statement make it checkable.

### R4-18 (SCOPE). No cognitive necessity is established; what a necessity test would require

See §6.

## 4. Verification ledger against RSR-25 §4 (items A–E)

| Item | Result |
|---|---|
| A. Reconstruct finite examples; separate supplied model / observation / inference / acquisition | Done; all examples reproduce (S5, S6). Hidden oracles and access assumptions: R4-01. Nothing beyond conventional signaling and latent-parameter inference is established. No acquisition claim made or supported; RSR-17 is not rehabilitated. |
| B. SCC and P9A0 compatibility; signs, inverses, orthogonality, independence, Q8, H-module, free action, quotient | SCC3A fixture and private pairs verified (S5). All Gamma9 identities verified for 504 ordered triples (S2, S3). No unqualified common-phase assumption is used. Gamma9 versus Fock carriers: RSR-24 §1 is accurate. Donor-atlas equivalents: an existing donor `K13/K25/K46` commuting-triple track and a P9A1 family exist (R4-16); no donor file I found proves the Q8 or H-module statements. The remaining donor files were not audited. |
| C. Topology: sections; graph balance and covers; CW; integral lift; RP²; lower bounds; base independence; Q8 vs monodromy; ordinary models; extra relation needed | Sections verified for all four (R4-05). Balance, covers, 2^r classes, adaptive bound r (r ≤ 3 exhaustive), square table, integral lift and RP² verified (S7). −I as a filled-disk flat transport is rejected (R4-17). Ordinary graph and representation models explain all examples. The extra relation needed is in §6. |
| D. CRYST | Homometric counts and orbit-invariant triple witness reproduce exactly (R4-09). No stronger reconstruction is implied. Source cautions: global sign (R4-10, **actual donor error**), origin versus stabilizer (R4-11, **gap**), finite phase information (R4-12, **unresolved**), positivity, Bijvoet, convergence (R4-13, **unresolved**), status text (R4-14, **historical discrepancy**). |
| E. Geometry conjecture | §6. |

## 5. Redundancy and prior art

These existing results already cover the mathematical content of the analytical claims. Items marked (retrieved) were found by targeted search in this review; items marked (recalled) are standard but were not retrieved or checked here.

- **A1–A3:** signaling-game and intervention results, including Lewis 1969, Skyrms, Shea–Godfrey-Smith–Cao 2017 and Lowe et al. 2019 (all cited in RSR-18); Pearl-style interventions (recalled). Finite-hypothesis identifiability is elementary.
- **Signed graphs and covers:** Harary balance and Zaslavsky switching (recalled); voltage-graph derived covers (cited in RSR-21).
- **Bockstein, integral Stiefel–Whitney class and double covers:** [nLab, integral Stiefel–Whitney class](https://ncatlab.org/nlab/show/integral+Stiefel-Whitney+classes) (retrieved); real Hopf as the nontrivial double cover of the circle: [nLab, double cover](https://ncatlab.org/nlab/show/double+covering) (retrieved).
- **Homometry:** Patterson 1944, Bullough 1961, Rosenblatt 1984; [Mandereau, Ghisi, Amiot et al., *Z-relation and homometry in musical distributions*](https://math-musique.pages.math.unistra.fr/bibliothèque/2012%20-%20MANDEREAU,%20GHISI,%20AMIOT%20-%20Z-relation%20and%20homometry%20in%20Musical%20Distributions.pdf) (retrieved; cites {0,1,4,6} and {0,1,3,7} as the well-known ℤ12 example); [*The Structure of Z-related Sets*, arXiv:1304.6608](https://arxiv.org/pdf/1304.6608) (retrieved).
- **Phase retrieval uniqueness:** [Bendory–Beinert–Eldar, arXiv:1705.09590](https://arxiv.org/pdf/1705.09590) (retrieved: one-dimensional non-uniqueness; almost all multidimensional signals uniquely determined); [arXiv:1211.2383](https://arxiv.org/pdf/1211.2383) (retrieved: Bruck–Sodin 1979, Hayes 1982).
- **Negative scattering lengths:** [Wikipedia, neutron scattering length](https://en.wikipedia.org/wiki/Neutron_scattering_length) (retrieved: lengths may be negative; hydrogen and titanium cited).
- **Spin(9), octonionic Hopf fibration, Clifford systems:** [Parton–Piccinni, arXiv:1107.0462](https://arxiv.org/pdf/1107.0462) (retrieved: Hurwitz–Radon number and the role of Spin(9) on ℝ¹⁶); [Ornea–Parton–Piccinni–Vuletescu, arXiv:1208.0899](https://arxiv.org/pdf/1208.0899) (retrieved: Spin(9) geometry of S¹⁵→S⁸ and the analogy with S⁷→S⁴); [Parton–Piccinni, arXiv:1810.06288](https://arxiv.org/pdf/1810.06288) (retrieved).
- **Hopf invariant one / division algebras, Clifford-module classification and minimal dimensions** (Adams, Hurwitz–Radon, Atiyah–Bott–Shapiro): recalled, not retrieved.
- **Hopf geometry in cognition:** my search found only informal or unreviewed preprints proposing Hopf or topological structure for neural or cognitive models. I did not evaluate them and make no claim about their quality. I found no peer-reviewed derivation that Hopf geometry is required by a relational or cognitive model.
- **Limits.** This is a targeted search, not a survey. Further literature on emergent communication and on Clifford or Hopf structure in learning systems may exist and was not searched.

**Net:** further analytical work in the SCC, signed-graph, CRYST-analogy and Clifford directions would largely re-derive standard material. Only the source-law adapter (§7) is non-redundant.

## 6. Evaluation of the geometry conjecture

**What the mathematics establishes.**
- *Availability.* For binary transports on graphs the real Hopf cover can represent any assignment (R4-06). For two anticommuting skew complex structures an H-module, an S³→S¹⁵→HP³ and an S⁷→S⁴ exist (R4-15). Section obstructions exist for all four classical bundles (R4-05).
- *Non-selectivity.* Every example is explained by a finite-state or linear-algebra control with the same evidence. RSR-21 §5 already says so for graphs; RSR-24 §4 says so for Γ9.
- *One conditional constraint that could become falsifiable.* The real-Hopf pullback fails in the presence of 2-torsion in the composition law (R4-06 item 3).

**What it does not establish.** No deduction supplies a relational-intelligence carrier, composition law, observable or evidence that RI is constrained by Hopf, Clifford or quaternionic structure. Geometry in the corpus comes from BFSS Gamma9, from CRYST analogies or from the owner's conjecture. It does not come from independently motivated RI semantics. I draw no conclusion about subjective experience.

**What would make a Hopf-type structure *required* rather than available.** I propose this necessity test; it is a reviewer proposal, not in the corpus:
1. State an axiom system R for the relational model: carrier, composition laws (as relations), observation maps and target. It must be written without geometry and independently justified.
2. Prove a representation theorem: every model of R carries structure X (a double cover, a Clifford relation, a bundle class).
3. Show X is **not** equivalent to a matched control: a trivial bundle, a non-Hopf bundle, or an ordinary finite-state or linear model with the same declared evidence. That means exhibiting a *lawful witness* that separates X from the control and that the controls cannot reproduce. The cheap form for the Clifford route is a **representation-dimension lower bound** (if R contains k mutually anticommuting reversible sign-twist operations with U² = −1, every faithful real linear model has at least the Hurwitz–Radon minimal dimension; recalled, not checked here). The cheap form for the real-cover route is the **integral-class obstruction** of R4-06 for independently justified torsion.
4. Check that the witness is available in RI: observation maps, applicability and reset semantics.

**Minimal natural composition law, if one exists.** I could not identify one in the corpus that satisfies the test. The only independently stated composition law is LING-RI-P1's context monoid with identity, left/right fixed-argument substitution and closure under composition. Candidate observations:
- **Free context monoid.** Left and right substitutions commute by associativity, so commuting squares are independently justified. For a free monoid on k generators the classifying complex is a wedge of circles (and for the left/right pair a product of two wedges). It has torsion-free cohomology, so *every* binary character is a real-Hopf pullback. The real Hopf cover is available but cannot be required.
- **Reciprocal role exchange.** If an involutive exchange law ρ² ≃ identity is independently justified (RSR-16 recentering), 2-torsion appears and the real-Hopf pullback fails (R4-06 item 3). That would be a genuine, falsifiable relation. The corpus has not shown that this involution is a filled cell of the semantic context space rather than only an equation on a quotient.
- **Quaternionic/Clifford route.** It needs independently established order-sensitive, sign-quotient-commuting transports and a sign-sensitive (non-quadratic) comparison. RSR-24 §3 correctly says that comparison is conditional.
- I did not analyze whether the S_n permutation-sign or Schur double-cover structure on role permutations offers a further candidate. That is a pointer, not a result.

**Owner conjecture.** "Hopf geometry governs intelligence" has no fixed carrier, action, dimension, topology, observable or scope of "governs". It stays open. Nothing here supports or refutes it, and I did not use the appearance of familiar geometry as evidence in either direction.

## 7. Recommended next question (narrow; not authorization)

**RECOMMEND_NARROW_SOURCE_ADAPTER_RESEARCH.** Exactly one question, analytical only:

> From the independently justified composition laws already in the corpus (LING-RI-P1's context monoid with left/right substitution, and RSR-16's recentering and role-exchange laws, including whether recentering twice is an *identity relation* or only an equality on a quotient), write a presentation of the transport monoid and its presentation complex K. Compute H¹(K;ℤ/2), H¹(K;ℤ) and H²(K;ℤ) (torsion). State: (i) whether a nontrivial binary semantic cover survives all justified cells (d > 0); (ii) whether it has vanishing integral Stiefel–Whitney class (a real-Hopf pullback); (iii) which closed-walk parity witness, if any, is lawful in RI semantics.

A positive result would be the first independently motivated, falsifiable bridge. A negative result (no 2-torsion, or d = 0, or no lawful witness) is a valid outcome that retires the real-cover route. This authorizes no code, CI, native gate, experiment, laboratory or model access.

## 8. Assurance limitations

- Single reviewer; no human review and no formal proof assurance. Lean was not built; statements were read as text.
- Model and vendor independence is limited: the reviewer is a Claude model, and the repository contains directories named for prior Claude and Grok reviews. I did not read them, to preserve independence, but I cannot rule out shared biases with reviewers of the same model family.
- My Python checks (§9) are independent brute-force reconstructions authored by me from the definitions. They share my understanding of those definitions and are not independent of me. They are reproduction of calculations, not formal proof.
- Targeted prior-art search only (US-only web search; snippets and short passages, not complete papers). Items marked "recalled" were not verified. A comprehensive prior-art review is still open.
- RSR-12 to RSR-17, all review directories, GitHub issues, the donor RHOPF track beyond the files named, CRYST Book II and Book III, and the complete CRYST text were not audited.
- Findings R4-10 to R4-14 concern the frozen donor text. They are not adjudication of the donor and propose no change to it.

## 9. Reproducible calculations

Both files are in the same folder as this report and were preserved as produced.

- `rsr_review_checks.py` (sha256 `88659cb07dba1d3abaf54e83db9d647ae9f36ddae097a006abc96d3baa91df7c`). Run as `python3 -I rsr_review_checks.py <SU2RealGammaProbe.lean at math 7e4d9a5>`. It needs only numpy, no network, and is deterministic.
- `rsr_review_checks_stdout.txt` (sha256 `6474192c9392a79a74fc2c0a4352021c6b717b2db138aa913cf5bfea8a163fa3`). Exit code 0; stderr empty.
- Source file used for the Gamma9 tables: `lean/OAI/MathematicalPhysics/BFSS/Contrib/Kotler/SU2RealGammaProbe.lean` at math `7e4d9a5`, git blob `b9b8192055c70f0d001d7982669b9823c55562ed`. Output confirms the nine matrices are symmetric, square to I and pairwise anticommute.

| Section | Covers | Key quoted outputs |
|---|---|---|
| S1–S3 | Gamma9 relations; RSR-24 for all ordered triples; H-module; commutant; 84 subalgebras; Q8 non-splitting | 504 triples, 0 failures; 4 H-lines; commutant dim 64; pairs {(2,False):756, (1,False):1890, (0,True):840}; 0 sections |
| S4 | Donor relational projector versus the 84 structures | K13, K25, K46 commute; P rank 4; exactly one triple (0,7,8) commutes with P; 7 triples contain K13 |
| S5–S6 | RSR-19 table, fixture map, private pairs, joint recovery, TV; RSR-20 (k,b) table | φ matches `toyPredict` entrywise; private pairs as stated; 2-subsets of {w0,w1,wk} fail; TV = 1, 1/2, 0 at η = 0, 1/4, 1/2 |
| S7 | RSR-21/23 | 300 random graphs; 2^r classes; adaptive minima r = 1, 2, 3; square table; integral lift; RP² has no lift |
| S8 | RSR-22 homometry | Counts as in R4-09: 23 groups; W separates 14; full triple function separates 23 |
| S9 | CRYST cautions | Stabilizer example; sign-flip gives −ρ; ℤ/8 centrosymmetric counterexample |

## 10. Closing statement

Disposition: **ACCEPT_SCOPED_ANALYTICAL_RESULTS_ONLY** with **RECOMMEND_NARROW_SOURCE_ADAPTER_RESEARCH** (§7). The geometry conjecture is neither validated nor rejected. I award no native qualification and no implementation authorization.
