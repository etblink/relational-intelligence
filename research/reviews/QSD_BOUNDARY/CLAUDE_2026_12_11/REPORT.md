# Independent referee report: RI × QSD bridges (QSD-T1, QSD-T2)

Dec 11, 2026 · @Evan Kotler

## 0. Reviewer identity and separation disclosure

**Reviewer:** Claude Sonnet 5.5 (model ID claude-sonnet-5-5), Anthropic, acting as an independent mathematical referee. **Review date:** 2026-12-11 (America/Los\_Angeles). This report was produced in one agentic session; I have no memory of any prior review of these programs.

**Was Phase A separation maintained? Partially.** What I did and did not do:

- I fetched only the two Phase A commits (`git fetch --depth 1 <sha>`), so no later RI revision, Lean consumer or review note was in my working copy while I derived.
- I read the four RI sources and all of `EpochI.lean` at the pinned QSD commit. I also grepped the whole file for bridge-lemma names (`iterRuleClosure`, `GroundDerives`, deletion/minimality/identifiability terms), beyond the three line ranges you named.
- Separation is not clean in two ways. The task statement itself named the claims (closure correspondence; relative completeness, witness minimality, counterfactual identifiability) and the CI outcomes (T1 GREEN, T2 R1 RED, T2 R2 GREEN) before I derived anything. And F1-P1 and F5-P2/P3 in the RI specs already state the criteria I was asked to derive, so derivations 1, 3 and 4 are re-derivations and verifications of stated RI claims, not discoveries.
- Before Phase B I ran exhaustive or randomized small-case checks of my own derivations (code written by me, not taken from either repository). They test my mathematics, not the repositories.

Nothing in this report was executed against your repositories: I did not run Lean, CI, LAB-0 or any repository script, and I modified no repository.

## 1. Source revisions and access limitations

| Role | Repository | Revision | Access status |
| --- | --- | --- | --- |
| Phase A: RI specs | etblink/relational-intelligence | `f2345cab9bf73d3da8bc57a0e703161693b917a3` | Fetched and read in full (RELATIONAL\_SEMANTICS 0.4, STRUCTURAL\_COUNTERFACTUALS 0.3, GOVERNANCE 0.3, L1\_ACTIVATION) |
| Phase A: QSD Lean | SophonticAI/Quantitative-Symbolic-Dynamics | `97bbd423779f41859f4a05fd47658cad5cb86269` | Fetched; `lean/QSD/EpochI.lean` (1223 lines) read at lines 1-130, 480-575, 930-995, plus name-grep of the rest |
| Phase B: consumers | etblink/relational-intelligence | `29ff100e728a94e5cfde8c90758e6aefffbb4e02` | Pending |
| Phase B: CI runs | GitHub Actions 48923840510, 48924347241, 48924468609 | n/a | Pending |
| Phase D: consolidation | etblink/relational-intelligence | `37fa2827187c7102320b941667af6afffd051df7` | Pending |

**Limitations so far.** Git over HTTPS to GitHub works from this workspace. I have not yet confirmed that I can read Actions run logs or install the Lean toolchain; any such limit will be recorded where it binds. Everything I report as read was read from the pinned commit, not a branch head.

## 2. Phase A: independent derivations (recorded before reading any consumer)

The four correspondences hold as mathematics, but two of them are logical triviality in disguise and one needs a hypothesis the QSD source does not state. Notation: RI side is (G, R, S0) with finite fact carrier V\_f of size n, seeds of size s, operator T\_R. QSD side is `GroundRule` (premise list, conclusion), `applyRulesStep`, `iterRuleClosure k`, `GroundDerives`, `GroundDerivesAtMost d`.

### D1. Boolean rule evaluation and propositional closure

**Encoding ε.** Take atoms = V\_f(c). Send each admitted rule edge e to the ground rule ⟨ℓ(U\_e), v\_e⟩, where ℓ(U\_e) is some list enumerating the premise set U\_e. Send seeds to the indicator Boolean valuation.

1. **One step.** `applyRulesStep` evaluates a ∈ S ∨ ∃ r ∈ rules, (∀ p ∈ r.premises, p ∈ S) ∧ r.conclusion = a. Because ℓ(U\_e) lists exactly U\_e, this is a ∈ T\_R(S). So one Boolean sweep equals T\_R as a set map.
2. **Any finite k.** `iterRuleClosure (k+1) S R = iterRuleClosure k (step S R) R`. Induction on k, generalized over S, gives that it equals the indicator of T\_R^k(S) = S\_k. This holds for every k, with no finiteness assumption.
3. **Depth semantics.** x ∈ S\_k ⇔ `GroundDerivesAtMost R S0 k x`. Induction: depth 0 admits only seeds; depth k+1 is `weaken` (x ∈ S\_k) or `step` (all premises at depth k, which by induction means U\_e ⊆ S\_k). An empty-premise rule fires at depth 1, matching the RI reference case. Hence RI rank r(v) = min{k : GroundDerivesAtMost k v}, and v ∈ C\_R(S0) ⇔ `GroundDerives v` (via ∃d).
4. **Stabilization and least fixed point.** With V\_f finite, each non-stationary round adds a vertex, so S\_{n−s} is fixed and is the least T\_R-closed superset of S0 (F1-P1). This needs finiteness. The QSD source gives only the conditional `hFix : step S R = S → iter k S R = S`.
5. **Unsupported cycles.** `GroundDerives` is an inductive (least-fixed-point) predicate, so a cycle with no seed or empty-premise entry has no derivation; self-loops likewise. This matches F1-P3.
6. **Closure-operator status.** C\_R (the limit) is extensive, monotone and idempotent. **A fixed-k iterate is not idempotent.** Counterexample: seed a, rules a⇒b, b⇒c, k = 1: S\_1 = {a,b} but T(S\_1) = {a,b,c}. Any statement that `iterRuleClosure k` is a `ClosureOperator` is true only for k ≥ n−s (or at a fixed point). I confirmed this example by running it.

**Information lost by ε (representation mismatches, not errors).**

