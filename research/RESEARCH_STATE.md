# Research state

Snapshot of 23 December 2026 Pacific · `main` at [36e1e3b](https://github.com/etblink/relational-intelligence/tree/36e1e3b22003dc30bdc0d30738a9176f063832d2) plus 18 unmerged branches · housekeeping summary, not new evidence, a decision or a qualification

The [knowledge index](../knowledge_network/INDEX.md) lists studies. This page lists what they add up to: what holds, what failed, what is assumed, what is open, and why we are looking where we are. The linked study is always the authority. If this page disagrees with it, this page is wrong.

## In one minute

- **Nothing in RI is qualified.** No RI result has the [F4](../charter/GOVERNANCE.md#2-separate-scientific-status-review-and-workflow) verdict GREEN_QUALIFIED. "Qualified" beside a mathematics result refers to the donor project, at the donor's scope.
- **The strongest results are small theorems.** Six Lean receipts on `main` cover 57 named roots about recurrence, matrices and linear maps. They do not verify our programs or say anything about minds.
- **Most other results are exact counts on synthetic problems,** checked by a second program from the same author.
- **The recurring gap:** the methods work when someone supplies the possible explanations, the trusted checks and the limit on errors. No study shows a system finding these for itself in ordinary records.
- **The one model test of our witness procedure did not favour it.** With the procedure in the prompt a local model scored 0 of 12, against 1 of 12 without. Both arms mostly failed. It is on an [unmerged branch](#work-that-main-cannot-see).
- **Gate:** L1 is open. L1-FREEZE is open, its precheck is blocked and HOST-0 is paused.

## What holds

**Kernel** = Lean-checked statement. **Argument** = written proof, not machine-checked. **Exact** = complete count of a finite synthetic problem, same-author check. **Observed** = something that happened outside our own calculations. Terms are mapped in the [vocabulary](../knowledge_network/VOCABULARY.md).

| Claim | Basis | Where it stops |
|---|---|---|
| A question is answerable from the evidence exactly when every world that fits the evidence gives the same answer | Kernel for linear maps, [RI-LEAN-06](formal/RI_LEAN_06_RECEIPT.md). Argument in general, [F5-P3](../specifications/STRUCTURAL_COUNTERFACTUALS.md) | Needs the full set of possible worlds. Says nothing about how to find them |
| When evidence is added or withdrawn, we can say which answers survive, need repair or fail | Kernel for the linear criterion. Exact: [expansion](quantum_information/RI_INCREMENTAL_COVERAGE.md), [withdrawal](quantum_information/RI_WITNESS_WITHDRAWAL.md) | The programs are not verified |
| Keeping a conclusion without its reasons is unsafe. It gave 624 wrong answers in 1,296 withdrawals; keeping the decisive report IDs gave none | Exact, [review rule](review_rule/README.md) | Two supplied rules. Ordinary inference also solved it |
| What memory must hold depends on which corrections may come | Exact, [revision memory](provenance/revision_memory/README.md) and [rollback](protected_edits/rollback/README.md) | The family of corrections is given in advance |
| Choosing the next question from earlier answers can cost less: 9 against 10 replies, 10 against 15, 5 against 8 | Exact, [rule transfer](rule_transfer/README.md), [decision inquiry](decision_inquiry/README.md), [memory questions](provenance/memory_questions/README.md) | Not general. No worst-case gain in [RWSP-03](protected_edits/shared_errors/README.md), and none over the best fixed order in [targeted repair](targeted_repair/README.md) |
| Agreement does not show independence. Matching readings cannot certify a shared or separate source | Exact, [RWSP-03](protected_edits/shared_errors/README.md). Demonstrated in our own code by [RI-WD-06](provenance/shared_origin/README.md) | Finding an unlisted shared source remains open |
| Whether a linear edit can meet its request and keep protected responses is decidable, with a short certificate when it cannot | Argument and Exact, [RWSP-01](protected_edits/README.md) | Fixed features, linear change. No model has been edited |
| On the original BFSS carrier, a distinction can move out of reach of simple observations while remaining fully present | Argument with exact coefficient checks, [witness scrambling](quantum_information/BFSS_WITNESS_SCRAMBLING.md) | A constructed transformation, not BFSS Hamiltonian dynamics |
| A protected relation can be stable without being rigid | Argument, [LAP-12](agape/LAP_12_ADAPTIVE_STABILITY.md). Kernel for parts of the matrix algebra, [RI-LEAN-03 to 05](../knowledge_network/INDEX.md#formal-results-and-bfss-witnesses) | A property of a mathematical flow. Nothing adapts on its own |
| The mathematics project adopted two interfaces RI proposed, and later gates there passed | Observed, [BD-to-AM](provenance/RI_BD_AM_REUSE_OUTCOME.md) | No comparison with what it would have done anyway |

## What failed or was ruled out

| Tempting idea | What we found |
|---|---|
| Wait for a contradiction before doubting an explanation | 276 wrong predictions in 2,016 cases that needed a new distinction. [Explanation repair](explanation_repair/README.md) |
| Prefer the smallest explanation | It can hide an equally supported opposite answer. [Repair search](repair_search/README.md) |
| Challenge assumptions one at a time | Two can hide the same mistake. Only questioning both exposes it. [Assumption inquiry](assumption_inquiry/README.md) |
| Trust a calculation that passes its final test | With a whole degree deleted, the FIXED52 margin stayed positive and grew about 27,848 times. [RI-WD-02](provenance/fixed52_moment_dependency/README.md) |
| Check each part separately | Four interaction terms passed every single check. [RI-WD-04](provenance/evidence_adequacy/README.md) |
| Repair a conflict as cheaply as possible to find the bad source | In 8 of 40 cases every cheapest repair kept it. [Conflict repair](quantum_information/RI_CONFLICT_REPAIR_RESULTS.md) |
| Learn from past corrections which ones to expect | Matches the best choice while conditions hold. Worse than treating all as equally likely when they reverse. [Revision learning](quantum_information/RI_REVISION_LEARNING_RESULTS.md) |
| Keep a small cache to beat rebuilding | It did not. An earlier run timed out and is preserved. [Hybrid coverage](quantum_information/RI_HYBRID_COVERAGE_RESULTS.md) |
| Persistence implies generativity or care | Counterexample. [AGAPE-0](agape/AGAPE_0_PERSISTENCE_GENERATIVITY.md) |
| Physical or categorical structure gives a participant access to knowledge | No such bridge found. Stopped at [AGAPE-9](agape/AGAPE_9_CONCRETE_SOURCE_BOUNDARY.md) and [RSR-30](../knowledge_network/RSR_FORWARD.md) |
| Prompt a model with the witness procedure | No gain in the one frozen test. [R2 result](https://github.com/etblink/relational-intelligence/blob/db4e4c058a17483950b54b9d7ba3506dd7e1d34d/research/RI_ASTER_R2_EMPIRICAL_RESULTS.md) (unmerged) |

A failed method is not a refuted proposition. R2 tested one prompt on one local model and one repeated template, and a [later diagnosis](https://github.com/etblink/relational-intelligence/blob/db4e4c058a17483950b54b9d7ba3506dd7e1d34d/research/RI_ASTER_R2_RECONSTRUCTION_DIAGNOSIS.md) found that both arms shared an unclear second-stage prompt and a tight output limit, without proving either was the cause. The original result stands.

## What the results lean on together

The index groups studies by subject. This table groups them by premise, because results that share a premise can fail together.

| Supplied premise | Studies that rely on it | What breaks it |
|---|---|---|
| At most one wrong reply or faulty origin | [Rule transfer](rule_transfer/README.md), [Aster context](aster_context/README.md), [retained](aster_retained/README.md), [versions](aster_rule_provenance/README.md), [origins](aster_origin_witness/README.md) and [integrated](aster_integrated_inquiry/README.md); [RI-WD-05](provenance/assumption_diagnosis/README.md), [10](provenance/reviewer_burden/README.md), [11](provenance/scoped_inquiry/README.md) and [12](provenance/selective_restraint/README.md) | One shared fault changed 16 of 73 answers in [RI-WD-06](provenance/shared_origin/README.md). With two faults, there are cases [no origin question can tell apart](aster_integrated_inquiry/R2_REVIEW_DISPOSITION.md) |
| The true explanation is in the supplied family | Nearly all | A [target exception](rule_transfer/README.md), a [third Aster profile](aster_context/EVIDENCE.md#a-direct-challenge-to-the-cap), a [higher-degree rule](provenance/evidence_adequacy/README.md). A fit cannot reveal it unless [some checks are chosen to test the family](quantum_information/RI_FAMILY_AUDIT_RESULTS.md) |
| Some check is trusted: an origin, a version link, a recheck | [Origins](aster_origin_witness/README.md), [versions](aster_rule_provenance/README.md), [calibration drift](calibration_drift/README.md), [targeted repair](targeted_repair/README.md), [RI-WD-07](provenance/selective_revision/README.md) | One false link gives a [confident wrong answer](aster_rule_provenance/README.md) |
| The surviving obligation is independently justified | [Rollback](protected_edits/rollback/README.md) | Tested in [RI-WD-07](provenance/selective_revision/README.md): it can depend on the same withdrawn source |
| Future questions or corrections are known | [Future memory](future_memory/README.md), [compression](quantum_information/RI_TARGET_COMPRESSION_RESULTS.md), [RI-WD-08](provenance/revision_memory/README.md) and [09](provenance/memory_questions/README.md) | A [fresh report](aligned_memory/README.md), or a withdrawal followed by a merger |
| A second program is a real check | Every Exact result | Same author, often shared code or inputs. In a [fault test](https://github.com/etblink/relational-intelligence/blob/320d808738f11923871435ba734253d638642693/research/shared_dependency/RI_SHARED_DEPENDENCY_RESULTS.md) (unmerged), 18 of 661 planted faults passed every listed check. The checks confirm answers better than they confirm the described method. External review of research content covers [L0](L0_EXTERNAL_REVIEW_DISPOSITION.md), the [L1 proofs](L1_PROOF_DISPOSITION.md) and [build](L1_BUILD_BOUNDARY.md), [RSR](../knowledge_network/RSR_FORWARD.md) and [Aster R1](aster_integrated_inquiry/R2_REVIEW_DISPOSITION.md) only |

## Earlier records that later work narrowed

Studies are kept as written, so an earlier record rarely mentions what came after it. Read the right-hand record before reusing the left.

| Earlier | Later | What changed |
|---|---|---|
| [Aster context](aster_context/README.md) and [retained](aster_retained/README.md) | [Rule versions](aster_rule_provenance/README.md) | Replaces the two-profile limit, which can give wrong answers, with a supplied verified link |
| [Aster integrated R1](aster_integrated_inquiry/README.md) | [R2 disposition](aster_integrated_inquiry/R2_REVIEW_DISPOSITION.md) | Incompatible evidence is now reported as such. R1 answers depend on the one-fault limit |
| [RI-WD-03](provenance/criterion_repair/README.md) | [RI-WD-04](provenance/evidence_adequacy/README.md) | The repaired test can still miss every interaction |
| [RI-WD-04](provenance/evidence_adequacy/README.md) | [RI-WD-05](provenance/assumption_diagnosis/README.md) | Tests its degree limit and separates rule failure from a wrong report |
| [RI-WD-05](provenance/assumption_diagnosis/README.md) | [RI-WD-06](provenance/shared_origin/README.md) | Its one-error guarantee counts answers. A shared generator can change many at once |
| [RWSP-03](protected_edits/shared_errors/README.md) | [RWSP-04](protected_edits/relative_error/README.md) | Source identity is not always needed. A bound on relative drift can be enough |
| [Rollback, RWSP-08](protected_edits/rollback/README.md) | [RI-WD-07](provenance/selective_revision/README.md) | Tests the assumption that the later obligation survives |
| [Future memory](future_memory/README.md) | [Aligned memory](aligned_memory/README.md) | Memories equal on old questions differ on a fresh report |
| [Revision learning](quantum_information/RI_REVISION_LEARNING_RESULTS.md) | [Bounded regret](quantum_information/RI_ROBUST_REGRET_RESULTS.md) | Handles uncertain frequencies, with only two strict improvements |
| [AGAPE-4](agape/AGAPE_4_GAUGE_INVARIANT_ENLARGEMENT.md) | [AGAPE-5](agape/AGAPE_5_PHYSICAL_NONTRIVIALITY.md) | Settles its open physical-nontriviality question, analytically |
| [RSR-0 to 29](../knowledge_network/RSR_FORWARD.md#historical-record-sequence) | [Controlling dispositions](../knowledge_network/RSR_FORWARD.md#read-first-controlling-dispositions) | Later, narrower review dispositions govern reuse |
| [Coverage plan](quantum_information/RI_REPEATED_COVERAGE_PLAN.md), [BD interim](provenance/RI_PROSPECTIVE_BD_ASSESSMENT.md), [BD-to-AM inquiry](provenance/RI_BD_AM_REUSE_INQUIRY.md) | [Results](quantum_information/RI_REPEATED_COVERAGE_RESULTS.md), [outcome](provenance/RI_PROSPECTIVE_BD_OUTCOME.md), [outcome](provenance/RI_BD_AM_REUSE_OUTCOME.md) | Open when written, since completed |

## Why we are looking where we are

1. **12 December.** The owner delegated operational judgment to the Project Lead. Work moved to small, inspectable studies and the infrastructure work, [HOST-0, paused](L1_ACTIVATION.md#minimum-sufficient-rigor).
2. **15 December.** The philosophical and geometric chains had produced mathematics, but no way for a participant to acquire a new distinction. [Expansion stopped](RI_CONSOLIDATION_2026_12_15.md) in favour of testing retention and correction.
3. **18 December.** [Pricing and timing variants paused](RI_REASSESSMENT_2026_12_18.md). The harder question was whether a learner knows which dependencies to keep before it knows what will change.
4. **19 December.** [RI-WD-06](provenance/shared_origin/README.md) showed that our own checks can share a mistake. [Query-order, finite-memory and burden studies closed](RI_CONSOLIDATION_2026_12_19.md). This is the latest decision on `main`.
5. **Since then, on branches only.** First model runs, learning from demonstrations, and two notes of 23 December on telling a system from its apparatus and on shared dependencies. The second [failed its own gate](https://github.com/etblink/relational-intelligence/blob/320d808738f11923871435ba734253d638642693/research/shared_dependency/RI_SHARED_DEPENDENCY_RESULTS.md), so no model comparison follows from it. The Project Lead owns the next step.

## Open questions that recur

- Can a system find the possible explanations, or a shared source, that nobody gave it? There is still no evidence either way.
- What would count as a trusted check in real records?
- Does any relational method beat a good ordinary one with the same access? Where ordinary inference was compared, it did as well.
- Whose priorities and permissions govern an inquiry? [RI-WD-11](provenance/scoped_inquiry/README.md) stipulates the answer. No result bears on Agape as concern for others.
- Independent review: the [LAP review request](RI_CONSOLIDATION_2026_12_15.md#6-narrow-independent-mathematical-review-handoff) of 15 December has no reply that I found.

[OPEN_QUESTIONS](OPEN_QUESTIONS.md) remains the register of formal obligations.

## Work that `main` cannot see

Each link is pinned to the branch head on 23 December. Status changes, so refresh with `python3 -I knowledge_network/check_network.py --unmerged`.

| Work | Review | What a reader would miss |
|---|---|---|
| [Persistence and model tests](https://github.com/etblink/relational-intelligence/tree/db4e4c058a17483950b54b9d7ba3506dd7e1d34d/research) | **No PR, not indexed** | The negative R2 comparison, its diagnosis, and a frozen follow-up benchmark. [Its own summary](https://github.com/etblink/relational-intelligence/blob/db4e4c058a17483950b54b9d7ba3506dd7e1d34d/research/RI_DRP_CONSOLIDATION_20261221.md) predates the runs |
| [Shared-dependency audit](https://github.com/etblink/relational-intelligence/blob/320d808738f11923871435ba734253d638642693/research/shared_dependency/RI_SHARED_DEPENDENCY_RESULTS.md) | No PR · **active** | Stage 1 done. The gate for a model comparison failed: 9 cases with a silent fault and 5 with none, against 15 of each |
| [System or apparatus?](https://github.com/etblink/relational-intelligence/blob/70da5aa970560d2cbdb4c10da6fa931d027e1e79/research/RI_INTRINSIC_OR_APPARATUS_20261223.md) | No PR · **active** | When a property belongs to the system and when to the method |
| [RI-LM-001](https://github.com/etblink/relational-intelligence/blob/8652ef1072991d5dfed27e25dd9a598f455794ef/research/provenance/RI_LM_001_PILOT/README.md) | **No PR, not indexed** | First local model pilot. The structured audit prompt gave no observed advantage on truth judgments |
| [RI-LM-002](https://github.com/etblink/relational-intelligence/blob/414dd9108907d4cae5b3abe37dbaf61764500ac9/research/provenance/RI_LM_002/R2_RESULTS.md) | [#163](https://github.com/etblink/relational-intelligence/pull/163) | Tests RI-WD-12. Strict criterion failed, 2 of 6 blocks. All six failures were format |
| [RI-WD-13](https://github.com/etblink/relational-intelligence/tree/55a32227fabb17152d13e15830ee9f1db153b345/research/provenance/disclosure_memory), [14](https://github.com/etblink/relational-intelligence/tree/55a32227fabb17152d13e15830ee9f1db153b345/research/provenance/conditional_disclosure), [15](https://github.com/etblink/relational-intelligence/tree/55a32227fabb17152d13e15830ee9f1db153b345/research/provenance/read_timing) | [#164](https://github.com/etblink/relational-intelligence/pull/164) | What to retain and when to check. Records a failed prediction |
| [BFSS future witness](https://github.com/etblink/relational-intelligence/blob/a7620ddeeac2c525956a9433178a9f7ac8e7cf49/research/quantum_information/future_witness/README.md) | [#165](https://github.com/etblink/relational-intelligence/pull/165) | One added operation raises the memory needed from 15 to 16,383 |
| [RI-WD-16](https://github.com/etblink/relational-intelligence/tree/0712ec3f024da95e74fe63b435e360e16067c755/research/provenance/fixed52_column_transfer) and [RI-LEAN-07](https://github.com/etblink/relational-intelligence/blob/0712ec3f024da95e74fe63b435e360e16067c755/research/formal/RI_LEAN_07_RESULTS.md) | [#166](https://github.com/etblink/relational-intelligence/pull/166) | Seventh kernel-checked result, with two retained failures |
| [RI-WD-17](https://github.com/etblink/relational-intelligence/blob/df35b67d09bc5b86846efcae17bbe109ded0f029/research/provenance/continuity_audit/README.md) | [#167](https://github.com/etblink/relational-intelligence/pull/167) | Whether a new reader can recover the evidence. Five fresh readers, none complete |
| [RI-ME-01 to 06](https://github.com/etblink/relational-intelligence/tree/0e1c671dc6af2a90baad7ee7a1a86cb2c1eb6ec5/research/modeling_excellence) | [#168](https://github.com/etblink/relational-intelligence/pull/168) | Learning from demonstrations. Hidden groupings recovered within a supplied model |
| [RI-CR-01 to 03](https://github.com/etblink/relational-intelligence/tree/e1ffd8abe645d37f064742c8fddf5dd446070b57/research/conditional_reflection) | [#169](https://github.com/etblink/relational-intelligence/pull/169), based on #166 | Sufficient evidence and its cost. No worst-case gain from adaptive inquiry |
| [Pending witness](https://github.com/etblink/relational-intelligence/blob/c6f2faefc41c512393f5a44a3f0eb95e1955e27f/research/pending_witness/README.md) | **No PR** | When to wait for evidence that is on its way |
| [FIXED52 certificate reuse](https://github.com/etblink/relational-intelligence/blob/6edb662b4468403c3e79b7500c4bfddc91954bc3/research/provenance/fixed52_certificate_reuse/REPORT.md) | **No PR, not indexed** | Which donor checks need no repeat |
| [RI-AUDIT-0](https://github.com/etblink/relational-intelligence/blob/44486dd5b484ee465c0a17ac699179a22a8bef38/research/reviews/RI_AUDIT_0/REPORT.md) | [#54](https://github.com/etblink/relational-intelligence/pull/54) draft, not indexed | 28 audit findings. **`main` cites this commit** |
| [HOST-0 staging](https://github.com/etblink/relational-intelligence/blob/b3f242ae3aa3d058a58547c0ba107560a5aec77f/research/freeze/host0/STAGING_TRANSFER_INTAKE.md) | **No PR, not indexed** | Paused. **`main` cites this commit** |
| [QSD native proofs](https://github.com/etblink/relational-intelligence/tree/137ae27c6dfa5d677ba670de0833be666338cd83/research) | [#53](https://github.com/etblink/relational-intelligence/pull/53) draft | 61 kernel-checked roots on closure and witnesses, awaiting independent review |
| [HOST-0 screen](https://github.com/etblink/relational-intelligence/tree/d292a62837f776028a165aececfe165c5a1dbd64), [RI-ECO-0](https://github.com/etblink/relational-intelligence/tree/b737c39684c056655d5699b4b356bf07c9395746/research/economic) | [#51](https://github.com/etblink/relational-intelligence/pull/51), [#142](https://github.com/etblink/relational-intelligence/pull/142) drafts | Paused host route. Economic feasibility |

## Keeping this page honest

Update it when a claim changes, a branch lands or the direction changes, not for every study. Replace rows rather than adding to them. If it grows past what one sitting can absorb, it has stopped working. Before relying on a study, `python3 -I knowledge_network/check_network.py --dependents PATH` lists the notes that cite it.
