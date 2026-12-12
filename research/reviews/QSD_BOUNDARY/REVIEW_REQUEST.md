# QSD-T1/T2 — consolidation boundary and external review request

2026-12-11 Pacific. **CI_GREEN / REVIEW_PENDING**. Scope: selective source reuse under L1, no new gate. No independent reviewer has been obtained in this context. Review request is not evidence of review. Preserve RSR-30 stop boundary and L1-FREEZE.

## Exact review pins

- RI specification baseline [f2345cab9bf73d3da8bc57a0e703161693b917a3](https://github.com/etblink/relational-intelligence/tree/f2345cab9bf73d3da8bc57a0e703161693b917a3); read F1, F5, F4 governance, L1 activation.
- Donor [97bbd423779f41859f4a05fd47658cad5cb86269](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/tree/97bbd423779f41859f4a05fd47658cad5cb86269); read EpochI lines 15–121, 486–567, 935–991 and LICENSE. Lean 4.32.2, CC BY 4.0, patent rights not granted.
- Joint tested head [29ff100e728a94e5cfde8c90758e6aefffbb4e02](https://github.com/etblink/relational-intelligence/tree/29ff100e728a94e5cfde8c90758e6aefffbb4e02); [run 48924468609](https://github.com/etblink/relational-intelligence/actions/runs/48924468609). Six strict builds, 27 selected axiom reports, seven concrete control roots, both sentinels. T1 R1 [48923840510](https://github.com/etblink/relational-intelligence/actions/runs/48923840510), T2 R1 RED [48924347241](https://github.com/etblink/relational-intelligence/actions/runs/48924347241). See [canonical evidence](../../../knowledge_network/QSD_TRANSFER.md).
- Evidence head [04df168a98e792612af42b99551e4013dd300e8d](https://github.com/etblink/relational-intelligence/tree/04df168a98e792612af42b99551e4013dd300e8d). Verified exact blob equality of four executable sources with tested head: workflow 7b3e44c9407316694411aaabf3765cc4918f10a3; checker 9360f0b00414244a46ee2de7aa41c1255efb2bbb; ClosureConsumer 88bbc50bc7140776de85cec0ac885fb4fad6c7eb; WitnessConsumer 9091639dad54ab98f8a61b701ac0b47895d720b6. No changed active L1 file.
- [PR #53](https://github.com/etblink/relational-intelligence/pull/53), draft, no merge authorization inferred.

## Same-context adversarial pass and native comparator

A small, original JS calculation [finite_crosscheck.js](finite_crosscheck.js) was evaluated in the Project Lead's JS runtime with no donor imports, models or LAB-0 inputs. Reproduce via node finite_crosscheck.js. It compares set-based rule application and least closed-superset intersection with an independently expressed Boolean recurrence; pair coverage by union of separated pairs with filtering unresolved pairs; deletion by recomputed cover with private-pair condition; target identification by signature cells with target-disagreeing pair separation. Same author and elementary mathematics: not independent external review or execution of compiled Lean. Exact output:

```json
{"closureCases":1024,"roundChecks":4096,"leastChecks":1024,"coverageCases":2048,"deletionChecks":7828,"targetCases":2048,"passed":true}
```

Closure domain: all 8 possible positive rule shapes on 2 facts, all 256 rule subsets and 4 seeds; rounds 0–3, least-closure check at n-s. Does not cover parallel provenance or arbitrary finite graph sizes. Witness domain: all 8 Boolean functions on 3 branches, all 256 subsets of function IDs and 8 subsets of the 3 unordered pairs; deletion checked only for covers; target ranges over all 8 Boolean maps. Distinct equal-function witness IDs and heterogeneous codomains are outside this JS enumeration (the Lean proof supports them, duplicate-ID-behavior control separately proved). No evaluation suite, external reviewer, or general proof follows from enumeration.

Findings:
- C01: T1 transports only admitted premise/target shape and Boolean truth. It neither reconstructs edge IDs from truth nor proves the frozen RI schema maps to these lists. All-round correspondence is not the finite stabilization theorem. Keep F1 native, QSD as cross-check.
- C02: T2 uses synthetic none as a formal reference, not the true system or candidate. An accepted actual pair is unresolved; not an accepted mechanism. R must cover all target-disagreeing pairs for identification; a missing pair can invalidate a scientific conclusion even if computed residue is empty. Diagonal exclusion and deduplicated pair orientation needed for counts, not logical coverage. Deletion minimality is not minimum size.
- C03: Native F1/F5 arguments and small comparator are simpler than requiring the entire QSD package. Recommend **external research comparator only**, no production or core RI dependency, no Mathlib port, keep exact pin and license. Benefit is interoperability and falsifier patterns, not new proof strength for elementary closure or coverage. Consider stronger external lemmas only on a justified future task.
- C04: CI is selected-root evidence only. T1 expected names are derived from source plus fixed count, so not an independent immutable root manifest; T2 names explicit in checker. Artifact ZIP hash is metadata, not independently rehashed. Toolchain archive digest was observed not preregistered. No stronger security or library-wide claim. For future runs freeze expected roots externally and trusted release digest; do not retroactively relabel original checks. Keep branch-scoped workflow, remove/deactivate it before any permanent main integration if no continuing verification need. No execution in candidate host.
- C05: QSD-T3 remains deferred. No implicit source-law or cognitive carrier, no RSR-31. Extension calculus source review can inform future owner-authorized research but does not reopen implementation.

## Fresh-context reviewer instructions

Phase A: read pinned RI F1/F5 and donor EpochI definitions first, independently derive one-step and all-round Boolean equivalence, pair-residue membership, deletion/private-pair equivalence, and target-factorization criterion. Write derivations before reading recipient consumers and this disposition's conclusions if possible; disclose prior exposure. Check degenerate cases and counterexamples, including incomplete pair enumeration, equal-behavior distinct witness IDs, empty lists, and parallel rule instances. Distinguish source-relative completeness from generalization. Is an explicit native proof or direct filtering simpler than QSD dependency?

Phase B: inspect exact tested head's ClosureConsumer.lean, WitnessConsumer.lean, check.sh, workflow, logs and artifact metadata; compare claims and hypotheses with Phase A, check selected axiom audit vs full imported environment, reproducibility and evidence custody. Report any missing access, no invented tests. Flag whether issue is mathematical defect, representation obligation, verification limitation or deferred work. Review same-author finite comparator separately. Return exact reviewed SHAs, reviewer/model/version/date if available, assumptions, derivations, counterexamples, findings, severity, repairs, and independent disposition. Do not modify repo, execute LAB-0, access models, or infer scientific qualification. Review is requested for the bounded claims only. No presumption of acceptance.

## Boundary recommendation

Retain CI_GREEN / REVIEW_PENDING; no admitted proof dependency or gate changes. Pending fresh review, preserve candidate branch and draft PR; independent acceptance must be recorded at exact revision before promotion. Main remains untouched. Continue active L1-FREEZE separately. Any future T3 must have a specific source-grounded target and explicit scope, rather than exploratory expansion for its own sake.