- **Edge identity, multiplicity and provenance.** Parallel edges with equal premises and target map to equal `GroundRule` values; the Boolean closure cannot see them. The RI witness set W(v) = {e ∈ R : v\_e = v, U\_e ⊆ C, r(u) < r(v) ∀u ∈ U\_e} is recoverable only if rules stay indexed by edge ID. `GroundDerives` is a `Prop`, so it carries no derivation to extract W from.
- **Premise set versus list.** RI premises are unordered sets without multiplicity; `GroundRule.premises` is a list. ℓ is a non-canonical choice. Closure is independent of it, but the encoded rule value is not, so ε is canonical only up to list permutation and duplication.
- **Prop versus Bool seeds.** `GroundDerives` takes `seeds : α → Prop`; `iterRuleClosure` takes a `Bool` valuation. Relating them needs decidability of seed membership (automatic for a finite carrier with `DecidableEq`, otherwise classical).
- **Typing.** Vertex types and attributes play no role in closure (F1 §2 says so), so a single atom type is fine for closure but does not encode admission, context or provenance transport.

### D2. Required-pair coverage and an empty unresolved residue

Let W be finite typed tests w : B → Y\_w, R a set of unordered distinct pairs, and sep\_w({b,c}) :⇔ w(b) ≠ w(c). Define the residue U(W,R) = {p ∈ R : ∀w ∈ W, ¬sep\_w(p)}.

**Claim.** W covers R ⇔ U(W,R) = ∅. **Proof.** Negate the quantifiers: ∀p ∃w sep ⇔ ¬∃p ∀w ¬sep. No finiteness is used; computing the residue needs decidable equality on each Y\_w (classically free).

Properties: coverage is monotone in W and antitone in R; U(W∪W') = U(W) ∩ U(W'); R = ∅ is covered by every family including the empty one; a pair with b = c can never be covered, so R must contain only distinct branch pairs.

**QSD instantiation.** `CompletenessRelativeToClass O fStar F ⇔ unseparatedImpostors O F = []` needs a distinguished truth `fStar` that passes every obligation. RI pairs have no such point. A faithful encoding takes Fn := Option (B × B), fStar := none, F := R, and for each w the obligation ob\_w(some (b,c)) = decide (w b = w c), ob\_w(none) = true. Soundness then holds by construction and the QSD theorem becomes exactly the quantifier negation above. Heterogeneous Y\_w are handled because each test is collapsed to an equality-agreement Boolean, at the price of forgetting output values and requiring decidable equality. A real reference point (fStar = b\*) captures only star-shaped R.

**Consequence.** The QSD theorem is correct and applicable, but its content here is De Morgan, and its `hSound` hypothesis is vacuous under the encoding. The mathematical risk is entirely in choosing R and W, not in the equivalence.

### D3. Private-pair characterization of deletion-minimal witness families

Treat a family as indexed (duplicates allowed). W0 is deletion-minimal if it covers R and no single member can be removed without losing coverage.

**Claim.** W0 is deletion-minimal ⇔ W0 covers R and each w ∈ W0 has a private pair p ∈ R: w separates p and no *other index* of W0 does.

**Proof.** W0 \\ {w} fails to cover R ⇔ some p ∈ R is unseparated by every other index. Since W0 covers p, w must separate p. □

Further consequences:

- **Inclusion-minimality.** Because coverage is monotone, 1-deletion-minimal ⇔ inclusion-minimal among covers (if a proper subfamily covers, deleting any member outside it still covers).
- **Size bound.** Private pairs are distinct, so size of W0 at most size of R.
- **Existence.** Every cover on a finite family contains a deletion-minimal subcover (delete greedily).
- **Not minimum cardinality, not unique.** R = {1,2,3,4}; w\_big separates all four; w\_x separates {1,2}; w\_y separates {3,4}. Both {w\_big} and {w\_x, w\_y} are deletion-minimal, with sizes 1 and 2.
- **Duplicates.** If two witness identities have the same separation behavior, neither has a private pair under the index reading, so neither belongs in a deletion-minimal family. If "other member" is read by *value* (other distinct function), each duplicate has a private pair yet either copy can be deleted. I verified this: index-private = \[False, False\], value-private = \[True, True\], coverage survives deleting one copy. The theorem is true only under the index reading.
- **QSD side.** In QSD terms the private set of ob is `unseparatedImpostors (O.erase ob) F`. The pinned `EpochI.lean` contains only a `decide`d 2-obligation instance (`concrete_impostor_family_separated_and_minimal`), not the general characterization (by name-grep of that file only).

### D4. Witness coverage and target identifiability

Let H be a finite set of candidate mechanisms, O : H → Z the complete transcript under a fixed protocol, T : H → Y the target. Define R\_T = {{h,h'} : T(h) ≠ T(h')}.

