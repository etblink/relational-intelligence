# RI research continuity audit
20 December 2026 Pacific · Read-only project review · L1 remains open

**Decision — keep the current repository layout.** Add a temporary list of open research links to the handoff between project leads. Bind a result to the source files its successful check actually used. Retire the corresponding entry once the result is incorporated into the canonical index or superseded. No repository was modified by this audit.

## What a new reader can find

The [main snapshot](https://github.com/etblink/relational-intelligence/tree/36e1e3b22003dc30bdc0d30738a9176f063832d2) contains 1,048 files, including 392 Markdown documents. The [research guide](https://github.com/etblink/relational-intelligence/blob/36e1e3b22003dc30bdc0d30738a9176f063832d2/research/RI_CONSOLIDATION_2026_12_19.md) directs the reader to RI-WD-12. That is a reasonable account of the merged work. Four of the eight open PRs share this exact base and hold the recent research reviewed here. Open proposals have a different status from merged work.

I chose seven primary records from these four PRs, then extracted all newly linked Markdown files from their added index rows. The resulting nine links include two useful companion documents. The table counts distinct local targets of inline links in each knowledge index. It checks file or directory presence on the correct revision, excluding external links and heading anchors.

| Snapshot | Local targets | Missing | Selected primary records reachable by direct index link |
|---|---:|---:|---|
| [Main](https://github.com/etblink/relational-intelligence/blob/36e1e3b22003dc30bdc0d30738a9176f063832d2/knowledge_network/INDEX.md) | 184 | 0 | 0 of 7 |
| [#163](https://github.com/etblink/relational-intelligence/pull/163) | 186 | 0 | RI-LM-002 R2 |
| [#164](https://github.com/etblink/relational-intelligence/pull/164) | 187 | 0 | RI-WD-13, 14 and 15 |
| [#165](https://github.com/etblink/relational-intelligence/pull/165) | 185 | 0 | BFSS future witness space |
| [#166](https://github.com/etblink/relational-intelligence/pull/166) | 187 | 0 | RI-WD-16 and RI-LEAN-07 |
| Generated open research list | 9 pinned documents | 0 | 7 of 7 |

All six pairwise, three-way text comparisons of the index edits had zero conflict regions on disposable copies. This says nothing about merge authorization, semantic compatibility or a four-way integration.

**Reading cost.** The four branch indexes total 274,819 UTF-8 bytes. The list is 2,493 bytes and carries direct links only. A program still read the indexes to produce it. A person could also search the PR list. This comparison measures the size of the discovery material shown to a reader. It does not measure tokens, time saved, scientific comprehension or the cost of reading the linked evidence. The six entry documents named by the project, including AGENTS.md itself, total 101,560 bytes on main. The list leaves those requirements in force.

## What fails under interruption

Removing #164's entries hides three primary records. Removing #166's hides two. Removing #163 or #165 hides one each. Substituting main for the intended revision had the same effect. Restoring the links or using the known exact path and pinned tree recovered seven out of seven after each removal. That fallback presupposes a retained path and revision.

Withdrawing the underlying file in each of seven trials defeated both access paths for that record. Neither a second pointer nor a summary supplied the missing evidence. A changed blob identifier and a wrong path were rejected for each target. These are deterministic checks of the retrieval rule. They do not measure how a model behaves when uncertain.

### A real false positive in the Gram handoff

The final Lean consumer, which states the integral identity, has the same Git blob in two failed attempts and the successful one. A reader comparing only that file would see no difference. I compared the GitHub run revisions against [the #166 review snapshot](https://github.com/etblink/relational-intelligence/tree/0712ec3f024da95e74fe63b435e360e16067c755) using the workflow, extractor, proof module and consumer.

| Historical run | Build result | Files differing from the review snapshot |
|---|---|---|
| [50725930645](https://github.com/etblink/relational-intelligence/actions/runs/50725930645) | Failed | Workflow and proof module |
| [50726213027](https://github.com/etblink/relational-intelligence/actions/runs/50726213027) | Failed | Proof module |
| [50726442543](https://github.com/etblink/relational-intelligence/actions/runs/50726442543) | Passed | None of the four |

The [successful revision](https://github.com/etblink/relational-intelligence/commit/5e73da15ecf53ba429aeb6d07eec9ae1a16c922c) differs from the later PR head. Requiring identical commit IDs would discard useful evidence of unchanged proof inputs. Comparing the four files supports citing the historical pass for that unchanged scope. It does not certify the later commit as a whole. The isolated run also depended on its pinned donor and toolchain. No build was rerun in this audit.

In a follow-up check I changed or removed each of the four identifiers separately and simulated an unrelated notes edit. The full comparison rejected all eight changes or omissions and retained the unrelated edit. The proof module alone distinguishes these three historical cases, but misses changes elsewhere. All 16 subsets are recorded in the replay package. Requiring all four is sufficient for these constructed controls by design. There is no universal minimality claim.

## A handoff that preserves what matters

The [RI-LEAN-07 evidence record](https://github.com/etblink/relational-intelligence/blob/0712ec3f024da95e74fe63b435e360e16067c755/research/formal/RI_LEAN_07_RESULTS.md) distinguishes a conditional table implication, a Lean proof for nine rows and three columns at variance 1/2, and a finite Python comparison through degree 11. The 415 classes belong to the finite comparison. The general matched-radial converse remains analytical. A useful next review question is whether the existing BFSS implementation needs the diagonal identity and color symmetry to verify its actual routes. Confirm that need before expanding formal work. No architecture or gate change follows.

The offline exercise asks a reader to recover authority, the two statements, run history, a negative control, the two counting domains and an open obligation. The five source documents total 26,119 bytes. The complete excerpt packet is 9,941 bytes including the 1,204-byte task header. Removing each of seven designated evidence groups invalidated its corresponding source check. Restoring it recovered that check. Removing the extra source-provenance group left the seven required checks intact. This is coverage of chosen excerpts. Other material might answer the same questions.

**Unfamiliar model test — pending.** No independent inference endpoint was available here. The included five reader packets and separate scoring guide let an evaluator test a fresh session without giving it previous chat history. No inference, private replies, model downloads or LAB-0 activity occurred. The packet is for evaluating reading only.

## How the video changes the operating decision

Van Clief and McDermott's [ICM paper](https://arxiv.org/abs/2603.16021) and [ICM Architect](https://github.com/RinDig/icm-architect) describe staged work with local instructions, short catalogs and durable intermediate state. RI already has these elements in plans, studies, receipts, code and its index. The weak point we observed is the transition between parallel branches. A short, generated list can make that transition visible without reorganizing hundreds of records.

| When resuming | What to retain | What to do if missing |
|---|---|---|
| Locate the inquiry | Research ID, PR, exact revision and path | Consult the live PR list and recover the pin |
| Decide what the evidence supports | Statement, assumptions, test scope, failed attempts and successful run | Withhold the affected claim until the source is available |
| Reuse a prior pass | Verified run, file identities, donor and environment | Investigate the changed dependency or rerun the affected check |
| Choose a next action | Unresolved question, counterexample, permission boundary | Ask for the smallest missing piece of evidence |

This audit is a same-author, post hoc study of selected cases. The live [L1 tracker](https://github.com/etblink/relational-intelligence/issues/28) and current branch status take precedence over the snapshot. No claim is made about unseen tasks, the four older PRs, model interchangeability or superiority over other retrieval systems.
