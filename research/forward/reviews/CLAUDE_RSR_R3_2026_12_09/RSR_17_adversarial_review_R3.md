# Independent adversarial review of RSR-12 to RSR-17 (R3 series)

Date: 2026-12-09 Pacific. Reviewer: Claude Sonnet 5.5, independent context, no access to the repository owner's working session.
Repository `etblink/relational-intelligence`, pinned revision `ddcaf1f1dab0187b593c4429c39a8abced9f06aa`.
Primary document: `research/forward/RSR_17_OPERATIONAL_RECOGNITION_SPECIFICATION.md` (144 lines at the pin; line numbers below refer to it unless another file is named).
This review awards no scientific qualification and no execution authorization.

## 1. Recommendation

**REVISE_SPECIFICATION.**

The mathematics in RSR-17 is correct: every count, prediction, counterfactual and revision set I derived independently matches the document. The specification cannot yet go forward because (a) three of its five claim layers (SA, joint role/binding representation, CT) are not exercisable by the fragment it uses to illustrate them, (b) its observation and withdrawal contract is ambiguous in a way that changes stated results, so an independent oracle could not be authored uniquely, and (c) its status algebra and review crosswalk are incomplete. All of these are bounded, correctable defects. If the owner prefers neither to enlarge the world family nor to narrow the claims, the correct terminus is `STOP_AT_ANALYTICAL_RESULT`. Both that fallback and the conditions that would move this to `READY_FOR_NARROW_REFERENCE_PREPARATION_ONLY` are in section 10.

## 2. What I did

| Step | Result |
|---|---|
| Clone at pin, verify SHA | `ddcaf1f…` confirmed |
| Verify every blob pin in RSR-17 §1 | RSR-12 `392f292`, RSR-13 `fce2517`, RSR-14 `72b8d6c`, RSR-15 `47984e9`, RSR-16 `f9ea3a6` at input revision `38c8b6e`; joint disposition `c5833f0`; F5, F1, F2, SCC and LING transfer notes and INHERITANCE at baseline `6c38bb7` all match |
| Clone donor `Nested-Fibrational-Cosmology` at `ed3047c` | commit, tree `00ef55f`, `NFC_SCC_Branch.tex` blob `1f340e6` and `NFC_LING_Branch.tex` blob `4d647ba` all match |
| Spot-check donor line citations | SCC 372–381 (structural-category remark excludes reasoning or experience), SCC 646–653 (WeakGlue, status C), SCC 2132–2157 (conditional CERT-CLOSE), LING 1756–1771 (context-response meaning is not reference), LING definition of internal-factorization near 1898–1911 (phrase "constant on reference fibers" present, with a gloss that shows the intended direction): all as RSR-12/13 report |
| Rebuild the 16-world model from RSR-17's prose only | no repository code exists for RSR-17, so nothing was reused; three cells in the Claude Science compute tool (runs `run_rb01jqf91ta75f00x61nvjrbv1`, `run_kkzy7xp9jj6jjktypkwk11cczx`, `run_1np0p4cnyvbna2n9xaecm0z264`), then consolidated into the standard-library script `rsr17_independent_check.py` (run `run_aevrs9d91rkgeefbyfwxc61ckq`, exit 0), which regenerates every number in this review |
| External prior art | Gold and Scassellati (EpiRob 2006) figures and the preprogrammed-correspondence statement as RSR-14 reports them: 16/20 and 11/20 on the original schedule, 18/20 and 20/20 on the revised one; role correspondence explicitly programmed. Checked against a stored copy of the paper |

## 3. Independent derivation versus RSR-17

All of the following were computed from the model in §3.1–3.3 and match the document.

| RSR-17 claim (lines) | Independent result |
|---|---|
| 16 hypotheses (57) | 16 |
| Counts after C0, C1, E0, E1, E2: 8, 4, 4, 2, 1 (77–83) | 16 → 8 → 4 → 4 → 2 → 1; unique world (SENDER, s=1, d=1) |
| E2 alone identifies s and d for this log; E1 not indispensable (85) | Confirmed. E2 alone leaves four worlds, one per character, all with s=1, d=1 |
| SEND denotes P1, RECEIVE denotes P0 (87) | Confirmed |
| Tick 3, (u,v)=(1,1), previous a=0: log (1,1); (0,1): log (1,0) (88–89) | Confirmed |
| Tick 4, (u,v)=(0,1), previous a=1: baseline (0,0); d:=0 gives (1,0) (90) | Confirmed |
| Tick 4, (u,v)=(1,1), previous a=1: baseline (0,1); s swapped (1,0); SEND reference becomes P0 (91) | Confirmed |
| Withdraw C1: SEND {P1,P0}, RECEIVE P0 identified (94) | Confirmed; surviving worlds (SENDER,1,1) and (FIXED_P0,1,1) |
| Restore C1, withdraw E2: tick-4 log (0,0) or (1,0) (95) | Confirmed, under the channel assumption in R3-03 |
| Withdraw E1 and E2: neither reference determined (96) | Confirmed; four worlds |
| E0=(1,1) incompatible with all 16 (97) | Confirmed |