**Claim.** T is determined by O on H ⇔ the coordinate witnesses of O cover R\_T. **Proof.** O(h) ≠ O(h') iff some coordinate separates them; contrapositive of "O(h) = O(h') ⇒ T(h) = T(h')". □

Further consequences:

- **Direction.** For any W, W covers R\_T ⇔ T factors through the signature s\_W. If the required set R ⊇ R\_T, covering R is sufficient, not necessary, for identifiability; only R = R\_T is exact.
- **Nonidentifiability witness.** An element of U(W, R\_T) is a nonidentifiability certificate: two mechanisms agreeing on every witness yet disagreeing on the target.
- **Global versus per-transcript.** Empty residue gives identification at every realized transcript. A nonempty residue is compatible with identification at a particular z whose fiber H\_z has constant T, so "identifiable" must say whether it is uniform or fiberwise.
- **Observational versus causal.** If the witnesses are baseline observations and T is an intervention outcome, pairs equal under \~\_W but different under T lie in the residue. F5's example h1 = x ∧ c, h2 = x is exactly such a pair; adding the intervention observation covers it. Observational equivalence is not causal equivalence, and the correspondence preserves only what R\_T and W encode.
- **Relative to H and the protocol.** Enlarging H can only add residue pairs (antitone). Coverage on H says nothing about H' ⊃ H. This is the mathematical content of "relative completeness", and QSD's `transfer_separation_witness` is the matching caution.
- **Carrier identification.** F5 uses branches B in §3 and mechanisms H in §4. The bridge needs the explicit identification B := H.

### D5. My own sanity checks of D1-D4 (not evidence about your repositories)

Code I wrote, run in one cell: 2,000 random instances (carrier size ≤ 4) comparing iterated closure, proof-height reachability, stabilization at n−s and least-closed-superset: 0 violations. 594 covering families (up to 3 witnesses over |R| ≤ 4): private-pair, 1-deletion-minimal and inclusion-minimal agreed in every case. 3,000 random identifiability instances: identifiable ⇔ coverage of R\_T, 0 violations. 2,000 instances of the Option-star encoding: relative completeness ⇔ empty residue ⇔ coverage, 0 violations. These are small-case checks of statements I also proved by hand, not a proof.

### D6. Predictions recorded before Phase B

If the consumers are faithful I expect them to show: (a) an explicit stabilization or fixed-point hypothesis, not a bare fixed-k closure operator; (b) edge-indexed or otherwise provenance-preserving rules in T2, or else an explicit disclosure of lost provenance; (c) an index-based (not value-based) reading of "other witness"; (d) coverage stated against R\_T specifically for identifiability; (e) no extra axioms beyond the Lean core set. Each is checked in Phase B.

## 3. Phase B: formalization and evidence audit

The Lean declarations prove what the notes say they prove, and they are not weaker or tautological substitutes for the bridge theorems as stated. They are, however, narrower than "RI relational closure" in F1's sense and "counterfactual identifiability" in F5's sense, and the CI evidence is reproducible but only partly independently inspectable.

### 3.1 What I executed, and what I could not

| Item | Result |
| --- | --- |
| Lean toolchain | Downloaded the v4.32.2 Linux archive from the release URL in the workflow. SHA-256 `5f2069e6…c72aa` equals the digest in the record's T1 log excerpt. `lean --version` string, including commit `f3b06c70…`, is identical to the recorded one. |
| Unmodified `check.sh` on copies at RI `29ff100` and donor `97bbd42` | Six `BUILD_OK`, 17 T1 and 10 T2 `AXIOMS_OK`, `QSD_T1_R1_CHECKS_PASSED`, `QSD_T2_R2_CHECKS_PASSED`. Completed in under 45 s. |
| Comparison to the record | The 39 distinct build, axiom, version and sentinel lines of my run equal the lines in the record's R1 and R2 excerpts (timestamps removed, set comparison). Nothing present in one and missing from the other. |
| T2 R1 RED | Compiled the R1 consumer (`247773d`) with the same toolchain: `unknown tactic` at lines 108 and 147, as the record says. R1 to R2 differ only in `by_contra` replaced by `apply Classical.byContradiction; intro`, plus sentinel names. `check.sh` differs only in sentinel strings. |
| Source custody | The four executable files at the consolidation revision `37fa282` are byte-identical to the tested head `29ff100`. |
| Donor hygiene scan | In `QSD.lean` and `QSD/*.lean`, no `#eval`, `native_decide`, `sorry`, `axiom`, `unsafe`, `implemented_by`, or macro/elab definitions (the word "macro" occurs only in prose comments). Scan by grep, not an elaboration-level audit. |
| **Not done** | The three GitHub Actions runs, job pages, logs and artifacts. The page fetcher refused the run URLs and the REST API returned "access not enabled" for the repository; I did not request push or credentialed access. PR #53 and evidence head `04df168` were not read. So run 48923840510 (T1 GREEN), 48924347241 (T2 R1 RED) and 48924468609 (T2 R2 GREEN) are **not independently inspected by me**. What I can say is that the same commits, toolchain and scripts reproduce the recorded outputs elsewhere. |

### 3.2 Statement audit: T1 (`ClosureConsumer.lean`)

| Intended RI claim | Lean declaration | Verdict |
| --- | --- | --- |
| One Boolean sweep equals the propositional rule step (D1.1) | `one_step` | Faithful. RI-side `step` is consumer-defined over lists and has the same shape as the donor `applyRulesStep`, so the proof is a reflection of `any`/`all` into ∃/∀, not an independent derivation. |
| Equality for every finite iteration (D1.2) | `all_rounds`, quantified over all k and generalized over S and P | Faithful. |
| Seeds persist | `seed_persists` (uses donor `iterRuleClosure_extensive`) | Faithful, minor. |
| Negative control: relative completeness does not generalize | `unseen_cell_counterexample` | Genuine. I re-derived it: p.1 && !p.2 passes both contrast predicates and differs from xor at (false, true). |
| Parallel edges, empty premise, unsupported cycle, no rules | three `decide` controls | Valid but thin. The "parallel" control has two edges with identical shape and no provenance; the cycle control is one self-loop at k = 4. |
| **Not stated** | stabilization at n−s, least closed superset, bridge to `GroundDerivesAtMost` and ranks, witness family W(v), equivariance F1-P2, carrier/admission/context | Disclosed in the file header and the record. Four donor roots are audited that no consumer theorem uses (`iterRuleClosure_monotone`, `iterRuleClosure_fixpoint_idempotent`, `groundDerives_iff_exists_depth`, `transfer_separation_witness`), plus four from modules the consumer does not use. |

### 3.3 Statement audit: T2 (`WitnessConsumer.lean`)

| Intended RI claim | Lean declaration | Verdict |
| --- | --- | --- |
| Coverage ⇔ relative completeness (D2) | `coverage_iff_relative_complete` | Exactly the Option-star encoding of D2. `reference_sound` holds by definition of `obligation`. |
| Coverage ⇔ empty residue; residue membership | `coverage_iff_residue_empty`, `residue_pair_iff` | Faithful. |
| Deletion-minimal ⇔ private pair (D3, F5-P2) | `deletion_failure_iff_private`, `deletion_minimal_iff_private` | Faithful, under the **identity** reading: `without` removes every occurrence of an ID, and `PrivatePair` quantifies over other IDs. This avoids the value-reading trap in D3. |
| Identification ⇔ coverage (D4, F5-P3) | `target_identification_iff_coverage` | Faithful, with `hR` requiring the exact set of target-disagreeing **ordered** pairs, both orientations. |
| Controls | anchor, empty/diagonal, duplicate-ID | Valid. No control uses heterogeneous output types, although the statements allow them. |
| **Not stated** | inclusion-minimal ⇔ deletion-minimal; size of W0 at most size of R; existence of a deletion-minimal subcover; non-minimum-cardinality example; per-transcript identification; empty compatible set; query refinement; F5-P1 partial maps and saturation | Outside the stated claim, but several are named in F5 and have no machine-checked counterpart. |

T2 uses the donor only in six of its ten roots; `reference_sound`, `deletion_failure_iff_private`, `deletion_minimal_iff_private` and `target_identification_iff_coverage` do not touch donor definitions.

### 3.4 Assumptions and transitive axioms

All 27 audited roots depend only on `propext`, `Quot.sound` and, for some, `Classical.choice`; no `sorryAx` and no `Lean.ofReduceBool`. `Classical.choice` enters T2 through the donor theorem and the by-contradiction proofs. Typeclass assumptions (`DecidableEq` on atoms, on each output type, on witness IDs) are explicit and harmless classically. The T1 consumer imports four donor modules (about 5.7k lines including Carriers) though it uses only `EpochI`; `#print axioms` audits only named roots, not the imported environment, as the record acknowledges.

### 3.5 Verification procedure and custody

- **Strengths.** Donor commit pinned and checked; clean-tree check; exact toolchain version check; `-DwarningAsError`; standard-axiom allowlist with `sorryAx` and `ofReduceBool` excluded; unique completion sentinel; source hashes logged; Actions pinned by SHA, read-only permissions, no persisted credentials; evidence upload on failure.
- **Statement text is not pinned.** The checker verifies theorem **names** and axioms. A theorem renamed-in-place with a weaker statement would pass. Only human review binds the statements to F1/F5.
- **Toolchain digest is logged, not compared.** The archive is downloaded and hashed but nothing fails on mismatch. The record admits this (C04); my digest matches the recorded one.
- **T1 expected roots come from the file being audited,** with a fixed count of 17. Removing a root and a `#print` line together changes the count and fails, but a replaced statement does not.
- **Trigger and naming.** The workflow is named T1, is limited to one branch, and its path filter excludes `research/qsd_t2/**`, so a T2-only edit does not trigger it; `check.sh` edits and manual dispatch do. The runner image `ubuntu-24.04` floats.
- **Custody.** Evidence is a 2.5-3.2 kB artifact with expiry 2027-03-12, recorded by metadata hash and never re-hashed by the authors, plus hand-pasted log excerpts in `QSD_TRANSFER.md`. No signed attestation. Selected-root evidence only, as the record says.

## 4. Phase C: adversarial investigation

I found **no counterexample to any theorem the consumers prove**. I found several counterexamples to readings of those theorems that are wider than their statements, and one real loss of relational information. "Executed" below means I ran it: Lean probes compiled against the pinned donor and the consumer copies (files in the appendix), or my Python checks from Phase A.

| Case | Counterexample or probe | Status | Consequence |
| --- | --- | --- | --- |
| Parallel instances and provenance | Edges e1, e2 both a ⇒ b. `encode [0,1] (fun _ => [true]) (fun _ => false)` equals two identical `GroundRule` values. Closure is the same with one edge or two. | Executed (Lean) | **Information loss.** W(b) = {e1, e2} cannot be read from closure; F5's case "two equivalent parallel rules, remove one: closure same, witness set changes" is invisible to the T1 encoding. Provenance must live in an edge-indexed layer outside T1. |
| Premise order and duplicates | One RI rule enumerated as \[true,false\] versus \[false,true\] gives unequal `GroundRule` values, yet iterated closure agrees on all four valuations at k = 2. | Executed (Lean) | Closure is enumeration-invariant; the encoder is canonical only up to list permutation and duplication. |
| Fixed-k iterate versus closure operator | Seed a, rules a ⇒ b, b ⇒ c: one round gives {a,b}, a second application of the same one-round map gives {a,b,c}. | Executed (Lean, `decide`) | `iterRuleClosure k` is a closure operator only at or beyond stabilization (k at least n−s). Neither donor nor consumer proves stabilization. |
| Empty premises | A rule with premises \[\] fires in round 1. | Consumer control | Matches F1. |
| Empty carrier | Vacuous by universal statement. | Not executed by anyone | No fixture; the record says so. Low risk. |
| Unsupported cycles | Consumer checks a single self-loop at k = 4 by `decide`. For any set U of atoms with no seed in U and every rule concluding in U having a premise in U, no atom of U is derived at any k. | **Proved by me** (`unfounded_never_derived`, axioms propext and Quot.sound) | The general statement F1-P3 needs is cheap and absent from the repository. |
| Admission and carrier restriction | F1 says a premise or target outside V\_f(c) causes input rejection. `encode` accepts any atom type, so a resource atom used as a premise silently enters closure. | Hand argument | Validation must precede encoding; T1 does not state it. Representation obligation. |
| Incomplete pair enumeration | B = Nat, target = identity, one witness that tests only whether b = 0. List R = \[(0,1),(0,2),(1,0),(2,0)\] is covered, yet atoms 1 and 2 have equal observations and different targets. | Executed (Lean) | Coverage of R implies identification only if R holds exactly the target-disagreeing pairs, which `hR` enforces. An omitted pair makes an empty residue meaningless. |
| Identical witnesses, distinct IDs | Two IDs with the same separation behavior. Index reading: neither has a private pair. Value reading: both do, yet either can be deleted. | Executed (Python) and consumer control | The consumer's identity reading is the correct one. |
| Deletion-minimal versus minimum cardinality | R = {1,2,3,4}; w\_big separates all four, w\_x separates {1,2}, w\_y separates {3,4}. Both {w\_big} and {w\_x, w\_y} are deletion-minimal. | Executed (Python) | Not formalized in Lean. The record states the distinction; a machine-checked control is missing. Minimum cover is a set-cover problem, NP-hard in general. |
| Heterogeneous outputs | `Y : I → Type` with per-ID decidable equality. | Statements allow it; no control uses it | Only equality patterns survive: the Boolean encoding discards output values, order and magnitude. Any later requirement to retain more than equality is not served. |
| Observational versus causal | F5's example h1 = x ∧ c, h2 = x; target is the outcome at x = 1 under do(c = 0). Baseline witnesses on x do not cover the target-disagreeing pair; the interventional witness does, by revealing the target directly, which F5 credits as measurement, not prediction. | Executed (Lean, via `target_identification_iff_coverage`) | The theorem expresses the example cleanly. The causal content lives entirely in how B, the witnesses and the target are chosen, which Lean does not check. |
| Relative completeness versus generalization | The consumer's rival p.1 && !p.2 passes both donor contrast predicates and differs from xor at (false, true). | Executed (Lean, consumer control, and re-derived by hand) | Completeness holds only against the named impostor class. Enlarging the class or adding pairs outside R can reintroduce residue. |
| Identification theorem and infinite B | `hR` demands a finite list holding every ordered target-disagreeing pair. If B is infinite and the target is non-constant, no such list exists, so the hypothesis cannot be met. | Hand argument | The theorem is informative only for finite B. The record says the construction needs no finiteness of B; that holds for the coverage theorems, not for this one. |
| Mathematical versus operational or deliberative SCC | F5 separates structural SCC from deliberative SCC and neither implies the other. | Specification text | The Lean results are structural facts about declared finite models. Nothing here bears on LAB-0 outcomes or a candidate's reasoning. |

### Does any correspondence lose information RI requires?

**Yes, in T1.** The Boolean closure keeps closure membership at every round, and with the depth bridge below it also keeps ranks. It loses edge identity, multiplicity and provenance (hence the F1 witness family W(v) and its transport, F1-P4), the typed attribute and admission layer, and the distinction between a derivation and a merely rank-compatible one. The record states the first and last of these. **No, in T2** for the claims it makes: coverage, residue, private pairs and identification are preserved exactly, and what is lost is output values beyond equality, which F5-P2 and F5-P3 do not ask for.

### Machine-checked bridge that was missing

The record says the donor's depth lemma is "not equality with the Boolean iteration until proved". I proved it in a scratch file (no repository touched):

```latex
\text{iterRuleClosure } k\ S\ R\ a = \text{true} \iff \text{GroundDerivesAtMost } R\ (\lambda x.\, S\,x = \text{true})\ k\ a
```

It compiled first try against the pinned donor with axioms `propext` and `Quot.sound` only. With it, F1's rank r(v) is the least k at which v is derived, and T1's "all finite iterations" connects to the proof-depth semantics. Cost: about 55 lines, no stabilization needed.

## 5. Phase D: research reuse and the dependency recommendation

**Recommendation: keep QSD as a pinned external research comparator (your option 3), but change what is kept.** QSD adds almost no mathematical leverage to T1 and T2. The better asset is a donor-free Lean twin of the bridges, with QSD retained only as an exact-pin cross-check.

### 5.1 How much of QSD do the bridges use?

- **T1 uses** the definitions `GroundRule`, `applyRulesStep`, `iterRuleClosure` and one six-line lemma (`iterRuleClosure_extensive`), plus three small definitions for the negative control. `all_rounds`, the substantive theorem, is RI-authored.
- **T2 uses** `CompletenessRelativeToClass`, `unseparatedImpostors` and one roughly 20-line list lemma (`completenessRelativeToClass_iff_unseparated_nil`). Four of ten T2 roots touch no donor definition. Under the Option-star encoding the donor theorem is the quantifier negation of D2, and `hSound` is vacuous.
- **Everything stronger that RI needs is absent from the donor:** stabilization at n−s, least closed superset, rank and witness recovery, edge provenance, equivariance, identification, deletion minimality. I proved the depth bridge and the unfounded-set theorem natively in about 90 lines using only the donor's definitions.
- **Cost of the dependency:** about 5.7k lines of donor Lean in the elaboration environment of a file that uses one module, an unverified toolchain download in CI, CC BY 4.0 with no patent grant, and an audit list padded with roots the claims never consume (so "27 reports" overstates the evidence for T1 and T2).
- **Independent cross-checks in hand:** the same-author JS comparator reproduces its recorded counts exactly (1024 closure cases, 4096 round checks, 1024 least-closure checks, 2048 coverage cases, 7828 deletion checks, 2048 target cases). Its domain is narrow: closure only on 2 facts, witnesses only as 8 Boolean maps on 3 branches, no duplicate IDs, no heterogeneous outputs, no parallel provenance. My Python checks (carrier up to 4, 594 covering families including duplicates, random identification) reach further but are also small and same-reviewer-for-my-own-derivations.

### 5.2 The four options, challenged

| Option | Verdict | Reason |
| --- | --- | --- |
| 1. Foundational dependency | **Reject** | Nothing RI needs rests on a donor theorem it could not prove in minutes. It would also import unrelated modules and a licence/patent posture into a charter that says no proof counts as qualified without independent checking. |
| 2. Selectively imported dependency | **Not now** | Defensible only if RI later wants a donor lemma it would otherwise re-prove at real cost. Today the import saves an estimated 30 to 50 lines of Lean and adds a pinned toolchain and CI. |
| 3. Pinned external comparator | **Accept, with a change** | Keep the exact pin, licence notice and the reproducible check, but run it by manual dispatch rather than as live branch CI, and say plainly that its leverage is interoperability and falsifier patterns, not proof strength. |
| 4. Historical reference only | **Right for EpochII and Weave** | No source-grounded RI target exists for them in the record. |

**Where I differ from the current recommendation.** The record says to retain QSD as a comparator and to prefer native proofs where simpler. I would go one step further: the native proofs are simpler for every claim in T1 and T2, so the Lean twin should be written **without** `import QSD`, and the donor comparison should be one extra file that states the equivalence to the donor's definitions. That makes RI's evidence self-contained and turns the donor into a genuine cross-check instead of a hidden dependency. The record's own conclusion (no admitted dependency, no gate change) is consistent with this.

### 5.3 Consolidation record: accuracy checks

- The excerpts in `QSD_TRANSFER.md` match my independent run line for line. Per the record's excerpt, the T1 GREEN run executed commit cde4e154, not 29ff100; T1 at 29ff100 rests on the R2 run's T1 regression sentinel (as recorded) and on my own local run.
- The record's own findings C01 to C05 are accurate, and I agree with each. Two statements need qualification: "no need for all of B to be finite" is false for the identification theorem, and the T1 acceptance list names "duplicate shape with distinct provenance" and "native edge-instance witness reconstruction" as acceptance items that the T1 consumer does not deliver (the record's later text discloses this).
- The unseen-cell counterexample and the three-branch anchor control are genuine and useful. The tactic-availability RED is correctly classified as non-mathematical.

