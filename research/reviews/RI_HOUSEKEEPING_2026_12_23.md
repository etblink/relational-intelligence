# Can a newcomer reconstruct the research state?

23 December 2026 Pacific · housekeeping review by Claude at the owner's request · baseline [36e1e3b](https://github.com/etblink/relational-intelligence/tree/36e1e3b22003dc30bdc0d30738a9176f063832d2) · documentary, not a qualification or gate change · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28)

**Answer: partly.** Individual studies are unusually recoverable. They state their assumptions, keep their failures and pin their sources. What a newcomer could not get from `main` was the state *across* studies: which premises are shared, which results were later narrowed, and what had happened since 19 December, including a negative model result. The [research state](../RESEARCH_STATE.md) now supplies a first version of that.

I am one newcomer who read it once, with tools. That is a report of a route, not a test of comprehension. RI-WD-17 holds the only reader test so far, and none of its five readers gave a complete answer.

> **Project Lead disposition, 23 December 2026.** Recommendations 1, 3, 5 and 7 are done, and the citation in H10 is corrected. Recommendation 2 is half done: RI-AUDIT-0 is merged, but the HOST-0 commit still depends on its branch. Recommendation 4 awaits the owner. Recommendation 6 is open. See the [decision log](../DECISIONS.md). The findings below describe the baseline and are unchanged.

## Findings

