# Aster — retaining and repairing knowledge after withdrawal

2026-12-15 · bounded synthetic L1 study. [Prospective plan](https://github.com/etblink/relational-intelligence/blob/8741521a1cfb2d9ee45ffc508ceaa19af6f695a3/research/aster_retained/PLAN.md) recorded before execution; [source](study.py), [raw counts and witnesses](results.json). Reuses Aster context infer.py exactly (Git blob 66a8e3b0673ac20d030c35ee34479a17b9df5790). No LAB-0, new model, architecture, gate or qualification.

## Actual execution

CPython 3.13.5, standard library, Linux local analysis environment, 256 MiB address limit and 60-second timeout. First successful run 1.84 s; added explicit all-eight no-history controls (already planned), second run 1.74 s, peak RSS 36,872 KiB. The study and results Git blobs are 71b831358f1ed308e5fb2fef45d64e67db280997 and 9666fc53136bb6835ffce65426020a24e0e01dae respectively, checked against the actual local bytes. Existing infer.py local Git blob checked. All 56,601 distinct candidate history/target combinations checked against a separately written literal minimum-disagreement oracle; no mismatches. Same author, shared model assumptions; not independent qualification. The generator supplies the replacement bit only in the designated replacement branch. Candidate receives retained masked history and fresh target, not original complete history or generator truth; the driver has both for scoring. This is an information-flow test in ordinary Python, not enforced process isolation. No hidden truth passed to candidate. No current runtime/optimal memory claim. Acquisition schedule depends only on old Q; retains selected companion column labels and recorded Q. Q invalidation outside scope. Replacement treated conservatively within the original one-error model.

Replay from repository root with the original source pinned as above:
```bash
git hash-object research/aster_context/infer.py
(ulimit -v 262144; timeout 60 python3 -I -S -B -c 'import sys; sys.path[:0]=["research/aster_retained","research/aster_context"]; import study; study.run()') > /tmp/aster-retained.json
cmp /tmp/aster-retained.json research/aster_retained/results.json
```
The replay command is the repo-relative equivalent of the executed local command with both files in a temporary directory, not a separate executed replay.

## Held-out profile census

Four complementary pairs × 20 placements × 2 targets × 28 error placements = 4,480 initial cases per acquisition strategy. Each has six independent cell edits, so 26,880 branches per withdrawal or replacement. The development census covers the other four pairs and gives identical totals by symmetry; these are exhaustive repeated synthetic conditions, not independent sampled observations.

| Stage | Guided correct definite | Fixed correct definite | Guided open | Fixed open |
|---|---:|---:|---:|---:|
| No edit | 4480 | 4192 | 0 | 288 |
| One acquired companion invalidated | 24480 | 21696 | 2400 | 5184 |
| Replacement supplied | 26880 | 25248 | 0 | 1632 |

Zero wrong definite and inconsistent cases inside this domain (assertions check true Q remains possible). Same 12 recorded binary cells, not equal measured runtime or full storage footprint. Fixed XXYYZZ is one predetermined strategy, not established best fixed. Counts show 2784 more definite answers after withdrawal, a 53.7% reduction in open answers. After replacing the invalidated cell, guided restores all 2400 open branches, fixed restores 3552 of 5184. Only 960 replacement events per method actually change the old recorded bit; other events restore the same value with admissibility renewed. Count is not evidence of learned correction of all wrong bits or universal robustness. Old/new answer set equal in 24480 guided withdrawal branches, 23424 fixed; after replacement equal in 26880 guided, 26784 fixed. The study tests one target per branch, not persistence of every unrelated knowledge item.

Stale-answer control: 2400 guided and 3456 fixed withdrawal branches retain a formerly definite answer that the current evidence no longer warrants. These answers remain accidentally correct on this generator; not false truth claims, but unjustified certainty. No-history control: all eight target companion strings yield both Q values; thus no definite fresh answers in the model without historical evidence. Constant clean histories: all 16 controls had no false refutation of the one-profile hypothesis. No need to invent change when none is justified.

Concrete held-out witness: retained rows (11??,01??,0?0?,10??,1?1?,1?1?), fresh target ?100. Initially Q=0; invalidate X in row 4, so row becomes 1???. Both Q=0 and Q=1 fit. Verified replacement X=0 restores Q=0. The original answer happened to be true, but after invalidation the program must reopen the question. Aster replays retained observations, not a new autonomous learning mechanism. The actual answer is not retained at acquisition. The test is fresh-context use of recorded evidence, not independent physical realization or supplier-independent acquisition of a new operation.

## Crucial boundary

The earlier third-profile counterexample survives: 0000 repeated three times and 1111 repeated three times, target ?000. Under at most two profiles with one error Q=0 is forced; a fresh 1000 profile changes the actual answer to 1 without changing visible data. Without a warranted cap both remain possible. No learned model of the cap, no out-of-model generalization, no new rule architecture. The comparison establishes value of adaptive acquisition and reversible *evidence* handling on a finite family, not an intrinsic Agape realization. Model capacity, source authority, retention of unrelated distinctions and true independent learning remain separate. No equivalence to LAP's physical transformation or resolution of AGAPE-9. Next minimal question: whether a small number of observations can justify narrowing a changed-context family without trusting a cap that is only supplied by the analyst. Preserve impossibility where a fresh arbitrary profile can change Q. Do not endlessly extend synthetic fixtures; prioritize useful source/provenance application after independent verification.