### 5.4 Prospective connections to Relational Self-Recognition (not established)

The donor's `ExtensionCalculus` defines realization families (presheaves of partial realizations over build domains), extension fibers as preimages of restriction maps, and obstruction as proved emptiness of a fiber, with obstruction persisting upward. I read only that definitional core (lines 280-345) and the record's summary of the rest, and I did not review its theorems.

- **Analogy worth testing:** an empty fiber is an obstruction, a singleton fiber is unique extension, and several elements is ambiguity. That parallels F5-P3's empty compatible set, singleton target set and nonidentifiability witness. A precise map from H\_z (mechanisms consistent with a transcript) to an extension fiber could let RI state per-transcript identification and persistence under more observations.
- **What is not shown:** that RSR's local-to-global question fits the presheaf laws, that restriction maps exist for RI's record graphs, or that any QSD theorem transfers. The record's own caution applies: these are mathematical distinctions, not evidence of self-recognition or learning.
- **Suggested form:** a source-grounded paper-and-pencil mapping first, with a finite example where H\_z is computed natively, before any Lean.

## 6. Findings register

**No finding is rated High.** I found no false theorem and no failure to reproduce. Severity scale: High means a claim as stated is invalid; Medium means it limits what the claim may be used for or leaves an unresolved obligation; Low means hardening or clarity; Info means context. Classes follow your request: mathematical, representation mismatch, verification deficiency, empirical uncertainty, prospective opportunity.

