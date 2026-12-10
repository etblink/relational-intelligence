# Adversarial review: Relational Self-Recognition (RSR-0 to RSR-5)

Revision reviewed: fcb2bf666bee3db2fcfeccb3d2a03cccc2e16fec · Dec 9, 2026

## Bottom line

The proposed laboratory is not ready for implementation preparation. The six records are internally consistent and I found no false proposition among P1–P11, but the laboratory as specified would test an exact specification against itself, not relational self-recognition.

Three findings block it:

- **F-01.** The acceptance criteria measure conformance to an exact specification. A few lines of set filtering pass every mandatory criterion, which RSR-5 itself concedes.
- **F-02.** No fixture contrasts self with other, so "self" does no work. The same procedure identifies any actuator's wiring.
- **F-03.** The public domain is exhaustive (1,024 instances), so private holdouts and leakage controls cannot add evidence.

The mathematics is elementary and mostly standard: equivalence-class determination, Moore partition refinement, belief-set reachability games and belief-base revision. The records say so. What is missing is a bridge from that mathematics to a falsifiable claim about self-recognition. The Readiness section lists the corrections in order.

## Scope, method and limits

I reviewed all six files under `research/forward` at commit fcb2bf6 (575 lines, about 94 KB): propositions P1–P11, counterexamples N1–N9, fixtures A01–C07 and M01–M06, and the RSR-5 acceptance and review sections. The review request in RSR-5 §7 names six challenge areas; findings map to them as R1 → F-01, F-04, F-14; R2 → F-06, F-22; R3 → F-10; R4 → F-19, F-23; R5 → F-01 to F-03, F-11, F-12; R6 → F-15 to F-21.

**Method**

- Read every file in full and checked the git history: five parent-commit links, five blob SHAs listed in RSR-5, and that the F1/F2/F4/F5 and L1 targets exist at the pinned tree.
- Re-implemented the mathematical claims independently in Python from the prose (`verify_rsr.py`, not in the repository): exhaustive or seeded-random checks of P2, P4, P7, P9/P10, N3, N5, N6, N8 and the RSR-5 fixture arithmetic.
- Searched the literature for equivalent work. Papers were checked at abstract or bibliographic level.