Mathematical consistency of RSR-17 is therefore established for the fragment. Everything below concerns what that consistency does and does not support.

## 4. Findings

Severity follows the repository's convention: BLOCKING means a named claim cannot be supported as written or an oracle cannot be authored; SCOPE means a claim or crosswalk entry is broader than the evidence; EDITORIAL is wording.

| ID | Severity | One line |
|---|---|---|
| R3-01 | BLOCKING | Semantic acquisition (SA) is vacuous: calibration exhausts the context space |
| R3-02 | BLOCKING | The joint role/binding machinery cannot be exercised: every reachable evidence state is a product |
| R3-03 | BLOCKING | The observation contract leaves open which channels a withdrawal removes; stated revision results depend on it |
| R3-04 | SCOPE | The fragment is hidden-parameter identification over a fully supplied model |
| R3-05 | SCOPE | The token T plays no role in any dynamics; "reference" is an evaluator-defined function of the routing bit |
| R3-06 | SCOPE | Echo is not a control for grounding in this model |
| R3-07 | SCOPE | Status algebra: MIXED has no status, and no worked case exercises a non-total target or four of the six statuses |
| R3-08 | SCOPE | The causal-use test cannot separate acquired reuse from the supplied equations |
| R3-09 | SCOPE | Continuity (CT) is claimed for changed contexts and partial domains but only filter recomputation is exercised |
| R3-10 | SCOPE | Misspecification: a delay-2 echo silently yields a wrong d in 8.8 % of cases |
| R3-11 | SCOPE | Crosswalk understates three original findings and cites a repair that RSR-17 does not contain |
| R3-12 | EDITORIAL | Branch bookkeeping in the tick-3/tick-4 predictions is ambiguous |

### R3-01 — SA is vacuous (BLOCKING)

Source: SA row (line 26); §3.2 (lines 51–57); trace (lines 75–99). RSR-14 §3 (RSR-E3, lines 37–43) for the contrast.

The only contexts with sender ≠ recipient are (P0,P1) and (P1,P0). The four characters map to the value pairs SENDER (0,1), RECIPIENT (1,0), FIXED_P0 (0,0), FIXED_P1 (1,1). That is every function from the two contexts to {0,1}. Consequences, all computed:

- After any single calibration, the unmeasured context's value is still {0,1} in every case (four cases checked). The "rule" gives no inductive bias, so no value at an unmeasured context can ever be predicted before reveal.
- After C0 and C1 the whole value table is measured. "Fresh T at L SEND denotes P1" (line 87) is the already measured C1 answer, selected by s. The reference is a lookup in the calibration table indexed by the routing bit.
- A candidate that stores the raw calibration table and never represents a character produces identical set-valued predictions on every evidence state.

So the Kaplan character/content distinction that RSR-14 and RSR-16 rely on is not instantiated, and the SA evidence column ("varying contexts, prediction before target reveal", line 26) cannot be met. RSR-14's three-participant design had a held-out context (c3 predicts C before reveal); the move to two addresses removed it.

Correction: either mark SA as not exercised by this fragment and drop it from the claims the fragment illustrates, or enlarge to at least three addresses with a held-out ordered pair and a character family strictly smaller than the function space on contexts.

### R3-02 — Joint-uncertainty machinery is unreachable (BLOCKING)

Source: obligation 1 (line 106); reviewer request 1 (line 136); RSR-14 §4 (RSR-N15, lines 45–54); RSR-16 §5 (lines 47–53).

Calibration records depend on k only. Log records depend on (s,d) only (line 53: calibration "provides evidence about k, not s,d"). Therefore every surviving set is a product S_k × S_(s,d).