### Mathematical and scope

| ID | Severity | Applies to | Finding | Required repair |
| --- | --- | --- | --- | --- |
| M-01 | Medium | T1 | A fixed-k iterate is not idempotent (executed chain counterexample), and finite stabilization at n−s and the least closed superset (F1-P1) are proved in no repository artifact; the donor fixed-point theorem is conditional. | State the T1 claim as k-round correspondence only. Prove stabilization and least closure for a finite carrier. |
| M-02 | Medium | T1 | The bridge to bounded derivation depth (hence F1 ranks) and the general unsupported-cycle theorem are absent. Both are cheap: I proved them in scratch (`iter_iff_atMost`, `unfounded_never_derived`). | Re-prove or adopt after independent re-check; add to T1. |
| M-03 | Low | T2 | Minimality results beyond the stated iff are not machine-checked: inclusion-minimal equals deletion-minimal, size at most the number of required pairs, existence of a minimal subcover, and the non-minimum-cardinality example. | Add as lemmas or controls. |

### Representation mismatches

| ID | Severity | Applies to | Finding | Required repair |
| --- | --- | --- | --- | --- |
| RM-01 | Medium | T1 | Edge identity, multiplicity and provenance are lost by the Boolean encoding, so W(v) and its transport (F1-P4) and F5's remove-one-parallel-rule case cannot be expressed. The acceptance item "native edge-instance witness reconstruction" is not delivered. | Edge-indexed encoding; define W(v); prove every reached non-seed has a witness; formalize the choose-one non-equivariance control. |
| RM-02 | Low | T1 | Premise sets become lists through a non-canonical enumeration; encoded rules differ while closure agrees (executed). | State an enumeration-invariance lemma in general. |
| RM-03 | Medium | T1 | Admission and carrier validation (F1 rejects out-of-carrier premises, targets and seeds) is outside the encoding. | Specify a validated-input predicate and prove closure stays inside V\_f(c). |
| RM-04 | Medium | T2 | Under the Option-star encoding the donor's soundness conjunct is vacuous, so "relative completeness" is De Morgan, not a truth-versus-impostor result. | Name the claim "coverage iff empty residue"; keep the donor statement as comparator. |
| RM-05 | Low | T2 | "Counterfactual identifiability" is a kernel-inclusion criterion on an arbitrary target. Interventions, paired branches, per-transcript identification, empty compatible set, query refinement and F5-P1 partial maps are not formalized. | Narrow the claim wording. Add F5's worked example (probe supplied). |
| RM-06 | Low | T2 | The identification theorem needs both orientations and a finitely listed disagreeing set, so it is vacuous for infinite B with a non-constant target; the one-orientation, unordered form used in practice has no Lean statement. | Add swap-invariance and an unordered variant; state the finite-B restriction. |