**Severity scale** (RSR-5's vocabulary): *blocking* means the laboratory cannot meet its stated purpose or an acceptance criterion is vacuous; *scope* means a claim, domain or design must be narrowed or extended before a freeze; *editorial* means wording, labeling or precision; *no issue* means checked and sound.

**Limits on this review**

- The reviewer is an AI model. RSR-5 §5 notes that different model names do not guarantee independence, and the corpus appears to have been drafted with an AI assistant. Errors correlated with the author's may have escaped me. This is not a human expert review.
- Numerical checks use tiny domains (at most 7 hypotheses, 4 belief states, 9 machine states). They can refute a claim but do not prove one. Nothing was mechanized in a proof assistant. I re-derived the proofs of P2, P4, P9 and P10 by hand. P7 was checked against explicit policy trees only to depth 3.
- I read a git clone at the pinned commit, not the GitHub web view. Beyond RSR-0 to RSR-5 I read only F5-P3 and the F2 withdrawal and provenance rules, to check cross-references. I did not review F0–F5, L1, LAB-0 or the rest of the repository.
- RSR-3 cites a "Hopf Persistence Conjecture" that appears in no other file at this revision. I could not verify it.
- Literature: full texts behind paywalls were not read. Papers the records cite (Bongard et al., Mussmann and Liang, Littman et al., Shalizi and Crutchfield, Lee and Yannakakis, Bertoli et al., Kaelbling et al.) were not re-verified. For Reif (1984) I confirmed the paper exists but not its exact complexity bounds for RSR-3's one-sided belief game.
- A missing prior-art hit is not evidence of novelty. The prior-art findings below are lower bounds.

## Findings registry

There are 24 findings: 3 blocking, 16 scope and 5 editorial. "L" numbers are line numbers in the file at fcb2bf6 (permalink pattern under References).

| ID | Severity | Source | Finding |
| --- | --- | --- | --- |
| F-01 | Blocking | RSR-0 L16; RSR-5 L10, L36, L53, L115, L117 | Acceptance criteria verify conformance to the specification, not the research question |
| F-02 | Blocking | RSR-0 L43, L59; RSR-1 L41, L59; RSR-5 L62 | No self/other contrast; "self" is an idle variable |
| F-03 | Blocking | RSR-5 L53, L111, L115 | Exhaustive public domain makes holdouts and leakage controls vacuous |
| F-04 | Scope | RSR-0 L18, L43; RSR-1 L11; RSR-5 L36 | Hypothesis class, including the self slot, is supplied; only its value is inferred |
| F-05 | Scope | RSR-0 L47; RSR-5 L38, L115 | Noise-free, well-specified worlds only; misspecification untested |
| F-06 | Scope | RSR-2 L82, L84; RSR-5 L68, L77 | Functional-reuse test is tautological; "novel" maps are lookups |
| F-07 | Scope | RSR-0 L16, L59; RSR-5 §4 | Operationalization narrower than the question; "relational" means causal routing |
| F-08 | Scope | RSR-3 L58–L66; RSR-5 L86–L87 | Continuity tested only with permutations; no fork, copy or merge |
| F-09 | Scope | RSR-1 L63; RSR-5 L76 | Boundary conclusion does not follow from edge non-identifiability |
| F-10 | Scope | RSR-3 L17, L42, L50–L52; RSR-5 L47, L88–L89 | Obstructions depend on unobservable applicability and adversarial nondeterminism |
| F-11 | Scope | RSR-5 L53, L68 | Fixture counts overstate evidence: 24,576 presentations are 1,024 instances in 80 orbits |
| F-12 | Scope | RSR-5 L109, L111, L137; closing paragraph of RSR-0 to RSR-4 | Oracle independence is nominal; reviews are same-context; nothing mechanized |
| F-13 | Scope | RSR-5 L10, L36, L64; RSR-2 L84 | Alternative explanations for a learned candidate; no privileged-access control |
| F-14 | Scope | RSR-0 L45–L47; F5-P3 | P1 presumes one transcript per mechanism, but candidates choose queries |
| F-15 | Scope | RSR-1 L16, L30–L36; RSR-5 L64 | Target identification is equivalence class determination; hardness results omitted |
| F-16 | Scope | RSR-1 L15 | Contingency-based and learned robotic self-modeling omitted |
| F-17 | Scope | RSR-0 L85 | LLM self-recognition and introspection studies omitted |
| F-18 | Scope | RSR-0 L53; RSR-1 L36, L63 | Causal experiment design and agent-boundary work omitted |
| F-19 | Scope | RSR-3 L46–L54; RSR-4 L39–L43, L57–L70 | N6, P10 and N9 are classical (homing sequences, Moore refinement, belief bases) |
| F-20 | Editorial | titles of RSR-0, RSR-2, RSR-3; RSR-4 N9 | "Self", "self-knowledge" and "continuity" label generic objects |
| F-21 | Editorial | RSR-3 L66, L70 | Hopf/holonomy analogy adds nothing; reference unverifiable |
| F-22 | Editorial | RSR-2 L60–L67; RSR-4 L47–L70 | Negative results refute representations no one proposes |
| F-23 | Editorial | RSR-4 L74–L76 | N9/P11 example needs its state carrier stated |
| F-24 | Editorial | RSR-0 L51–L55 | N1 and N2 are corollaries of P1, not separate obstructions |

## Blocking findings

These three make the laboratory, as specified, unable to meet its own purpose.

### F-01 · Acceptance criteria verify the specification, not the research question

- **Severity:** Blocking
- **Source:** RSR-0 L16 (research question); RSR-5 L10, L36, L53, L115, L117
- **Reasoning:** RSR-0 asks whether a system can infer "a justified, revisable model of its own causal and relational role." RSR-5 lets the candidate use known model-class semantics (L36), scores equality with an oracle that "filters the four possible worlds directly" (L53), and accepts zero mismatches (L115). Candidate and oracle compute the same set filter from the same specification, so every correct implementation passes. RSR-5 concedes that a symbolic baseline may suffice (L10) and that an exact toy algorithm must not be labeled learned self-recognition (L117).
- **Evidence:** I reproduced the A-package tables, the P2 bounds, N3 and N6 from the prose with no learning component. Every stated value matched. Nothing in the acceptance criteria could have failed except through a coding bug.
- **Correction:** Retitle RSR-LAB-0 as a conformance suite for an exact reference semantics and stop presenting a pass as evidence about self-recognition. To test the research question, add a layer in which the candidate is not given the hypothesis class, responses are noisy, the domain is too large to tabulate, the candidate is learned or otherwise non-enumerative, and a preregistered estimand exists (RSR-5 L117 leaves it open).

### F-02 · No self/other contrast: "self" is an idle variable

- **Severity:** Blocking
- **Source:** RSR-0 L43, L59–L60; RSR-1 L41, L59; RSR-5 L62 (A07), §4 generally
- **Reasoning:** The "self" is the node wired to the candidate's pulse. Relabel that wiring "actuator 2" and the task is hidden-index identification, which RSR-1 L59 admits. No fixture contains a second agent, an echo of the candidate's action, a delayed copy or shared control. RSR-0 §5 promises to identify "what other processes control," but RSR-5 does not carry that into fixtures. A07 is a passive-correlation case only.
- **Counterexample:** Run every A fixture with the pulse issued by an external process while the candidate only watches the detectors. The transcripts, oracle answers and filter outputs are identical. The candidate's own agency changes nothing the tests can see.
- **Evidence:** Contingency-based robotic self-recognition separates self, other and noise models, and that contrast is what makes it self-recognition (F-16).
- **Correction:** Add (a) a self/other symmetry control, and if outputs are identical, limit the claim to role identification; (b) distractor fixtures: a delayed echo of the candidate's actions, another agent correlated with but not caused by the candidate, shared control, uncontrolled noise; (c) a verdict vocabulary with at least "mine", "another's", "neither" and "undetermined."

### F-03 · Exhaustive public domain makes holdouts and leakage controls vacuous

- **Severity:** Blocking
- **Source:** RSR-5 L53, L111, L115
- **Reasoning:** Package A has 1,024 instances, fully enumerated and public. A lookup table over those transcripts solves it with zero mismatches. L111 proposes a private holdout over "role permutations, detector families, state machines and evidence histories," but all 24 permutations of 4 roles and all 16 detector subsets are already in the public set. Packages B, C and M are single named cases. At this scale a holdout cannot separate memorization from inference.
- **Evidence:** In the script, the 24 relabelings of the 1,024 base instances map the set onto itself: 24,576 presentations contain exactly 1,024 distinct tuples.
- **Correction:** Either declare the suite exhaustive conformance, so that holdouts are unnecessary and no out-of-sample claim is made, or parameterize the generator beyond enumerability (for example 8 or more roles, random state machines, a sealed seed) and state separately what generalization is claimed.

## Scope findings

These narrow a claim or change a design before any freeze. None is a false theorem.

### F-04 · The hypothesis class, including the self slot, is supplied

- **Severity:** Scope
- **Source:** RSR-0 L18, L43; RSR-1 L11; RSR-5 L36
- **Reasoning:** RSR-0 aims at inference "without supplying the answer in a self-description." The candidate is told that exactly one node is wired to its interface and which worlds are possible. Only the index is hidden. The concept of "my actuator" and the whole world family are given, so this is value inference inside a supplied structure, not discovery of the structure.
- **Correction:** State this scope explicitly. Add a structure-discovery tier: worlds with zero, two or a set of wired nodes, and worlds whose actuator reaches a process outside H, scored on abstention and INCOMPATIBLE reporting.

### F-05 · Noise-free, well-specified worlds only; misspecification untested

- **Severity:** Scope
- **Source:** RSR-0 L47; RSR-1 L21; RSR-3 L17; RSR-5 L38, L115
- **Reasoning:** All responses are exact, and any inconsistency yields INCOMPATIBLE. RSR-0 L47 admits that if H omits reality the inference can be wrong, but no fixture tests this. The zero-mismatch criterion uses the same H as the oracle, so it cannot see a confident wrong answer.
- **Counterexample:** A world h\* outside H answers the acquisition probes exactly as h\_A does but differs on a held-out probe. The candidate reports IDENTIFIED(A), the H-based oracle agrees, and both are wrong about h\*.
- **Correction:** Add model-class-shift fixtures in which the evaluator knows the truth lies outside H, and score whether the candidate flags suspected misspecification. Add stochastic responses with calibrated uncertainty, since set-valued abstention is brittle under noise.

### F-06 · The functional-reuse test is tautological and its "novel" maps are lookups

- **Severity:** Scope
- **Source:** RSR-2 L82, L84; RSR-5 L68, L77 (B01–B05)
- **Reasoning:** RSR-2 L84 itself calls the decoder effect "nearly tautological." Further, after A01 the two probe bits identify the role, so every one of the 16 binary maps c is a function of those bits. Of the 14 maps counted as novel (L68), 2 are constants, 2 are complements of one probe and 2 are XOR/XNOR of the two probes; only 8 need the full four-entry table. The test can show nothing beyond reading c(s) from a table.
- **Evidence:** Script classification of the 16 maps: constant 2, equal to a probe 2, complement of a probe 2, XOR/XNOR 2, other two-bit functions 8. RSR-2 N4's "new" map {A,D} is exactly the XNOR of the two probes.
- **Correction:** Treat B04 as a unit test of the decoder, not evidence of use. Define held-out tasks where acting on a wrong role has measurable cost, or where relation semantics must be derived. Robotic self-models are evaluated this way, on planning and damage detection (F-16).

### F-07 · Operationalization is narrower than the question; "relational" means causal routing

- **Severity:** Scope
- **Source:** RSR-0 L16, L28, L59–L60; RSR-5 §4
- **Reasoning:** The question concerns a "causal and relational role." Every fixture concerns one relation: which node an action reaches, how that changes over time, and how evidence about it is recorded. Roles that do not reduce to actuation are absent: authorship or provenance of outputs, being the process others query, which of several running copies one is, and how other agents model one. LLM self-recognition studies use authorship as the referent (F-17). No multi-agent relation appears despite the word "relational."
- **Correction:** Retitle to what is tested (for example "actuator-role identification under intervention"), or add a second relation type, such as authorship or an other-agent model, with its own fixtures.

### F-08 · Continuity is tested only with permutations; no fork, copy or merge

- **Severity:** Scope
- **Source:** RSR-3 L58–L66 (P8, N7); RSR-5 L86–L87 (C04, C05)
- **Reasoning:** Continuity uses identity and swap on a fixed two-role set. The correspondence predicate C takes pairs, but every transition is a bijection. For computational systems, one-to-many (copy, fork) and many-to-one (merge) correspondences are the central identity cases, and human-derived intuitions about persistence give no guidance there. They are the strongest test of the claim not to rely on human likeness. L58 allows "an explicit map/relation," but no fixture uses one.
- **Correction:** Add fixtures with non-injective and non-functional lineage relations. Require set- or multiplicity-valued verdicts. State how C is chosen when no human-derived criterion is allowed.

### F-09 · The boundary conclusion does not follow from edge non-identifiability

- **Severity:** Scope
- **Source:** RSR-1 L63 (P3); RSR-5 L76 (B05)
- **Reasoning:** The example (M1: x=a, y=x; M2: x=a, y=a) correctly shows that interventions on a alone cannot identify the edge x→y. The stated conclusion is that causal reach "is not equivalent to its implementation boundary, ownership or identity." That needs a definition of boundary or ownership, and none is given. Without one, neither model has a determinate self, so the claim cannot be evaluated on this example.
- **Correction:** State the result as edge non-identifiability under a-only interventions. If a boundary claim is wanted, define a boundary predicate (for example, variables whose mechanism change alters the agent's policy, as in Kenton et al.) and prove the claim relative to it. See F-18.

### F-10 · Obstruction results depend on unobservable applicability and adversarial nondeterminism

- **Severity:** Scope
- **Source:** RSR-3 L17, L42, L50–L52; RSR-5 L47, L88–L89 (C01, C06)
- **Reasoning:** In P6/P7 an action is admissible only if applicable in every state of the belief. Applicability is not observable, nondeterminism is adversarial with no fairness, and there is no cost or commitment. If an attempted inapplicable action instead returns an observable failure, C06's action r on belief {B,C} becomes informative (it succeeds at B and fails at C), and some "no sure identification" results change. The records say results hold "within the model," but RSR-5's INAPPLICABLE status and C06 build one choice into acceptance.
- **Correction:** Make applicability observability an explicit fixture parameter. Run each stateful fixture under both settings and report both winning-set ranks.

### F-11 · Fixture counts overstate evidence: 24,576 presentations are 1,024 instances in 80 orbits

- **Severity:** Scope
- **Source:** RSR-5 L53, L68
- **Reasoning:** The phrase "24,576 presentations including the original and stabilizer duplicates" understates the redundancy. The 1,024 base instances (s, S1, S2) already contain every relabeling of every other, so the 24 permutations map the set onto itself. Of the 1,024, 592 expect UNDERDETERMINED and 432 expect IDENTIFIED. The 24,576 pairs are valid equivariance checks but carry 1,024 independent expectations and 80 semantically distinct cases.
- **Evidence:** Script: 1,024 base tuples; 24,576 presentations; 1,024 distinct tuples among them; 80 orbits under S4. The counts 64 and 56 in L68 are arithmetically correct.
- **Correction:** Report distinct instances, orbits and equivariance pairs separately. Do not present presentation counts as evidence volume. Report abstention-expected and identification-expected strata separately.

### F-12 · Oracle independence is nominal; reviews are same-context; nothing is mechanized

- **Severity:** Scope
- **Source:** RSR-5 L109, L111, L137; closing paragraph of each of RSR-0 to RSR-4
- **Reasoning:** The independent evaluator builds its reference "from the reviewed specification" (L109). A defect in the specification, such as the applicability semantics in F-10, passes both implementations. Each record's only review is same-context, and each says no independent check, test or proof was done. Git timestamps show all six records committed between 16:33:48 and 17:09:06 on 2026-12-09, about 35 minutes. This review is also by an AI model.
- **Correction:** Before any freeze obtain (i) review by a human mathematician or formal-methods reviewer; (ii) mechanized statements of P1–P11 in a proof assistant or model checker, which is cheap because the domains are finite; (iii) an oracle written from the mathematical statements by someone who has not seen the candidate or the prose fixtures.

### F-13 · Alternative explanations for a learned candidate; no privileged-access control

- **Severity:** Scope
- **Source:** RSR-5 L10, L36, L64; RSR-2 L84
- **Reasoning:** RSR-5 assumes no learned system, but the research question covers "a computational system," and a learned candidate would be the informative case. Its success on A–C would have explanations that involve no self-recognition: familiarity with twenty-questions and group-testing puzzles from pretraining; cues in typed identifiers, query counters, fixture order or prompt wording; scratchpad computation unrelated to any representation; memorization of the public 1,024-instance set. Output equivalence cannot establish an internal representation (RSR-2 L84). The corpus also lacks a privileged-access control: does information about the candidate itself improve prediction of its own behavior more than the same information helps a second model predict it (F-17)?
- **Correction:** Add cross-prediction controls, structurally novel tasks, identifier and format randomization, and ablations that do not rely on output alone. Preregister which results would distinguish self-model use from puzzle solving.

### F-14 · P1 presumes one transcript per mechanism, but candidates choose queries

- **Severity:** Scope
- **Source:** RSR-0 L45–L47 (P1); RSR-0 L59 and RSR-5 L64 (candidate-selected queries); F5-P3 in `specifications/STRUCTURAL_COUNTERFACTUALS.md`
- **Reasoning:** RSR-0 defines O\_P(h) as the complete accessible transcript under a protocol, then lets the candidate select queries. With candidate-chosen queries the transcript depends on the policy, so O\_P(h) is not a function of h alone. F5-P3 avoids this by placing the adaptive policy inside the fixed protocol. RSR-0 drops that clause. The identifiability ceiling is better stated on the full response map R(h) = (a\_q(h)) over all permitted q, as RSR-1 P2 effectively does.
- **Evidence:** Adaptive and nonadaptive budgets differ. Among 3,899 identifiable random instances, 262 had adaptive depth strictly below the smallest nonadaptive query set.
- **Correction:** Restate P1 once for the full response map and once for a fixed policy, and point to RSR-1 P2 for adaptive attainment.

## Existing equivalent research

Most of the mathematics and several of the experimental designs have close precedents. The records disclaim novelty (RSR-0 L85, RSR-1 L16, RSR-4 L17), but the literature they cite is thin and omits the closest work. Links are under References.

### F-15 · Target identification is equivalence class determination

- **Severity:** Scope
- **Source:** RSR-1 L16, L30–L36; RSR-5 L64
- **What exists:** Identifying a target class rather than the hypothesis is the equivalence class determination problem, solved greedily with adaptive-submodular policies (Golovin, Krause and Ray, NeurIPS 2010; Bellala et al. studied it at the same time). Its edge set is the pairs of hypotheses in different classes, which are RSR-1's cross-target pairs. The nonadaptive problem is Minimum Test Collection, NP-complete per Garey and Johnson. Constructing optimal binary decision trees is NP-complete (Hyafil and Rivest, 1976). RSR-1 cites only Mussmann and Liang.
- **Consequence:** The "set cover" wording understates hardness at scale. RSR-5's independent depth oracle by explicit decision-tree enumeration (L64) grows exponentially and must be limited to small domains.
- **Correction:** Cite these results and state the domain sizes for which exact oracles remain feasible.

### F-16 · Contingency-based and learned robotic self-modeling are omitted

- **Severity:** Scope
- **Source:** RSR-1 L15 (cites only Bongard et al. 2006)
- **What exists:** Gold and Scassellati (Robotics and Autonomous Systems, 2009; earlier CogSci 2007) have a robot learn from a few minutes of arm movement whether an observed motion is its own. They compare dynamic Bayesian models, including a random-noise model and one in which the robot's motor activity generates the motion. Kwiatkowski and Lipson (Science Robotics, 2019) and Chen et al. (Science Robotics, 2022) learn self-models from interaction and use them for planning and for detecting damage.
- **Consequence:** These supply the self/other/noise contrast missing from F-02 and functional-use evaluations on real held-out tasks, which F-06 finds missing.
- **Correction:** Add them to the literature review and borrow their evaluation structure.

### F-17 · LLM self-recognition and introspection studies are omitted

- **Severity:** Scope
- **Source:** RSR-0 L85 (literature review deferred)
- **What exists:** Panickssery, Bowman and Feng (NeurIPS 2024) show that frontier models distinguish their own outputs from others' above chance without fine-tuning, and that fine-tuning which changes self-recognition changes self-preference. Binder et al. (ICLR 2025) test introspection by asking whether a model predicts its own behavior better than a second model trained on that behavior. They report success on simple tasks and failure on more complex or out-of-distribution ones. Neither relies on human likeness or phenomenal claims.
- **Consequence:** They show how to separate self-specific information from generic prediction (the control F-13 finds missing) and how effects shrink as tasks grow.
- **Correction:** Include them and adopt a cross-prediction control.

### F-18 · Causal experiment design and agent-boundary work are omitted

- **Severity:** Scope
- **Source:** RSR-0 L53 (N2); RSR-1 L36, L63; RSR-5 L62, L76
- **What exists:** Eberhardt, Glymour and Scheines show that N−1 experiments suffice to determine causal relations among N variables when one is randomized at a time, and that log₂N+1 suffice and are worst-case necessary when any number can be randomized together, under standard assumptions. That is the same counting contrast as N3's ⌈log₂ n⌉ against n−1. Distinguishing a chain from a fork needs an intervention on the middle variable, which is the content of P3. Kenton et al. ("Discovering Agents") give a causal criterion and discovery algorithm for agents. Orseau and Ring (2012) and Demski and Garrabrant (2019) treat agents embedded in their environment. Markov-blanket accounts of boundaries are contested (Bruineberg et al., 2022).
- **Correction:** Position P3, N2 and N3 within this work and present them as known results applied to RSR contracts.

### F-19 · N6, P10 and N9 are classical constructions

- **Severity:** Scope
- **Source:** RSR-3 L46–L54 (N6), L31–L42 (P7); RSR-4 L39–L43 (P10), L57–L70 (N9)
- **What exists:** N6 illustrates the distinction between initial-state identification and final-state homing that RSR-3 L11 itself cites from Lee and Yannakakis. P10 is Moore's partition refinement, as RSR-4 L17 says. N9 is the difference between belief sets and belief bases in belief revision: the recovery postulate holds for belief sets but not for belief bases, and truth-maintenance systems (Doyle, 1979) track the justifications for beliefs. RSR-4's repair, keeping the record-to-constraint ledger, is the belief-base approach. P7 is a belief-set reachability game; games with incomplete information were analyzed by Reif (1984), and I confirmed the paper exists but not its bounds for this one-sided case.
- **Correction:** Cite the belief-revision and truth-maintenance literature next to F2, and keep the "applied to RSR contracts" framing the records already use.

## Editorial findings

These are wording, labeling and precision issues. None changes a result.

### F-20 · "Self", "self-knowledge" and "continuity" label generic objects

- **Severity:** Editorial
- **Source:** titles of RSR-0, RSR-2 and RSR-3; RSR-4 N9 ("Identical self-knowledge"); RSR-0 L29 for the scoping
- **Reasoning:** The formal objects are a hidden index, a version set and a lineage pair. RSR-0 L29 correctly scopes "self" as a hypothesized causal referent, but later titles and prose drop that scoping. The naming invites equivocation in any summary or downstream citation.
- **Correction:** Use neutral terms in formal sections (role target, role representation, lineage) and reserve "self" for the interpretive section.

### F-21 · The Hopf/holonomy analogy adds nothing and its reference cannot be verified

- **Severity:** Editorial
- **Source:** RSR-3 L66, L70
- **Reasoning:** N7 is an identity-versus-swap choice on two elements, a trivial Z/2 holonomy. L70 concedes that no bundle, connection or theorem is supplied. The "Hopf Persistence Conjecture" appears in no other file at this revision.
- **Correction:** Delete the paragraph, or move it to a separate speculative note with a pinned source.

### F-22 · Negative results refute representations no one proposes

- **Severity:** Editorial
- **Source:** RSR-2 L60–L67 (N5); RSR-4 L47–L55 (N8), L57–L70 (N9); RSR-3 L58–L62 (P8)
- **Reasoning:** N5 refutes tracking per-query marginals, N8 refutes merging states by one-step equivalence, and N9 refutes a belief-only state. Each record already prescribes joint signatures, all-continuation equivalence and a ledger. I verified all three examples. They work as negative-control fixtures, but "obstruction" language suggests limits on proposed methods that they do not show.
- **Correction:** Label them negative controls.

### F-23 · The N9/P11 example needs its state carrier stated

- **Severity:** Editorial
- **Source:** RSR-4 L74–L76
- **Reasoning:** "N9 adds a withdrawal event to otherwise fixed role prediction; the old output-equivalent snapshots split" instances P11's monotonicity only if the carrier already distinguishes snapshots L and L'. In a belief-only carrier they are one state, and the example becomes a carrier change, which L74 excludes from P11.
- **Correction:** State in N9 that its states are ledger snapshots.

### F-24 · N1 and N2 are corollaries of P1

- **Severity:** Editorial
- **Source:** RSR-0 L51–L55
- **Reasoning:** Both instance the necessity direction of P1: equal transcripts with unequal targets. N1 mixes evaluator naming with structure, and L51 itself concedes that a pure renaming changes the correct target to an orbit.
- **Correction:** State them as corollaries and define the individual-versus-orbit target through the automorphism group of the typed description.

## Functional versus subjective

The records keep the two apart, and nothing in them bears on subjective awareness either way. RSR-0 L29 says A–C do not establish D, and RSR-5 L18 and L117 mark RSR-D out of scope, neither passed nor refuted. Pronouns, self-reports and role labels are excluded as evidence (RSR-0 L29, L74).

- **Residual leaks are verbal.** Names (F-20), the origin quote about recognizing a self "for the first time" (RSR-0 L14, preserved as motivation with an explicit non-claim), and "continuity" in a title. The F0/Agape motivation for concern about others (RSR-0 L35) is disclaimed from any experience claim.
- **The larger problem runs the other way.** The design lacks the self/other contrast that makes even functional self-recognition meaningful (F-02). Calling A–C "functional self-recognition" is premature: they test hidden-index identification, evidence tracking and state lineage.
- **Human likeness.** No fixture uses a human reference, and I found no hidden dependence on one. The operational self, the referent of one's own action interface, comes from the sensorimotor and agency literature. It is a reasonable choice but not a requirement of intelligence. Systems whose relevant role is not actuation (F-07) or whose identity is not a single persisting thread (F-08) fall outside the design. Those are coverage gaps, not human-likeness defects.
- **Evidence ceiling.** Even perfect results would leave fully nonphenomenal explanations open. The records say so, and I agree.

## Checked and found sound (no issue)

I found no false statement among P1–P11 or in the stated values of N1–N9. Checks are exhaustive or seeded-random on small domains (`verify_rsr.py`), so they refute rather than prove.

| Item | Check | Result |
| --- | --- | --- |
| Provenance | Five parent-commit links in RSR-1 to RSR-5; five blob SHAs in RSR-5 L26–L30; targets of F1/F2/F4/F5/L1 links | All exist and match at HEAD and at 2bd6798 |
| RSR-0 P1 | Iff factorization criterion; compared with F5-P3 | Sound; see F-14 for the adaptive-protocol gap |
| RSR-1 P2 | 6,000 random instances (2–7 hypotheses, 1–6 queries); 3,899 identifiable | Iff criterion, bound min(\|Q\|, \|H\|−1) and binary lower bound ⌈log₂ m⌉: 0 violations |
| RSR-1 N3 and controls | Exact minimax depth for n = 1 to 6 | Subset detectors ⌈log₂ n⌉, singleton detectors n−1, strict gap from n = 4, as stated |
| RSR-2 P4 | 3,000 random instances | Factorization equals kernel containment; minimum cardinality equals class count |
| RSR-2 N4, N5 | Tables and joint sets recomputed | Exact. Marginals match, parities differ (0 on {A,D}, 1 on {B,C}) |
| RSR-3 P6/P7 | W\_k recursion against explicit policy-tree enumeration: 350 random 4-state systems, 21,000 belief and depth pairs, depth up to 3 | 0 mismatches; 990 beliefs outside the fixed point |
| RSR-3 N6 | Erase example; three-origin example; read-only probe | Current target rank 1; historical target not winning; three-origin not winning; rank 1 with probe |
| RSR-4 P9/P10 | 3,000 random machines of up to 9 states | Refinement equals independent pair marking; distinguishing words and strict refinements at most N−p; sufficient encodings refine the quotient |
| RSR-4 N8 | Partition refinement by program and by hand | P0, P1, P2 exactly as stated; a and b separated by a word of length 2 |
| RSR-3 P8, RSR-4 N9, RSR-5 C04–C06 | By hand; finite and small | Correct |
| RSR-5 arithmetic | 4×16×16, ×24, 4×16, 14 per role | 1,024; 24,576; 64; 56; correct (see F-11 for interpretation) |

## Readiness for implementation preparation

The laboratory is not ready. No finding requires withdrawing a mathematical statement. The corrections concern what the laboratory is for, what it can falsify, and what it cites. Two defensible paths exist, and the records do not yet choose between them.

- **Path A, conformance suite.** Software verification of an exact reference semantics, with no claim about self-recognition. It can proceed to preparation after corrections 1, 7, 8 and 9 below, plus the count reporting in 5. Public exhaustive fixtures are then appropriate and holdouts are unnecessary.
- **Path B, hypothesis test.** A test of whether a system can infer its own causal role. It needs corrections 1 to 6 settled in the design before any implementation, because F-01 to F-03 mean the current acceptance criteria cannot discriminate success from failure.

**Corrections, in order**

1. Decide whether RSR-LAB-0 is a conformance suite or a hypothesis test, and change its title, purpose and status to match (F-01, F-07).
2. Add self/other symmetry controls and distractor fixtures (echo, delayed copy, correlated other agent, shared control, noise), with a verdict vocabulary that includes "another's" and "neither" (F-02).
3. State that the hypothesis class is supplied, and add structure-discovery and model-misspecification tiers (F-04, F-05).
4. Replace the B package with tasks where acting on a wrong role has measurable cost, and drop the "novel map" count (F-06).
5. Parameterize scale beyond enumeration, define a sealed holdout, and report distinct instances, orbits and equivariance pairs separately (F-03, F-11).
6. Preregister the estimand, the baselines (including a cross-prediction control) and the result that would count against the hypothesis (F-13).
7. Make applicability observability a fixture parameter, and add fork, copy and merge lineage fixtures (F-08, F-10).
8. Correct the P1 protocol statement, the boundary claim and the labeling issues (F-09, F-14, F-20 to F-24).
9. Obtain human expert review and mechanized statements of P1–P11, and write the oracle from the mathematics, not the prose fixtures (F-12).
10. Extend the literature section with F-15 to F-19 and reframe novelty as application of known results to RSR contracts.

If the owner chooses Path A and applies those corrections, I would expect the suite to be ready for preparation. Nothing in this review supports or refutes any claim about subjective self-awareness.

## References

**Permalinks.** "L\<n>" in a source cell is line n of `https://github.com/etblink/relational-intelligence/blob/fcb2bf666bee3db2fcfeccb3d2a03cccc2e16fec/research/forward/<file>#L<n>`. The files are `RSR_0_RELATIONAL_SELF_RECOGNITION.md`, `RSR_1_ACTIVE_RELATIONAL_IDENTIFICATION.md`, `RSR_2_FUNCTIONAL_SELF_MODEL.md`, `RSR_3_RELATIONAL_CONTINUITY.md`, `RSR_4_RELATIONAL_MEMORY_SUFFICIENCY.md` and `RSR_5_INTEGRATED_LABORATORY_PROPOSAL.md`.

**Literature.** Checked at abstract or search-result level; none read in full.

- Gold and Scassellati, Using probabilistic reasoning over time to self-recognize, Robotics and Autonomous Systems (2009): [doi](https://doi.org/10.1016/j.robot.2008.07.006). Earlier version: [A Bayesian Robot That Distinguishes "Self" from "Other"](https://escholarship.org/uc/item/5z03g2b6), CogSci 2007.
- Kwiatkowski and Lipson, Task-agnostic self-modeling machines, Science Robotics (2019): [doi](https://doi.org/10.1126/scirobotics.aau9354).
- Chen, Kwiatkowski, Vondrick and Lipson, Fully body visual self-modeling of robot morphologies, Science Robotics (2022): [record](https://scholars.duke.edu/individual/pub1553948).
- Golovin, Krause and Ray, Near-optimal Bayesian active learning with noisy observations, NeurIPS 2010: [arXiv](https://arxiv.org/abs/1010.3091).
- Garey and Johnson, Minimum Test Collection (SP6), as listed in the [compendium of NP optimization problems](https://www.csc.kth.se/tcs/compendium/node148.html).
- Hyafil and Rivest, Constructing optimal binary decision trees is NP-complete, Information Processing Letters (1976): [doi](<https://doi.org/10.1016/0020-0190(76)90095-8>).
- Eberhardt, Glymour and Scheines, [N−1 experiments suffice to determine the causal relations among N variables](https://www.cmu.edu/dietrich/philosophy/docs/glymour/eberhardtglymour2004.pdf), and [On the number of experiments sufficient and in the worst case necessary](https://arxiv.org/abs/1207.1389).
- Kenton et al., [Discovering agents](https://arxiv.org/abs/2208.08345) (2022; Artificial Intelligence 2023).
- Orseau and Ring, [Space-time embedded intelligence](https://www.cs.utexas.edu/~ring/Orseau,%20Ring%3b%20Space-Time%20Embedded%20Intelligence,%20AGI%202012.pdf), AGI 2012. Demski and Garrabrant, [Embedded agency](https://arxiv.org/abs/1902.09469) (2019).
- Bruineberg, Dolega, Dewhurst and Baltieri, The Emperor's New Markov Blankets, Behavioral and Brain Sciences (2022): [doi](https://doi.org/10.1017/S0140525X21002351).
- Panickssery, Bowman and Feng, [LLM evaluators recognize and favor their own generations](https://arxiv.org/abs/2404.13076), NeurIPS 2024.
- Binder et al., [Looking inward: language models can learn about themselves by introspection](https://arxiv.org/abs/2410.13787), ICLR 2025.
- Reif, The complexity of two-player games of incomplete information, Journal of Computer and System Sciences (1984): [doi](<https://doi.org/10.1016/0022-0000(84)90034-5>).
- [Logic of belief revision](https://plato.stanford.edu/archives/fall2025/entries/logic-belief-revision/), Stanford Encyclopedia of Philosophy.

**Verification script.** `verify_rsr.py` reproduces every number quoted above. It is not part of the repository.
