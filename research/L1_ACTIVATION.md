# L1 — Activation and bounded scope

2026-12-08. Status: OWNER_AUTHORIZED / OPEN. Owner statement: "I accept L0's scoped administrative completion and authorize **L1**. I am also going to begin manually remove merged branches." Pre-transition main `81d882be422bff5cc3706a7480abdac109863a98`. [L0 tracker #1](https://github.com/etblink/relational-intelligence/issues/1); [active L1 tracker #28](https://github.com/etblink/relational-intelligence/issues/28). [External review disposition](L0_EXTERNAL_REVIEW_DISPOSITION.md), [referee supplement](reviews/GROK_L0_2026_12_08/README.md), [L0 boundary](L0_BOUNDARY_REVIEW.md).

## Gate authority and scientific status

L0 is complete as a design/intake milestone. F0/F4 owner ratified; F1/F2/F3/F5 design complete at L0 scope; LIT-0/NET-0 scoped intake complete; LAB-0 protocol design and SUB-0 rubric complete. Close L0 work coordination issues with these limits; retained scientific questions and deferred work are not closed by issue state. GEO-0 remains forward. XR-01–04 required at L1, XR-08 later F2. No independent scientific qualification or actual laboratory run occurred. The referee calculation is archived external evidence only.

L1 authorizes independent mathematical specification/checking and implementation preparation: explicit finite domains, typed schema and transport, exact ReLU numeric/structural contract, separate reference A, worklist B, circuit C, exact manifest, resource and evaluator/adjudicator plan. Choose minimal tools; selective Lean when it supplies meaningful assurance. No actual LAB-0 suite execution until separately authorized L2. No model downloads/access, weight edits, paid compute, external deployment or changes to other repositories. No new architecture or CI required by this transition.

## Minimum sufficient rigor

12 December 2026. The owner delegated operational judgment to the Project Lead in response to the proposed bounded Python study. Apply that authority prospectively to small, inspectable calculations on synthetic data within L1. The [review-rule study](review_rule/README.md) asks which information survives a correction. It is separate from the formal compiler evaluation.

State the question, alternative explanations and failure criterion first. Use the simplest adequate baseline, reproducible inputs, a separate answer check and bounded execution. Keep the source, actual outcomes, counterexamples and limits. Require independent evidence before qualification. Add an infrastructure check only when a specific risk to the conclusion or to safe execution warrants it.

Pause VM work and HOST-0 at the [preserved staging record](https://github.com/etblink/relational-intelligence/blob/b3f242ae3aa3d058a58547c0ba107560a5aec77f/research/freeze/host0/STAGING_TRANSFER_INTAKE.md). The preview remains disabled and FZ-PRECHECK remains BLOCKED. The [formal freeze queue](L1_BUILD_BOUNDARY.md) is deferred. Its restrictions on LAB-0, including subsets, reference runs and candidate probes, continue. The exploratory work neither satisfies that queue nor changes L1 exit, separate L2 authorization or the RSR stopping boundary.

## Work queue

| Obligation | Issue | Deliverable | Dependencies |
|---|---|---|---|
| L1-PROOF | [#29](https://github.com/etblink/relational-intelligence/issues/29) | Independently checked finite mathematical targets and hypotheses; choose appropriate proof method and document its limits | first |
| L1-SCHEMA | [#30](https://github.com/etblink/relational-intelligence/issues/30) | Typed graph/seed/rule schema, transport signature, numeric input policy, exact valid/invalid fixture manifest | PROOF |
| L1-BUILD | [#31](https://github.com/etblink/relational-intelligence/issues/31) | Separate reference A, baseline B, explicit fixed-incidence candidate C and structural-audit preparation | SCHEMA |
| L1-FREEZE | [#32](https://github.com/etblink/relational-intelligence/issues/32) | Immutable implementation and protocol pins, independent checks, adjudicator, resources, exact commands and failure criteria | PROOF, SCHEMA, BUILD |

Exit requires actual independent checks appropriate to the claim; a review or matching output alone is not qualification. Freeze all executable contracts and acceptance criteria before L2. Missing required verification is BLOCKED, not a waiver. Owner explicitly authorizes L2 at a subsequent boundary. No speculative future-gate issues.

## Merged branch housekeeping audit

At pre-transition main `81d882be422bff5cc3706a7480abdac109863a98`, GitHub compare reported each of the following 15 exact branch heads as behind main with ahead_by=0. Each is an ancestor of main; pruning those refs does not discard their commits. The 29 Markdown files at that baseline were scanned for same-repository blob/tree/raw links using research/ or chore/ branch paths; no matches. This is a scoped repository-document check, not an exhaustive audit of external links, PR comments, or other consumers. Branch-specific URLs shared outside the repository may stop resolving. Preserve or replace such URLs with immutable commit links. Recheck head if changed since this audit; do not prune an unmerged branch. Owner handles deletion manually; no branch deletion performed by Project Lead.

| Branch at audit | Pinned head |
|---|---|
| `chore/github-research-workflow` | `b275c8d7dda848005a7b9c67ca6074715a4bf212` |
| `research/f0-foundational-charter` | `954a522ead57d1d39d130d431c60e3ef2da05e9d` |
| `research/f1-relational-semantics` | `d8a6c915ce16c9e390f015413206d45ac0f79067` |
| `research/f2-epistemic-semantics` | `af46e6451a25c484b9858525f8d91b03da3a262c` |
| `research/f3-compilation-semantics` | `1b83cd3af69315737cc8b141b2ff0834e2e60960` |
| `research/f4-governance-qualification` | `4255af4ef5514d1bb80f8dda43bfc1464bfedbb0` |
| `research/f5-structural-counterfactuals` | `edc1e262f44b3573ce094cd5ed5b69c6dac3b8da` |
| `research/l0-boundary-review` | `b5de7eb16327dbb3799a67d8d43a6ac5d54cd3f6` |
| `research/l0-external-review-disposition` | `da00a4caaed73d812a14e5bb987ab244493432df` |
| `research/l0-referee-checker-evidence` | `7264eaf5d2db552c95454acedde80a6ed17e5dc0` |
| `research/lab-0-protocol` | `54a1fff7162b95fe082631e0bac5bafbd7282a43` |
| `research/lit-0-foundational-audit` | `a4c6c94b96401bcf296dd04072473ac4a59c0613` |
| `research/net-0-ling-transfer` | `8147ab34f15ba831aff9e0eee52eb503f2d6a759` |
| `research/net-0-source-inheritance` | `9cf6e9a40a8df2ebceee7d42ff005aee7b30aaf7` |
| `research/sub-0-substrate-rubric` | `fa56c0805af7cc734902d1fc50cc63ae106baf42` |

The transition branch itself is excluded from the above historical audit; verify its reachability after merge before removing it. Current main and required artifacts remain canonical. No ruleset, visibility, automatic branch deletion or other settings change.