### Verification deficiencies

| ID | Severity | Applies to | Finding | Required repair |
| --- | --- | --- | --- | --- |
| VD-01 | Medium | T1 and T2 | The checker pins theorem names and axioms, not statement text. A weakened theorem under the same name would pass. | Freeze the expected `#check` types, or hashes of them, outside the audited files. |
| VD-02 | Medium | CI | The toolchain archive digest is logged, not compared. (My download matched the recorded digest.) | Pre-register the digest in `check.sh` and fail on mismatch. |
| VD-03 | Low | T1 | Four audited donor roots live in unrelated modules and four are not consumed; the root list is derived from the audited file; "27 reports" overstates evidence for T1 and T2. | Freeze consumed roots externally. Optionally add a whole-environment axiom scan. |
| VD-04 | Low | CI | The workflow carries the T1 name, its path filter excludes the T2 directory, it runs on one branch, and the runner image floats. | Rename, add a path or dispatch rule, record the image version. |
| VD-05 | Medium | Evidence | I could not open the three Actions runs. Artifacts expire 2027-03-12 and the authors did not re-hash them. The record keeps hand-pasted excerpts. | Archive full logs and artifacts with a committed hash. Have the adjudicator open the runs. |
| VD-06 | Low | Controls | Missing controls: minimum cardinality, heterogeneous outputs, incomplete R, empty carrier, F5 worked example, general cycles. | Add. Probes for four are supplied. |
| VD-07 | Info | Comparator | The same-author JS cross-check reproduced exactly, but covers 2 facts, 3 branches, no duplicate IDs, no heterogeneous outputs, no parallel provenance. | Widen the domain. |

### Empirical uncertainty and prospective research

