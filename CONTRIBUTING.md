# Research contribution and review

Start with the [roadmap](research/ROADMAP.md), [open obligations](research/OPEN_QUESTIONS.md), [governance](charter/GOVERNANCE.md) and [current gate](https://github.com/etblink/relational-intelligence/issues/1).

## GitHub roles

| Feature | Role |
|---|---|
| Issues | Questions, obligations, proposals and work coordination |
| Gate tracker | Checklist of active obligations and explicit deferrals |
| Branches | Isolated changes; use names such as research/f1-relational-semantics |
| Pull requests | Reviewable changes, linked evidence and decision record |
| Main | Canonical, reviewed research record |
| Actions | Future independent checks; not yet configured |
| Releases | Future versioned, qualified research snapshots; not yet configured |

Use stable research IDs and short descriptive titles. Reuse existing issues rather than duplicating them. Use existing labels for now (documentation, enhancement, question, bug). Keep dependencies explicit with issue links and keep forward work separate. Do not assign contributors without consent or infer authority from an assignee field.

## Workflow

1. Identify the active gate, issue, scope and dependencies; record planned acceptance and required authorization.
2. Create a focused branch; make reproducible changes with evidence and links.
3. Open a PR referencing the issue, not an automatic closing keyword unless the entire obligation is demonstrably resolved and reviewed.
4. Review evidence, assumptions, regressions, negative results, links, and scope. Record independent review where required.
5. Merge when authorized and reviewed. Update the canonical obligation and gate tracker; close an issue only with a linked disposition (complete, superseded, deferred or not planned). Do not delete failed evidence.
6. Record qualification independently using [the qualification template](qualification/TEMPLATE.md). A merged PR or closed issue is not a GREEN verdict.

No experimental model access, paid compute, weight edits or deployment without authorization. SCC inquiry may target all constraints, including its own, but operational authority remains separate.

## Scaling deliberately

A native GitHub milestone and Projects board may be useful after initial setup. Until configured, the L0 tracker is the operational gate checklist. Suggested board columns: Backlog, Ready, In progress, Review, Done; deferred items remain explicitly marked. Keep scientific status distinct from workflow state. Do not create future-gate issues speculatively. Do not add heavyweight CI until it has a clearly defined independent check.