| # | Finding | Evidence | Action |
|---|---|---|---|
| H1 | **The negative result is the hardest one to find.** The only frozen model test of our witness procedure scored 0/12, against 1/12 without it. Both arms mostly failed. It is on a branch with no PR and no index entry. Seven unmerged branches had no PR when this was measured, and five still have none | `--unmerged`, GitHub PR list | Listed in the state page. PR needed |
| H2 | **Corrections do not reach the record they correct.** Of 145 indexed research notes, 130 are cited by a later one. Only 7 link forward to a later note that cites them. RI-WD-05 does not mention RI-WD-06, which limits it | Link analysis, method below | Table of narrowed results. Studies left unchanged |
| H3 | **Shared premises were invisible.** The index groups by subject. At least ten studies assume one fault at most, and RI-WD-06 shows how one fault can exceed it | Source reading | Table of shared premises |
| H4 | **Required reading is mostly catalogue.** `AGENTS.md` asks for 101,560 bytes before acting. The index is 67% of it | Byte counts | Page added. Change to `AGENTS.md` proposed, not made |
| H5 | **Two commits cited on `main` exist only on unmerged branches:** RI-AUDIT-0 `44486dd` and HOST-0 staging `b3f242a`. Deleting either branch would endanger evidence that `main` relies on | `check_network.py` | Flagged. Merge or tag them |
| H6 | **Labels mix three things:** kind of evidence, F4 status and workflow. "Qualified", "GREEN", "SCC" and "R2" each have several meanings. About 20 compound status strings appear once each | Label survey | [Vocabulary](../../knowledge_network/VOCABULARY.md). No record relabelled |
| H7 | **A live navigation page pointed to paused work.** RSR_FORWARD said to resume HOST-0, paused on 12 December | [Scope update](../L1_ACTIVATION.md#minimum-sufficient-rigor) | Dated note added above the original text |
| H8 | **CONTRIBUTING said Actions were not configured.** Six Lean workflows exist, each triggered only on its own research branch | `.github/workflows` | Corrected |
| H9 | **I found no decision record for local model runs.** L1 says no model access. RI-LM-001, RI-LM-002 and the persistence tests ran a local model, started by an operator, with results the owner supplied. No branch changes `DECISIONS.md` or `L1_ACTIVATION.md` | Branch diffs | Owner to record, if authorised |
| H10 | **One citation in PR #168 names a commit that does not exist.** In `self_correction/README.md`, `2758422a…4dfa830e` should be `2758422a9f2acfc6701e3a8539ec124f4ebb2973` | Git and GitHub API | Not edited, since the PR is open |

**What is in good order.** All 2,224 local links and 416 pinned self-links on `main` resolve. So do all 179 file, folder and commit links into seven sibling repositories. Nine of those follow a branch name, so their content can change. Two other cited repositories, for the TFP-ORIENT and FOR-SEED rows of [INHERITANCE](../../knowledge_network/INHERITANCE.md), need a sign-in, so a public reader cannot check them. No private material was added.

## Philosophy, mathematics, evidence and speculation

The separation in [F0](../../charter/FOUNDATIONS.md#separation-of-layers) holds up well inside records: the AGAPE and LAP notes repeatedly refuse to read ethics or cognition into their mathematics. The weak point is the summary level. Mathematical results and philosophical readings sit in one index section, and abstract theorems are easy to mistake for evidence about intelligence. The state page therefore gives every claim both its basis and where it stops.

## Does our organisation practise what it studies?

| Principle we investigate | In our own records |
|---|---|
| Keep the reasons with the conclusion | **Yes.** Plans, sources, outputs and failures are kept together |
| Preserve negative knowledge | **Yes within a study, no across them.** See H1 |
| Say which conclusions fall when a premise falls | **Not until now, and only by hand.** See H2 and H3 |
| Do not count shared sources as independent | **Stated honestly, rarely resolved.** Nearly all checks are same-author. RI-WD-06 and the fault test of 23 December show why this matters |
| Know when to stop | **Yes.** AGAPE-9, LAP-12, RSR-30 and several study lines were stopped with reasons |
| Regard for others' burden | **Weak for readers.** See H4 |

So we practise relational inquiry within studies and mostly archive between them. That gap resembles the one the research keeps meeting: relations are used well once supplied, and are not discovered by default.

## Use of ICM

From [ICM](https://arxiv.org/abs/2603.16021) I used only the idea of plain files that carry the right context for each step, loaded when needed. The repository layout already works, as RI-WD-17 concluded, so nothing was moved. I read the paper's abstract and RI-WD-17's account, not the full paper.

## Changes

Three files added besides this one: the [research state](../RESEARCH_STATE.md), the [vocabulary](../../knowledge_network/VOCABULARY.md) and a read-only [checker](../../knowledge_network/check_network.py). Four files received short edits: README, index header, RSR_FORWARD and CONTRIBUTING. No study, plan, script, receipt or result changed.

- The checker reports 0 broken links. In a throwaway copy it caught a missing file, a missing heading, a missing path at a pin and an unknown commit, and ignored bracketed mathematics.
- At the baseline, 15 of the 18 unmerged branches merged cleanly with this one. The other three (`l1-host0-screen`, `ri-pending-witness`, `sophontic-qsd`) already conflict with `main` without it. Thirteen of the 15, including #163 to #169, also merged one after another in a throwaway copy with no conflict. That is a text check, not approval to merge.
- The shared-dependency study was active during this review. It copies and scores only `research/`, so the checker, which sits outside it, is not a case. Its files were not touched.

## Unresolved

- **The state page went out of date within the hour.** The [shared-dependency result](../shared_dependency/RI_SHARED_DEPENDENCY_RESULTS.md) was committed at 20:31, during this review, and `main` moved to [c8756ae](https://github.com/etblink/relational-intelligence/commit/c8756ae7ab69b4c4755cccde1c15f0e998c3ef36) soon after. Both changed entries here, which were corrected before handoff. Counts in the findings refer to the baseline. Any such page needs an owner and the `--unmerged` command, or it will mislead.
- The two tables of premises and narrowed results came from reading, not a complete search. Expect omissions. The long mathematical derivations were not re-derived, and no study was rerun.
- H2 counts links. A record can be narrowed by a note that never cites it, and many citations narrow nothing. For a study README, a link to any file in its folder counts, in either direction.
- The BD-to-AM and BK notes describe the mathematics project at mid-December. It has since moved on, and those notes were not updated.

## Recommendations

1. **Open a PR for the persistence branch,** or at least index its R2 result. A program that values negative knowledge should not have its main negative result out of sight.
2. **Protect the two outside commits** (H5) with a tag or a merge before pruning any branch.
3. **Decide on #163 to #169 as a set.** They do not conflict. #169 depends on #166.
4. **Record the authority for model runs** (H9).
5. **When a study narrows another, add one row** to the narrowed-results table in the same PR. This is the only new habit proposed.
6. **Commission one outside check** of a result others rest on. [RI-WD-01](../provenance/withdrawal_discovery/README.md) is a good candidate: four planted faults in its question budget and selection rule [went unnoticed](../shared_dependency/RI_SHARED_DEPENDENCY_RESULTS.md). Ask the reviewer to rebuild the method from its description, not only the answers.
7. **Shorten required reading.** Proposed first line for `AGENTS.md`, for the owner to accept or reject:

   > Read the research state, foundations, governance, roadmap and open obligations before acting. Then open the section of the knowledge index that covers your task.

   That is about 54 KB plus one index section of at most 12 KB, instead of 102 KB.

**Test the page before trusting it.** Give a fresh reader only the state page and ask three questions with known answers: what is qualified, what would fall if two faults were possible, and which result cuts against us. That needs separate authorisation and was not done.

## Reproduce

```sh
git fetch origin '+refs/heads/*:refs/remotes/origin/*'
python3 -I knowledge_network/check_network.py
python3 -I knowledge_network/check_network.py --unmerged
python3 -I knowledge_network/check_network.py --dependents research/provenance/assumption_diagnosis/README.md
```
