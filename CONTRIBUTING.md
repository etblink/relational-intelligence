# Research contribution and review

Start with the [roadmap](research/ROADMAP.md), [open obligations](research/OPEN_QUESTIONS.md), [governance](charter/GOVERNANCE.md) and [current gate](https://github.com/etblink/relational-intelligence/issues/28).

## GitHub roles

| Feature | Role |
|---|---|
| Issues | Questions, obligations, proposals and work coordination |
| Gate tracker | Checklist of active obligations and explicit deferrals |
| Branches | Isolated changes; use names such as research/f1-relational-semantics |
| Pull requests | Reviewable changes, linked evidence and decision record |
| Main | Canonical, reviewed research record |
| Actions | Eight workflows run named Lean checks for RI-LEAN-01 to 07, each on its own research branch. No general CI; a passing run is not GREEN_QUALIFIED |
| Releases | Future versioned, qualified research snapshots; not yet configured |

Use stable research IDs and short descriptive titles. Reuse existing issues rather than duplicating them. Use existing labels for now (documentation, enhancement, question, bug). Keep dependencies explicit with issue links and keep forward work separate. Do not assign contributors without consent or infer authority from an assignee field.

## Workflow

1. Identify the active gate, issue, scope and dependencies; record planned acceptance and required authorization.
2. Create a focused branch; make reproducible changes with evidence and links.
3. Open a PR referencing the issue, not an automatic closing keyword unless the entire obligation is demonstrably resolved and reviewed.
4. Review evidence, assumptions, regressions, negative results, links, and scope. Record independent review where required.
5. Merge when authorized and reviewed. Update the canonical obligation and gate tracker; close an issue only with a linked disposition (complete, superseded, deferred or not planned). Preserve required negative evidence under the declared retention contract; routine lossless garbage collection and authorized deletion follow [F4](charter/GOVERNANCE.md#5-purposeful-retention-garbage-collection-and-deletion).
6. Record qualification independently using [the qualification template](qualification/TEMPLATE.md). A merged PR or closed issue is not a GREEN verdict.

No experimental model access, paid compute, weight edits or deployment without authorization. SCC inquiry may target all constraints, including its own, but operational authority remains separate.

## Scaling deliberately

The [L0 milestone](https://github.com/etblink/relational-intelligence/milestone/1) is historical; the [L1 tracker](https://github.com/etblink/relational-intelligence/issues/28) is the active operational checklist. The owner created [L1 milestone #2](https://github.com/etblink/relational-intelligence/milestone/2); #28–#32 are assigned. L0 milestone #1 is closed. When a study narrows an earlier one, add a row to the [narrowed results](research/RESEARCH_STATE.md#earlier-records-that-later-work-narrowed) in the same PR. Delete merged branch refs only after verifying the exact head is reachable from main and required evidence/links survive; prefer immutable commit or canonical document links over temporary branch URLs. Projects boards remain deferred until a demonstrated need; deferred items remain explicitly marked. Keep scientific status distinct from workflow state. Do not create future-gate issues speculatively. Do not add heavyweight CI until it has a clearly defined independent check.
