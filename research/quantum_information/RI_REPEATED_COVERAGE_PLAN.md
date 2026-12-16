# Repeated adaptive coverage — dependency-space maintenance (analytical handoff)

2026-12-15 Pacific. L1 design and elementary mathematics only. Depends on RI_INCREMENTAL_COVERAGE.md and RI_WITNESS_WITHDRAWAL.md; RI-LEAN-06 verification pending. Not a benchmark result, executable model, new gate, or verified implementation. No execution of this prospective repeated-update study yet.

## Minimal question

Can a complete dependency basis itself be maintained across changes, so that a sequence of updates does not secretly rebuild all of its prior structural knowledge on every step?

Use coefficient-side map M:V→W and an injective linear map L:B→V with image ker M. This stronger basis assumption, beyond mere completeness, is essential if independent new basis vectors are claimed. Let E denote an injective parameterization of a kernel when indicated below.

## Exact dependency-update identities

1. Domain expansion: replace M by v↦(M v,C v). New kernel is L(ker(C∘L)). If E parameterizes ker(C∘L) injectively and completely, L∘E is a new complete independent parameterization. Proof: any new kernel vector lies in ker M and has unique parameter b; its second response is zero iff C(L b)=0. No old dependence can be created by adding constraints to the coefficient map; existing dependencies may be lost.

2. Withdrawal: P selects the deleted coefficient coordinates, J embeds surviving coefficients by zero extension, identifying its domain with ker P. The new map is M∘J. Its kernel is J^{-1}(L(ker(P∘L))), with J^{-1} restricted to ker P. Proof: Jc lies in both ker M and ker P iff c is in the new kernel. Given a basis E for ker(P∘L), restriction of L∘E to the surviving coordinates is independent and complete, since J is injective and L∘E lands in ker P. This is different from merely restricting each old relation to surviving coordinates, which may cease to be a relation.

3. Admission of one witness q∈W: new map (v,s)↦M v+s q. If q∉range M, every relation has s=0; extend the old basis by a zero coordinate. If q=M a, every relation is (L b−s a,s), hence append (−a,1) to the zero-extended old basis. Proof: in the independent case a nonzero s would express q through M; in the dependent case M(v+s a)=0. The new parameterization is injective in both cases and spans the entire kernel. Replacement is withdrawal followed by admission. A domain shrink or arbitrary simultaneous change of old coefficients is not covered by the expansion identity.

These formulas update dependency completeness; they do not themselves maintain an echelon solving basis, validate current target certificates, or guarantee lower runtime. A complete implementation must maintain a consistent solving basis or rebuild it and charge that cost. A naive repeated application of the earlier one-update studies rebuilding the old cache before each update is not a dynamic algorithm.

## Prospective bounded comparison

Before an execution, freeze a reproducible stream of exact rational matrices and operations, independent of policy outcomes: add/delete/replace a witness, add model coordinates, change target priorities. Include duplicate withdrawal, independent witness admission, zero/newly dependent rows, complete loss of access, an empty target set, a previously unresolved target becoming recoverable, and a change in precision/cost contract flagged as outside exact scope. Use a small dimension cap and deterministic seeds; state the cap, exact initial state, operations, target set and memory-accounting convention in the executable protocol before running.

Compare (A) rebuilding from currently available witnesses after each event; (B) a dependency/solving-basis maintenance candidate; (C) optionally the same candidate with a declared bounded cache and explicit rebuild fallback. All must see exactly the same input history and must not access withdrawn rows as currently available evidence. Historical source retention may be separately allowed and charged. At each event verify reconstruction coefficient identities or explicit kernel counterexamples against the actual active matrix, rank/nullity, complete kernel basis and no stale certification. Include target changes, not just full rank. No classification advantage credited if the target is directly supplied.

Report correctness first (zero stale positive certificates and zero false insufficiency for the declared exact problem), then end-to-end time including cache construction/update/rebuild and certificate extraction, operation counts, peak allocated memory under a stated measurement method, cache size, coefficient bit growth, and sensitivity to workload/seed. Equal resource caps and stop/fallback semantics; preserve negative findings. If bounded memory cannot certify a case, label unresolved/blocked with cause, not mathematical insufficiency. No actual destructive deletion. No speed or cognitive-capability claim until measured. A separate review and execution scope check precede study.

This handoff records useful generic identities while RI-LEAN-06 remains under strict verification; it does not extend that run's ten root obligations or imply their qualification.