- Over all exogenous prefixes of length 1 to 5 (5,094 fibers), the (s,d) fibers were product-shaped in every case; non-product count 0.
- Over 21,798 combinations of calibration subset and prefix fiber, the reference set computed from joint worlds equals the one computed from independent marginals in every case; mismatches 0.
- Singleton SEND reference with k unresolved and s resolved occurs (4 of the 45 product states enumerated); with k resolved and s unresolved occurs (2); with both unresolved never occurs, because that requires correlation.

The document asks reviewers to "check that a correct single reference need not resolve character/binding". That holds for the character side (the withdraw-C1 case, line 94) and trivially for the binding side with FIXED characters, but the correlation phenomenon the whole of RSR-14 §4 and RSR-16 §5 are about, J_same versus J_diff, cannot occur. A candidate keeping independent marginals would pass every case in the fragment, so requiring a "joint role/binding/mechanism representation" (line 106) has no discriminating test here.

Correction: state that correlation preservation is untested by this fragment, or add evidence whose outcome depends on both k and a binding, for example a calibration event that is itself a local occurrence with uncertain binding, as in RSR-14 §4 (r = k XOR j).

### R3-03 — Withdrawal does not say which channels it removes (BLOCKING for oracle authoring)

Source: lines 45, 63, 94–96.

Line 45 says the candidate sees "local a_t and received b_t if permitted" and that for the public table "local receipt payload is not needed". Line 63 says withdrawing evidence "does not undo an event or reset M". Consider E2: tick 2, (u,v)=(0,0), previous a=1, so the received b_2 equals d. If the local receipt is visible, b_2=1 alone leaves (s,d) ∈ {(0,1),(1,1)}: d is identified without the external log record. Then the stated result of "restore C1, withdraw E2 only: d ∈ {0,1}" (line 95) is true only if the receipt channel is invisible or is withdrawn with E2. The same applies to "withdraw E1 and E2" (line 96).

Two independent authors reading §3.1 and §3.3 could produce different oracles for the same revision. Correction: attach to each evidence record the list of channels it carries (log, receipt, own send, exogenous prefix), define withdrawal as removal of information rather than of a record, and either declare receipts invisible in this fragment or give a revision example with receipts visible.

### R3-04 — Hidden-parameter identification over a fully supplied model (SCOPE)

Source: §3.1 (lines 38–47); reviewer request 2 (line 137); prior findings F-01 and RV-01 (Claude and Grok dispositions).

The candidate is given the structural equations a_t = u_t and b_t = v_t XOR (d AND a_(t−1)), the exogenous u and v at every tick, the role vocabulary, faithful delivery, a trusted log, two-party bijective routing and tick synchronisation. Unknown: k (two bits), s, d. From a cold start (s,d) is identified by a two-tick prefix; of the 16 two-tick exogenous prefixes, four do it. The document says as much in places (lines 36, 103), but M is not independent in any useful sense: its "own input" v is public, so M is a deterministic function of public data and one hidden bit. L makes no decisions, since a_t = u_t is dictated by the evaluator. The "counterfactual changes to its participation" are evaluator-defined edits (d:=0, s:=1−s) to the supplied equations.

Supplied versus acquired in the fragment:

| Supplied | Acquired |
|---|---|
| The 16-world family and the policy equations | k (2 bits) |
| Public exogenous u,v for every tick | s (1 bit) |
| Local SEND/RECEIVE anchor, faithful delivery, trusted simulator log (line 45) | d (1 bit) |
| Role vocabulary and cross-context character stability (line 53) | |

This is exactly Grok's RV-01 ("a stipulated local interface and known observation law reduce A to hidden-parameter identification"). The crosswalk (line 128) records the residual as "No evidence of realization yet", which suggests more evidence would close it; the fragment instantiates the objection by design. Original F-02 also asked for comparison among own action, other action, echoes, common cause, shared control and neither; only own, other and delayed echo are present.

Correction: say plainly in §7 that RV-01/F-01 are instantiated, not merely unaddressed, and record the supplied/acquired table above.

### R3-05 — Token T has no role in the dynamics (SCOPE)

Source: lines 51–55.

T is never emitted or consumed by L or M. The "reference of T at a local SEND" is defined by the evaluator as val_k(s, 1−s); with k = SENDER it equals s. "Self-reference" in the fragment is therefore the routing bit, read off a trusted log by matching the candidate's own emitted bit to the address that carries it. That is contingency detection, the same family as the Gold and Scassellati motion-timing method that RSR-14 cites. It is legitimate, but it should not be described as semantic grounding of a self-expression, since the semantics (k) and the self-location (s) never interact (see R3-02).