| ID | Class | Finding |
| --- | --- | --- |
| EU-01 | Empirical uncertainty | Whether coverage over a declared R predicts anything about LAB-0 candidates or deliberative SCC is untested. The completeness of the enumerated pairs is the weak link, and nothing in Lean checks it. |
| EU-02 | Empirical uncertainty | Whether the frozen RI schema and manifest map faithfully to the encoded lists has not been tested (the record's C01). |
| PR-01 | Prospective | Test an ExtensionCalculus fiber analogy for per-transcript identification (section 5.4). Not established mathematics. |
| PR-02 | Prospective | A donor-free Lean twin with an edge-indexed witness graph (section 7). |
| PR-03 | Prospective | Formalize F5-P1 quotient maps and domain saturation, untouched by T1 and T2. |

## 7. Dispositions, repairs and next milestone

These are reviewer recommendations. Adjudication and any GREEN\_QUALIFIED status belong to your F4 process; this review is one input and does not replace an adjudicator who opens the Actions evidence (VD-05).

### 7.1 QSD-T1: relational closure correspondence

**Recommended disposition: scoped acceptance of the bounded lemma, not acceptance as F1 closure correspondence.**

- **Accept:** for any enumerated admitted edges, premise lists, targets and pointwise-equivalent Boolean and propositional seed valuations, the donor Boolean step and the RI positive step agree pointwise, and so do all finite iterations (`one_step`, `all_rounds`). I derived this independently (D1.1 and D1.2), confirmed it compiles at the pinned revisions, and found no counterexample.
- **Do not accept** the label "relational closure correspondence" for F1-P1 to P4. Stabilization, least closure, ranks, witnesses, equivariance and admission are not established by any artifact in the repository (M-01, M-02, RM-01, RM-03).
- **Conditions for a wider claim:** repairs 1 to 4 below.

### 7.2 QSD-T2: relative completeness, witness minimality, counterfactual identifiability

**Recommended disposition: scoped acceptance of the finite pair-coverage bridge, with the claim renamed.**

- **Accept:** coverage iff empty residue; deletion-minimal iff every member has a private pair, under the identity reading of "other witness"; and, when R is exactly the target-disagreeing pairs, identification iff coverage. All match my D2, D3 and D4 and handle duplicate IDs and heterogeneous output types correctly.
- **Rename:** the first result is a quantifier negation (RM-04), and the third is a finite factorization criterion, not counterfactual identification in F5's full sense (RM-05).
- **Strongest caution:** every conclusion is relative to the enumerated R, the witness family and the mechanism class H. An empty residue says nothing about omitted pairs or unlisted mechanisms (Phase C, incomplete enumeration).

### 7.3 External dependency

Pinned external research comparator (option 3), with the donor-free Lean twin as the working artifact. Details and the challenge to the current wording are in section 5.2.

### 7.4 Required repairs, in order

1. Prove finite stabilization at n−s and the least closed superset for finite carriers (M-01).
2. Add the depth bridge and the unfounded-set theorem (M-02), re-proved or adopted after independent re-check.
3. Edge-indexed encoding with a defined witness family W(v) and a proof that every reached non-seed has a witness (RM-01), plus the validated-input predicate (RM-03).
4. Narrow the T1 and T2 claim wording as above (RM-04, RM-05).
5. Pin theorem statements and the toolchain digest in the checker, and freeze the expected roots outside the audited files (VD-01, VD-02, VD-03).
6. Add the missing controls: minimum cardinality, heterogeneous outputs, incomplete R, empty carrier, F5 worked example (VD-06, M-03).
7. Archive full logs and artifacts with a committed hash, and have the adjudicator open the three runs (VD-05).

### 7.5 Unresolved obligations

- Independent inspection of runs 48923840510, 48924347241 and 48924468609 and their artifacts (not done here).
- Faithfulness of the frozen RI schema and manifest to the encoded lists (EU-02).
- F5-P1 quotient maps and domain saturation, untouched by both bridges (PR-03).
- Whether coverage over declared pair sets bears on any LAB-0 outcome (EU-01).

### 7.6 Recommended next research milestone

**QSD-M1: a self-contained Lean module that completes F1 positive closure with provenance, without importing QSD.**

- Define finite admitted edges with IDs, seeds and a fact carrier; the step operator over sets.
- Prove monotone, inflationary, stabilization at n−s, least closed superset (F1-P1), and transport under admissible relabeling (F1-P2).
- Prove rank equals least derivation depth, every reached non-seed has a rank-decreasing witness, and the parallel-edge case where the witness set changes while closure does not (F1-P3, F1-P4).
- Prove the T2 equivalences on the same carrier and add the controls listed in repair 6.
- Ship a checker that pins statement text and the toolchain digest, and one extra comparator file relating the module to the donor's definitions at the existing pin.
- **Exit criteria:** compiles warning-free from a fresh checkout; every expected root and statement frozen before the run; a reviewer other than the author opens the run logs; the record states what each theorem does not claim.

This is mathematical work only. It needs no LAB-0 execution, model access, or operational change.

## Appendix: sources, commands and scratch Lean

### Sources opened

All fetched with `git fetch --depth 1 <sha>` into separate scratch directories; nothing in either repository was modified.

- RI specifications: [f2345cab](https://github.com/etblink/relational-intelligence/tree/f2345cab9bf73d3da8bc57a0e703161693b917a3) (RELATIONAL\_SEMANTICS 0.4, STRUCTURAL\_COUNTERFACTUALS 0.3, GOVERNANCE 0.3, L1\_ACTIVATION).
- QSD donor: [97bbd423](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/tree/97bbd423779f41859f4a05fd47658cad5cb86269) (`EpochI.lean` in full for definitions and names; `ExtensionCalculus.lean` lines 280-345 only).
- Verified consumers: [29ff100e](https://github.com/etblink/relational-intelligence/tree/29ff100e728a94e5cfde8c90758e6aefffbb4e02) (`ClosureConsumer.lean`, `WitnessConsumer.lean`, `check.sh`, `qsd-t1.yml`).
- T2 R1 consumer: commit `247773d4` (for the RED reproduction).
- Consolidation: [37fa2827](https://github.com/etblink/relational-intelligence/tree/37fa2827187c7102320b941667af6afffd051df7) (`QSD_TRANSFER.md`, `QSD_BOUNDARY/REVIEW_REQUEST.md`, `finite_crosscheck.js`).
- Not opened: the three Actions run pages, logs and artifacts; PR #53; evidence head `04df168`.

### Commands run

- `lean --version` and the unmodified `bash research/qsd/check.sh <donor copy> <log dir>` with Lean 4.32.2 on `PATH`.
- `lean -DwarningAsError=true` on the R1 T2 consumer (expected failure), then `diff` against R2.
- `node finite_crosscheck.js` (output equals the recorded counts).
- Scratch compiles: the consumers copied as modules `RIT1`, `RIT2` beside the two files below, with `LEAN_PATH` set to the built donor tree and the scratch directory. Both files below compile with `-DwarningAsError=true` and exit 0.
- A Python cell with the small-case checks summarized in D5.

### Bridge.lean (my scratch file; imports only the donor's `EpochI`)

```lean
import QSD.EpochI
open QSD.EpochI

theorem iter_succ_outer {α : Type} [DecidableEq α] (R : List (GroundRule α)) :
    ∀ (k : Nat) (S : α → Bool), iterRuleClosure (k+1) S R = applyRulesStep (iterRuleClosure k S R) R := by
  intro k
  induction k with
  | zero => intro S; rfl
  | succ k ih =>
    intro S
    show iterRuleClosure (k+1) (applyRulesStep S R) R = applyRulesStep (iterRuleClosure (k+1) S R) R
    rw [ih (applyRulesStep S R)]
    rfl

theorem step_iff {α : Type} [DecidableEq α] (R : List (GroundRule α)) (S : α → Bool) (a : α) :
    applyRulesStep S R a = true ↔ S a = true ∨ ∃ r ∈ R, r.conclusion = a ∧ ∀ p ∈ r.premises, S p = true := by
  unfold applyRulesStep
  simp only [Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq]
  constructor
  · rintro (h | ⟨r, hr, hp, hc⟩)
    · exact Or.inl h
    · exact Or.inr ⟨r, hr, hc, hp⟩
  · rintro (h | ⟨r, hr, hc, hp⟩)
    · exact Or.inl h
    · exact Or.inr ⟨r, hr, hp, hc⟩

theorem atMost_succ_inv {α : Type} {R : List (GroundRule α)} {seeds : α → Prop} {k : Nat} {x : α}
    (h : GroundDerivesAtMost R seeds (k+1) x) :
    GroundDerivesAtMost R seeds k x ∨ ∃ r ∈ R, r.conclusion = x ∧ ∀ p ∈ r.premises, GroundDerivesAtMost R seeds k p := by
  cases h with
  | step hr hp => exact Or.inr ⟨_, hr, rfl, hp⟩
  | weaken hd => exact Or.inl hd

theorem iter_iff_atMost {α : Type} [DecidableEq α] (R : List (GroundRule α)) (S : α → Bool) :
    ∀ (k : Nat) (a : α), iterRuleClosure k S R a = true ↔ GroundDerivesAtMost R (fun x => S x = true) k a := by
  intro k
  induction k with
  | zero =>
    intro a
    constructor
    · intro h; exact .seed h
    · intro h; cases h with | seed hs => exact hs
  | succ k ih =>
    intro a
    rw [iter_succ_outer, step_iff]
    constructor
    · rintro (h | ⟨r, hr, hc, hp⟩)
      · exact .weaken ((ih a).mp h)
      · subst hc; exact .step hr (fun p hp' => (ih p).mp (hp p hp'))
    · intro h
      rcases atMost_succ_inv h with h | ⟨r, hr, hc, hp⟩
      · exact Or.inl ((ih a).mpr h)
      · exact Or.inr ⟨r, hr, hc, fun p hp' => (ih p).mpr (hp p hp')⟩

theorem unfounded_never_derived {α : Type} [DecidableEq α] (R : List (GroundRule α)) (S : α → Bool)
    (U : α → Prop)
    (hS : ∀ a, U a → S a = false)
    (hR : ∀ r ∈ R, U r.conclusion → ∃ p ∈ r.premises, U p) :
    ∀ (k : Nat) (a : α), U a → iterRuleClosure k S R a = false := by
  intro k
  induction k with
  | zero => intro a ha; exact hS a ha
  | succ k ih =>
    intro a ha
    cases hv : iterRuleClosure (k+1) S R a with
    | false => rfl
    | true =>
      exfalso
      have h := hv
      rw [iter_succ_outer, step_iff] at h
      rcases h with h | ⟨r, hr, hc, hp⟩
      · have := ih a ha; rw [h] at this; exact Bool.noConfusion this
      · subst hc
        obtain ⟨p, hpm, hUp⟩ := hR r hr ha
        have := ih p hUp
        rw [hp p hpm] at this
        exact Bool.noConfusion this

def anchorObs' (_ : Unit) (b : Nat) : Bool := decide (b = 0)
theorem incomplete_R_covered :
    ∀ p ∈ [(0,1),(0,2),(1,0),(2,0)], ∃ i ∈ [()], anchorObs' i p.1 ≠ anchorObs' i p.2 := by decide
theorem incomplete_R_not_identified :
    ¬ (∀ b c : Nat, (∀ i ∈ [()], anchorObs' i b = anchorObs' i c) → b = c) := by
  intro h
  have := h 1 2 (by decide)
  exact absurd this (by decide)
```

### Probe.lean (my scratch file; imports the consumer copies)

```lean
import QSD.EpochI
import RIT1
import RIT2
open QSD.EpochI

def chain : List (GroundRule Nat) := [⟨[0],1⟩, ⟨[1],2⟩]
def seed0 : Nat → Bool := fun a => decide (a = 0)
theorem p1_not_idempotent :
    iterRuleClosure 1 seed0 chain 2 = false ∧
    iterRuleClosure 1 (iterRuleClosure 1 seed0 chain) chain 2 = true := by decide

theorem p2_parallel_collapse :
    RI.QSDTransfer.encode [0,1] (fun _ : Nat => [true]) (fun _ => false)
      = [⟨[true],false⟩, ⟨[true],false⟩] := by decide
theorem p2b_enumeration_dependence :
    (RI.QSDTransfer.encode [0] (fun _ : Nat => [true,false]) (fun _ => true))
      ≠ (RI.QSDTransfer.encode [0] (fun _ : Nat => [false,true]) (fun _ => true)) := by decide
theorem p2c_closure_enumeration_invariant :
    ∀ s0 s1 a : Bool,
      iterRuleClosure 2 (fun b => if b then s1 else s0) (RI.QSDTransfer.encode [0] (fun _ : Nat => [true,false]) (fun _ => true)) a
      = iterRuleClosure 2 (fun b => if b then s1 else s0) (RI.QSDTransfer.encode [0] (fun _ : Nat => [false,true]) (fun _ => true)) a := by decide

-- F5 worked example: h1 = x ∧ c (false), h2 = x (true); target = outcome at x=1 under do(c=0)
def mech (m : Bool) (x c : Bool) : Bool := if m then x else (x && c)
def target (m : Bool) : Bool := mech m true false
inductive Wit | base (x : Bool) | interv
def obs : (w : Wit) → Bool → Bool
  | .base x, m => mech m x true
  | .interv, m => mech m true false
def Rt : List (Bool × Bool) := [(false,true),(true,false)]
theorem p3_hR : ∀ b c, (b,c) ∈ Rt ↔ target b ≠ target c := by decide
theorem p3_baseline_does_not_cover :
    ¬ RI.QSDWitness.Covers (Y := fun _ => Bool) obs [Wit.base true, Wit.base false] Rt := by
  unfold RI.QSDWitness.Covers; decide
theorem p3_not_identified :
    ¬ (∀ b c, (∀ i ∈ [Wit.base true, Wit.base false], obs i b = obs i c) → target b = target c) := by
  intro h
  have := (RI.QSDWitness.target_identification_iff_coverage (Y := fun _ => Bool) obs target
              [Wit.base true, Wit.base false] Rt p3_hR).mpr h
  revert this; exact p3_baseline_does_not_cover
theorem p3_interventional_covers :
    RI.QSDWitness.Covers (Y := fun _ => Bool) obs [Wit.interv] Rt := by
  unfold RI.QSDWitness.Covers; decide
```
