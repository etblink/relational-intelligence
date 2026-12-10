# Joint reassessment disposition — RSR-11

2026-12-09 Pacific. REASSESSMENT_RECEIVED / REVISE_DESIGN / IMPLEMENTATION_BLOCKED / NOT_QUALIFIED.
Reviewed pin: [1f9266d3f02d0d0a5f78d073b36340f260666a1f](https://github.com/etblink/relational-intelligence/tree/1f9266d3f02d0d0a5f78d073b36340f260666a1f/research/forward). The Grok reassessment and its preliminary [disposition](../GROK_RSR_REASSESSMENT_2026_12_09/DISPOSITION.md) remain unchanged. This reconciles both reviews, not an independent adjudication. Main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94.

## 1. Custody and evidence

All five owner-supplied originals preserved byte-for-byte in this directory. Git blob hashes calculated on local originals and matched against created remote blobs. All are UTF-8 with LF and terminal newline.

| File | Bytes | SHA-256 | Git blob |
|---|---:|---|---|
| [Adversarial-reassessment-RSR-6-to-11.md](Adversarial-reassessment-RSR-6-to-11.md) | 48515 | ecacc8c6a31b40f6a8cfc0ee82b1721fa227245c87703817fd90f2b114445a41 | e26f583cbda0ceaa7dd3593fb9667eeea3259513 |
| [verify_part1_stdout.txt](verify_part1_stdout.txt) | 2032 | 943e1a5dcb86073d466aad051b325bdad26d975c1e4095e3a92a583e933cbcc8 | f7f28432f3d0cf4c2be68e4f65f03e73228bd061 |
| [verify_part2_stdout.txt](verify_part2_stdout.txt) | 4589 | 4b6fe0e9f28d024ec70c917bca091c0f086472692fe330259aa5c2669fec4380 | 7f3e90b7ddfd1114e5550e4dc73ed735cd592f1b |
| [verify_part3_stdout.txt](verify_part3_stdout.txt) | 1639 | 23cc65937d7374b159b5c70610b6c654ea3ffc7265af8ccba9a20163bbfd92b2 | edea5d82218e245e593ca774873f44bea69f201e |
| [RSR_reassessment_verification.ipynb](RSR_reassessment_verification.ipynb) | 33984 | 8b20ae64115afd35a9d489e564b3a2fd7e3a621c858a57d40ad97850ac422597 | 2ba41d60b3d0c28ada3043c0744934265c210b6f |

Archive head 8afc59af9b9242822aeade0d1f393752b9481b3e. Notebook inspected as source. Replayed only the finite-math code cell (zero-based cell 3, unchanged code) in a separate temporary local directory, Python 3.13.5, -I -B, 15s timeout, with numpy and networkx available. Exit 0; generated 2032-byte verify_part1_stdout.txt exactly equals supplied artifact (SHA-256 above); transient environment startup stderr included unrelated spreadsheet warmup traceback, no checker error/exit failure. No notebook-wide execution. Did not rerun Monte Carlo cells 5/7 or cell 9; latter executes an environment-dependent literature helper. Thus no new claim to verify DOI checks or reproduce sensitivity study. The checker reproduction is neither independent algorithm authorship nor a laboratory run.

Part 1 confirms within finite checks: Fano automorphism counts 168 and 336; marked orbit sizes (1,6), (3,4), (1,2,4); sample lexicographic product checks; P15/P17/N13/N14/P22 examples; all 16 class-by-b-by-t cells have differing optimal action sets; 8 of 32 function/b pairs show existential own dependence but no effect at actual b; minimax recurrence vs bounded tree search 400 random instances, zero mismatches; named splitter counterexample optimum 2 versus naive 3. This is evidence for these checks only, not proof of P1–22, formal qualification or an independently assessed scientific result.

Claude reports 15 substantive findings (R2-01–15) plus R2-16 verified entry; 4 blocking, 8 scope, 3 editorial, 1 verified. Grok reports seven IRR entries. Both reject readiness. The original reviews were intentional inputs; the second Claude review may have correlated errors with the first, and neither external context is human assurance. The report explicitly omits F0–F5, L1, LAB-0 and full-text literature review. Preserve those limits.

## 2. Reconciliation and dispositions

| Finding | Disposition | Overlap with Grok |
|---|---|---|
| R2-01 | ACCEPT. H-R lacks defined representation and mechanism-specific contrast; retire its proposed priority rather than assume a distinct faculty. If engineering comparison revived, define named programs and controlled single-factor intervention, with scope. | IRR-01,07 |
| R2-02 | ACCEPT. B is a bit, not a participant policy; primary task cannot instantiate observational correlation, delayed echo and genuine independently acting counterpart as specified. Equal evidence is an identifiability control, not affirmative evidence. Correlation among chosen probe settings is possible, but not the proposed policy/confounding stratum. | IRR-01,05 |
| R2-03 | ACCEPT insufficiency; clarify not necessary means not necessary, not useless. All class/context cells have incompatible optimal actions; role class alone cannot guarantee exact optimal decision. It may still have predictive value under particular populations. Conditional response predictions or sufficient decision statistics required. | IRR-01,02 |
| R2-04 | ACCEPT. Reviewer-chosen law sensitivity demonstrates material dependence on unspecified design choices; numbers not estimates of future D. Specify law and prospective feasibility before a statistical comparison; no population-headroom certainty follows from noisy empirical estimates. | IRR-03,04 |
| R2-05 | ACCEPT. A task context in the probe domain can be directly read by two calls; restricted probes change the task. Epoch notice is supplied side information, not change detection. Separate prediction after known change from discovery. | IRR-03 |
| R2-06 | ACCEPT. Parameter sharing is not recursive individuality; no specified internal evidence mechanism connects to binding. Qualify: independent function laws alone do not imply zero information from the inner structure when topologies or bindings are correlated. Specify joint law before asserting independence. | IRR-05 |
| R2-07 | ACCEPT. Named competent methods, budgets and feasible approximations required if benchmark revived. Graph counts concern ordered labeled constructions under one convention; do not count them as distinct observable behaviors or prove all exact inference infeasible. | IRR-01,07 |
| R2-08 | ACCEPT with prior IRR-04 qualification. Correct bound, null-boundary behavior, margin/power/headroom and development-budget issues. Empirical gap below 0.09244 is a warning, not a proof of impossible observed support on a future draw. Equal budget and precise comparison conditional on D. | IRR-02,04 |
| R2-09 | ACCEPT. Public generator and sealed draws are not by themselves out-of-family generalization. Specify structural and model-class shifts separately; retain indistinguishable misspecification as limitation. | IRR-03,05 |
| R2-10 | ACCEPT. Exchange with replicable evidence is ordinary information gain and association. If claiming distinctive reciprocal evidence, specify separate legitimate access, matching and permission; not proof of mutual understanding or concern. | IRR-05,07 |
| R2-11 | ACCEPT. Human/formal assurance and independent evaluator remain open. Replayed same checker, not a new implementation. P7/P9 premises need verification; no promotion. | IRR-06 |
| R2-12 | ACCEPT. Prior-art coverage incomplete, including hierarchical overhypotheses, meta-learned causal inference, amortized structure learning, cross-prediction and contingency-based self-recognition. No novelty verdict; full-text intake required. | IRR-05,07 |
| R2-13 | ACCEPT. Separate global existential channel dependence d_A(z)=exists b contrast, from conditional d_A(b,z) at specified b, and actual-token attribution. RSR-6/10/11 must not be read as one unqualified target. | IRR-02,05 |
| R2-14 | ACCEPT. Keep project name as research question; use neutral names for operational claims and conformance/engineering artifacts. Normative foundations motivate inquiry, not derived from causal classifications. | IRR-05,07 |
| R2-15 | ACCEPT. VIDEO-002 canonical donor provenance still open; no source promotion. | prior F-21 |
| R2-16 | RETAIN scoped verification. No false statement in checked finite instances. The check reproduced exactly; not formal proof or scientific qualification. | IRR-06 |

Additional source-audit notes: the supplied simulation's role-class policy is trained on first-half class only, not (class,b,t); evaluated on second half while the best fixed policy is selected on the entire frame. Therefore the -0.015 to +0.010 range is illustrative, not an unbiased paired estimate of best class-conditioned performance. The exact enumeration, including t and b, supplies the real insufficiency result. Probe selection excludes the two test points using evaluator task knowledge; this is an explicit reviewer instantiation, not a frozen acquisition protocol. The sensitivity study uses 24 x 3000 worlds (plus six reachable-target runs) under reviewer-chosen laws; constant-output rates 1.4–46.9%, own conditional effects 9.5–31.4%, role-class neither 42.9–81.1%. These demonstrate sensitivity, not a future population, inferential intervals or evidence of H-R. Three of 24 estimated baseline-oracle gaps below the proposed observed support threshold suggest design risk, not population impossibility. Report and notebook remain unaltered.

## 3. Original review status

All seven original blocking IDs remain open. Distinguish partial correction from closure:
- RV-01/RV-02/F-01/F-02: remain blocking for the proposed scientific claims.
- RV-03: static minimax correction verified on finite instances; status algebra and independent exact oracle open (Path A).
- RV-04: narrower scope helps; exact schema/generator open for any new study.
- F-03: larger candidate world family removes original small-table exhaustiveness in the proposed design; actual generator, split, leakage and independent custody still open.

No discrepancy between Grok's "remains blocking" and Claude's "partially addressed" changes readiness. Original scope/editorial findings tracked in both earlier dispositions and Claude §3; no silent closure. Claude's conditional Path A readiness is at most a recommendation for specification preparation after conditions; it does not grant authority or require pursuing the suite. H-A/H-I calibration requires redesign and neutral label; H-R as posed should not proceed.

## 4. Decision recommendation — return to the foundational question

Recommend suspending RSR-11 as a proposed scientific protocol and retiring H-R's priority (preserve history, do not delete). Distinguish **functional capability**, **mechanism/use**, and **comparative engineering performance**. The owner's motivating question does not require a new computational primitive or superiority over classical inference. The two reassessments are evidence against the discriminative adequacy of our *design*, not against the possibility of computational relational self-location. A standard posterior may implement the capability; merely inferring a hidden index in a stipulated family is a narrower result, and neither proves selfhood.

Proposed next question (not a claim or frozen operational definition): under what independently specified relational evidence conditions can an interacting system construct, revise and causally use a model connecting its own local events to a shared process/environment, with appropriately scoped uncertainty, without relying on human likeness or a supplied binding answer?

Three separable research obligations:
1. Grounding: declare what minimal local event/interface record is available, what binding is inferred, and independent evaluator semantics for self/other attribution. Include genuine distinct policies/observational trajectories, delayed/relayed/shared events and unidentifiable cases. A supplied anchor is an assumption; an index recovered from evidence is not metaphysical identity.
2. Use and revision: distinguish a model that is acquired and actually consulted from output-only equivalence or supplied decoder input. On a transparent reference mechanism, inspect data dependencies and use targeted synthetic representation changes, matched sham/restoration and collateral-state controls. Specify what the model contains beyond a four-class label (e.g. conditional effects, provenance and binding uncertainty), and what tasks those facts suffice for. Standard mechanisms are acceptable; do not use comparison with a weaker program as evidence of novel cognition.
3. Limits and transfer: compare internally/external acquired evidence only where a predeclared relation links scales to the binding or target; preserve recursive structure and reciprocal perspective as optional separate questions, not necessary acceptance conditions. A null transfer result, equivalent implementations or unidentifiability certificate is legitimate negative knowledge.

Scope the first inquiry to conceptual and mathematical operationalization, not immediately another large circuit benchmark. First study the closest contingency-based self/other and de se/introspection literature, distinguish functional recognition from subjective awareness, and formulate noncircular criteria and impossibility controls. Only if those warrant it propose a narrow reference realization and reviewable protocol, with distinct authorization. An exact conformance suite or efficiency benchmark may be useful later, but is secondary and not a definition of recognition. H-R need not be salvaged merely to demonstrate difference. Seek owner agreement on this change of direction before promoting the next stage. No independent reviewer assessed this new recommendation; no gate opened.

## 5. Governance

Neither review nor this disposition authorizes implementation, model access, experiments, CI, host provisioning, or canonical merge. No new generator, candidate, holdout or oracle; no experiments performed by the Project Lead except the unchanged finite-review-checker reproduction above (review evidence only). All preceding RSR documents, original and revised reviews, main, L1, LAB-0 and other repositories remain unchanged. Original RSR-11 remains historical design with all applicable blockers. Human/formal review, literature, source donor provenance and independent adjudication outstanding.
