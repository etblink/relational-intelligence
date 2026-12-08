# L0 external review — adjudication and proposed gate disposition (revision 0.2)

2026-12-08. L0 remains OPEN pending owner authorization. Reviewed baseline `a6407f758532fcb8944598356a39225e66c8aed0`; [review instructions](https://github.com/etblink/relational-intelligence/blob/074e4c42c6e7247c05bfbf27efe2c1bc1cd4a451/research/L0_EXTERNAL_REVIEW.md). [Owner-supplied Grok response](reviews/GROK_L0_2026_12_08.md) preserved in full as normalized LF text (original supplied CRLF file SHA-256 5cce781aa46fe9dd8c6e5029b0089ca0783461c239d0ec8428c90fc04b35c815; normalized Git blob db45adb5aa7041263a889e7d374f091e5243e81b). Reviewer self-identifies as Grok/xAI Grok Build line, exact model build unknown. External-context review, not independent F4 qualification; actual source access and private calculation are reported by reviewer, not independently attested. Prior PR review bodies not read by reviewer; shared public specs and embedded review notes remain common context. The full response and pinned request are the evidence, not an inferred transcript.

## Adjudication

| Finding | Disposition | Required follow-through |
|---|---|---|
| XR-01 | ACCEPT — L1 required | C0 membership does not certify implementation. LAB-0 now explicitly requires structural audit of executed graph, exact synchronous unrolling, binary lowering, no closure lookup, oracle reuse or seed-dependent compile. Freeze audit and independent check at L1. |
| XR-02 | ACCEPT — L1 scope clarification / later C1 | C07 C0 checks joint-removal membership only; parallel-edge preservation cannot follow from membership. Specify separate single-removal variants and C1 witness-ID controls, audit metadata independently. C1 execution separately authorized. |
| XR-03 | ACCEPT — L1 required | Explicit worklist initialization and one-time processing of seeds/zero-premise targets, pending counts; freeze executable algorithm and seeded-chain control. |
| XR-04 | ACCEPT — L1 required | F1 now requires predeclared preserved attribute signature, maps and schema. Freeze concrete signature and invalid/valid transport cases before qualification. |
| XR-05 | NONISSUE under stated hypotheses | Elementary finite Horn closure and binary ReLU proof remain valid. Mandatory binary lowering for stated numeric bound made explicit; check exact arithmetic/environment. |
| XR-06 | NONISSUE / forward | LING conditional caveats justified at inspected source scope; no donor refutation, rate or uniqueness transfer. |
| XR-07 | NONISSUE mathematically; confirmed stale text | Historical wording in SCC continuity note reconciled with F0 ratification without erasing its original recommendation. |
| XR-08 | ACCEPT — later F2 | Explicit usable-snapshot/dependency-validity predicate and adjudication required for C2/C3a. No claim that C0 implements authority or stale-dependency handling. |

The reviewer found no L0-blocking false theorem and recommends entry to L1, not L2 or GREEN. Our reassessment agrees for the bounded design. No claim is strengthened merely by agreement.

### Corrections to the external report itself

- The family of closed supersets of S0 is nonempty (it contains V), but its intersection need not be nonempty. Example V={a}, R empty, S0 empty: the intersection is empty. The least-closure proof works without a nonempty intersection; correct the wording in our adjudication, not the archived response.
- Reviewer-reported private checker: 3441 base cases plus 16192 extra n=3 exactly-three-rule graph/seed cases (binomial(24,3)*8). The arithmetic checks out. At initial review intake the code and receipt were unavailable; the owner subsequently supplied the module-wrapped checker and fresh referee run record. The uploaded script SHA-256 matches that record. See [checker evidence supplement](reviews/GROK_L0_2026_12_08/README.md) for byte identities, static inspection and scope limits. This supplies reproducibility material, not an independently observed replay or independent adjudication. The phrase agreement on membership and earliest rank does not establish that the final C0 vector itself contains ranks; any rank extraction needs separate intermediate traces or computation. Do not promote the report to executed LAB-0, C1 or independent verification.
- The witness cardinality example is realizable: on three branches the probes with partitions {1}|{2,3}, {3}|{1,2}, and all singleton classes give a two-probe deletion-minimal cover and a one-probe minimum. This supports the distinction, not unique minimum.

## Boundary scope and next work

Analytic enumeration independently re-derived: rule family counts 1+4+256+301=562; seed cases 1+8+1024+2408=3441; vertex-permutation schedule 1+8+2048+14448=16505; edge-label/order crossing gives 66020. These are scheduled rows, not independent samples or executed tests. The additional empty-premise tight chain can require n rounds; n-1 is insufficient. No LAB-0 experiment ran here.

Proposed administrative completion: F0/F4 owner ratified; F1/F2/F3/F5 design dispositions complete for L0; LIT-0/NET-0 bounded intake complete; LAB-0 protocol design and SUB-0 rubric complete, subject to reviewed integration of this record. Close corresponding work issues as scoped administrative dispositions, not scientific GREEN. GEO-0 remains forward. Outstanding obligations below survive issue closure.

L1 proposed scope for explicit owner approval: independently check the elementary finite proofs and hypotheses; define concrete typed fact/rule and transport schemas; implement separate reference A, baseline B and explicit fixed-incidence circuit C and structural audit preparation; freeze exact test/invalid-input manifest, binary64 operation/lowering contract, actual independent verification route, evaluator/adjudicator, resource controls and acceptance record. Determine whether selective Lean formalization materially improves assurance. Write implementation only under L1 authorization; no actual LAB-0 suite execution without separate L2 authorization. Keep L3 SCC, F2 admission/workflow, language grounding, geometry, model/weight access, paid compute, and deployment out of the first C0 execution. A closed L0 issue is not the closure of its scientific question.

No new architecture, CI or experiment authorized. If additional independent checks cannot be arranged, mark the required L1 obligation BLOCKED. Gate #1 stays open until owner authorizes L1 and the transition is recorded.

## Owner disposition — 2026-12-08

The owner accepted L0's scoped administrative completion and authorized L1 within the proposed scope above. Earlier pending-authorization language is historical. See [L1 activation](L1_ACTIVATION.md) for effective authority and work coordination. No scientific GREEN or L2 execution authorized.
