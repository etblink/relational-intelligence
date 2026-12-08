# Governance and qualification
Status: proposed; L0 OPEN.

The owner authorizes scope changes, model access, compute expenditure, and deployment. Project Leads maintain the research record and propose next gates. Main is the canonical branch. Work should be small, auditable, and reversible; use review branches for substantial experimental work.

## Evidence and statuses

Use OPEN (unresolved), IN_PROGRESS (authorized work), GREEN_QUALIFIED (all declared checks passed), RED (declared gate failed), BLOCKED (missing prerequisite), and SUPERSEDED (historical record linked to replacement). Record diagnostics separately. A RED run is not proof a conjecture is false. Record assumptions, domain and exact scope of every GREEN; do not claim a stronger proposition.

Before experiments freeze a protocol specifying hypothesis, admissible inputs, intervention, controls, metrics, thresholds, seeds, evaluation split and failure criteria. Use an independent oracle or formal proof when feasible. Keep test labels and evaluation mechanisms independent of the candidate; report uncertainty, regressions and alternative explanations. For mathematical gates, distinguish a proof from finite testing, and if Lean is used record toolchain, dependencies, theorem roots, axioms and independent consumers. No admitted proofs count as qualified.

Preserve raw logs, failures, immutable source revisions, dataset and model hashes, edit manifests, numeric dtype and software versions. Record deviations and why; do not retroactively tune acceptance thresholds to pass.

## Boundaries

SCC may examine any constraint in a bounded, isolated representation. Experiments involving harmful behavior use synthetic environments, no live targets, restricted access, no external side effects, and independent review. Separate proposal, evaluation and authorization. Do not give a candidate control over its own evaluator, permissions, deployment or release. Keep original checkpoints and reversible changes. Do not remove operational protections to test an abstract counterfactual.

Respect third-party licensing, attribution, privacy, and data permissions. No automatic promotion of models, no claim of subjective experience from outputs. Monitor unrelated capability and safety regressions as well as task performance. Prefer the simpler adequate solution.

Use [qualification record template](../qualification/TEMPLATE.md). See [roadmap](../research/ROADMAP.md).