One piece is sound and worth saying explicitly: with C0, C1, E0 retained and E1, E2 withdrawn (line 96), two worlds with identical internal data (s=0 and s=1) have different SEND references. That is the REF-INVIS pair of RSR-13 §6 (equal internal data, different reference), and the log record is the separating probe in the sense of REF-RECOV. The text should name it as such.

### R3-06 — Echo is not a grounding control (SCOPE)

Source: RSR-14 controls (line 64); lines 85, 47.

Any tick with a ≠ b identifies s regardless of d, because the faithful routing places the candidate's own bit at its own address (verified for all prefixes up to length 5, both values of s and d). The echo affects only d. The "mimicry/echo causing false apparent association" control listed in RSR-14 is therefore not exercised: in this model echo cannot induce a false s. s and d are separable subproblems.

### R3-07 — Status algebra (SCOPE)

Source: lines 65–71, 126–133.

- MIXED applicability has no status label; the text says "separately reported" (line 65) and the list (lines 66–70) has none. The document concedes it is "not a complete serialized status algebra" (line 71).
- Every target in the worked fragment is total on the 16 worlds (reference at SEND and RECEIVE, log predictions, d:=0, s:=1−s; by inspection). NOT_APPLICABLE, MIXED, BLOCKED and INVALID are never exercised.
- The stated precedence (validate, then access, then compatibility) means BLOCKED masks INCOMPATIBLE. That is a defensible choice, but it should be stated as a choice and tested.
- An intervention d:=0 in a world with d=0 is a no-op (verified). The status for a vacuous intervention is not specified.

Correction: define a status for MIXED, add worlds or targets that make some target partial (for example zero routed processes, as in F-04), and give one worked case per status.

### R3-08 — Causal-use test (SCOPE)

Source: obligation 3 (line 108); §2 DU row (line 28).

Every prediction in the fragment is a pure function of five bits (k, s, d) plus the supplied equations. Any implementation that predicts correctly must carry a state isomorphic to S. The prescribed test (change one acquired distinction on a copy, predict the changed target, check irrelevant targets, sham and restoration) then confirms that the prediction map reads that state. That is useful for catching a stale cache or direct answer access, and the document is right that it requires a transparent implementation. It cannot distinguish "reuses an acquired model" from "evaluates the supplied policy equations at the surviving parameters", because in this family they are the same computation. The document already says DU cannot be awarded from analytic tables (line 112); I agree and would move that sentence into the claim table.

### R3-09 — Continuity (CT) is thin (SCOPE)

Source: CT row (line 29); line 119 (no coarse-graining); line 94 (historical assertion "keyed to prior evidence snapshot").

CT requires "fixed/changed contexts and partial domains, exact active evidence and loss bookkeeping". The fragment exercises withdrawal and restoration, which are set intersections and therefore order-independent, and one structural reroute. It has no occurrence or referent transport maps (the f and g of RSR-16 §2), no partial domain, no provenance record format, and no representation of the "historical assertion keyed to a prior evidence snapshot". The fragment says it includes no coarse-graining, so RSR-16 §4 (E6, where a coarse predicate fails to descend) is not exercised either.

### R3-10 — Silent misspecification, quantified (SCOPE)

Source: obligation 5 (line 110: "delayed echo"); §3.3 (line 71: "no guarantee of detecting" misspecification).

Take a world outside H: echo with delay 2 instead of 1, d=1, and run the H-filter on its logs (all exogenous prefixes up to length 5, both s; 2,728 cases):

| Outcome of the H filter | Cases | Share |
|---|---|---|
| Empty (detected as incompatible) | 2,240 | 82.1 % |
| Non-empty and contains the true (s,d) | 248 | 9.1 % |
| Non-empty and excludes the true (s,d) | 240 | 8.8 % |

Of the 240, 224 are singletons, i.e. the filter reports IDENTIFIED with a wrong d. s was never the wrong coordinate. Example: prefix (1,0),(0,0) with true s=0 returns {(s=0,d=0)}. This makes the document's acknowledged limit concrete and gives the delayed-echo challenge of obligation 5 an expected-status table.

### R3-11 — Crosswalk (SCOPE)

Source: lines 126–133; joint disposition lines 24–43, 49–55; Claude disposition F-01 to F-24; Grok disposition RV-01 to RV-14.

