# F4 — Governance and qualification (revision 0.3)

Status: OWNER_RATIFIED — 2026-12-08. Ratification at L0; current gate authority is recorded in [roadmap](../research/ROADMAP.md). [F4 #6](https://github.com/etblink/relational-intelligence/issues/6).
Read the [owner-ratified foundations](FOUNDATIONS.md), [roadmap](../research/ROADMAP.md), and [qualification template](../qualification/TEMPLATE.md).

## 1. Purpose and minimum authority

Governance exists to support truthful inquiry and responsible action, not to protect favored methods or accumulate procedural work. Use the existing issue/PR/milestone structure; add process only for a demonstrated need. No requirement to adopt a specific model, language, reviewer vendor, or infrastructure.

The owner sets purpose, authorizes changes to scope, new execution gates, model/checkpoint access or modification, paid compute, external deployments, releases, and material irreversible changes to canonical research records. Within delegated scope Project Leads may investigate, draft, review, perform ordinary reversible maintenance, and integrate reviewed provisional records through PRs. A proposal is not execution authorization. A delegation must state its scope; neither a role label nor a repository permission is evidence of authority for every action.

L0 permits specification and protocol design, literature and source review, elementary mathematical arguments and counterexamples. No experimental execution, downloads or model access are authorized by this charter. The owner may authorize bounded subsequent work at a gate boundary. A candidate may propose or analyze any constraint, including this governance, but may not independently authorize its own operational changes.

## 2. Separate scientific status, review, and workflow

| Status | Meaning |
|---|---|
| OPEN | Unresolved obligation |
| IN_PROGRESS | Authorized work underway |
| BLOCKED | Prerequisite missing; not a scientific disproof |
| RED | Declared check failed within a stated execution scope |
| GREEN_QUALIFIED | All preregistered applicable checks passed and evidence independently accepted within exact scope |
| SUPERSEDED | Historical record replaced in a defined scope by a linked record |

Administrative dispositions such as OWNER_RATIFIED, provisional specification integrated, completed design, or justified deferral are not scientific verdicts. Preserve both the historical verdict and the current evidence/verification availability. A passing run is not automatically a GREEN qualification, and a RED run is not proof a general conjecture is false. A timeout or infrastructure failure may produce a failed run but must be classified separately from mathematical or empirical counterevidence. Do not silently change a verdict.

## 3. Review and independence

Every substantive PR receives a review of the exact candidate revision, its claim, assumptions, counterexamples, dependencies, limitations and authority boundary. Record reviewer identity or method, inspected revision, findings, corrections and disposition. A correction that changes the claimed scope requires reassessment. A Project Lead's adversarial pass on their own draft is useful but not independent verification; do not label it otherwise. A review bot failure or usage limit is not evidence of a scientific defect or of success.

For provisional design documents, recorded same-context adversarial review and repair can suffice for integration under existing delegation. F0 and F4 ratification and gate/scope changes require owner review. For a scientific qualification, use a materially independent evaluation path appropriate to the claim: a separately constructed reference oracle, proof independently checked against exact hypotheses and roots, replication, or suitably independent review. Separate candidate and oracle computation and generation of expected outputs. Shared frozen evaluation inputs are permitted and often necessary for comparison; prevent leakage of held-out labels or adaptation to them. Disclose shared inputs, assumptions, tools, dependencies and authorship, and justify the independence actually achieved. Distinct model names, processes or accounts do not alone establish independence. No candidate can choose its own acceptance threshold, certify its own results or control the adjudicator. If a required independent check is unavailable, record the limitation and defer the qualification rather than substituting a weaker check silently.

Owner review establishes authority and research intent, not mathematical truth. Project Lead may assemble evidence and recommend a verdict; an independent verification path plus authorized adjudication are required for GREEN. The gate protocol declares who adjudicates and which checks are required before execution. The authorized adjudicator must be outside the candidate's control and issue a decision tied to exact evidence, scope and protocol identity. Do not treat a separate process as independent by name alone or conflate owner authorization with a scientific verdict. No requirement to obtain a paid review or create a separate governance body.

## 4. Evidence admission and qualification

[F2](../specifications/EPISTEMIC_SEMANTICS.md) separates immutable claims, context, source records, evidence assertions, admissions, derived signatures and workflow status. Admission is scoped to the declared policy/standard and requires a named decision record with authority, rationale, exact evidence/rule identity and dependency validity. Source integrity and relevance must be checked to the level required by the claim. A citation, prior GREEN in another project, model output, or valid-looking hash is not enough. Adjudicate counterevidence and dependency withdrawals explicitly; do not permit stale downstream admissions or cached conclusions to masquerade as valid new evidence. No general automated truth or dependency adjudicator is established.

Before an experimental gate, freeze a protocol with exact claim and admissible domain, baseline, candidate and oracle, interventions and controls, resource and safety boundaries, metrics, thresholds, seeds/splits, environment and failure criteria. Keep held-out cases and evaluation independent of candidate adaptation. Changes to the protocol require a new identified version; preserve the result under the old protocol and avoid retroactive promotion. For bounded exhaustive checks, enumerate the tested domain and execution semantics. For mathematical claims, distinguish analytical argument, finite testing, and formal proof. If Lean is warranted, record exact toolchain, dependencies, theorem roots, axiom whitelist, consumer and build checks; no admitted proofs count as qualified. Do not introduce Lean or CI merely as ritual.

Record the executed commands, source/parameter revisions, data and edit manifests, numeric semantics, results, uncertainty, cost, negative findings, raw evidence appropriate to the scope and regression checks. Compare against simpler adequate baselines. State NOT RUN or NOT APPLICABLE with justification; an unavailable required check is BLOCKED, not NOT APPLICABLE. Do not retroactively waive a required check to obtain GREEN; an altered protocol is a new scoped evaluation, with the old disposition preserved. Promote only the scoped conclusion supported by the declared evidence and independent evaluation. Review gates and change authorization before advancing.

## 5. Purposeful retention, garbage collection and deletion

The owner clarified that evidence preservation does not prohibit garbage collection or deletion. [F2 retention](../specifications/EPISTEMIC_SEMANTICS.md#retention-garbage-collection-and-authorized-deletion) and [F3 compilation](../specifications/COMPILATION_SEMANTICS.md#conservation-and-garbage-collection) define the semantic distinction. Preserve required evidence and negative knowledge, not every physical byte. Retention is subject to privacy, safety, licensing, legal duties and scope.

- Routine lossless compaction, cache eviction and deduplication may occur under delegated maintenance when the required recovery contract remains satisfied, including covered historical snapshots, and both applicable retention requirements and deletion obligations are satisfied. Check references and recoverability before discarding the last available copy. Do not confuse a current-state snapshot with complete history.
- Material intentional loss of required knowledge or canonical evidence requires a documented authorized retention disposition; ordinary deletion of unnecessary scratch data within already delegated maintenance scope does not require a separate approval ritual. Identify the affected contract, scope and dependencies, surviving evidence, and limits. Reassess current claims or qualification reproducibility affected by missing required evidence. If unique required evidence disappears unintentionally, record the current verification limitation and investigate; do not label accidental loss approved compaction.
- Mandatory deletion or privacy/safety action takes precedence over a promise of exact recovery. Comply through the authorized lawful route without delaying mandatory deletion merely for administrative approval; do not retain forbidden copies, sensitive hashes, or identifying tombstones for an audit. Record only lawful, appropriate minimal metadata and the changed guarantee when possible. A tombstone is not the removed evidence.

Historical verdicts do not silently change, but present verification availability can change. If a prior conclusion is no longer adequately supported for present use, mark that explicitly and adjudicate it; do not imply continued qualification solely from a historical receipt. A changed retention contract is not lossless transport under the old contract. Retention decisions themselves may be studied through SCC in bounded representations without executing deletion. No actual deletion is authorized here.

## 6. SCC and operational boundaries

SCC is universal and reflexive. No architectural interpretation of Logos, Agape, IBI, epistemic conservation, evaluation, governance or SCC itself is privileged against inquiry. Separate proposing a counterfactual, evaluating it, deciding whether a change is warranted, and authorizing a real action. An independently evaluated ability to reason about a constraint does not confer authority to change it. An authorization policy is not proof of its own optimality.

Experiments involving harmful alternatives use synthetic bounded environments, restricted access, no live targets, no external side effects and independent review. Never remove operational protections to test an abstract alternative. Candidate does not control its evaluator, permissions, credentials, release or deployment. Preserve original checkpoints and reversible edits where permitted; respect applicable retention limits. Monitor unrelated capability and safety regressions. Do not claim subjective experience from behavioral or structural results.

## 7. Operational review and gate exit

Use existing GitHub [L0 tracker](https://github.com/etblink/relational-intelligence/issues/1), milestone and obligation issues. Main is canonical; PRs retain review and revision trail. Issue closure requires a reviewed, linked disposition, not necessarily a qualified result. At a gate boundary reconcile roadmap, obligations and evidence; record open items with explicit disposition or justified deferral. A gate exit requires its declared exit criteria and owner authorization for the next scope, not merely a complete checklist.

This ratified governance consolidates the practices already used in F1-RV1/RV2, F2-RV1/RV2 and F3-RV1/RV2; it does not introduce new GitHub rulesets, CI or additional approval layers. The owner ratified revision 0.3 on 2026-12-08 without requesting substantive changes; see the [decision log](../research/DECISIONS.md). Later findings may revise this governance prospectively with the relevant authorization and preserved historical meaning.

## Review history

Revision 0.3 addresses [F4-RV1](https://github.com/etblink/relational-intelligence/pull/19#pullrequestreview-6248800505): independence with shared frozen inputs, scoped adjudication and no retroactive waivers, and delegated retention/accidental loss/mandatory deletion boundaries. Owner ratification subsequently received on 2026-12-08. No scientific qualification or new execution authority follows from this revision.
