# Vocabulary

Load this page when a label or abbreviation is unclear. It maps terms already in use onto [F4](../charter/GOVERNANCE.md#2-separate-scientific-status-review-and-workflow) and [F2](../specifications/EPISTEMIC_SEMANTICS.md). It adds no status, changes no verdict and does not ask anyone to relabel an old record.

## Three separate questions

Older labels often join these in one string. Read them apart.

| Question | Answers in use |
|---|---|
| What kind of evidence is it? | Kernel, Argument, Exact, Observed, Documentary (below) |
| What is its F4 status? | OPEN, IN_PROGRESS, BLOCKED, RED, GREEN_QUALIFIED, SUPERSEDED. **No RI result is GREEN_QUALIFIED** |
| Where is the work? | Merged, open PR, branch only. Administrative terms such as OWNER_RATIFIED or REVIEW_COMPLETE belong here too |

## Kinds of evidence

| Kind | Labels you will meet | Supports | Does not support |
|---|---|---|---|
| **Kernel** | STRICT_KERNEL_PASS, strict pass, Lean-verified | The exact formal statement, under the listed axioms and pinned toolchain | That the statement models the intended thing, or that any program implements it |
| **Argument** | L1_ANALYTICAL, SOURCE_NATIVE_ANALYTICAL, provisional analytical | A written derivation under stated premises | Machine checking or independent review, unless a disposition says so |
| **Exact** | COMPUTED, BOUNDED_CHECKED, LOCAL_EXACT_CHECK, exact replay, synthetic L1 | Every case in a finite declared domain | Frequency in the real world, larger domains, or independence of a same-author check |
| **Observed** | Empirical results, strict calibration, adoption outcome | What happened in that run or project | Cause or generality without controls |
| **Documentary** | L1_DOCUMENTARY, intake, consolidation, reconciliation | What the sources say, at their pins | New evidence |

"Exploratory L1", "Provisional L1", "Synthetic L1" and "Exploratory only" all mean the same thing for reuse: unqualified, within the L1 gate, normally same-author. The choice of word carries no ranking. The study's own limits do.

## Words with more than one meaning

| Word | Meanings to keep apart |
|---|---|
| **qualified** | RI's F4 verdict, which nothing has yet. A donor project's own verdict, at its scope. "Not Lean-qualified" means only that no kernel check exists |
| **GREEN** | F4 GREEN_QUALIFIED. A donor's strict GREEN. A CI job that passed |
| **SCC** | Structural Counterfactual Capacity: the principle in F0 and F5. *Structural* or *deliberative* SCC: [two different targets](SCC_CONTINUITY_TRANSFER.md). NFC-SCC and SCC0 to SCC3B: donor texts and theorem families |
| **R1, R2, R3** | Usually successive attempts at one check. In RSR, review rounds. "Aster R2" (interface repair) and the persistence branch's "R2" (model comparison) are unrelated |
| **witness** | An observation that separates two possibilities. In the BFSS work, a specific operator |
| **independent** | A separate route, by the same author unless a review disposition is linked |
| **memory** | Bits needed under a stated decoder. Not a program's storage or a model's context |

## Links between records

Use the types in the [index](INDEX.md). In practice: **depends_on** if withdrawing the other record would undermine this one; **tests** or **challenges** if this record puts the other at risk; **extends** or **follows** for sequence; **related_to** for everything weaker. Only depends_on carries support. When a record limits an earlier one, add a row to the [narrowed results](../research/RESEARCH_STATE.md#earlier-records-that-later-work-narrowed) and leave the earlier study unchanged.

## Record families

| Prefix | Subject |
|---|---|
| F0 to F5 | Charter, relational, evidence and compilation semantics, governance, counterfactuals |
| L0 to L7 | Program gates. LAB-0, HOST-0 and FZ-PRECHECK belong to the paused formal test |
| AGAPE, LAP | Persistence, access and protected relations. LAP: Logos, Agape, Pneuma |
| RSR | Relational Self-Recognition, stopped at RSR-30 |
| RWSP | Relational Weight-Space Programming, studied as linear edits. No model involved |
| RI-WD | Withdrawal and validation |
| RI-LEAN | Kernel-checked statements |
| Aster | A small invented archive used to test revision |
| RI-LM, RI-ME, RI-CR, RI-DRP | Model pilots, learning from demonstrations, sufficient evidence, distributed persistence. RI-LM-001 and RI-DRP are still on branches |

**Donors.** NFC: Nested Fibrational Cosmology. BIO, SCC, LING and CRYST name parts of it. FCP: Foundational Convergence Program. PCR: Project Continuity Research. EBMM: Evidence-Based Market Methods. RSKA: Relational Scientific Knowledge Architecture, the [mathematics project's](https://github.com/etblink/math) searchable record. FIXED52: its fixed 52-term BFSS trial state. HPC, ART, CSQ, HARDY and W0C1 are donor record IDs. RI never expands them, so follow the pinned link beside them.