- RV-03 "preserved minimax repair from RSR-11 where applicable" (line 130): RSR-17 contains no minimax content; the repair is preserved only by reference to RSR-11.
- F-03 (an exhaustive public domain cannot support generalization claims; held-out families and custody needed): RSR-17's answer "Explicitly public calibration only" concedes the claim rather than addressing custody or held-out structure. That is an acceptable response, but the residual column should say that the generalization question is withdrawn, not deferred.
- RV-01/F-01: see R3-04.
- The seven original blocking IDs (RV-01 to RV-04, F-01 to F-03) are all listed, and "earlier blockers are not closed" (line 124) is correct. The R2-05, R2-06, R2-09, R2-10, R2-11, R2-12, R2-14 and R2-15 entries of the joint disposition are not in the crosswalk table; line 135 preserves them by blanket statement only.

### R3-12 — Branch bookkeeping (EDITORIAL)

Source: line 90.

"Tick 4 with (u,v)=(0,0) would also be nondiscriminating for d" is true on the second tick-3 branch (a_3=0) and false on the first (a_3=1): computed logs for d=0 and d=1 are identical on branch two and are (0,0) versus (1,0) on branch one. The sentence reads as a general statement. Label the branches and give each tick-4 line its branch.

## 5. Circularity and supplied-assumption audit

- Direct measurement versus prediction. The calibration returns val_k(c) directly; it is the reference value at that context. Because C0 and C1 are the only two contexts, they directly measure both values that any local SEND or RECEIVE reference can take. The only inferred quantity is which measured value applies, i.e. s. The "pre-reveal prediction" at lines 87 and 91 is thus a selection among already measured values. The document's own caution that "one more direct observation of the target is measurement" (line 99) applies here.
- Noncircularity of s. The log is generated from the same variables that define the target, but the candidate sees its own emitted bit and the ordered log, not s. Identification of s from a ≠ b ticks is not circular. It is supplied-model identification.
- Stability assumption. "The same character is assumed to apply to calibration and local occurrences" (line 53) is the whole link between semantics and the local occurrence. It is stipulated, not acquired, and should be labelled as such wherever SA or GR is claimed.
- Trusted simulator. Line 45 says the model is "a trusted simulator, not real-world authentication". Grounding "against an independent external record" therefore means grounding against a record the evaluator promises is faithful.

## 6. What conventional inference already accomplishes, and what is unresolved

Already accomplished by conventional methods, in this fragment: a uniform-prior posterior or a 16-element version-space filter returns exactly the support sets in §3 above; the character is cross-situational lexicon learning over four hypotheses; s is contingency detection; d is parameter estimation of a known-form transducer; the structural counterfactuals are forward evaluation of the supplied equations with a parameter changed. The specification already accepts this (lines 32, 110, 112), and I find no capability in the fragment that a conventional realization lacks.

Unresolved, and not addressed by the fragment:

1. Acquiring the hypothesis family itself: the policy form, the role vocabulary, the anchor, and the character-stability assumption.
2. Generalization to an unseen context (blocked by R3-01), to an unseen mechanism class (R3-10), or to more than two parties and shared or relayed events (outside the model, lines 57, 132).
3. Correlated role/binding uncertainty (R3-02).
4. Causal use in a non-transparent system; behavioral tests alone do not identify a mechanism (line 32).
5. Continuity across changed contexts, partial domains and scale (R3-09).
6. Any link to a real, non-simulated external record.

## 7. Four-way distinction

| Level | Status for RSR-12 to RSR-17 |
|---|---|
| Mathematical consistency | Holds for RSR-17's fragment. Every count and revision independently reproduced; every repository pin and the cited donor lines checked. Not a proof audit of SCC or LING |
| Executable conformance | Not assessable. No code, trace file or oracle exists (line 144), and R3-03 means an oracle would not be unique |
| Functional capability | Not shown and not showable by this fragment. Hidden-parameter identification is shown to be possible in principle; SA, joint representation, DU and CT are not exercised (R3-01, R3-02, R3-08, R3-09) |
| Subjective awareness | Out of scope and correctly so (claim X, line 30). Nothing here bears on it |

## 8. NFC SCC and LING inheritance

