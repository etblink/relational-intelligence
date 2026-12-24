# Can a system find a shared dependency that nobody listed?

23 December 2026 Pacific · L1 audit and proposed plan · provisional, not qualified · nothing here is authorised to run a model

**Where this stands.** RI has not answered the question. An ordinary code tracer already finds most of the sharing in RI's own programs. The one new case tested was better protected than expected. So the first step is to count how often sharing hides a fault. A model comparison comes later, and only if that count supports it.

## 1. What RI has already done

| Study | Where the shared structure came from |
|---|---|
| [Source inquiry](https://github.com/etblink/relational-intelligence/tree/main/research/source_inquiry), [linked projects](https://github.com/etblink/relational-intelligence/tree/main/research/linked_projects) | The possible sources, and the limit on how many, were supplied |
| [Aster origins](https://github.com/etblink/relational-intelligence/tree/main/research/aster_origin_witness) | Unknown grouping, but exact answers about origins were available on request |
| [RWSP-03](https://github.com/etblink/relational-intelligence/tree/main/research/protected_edits/shared_errors) | Shows that matching readings cannot establish a shared source |
| [RI-WD-01](https://github.com/etblink/relational-intelligence/tree/main/research/provenance/withdrawal_discovery) | Recovered support sets, given a complete evaluator to query. Direct and indirect dependence can stay indistinguishable |
| [RI-ME-05 and 06](https://github.com/etblink/relational-intelligence/tree/0e1c671dc6af2a90baad7ee7a1a86cb2c1eb6ec5/research/modeling_excellence) (unmerged) | Closest to discovery: hidden groups found from measurements, within a supplied model |
| [Declaration intake](https://github.com/etblink/relational-intelligence/blob/main/research/provenance/RI_DECLARATION_DEPENDENCY_RESULTS.md) | Links found in real source files, by exact name matching |
| [RI-WD-06](https://github.com/etblink/relational-intelligence/tree/main/research/provenance/shared_origin) | A real shared generator, found by the investigators. One wrong sign changed 16 of 73 labels and left the main results file identical |

**Gap.** No study shows a system finding an unlisted shared dependency in ordinary records *and* judging whether it matters.

## 2. What an ordinary tool finds

A tracer read RI's Python files on `main` (`36e1e3b`) and three unmerged branches. It follows imports, files loaded by name, and which earlier study produced each input. It runs nothing and uses no model.

| Of 62 checking programs that sit beside a study | Count |
|---|---:|
| Share code with the study | 31 |
| Share only data from an earlier study | 10 |
| No sharing found | 21 |

- It finds the RI-WD-06 link directly.
- The first version missed a real chain, because several folders contain a `study.py`. It was corrected before counting.
- The data and no-sharing groups were checked by hand: two false reports removed, one miss added. The 31 were **not** each checked by hand.
- Sharing is often deliberate and stated. This is not a list of defects.

It cannot see an assumption typed separately into both programs.

## 3. Sharing is not the same as hidden risk

**Case.** The RI-ME-05 check says it makes no import from the discovery program or earlier studies. That is true. It does read the rival rules and earlier disagreement counts that those studies produced, and so does the program it checks. Its write-up mentions the archived counts but not the rules.

**Test.** In disposable copies, each of 99 rival rules was replaced by a neighbouring one, one at a time. The whole chain was then regenerated.

| Outcome | Faults |
|---|---:|
| Headline counts unchanged; an upstream check failed | 98 |
| Program stopped | 1 |
| Headline changed and every check passed | **0** |

I expected a silent failure and did not find one. The upstream check defines the rule list again for itself, and that single line caught all 98. These are 98 trials of one safeguard, not 98 independent successes. Other kinds of fault were not tested.

**Lesson.** Finding a shared component is the easy half. The harder half is knowing whether a fault in it would go unnoticed.

## 4. Proposed plan

### Stage 1: how often does sharing hide a fault? No model.

- **Cases:** the 41 checks that share something, confirmed by hand first.
- **Faults:** drop, duplicate, swap or minimally change one entry or constant in the shared component. Up to 20 for each case, drawn with a fixed seed and listed before any run. Copies only.
- **Outcomes:** result unchanged; caught by the study's own check; caught only elsewhere; **silent**, meaning a reported result changes and every check passes.
- **Record why a fault was caught.** A frozen total notices a later change. It would not notice a mistake present from the start. Count the two separately.
- **Gate:** go on only with at least 15 cases that have a silent fault and 15 that have none, from at least 8 studies. Otherwise stop, and publish the count as an audit.

**Forecast, before running:** fewer than 15 cases will have a silent fault, so the gate will probably fail.

### Stage 2: does relational inquiry help? Needs the owner's authorisation.

| Arm | What it gets |
|---|---|
| Tracer alone | Fixed ranking, nearest shared component first |
| Checklist | Model, files, tracer output, standard verification checklist |
| Relational | Same model, files, tracer output and token limit, with RI's procedure |

- **Task:** name up to three shared components whose fault would pass unnoticed, or say there are none. For each, give one check that would expose it.
- **Correct:** names a component shown to be silent in stage 1, or says "none" where none was found. Scored by file and component name, not by opinion.
- **Also report:** false alarms, misses, whether the proposed check works when run, tokens and time.
- **Leakage:** RI-WD-06 is the worked example and is not scored. Statements that give an answer away are removed. The repository is public, so a model may have seen it; report that limit.

**Rules fixed now**

| If | Then |
|---|---|
| The tracer alone scores 90% or more | Stop. This is a tooling problem |
| Relational does not beat **both** others in an exact paired test (p < 0.05) with no more false alarms | Drop the claim of relational advantage here |
| It does | Repeat on records by a different author before claiming more |

**What this can detect.** With 30 to 40 cases, a rise from 40% to 80% correct would be detected 84% to 94% of the time. A rise from 50% to 75% would be detected only 41% to 55% of the time. A null result would not rule out a modest benefit.

## 5. Limits

- One author wrote almost all the cases, so they are not independent examples.
- Code only. Assumptions typed into both programs need a different study.
- "No silent fault found" means none among the faults tried.
- Automated fault injection is itself an established method. If it answers the question cheaply, RI's contribution would be choosing what to test, not finding the sharing.

## 6. Stage 1 setup, fixed before any scored fault ran

Added 23 December 2026. No fault in the list had been run when this was committed. The rules in section 4 are unchanged except where stated here.

- **Cases: 34 of the 41.** Seven were left out before any fault, for the reasons recorded in [`cases.py`](cases.py). One of them is RI-WD-06, the worked example.
- **Every case reproduces.** Unmodified copies were run twice, with and without line recording, and gave the same files. They match the repository, apart from one line in one file that prints the Python version.
- **Faults: 661**, listed in [`faults.json`](faults.json) with seed 20261223. Code faults fall only on lines that both the study and its check execute. One case has a single eligible fault.
- **Control.** The known RI-WD-06 fault comes out silent, a harmless reordering changes nothing, and a larger fault is caught ([`control.txt`](control.txt)).

| Term | Meaning here |
|---|---|
| Silent | Every program finishes, no check objects, and a file written by the study changes |
| Silent for the gate | Also not caught by any other listed case that shares the component. A change that only records the altered input itself, such as its hash or a copy, does not count |
| Case with a silent fault | At least one fault that is silent for the gate |
| Case with none | No such fault, and at least five faults were noticed by a check. Otherwise the case is undecided and counts for neither side |
| Study | The folder holding the studied program |

- A crash is not a check objecting. The two are reported separately.
- When a check objects, its failing line is read and marked as a frozen total or a recomputation.
- A silent fault is not a defect in the archived result. It shows only what the check would not notice.