- Hashes, tree and the four spot-checked line ranges match RSR-12/13/17. Nothing is imported as a theorem; the caveats (conditional CERT-CLOSE, conditional REF-INVIS and REF-RECOV, the reference-fiber wording) are carried faithfully.
- RSR-12 §3's minimal-carrier negative control (two singleton witnesses that are each deletion-minimal with empty intersection) is correct, and its relation to WeakGlue's hypotheses at lines 646–653 is stated correctly.
- RSR-13's caution that the donor's phrase "constant on reference fibers" points the wrong way for the operational use is well founded: the same definition glosses it as dependence only on internal data, and the REF-INVIS proof uses an object with identical internal data.
- RSR-17 §6 does not use the inheritance in the fragment. Nothing in §3–§4 depends on SCC or LING beyond F5's finite factorization criterion, which is elementary. The inheritance motivates the claim structure, not any result.

## 9. Joint disposition of the earlier reassessments

The joint disposition (`JOINT_DISPOSITION.md`) accurately records that the H-R design was retired and that the next question should be foundational. RSR-12 to RSR-17 follow that route faithfully: performance superiority is no longer a criterion, conventional realization is accepted, supplied anchors are declared, and no experiment or code was added. What the disposition could not foresee is that the narrowing leaves a fragment small enough to exhibit R3-01 and R3-02. The route recommended by the joint disposition (first study the closest literature, then formulate noncircular criteria and impossibility controls, then propose a narrow realization only if warranted) has reached the point where the criteria exist as claims but the fragment does not yet test them.

## 10. Corrections that would move the recommendation

For `READY_FOR_NARROW_REFERENCE_PREPARATION_ONLY`, all of the following:

1. Narrow the claim layers the fragment illustrates to hidden-parameter identification plus evidence-ledger conformance, or enlarge the family so SA and the joint representation have content (at least three addresses, a held-out context, and one record coupling k and a binding).
2. Specify per-record channels and information-level withdrawal (R3-03).
3. Close the status algebra, including MIXED, with at least one partial target and one worked case per status (R3-07).
4. Add the delay-2 echo misspecification control with expected statuses (R3-10).
5. Fix the branch labels and publish the trace as a machine-readable table (R3-12).
6. Correct the crosswalk entries for RV-01/F-01, RV-03 and F-03 (R3-11).
7. Have the oracle authored by a party who has not seen this review's script.

If the owner chooses neither to enlarge the family nor to narrow the claims, the honest conclusion is `STOP_AT_ANALYTICAL_RESULT`: the analytical result is that, under the supplied model, relational self-location is hidden-parameter identification that conventional filtering already solves.

## 11. Evidence limitations

- One AI reviewer, same vendor family as the earlier Claude reviews; errors may be correlated with them. No human or formal-methods assurance.
- My code is mine alone, written from RSR-17's prose. It matches the document, which shows consistency between two readings, not that the specification is the right one.
- Finite enumeration: all exogenous prefixes up to length 5 and the evidence states listed above. These support the stated structural claims for this family; they are not proofs for larger families.
- I did not audit the full SCC (2,287 lines) or LING (2,096 lines) sources, only the cited ranges and hashes. I did not read F1, F2, F4, the 340-line second Claude reassessment, or either Grok source text in full; I used F5, the SCC and LING transfer notes, RSR-12 to RSR-17 in full, and the three dispositions (Claude original, Grok original, joint).
- I did not verify the Stanford Encyclopedia, Gentner, Binder et al. or Goguen and Burstall citations. The Gold and Scassellati check used a stored copy of the paper.
- No claim here depends on running any repository code; none exists for RSR-17.

## Appendix: counts quoted in this review

| Quantity | Value | Run |
|---|---|---|
| Worlds | 16 | run 1 |
| Trace counts | 16, 8, 4, 4, 2, 1 | run 1 |
| Contexts with sender ≠ recipient | 2 | run 2 |
| Characters equal to all functions on those contexts | true | run 2 |
| (s,d) fibers checked / non-product | 5,094 / 0 | run 2 |
| Evidence states, joint versus marginal reference mismatch | 21,798 / 0 | run 2 |
| Singleton SEND reference: k unresolved only / s unresolved only / both | 4 / 2 / 0 | run 2 |
| Two-tick prefixes identifying (s,d) | 4 of 16 | run 2 |
| Delay-2 truth: empty / contains truth / excludes truth (singleton) | 2,240 / 248 / 240 (224) of 2,728 | run 2, run 3 |
| Tick-4 (0,0): d discriminated on branch one / branch two | yes / no | run 3 |
