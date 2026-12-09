# L1-BUILD — independent source intake (revision 0.1)

2026-12-08. [Work issue #31](https://github.com/etblink/relational-intelligence/issues/31). Status: **received and statically reviewed; integration blocked pending source repairs and redistribution permission**. No LAB-0 execution, manifest materialization, scientific qualification or L2 authority.

## Evidence preservation and source identities

The owner supplied three original files attributed to Grok Build (xAI), April 2026 release, finer build unknown. The reviewer reports reading the exact independent-source request at `b627204011982d3825f7b94361e964cabbbd9ab0` and the prescribed specifications at `f2d97881b9be14772204cae876c092a46661b0bd`, without reading local laboratory code. This is separately reported authorship and source access, not independently attested internal execution.

| File | SHA-256 of exact supplied bytes | Git blob SHA-1 (computed locally; not uploaded) |
|---|---|---|
| reference_a.py | `9c576d9149e2c8d7b153852c61b621a06a8ee2f9c530ef9df188feb49bf8a759` | `57f3cbb9c0ac84ed302e303a524f91925ff7bb84` |
| manifest_interpretation.py | `172e8d558f7470fcd8928abdd83bcc8b820593610c2dfc8a8ec831c77688b000` | `98827de7bf55fc33e10c82a747e30d6e06c9a996` |
| PROVENANCE.md | `ebaf5b230a86ed3806e9b25bb09f6806404f936184e955d7e45c25e51c5ef404` | `287f0c661bb10c658ee3d39d709c1b8aedecc872` |

Both source hashes agree with the provenance note. The complete original bytes and SHA-256 manifest were packaged into an integrity-checked recovery archive supplied to the owner. Both Python sources passed a local AST parse (syntax only); neither was imported nor executed. Do not mistake the computed Git identities for available repository objects.

**Rights boundary:** the provenance statement expressly limits the permission stated there to reading and review; it does not grant redistribution or modification permission. Keep originals off the public repository, including Git blobs and draft branches, until the owner confirms sufficient rights or supplies a compatible license grant from an authorized rights holder. A syntax check and review do not convey a license. No original file content was uploaded to GitHub in this intake. This is a procedural rights hold, not a legal determination of who owns the work.

## Mathematical and source review

The separate reference uses a bounded hand-written JSON parser, a distinct model/validation implementation, and integer masks to intersect all closed supersets containing seeds. Source inspection supports the intended finite algorithm: the full fact carrier is closed, only admitted rules constrain the intersection, resources/citations/nonadmitted rules do not enter inference, signed vertices do enter the fact carrier, and no forward chaining or fixture-label lookup is present. This is static review, not a correctness verdict. The separate manifest interpreter implements the same schedule using an independently written enumeration, transport, and canonical serializer. Both are from one author, so neither independently checks the other.

The author reports syntax checks, hand-built examples, analytical count checks, enumeration of keys without constructing the complete schedule, and a structural fixture read. The reported totals reconcile analytically: 562 rule subsets, 3,441 base cases, 9,292 graph variants, 16,505 cases before the two presentation factors, 66,020 exhaustive rows, 66,045 total valid labels, 9,314 valid compile labels, 42 invalid labels. First/last exhaustive keys are E/0/0/x/0/0/0 and E/3/12582912/210/1/1/7. The identity slot uses the concatenated indices or x; the existing local recipe agrees. No manifest bytes/hash, named expected-answer reconciliation, full transport validation, or laboratory receipts were supplied. These reported checks are not RI execution evidence.

## Intake findings

| ID | Disposition / required correction |
|---|---|
| IA-01 | **BLOCKING external integration.** In reference_a.py, _check_vertex and _check_edge_shape use membership in frozenset before testing that kind is a string. A syntactically valid JSON array or object in kind is unhashable. E.g. change C08a graph.vertices[0].kind to [] (graph error required), graph.edges[0].kind to {} (graph error required), or admission.rules[0].kind to [] (admission error required). TypeError would propagate instead of the required structured rejection. Fix with an explicit string guard before the set membership tests. No need to catch arbitrary TypeError or mask implementation failures. Preserve originals and require corrected source, new hashes and focused regression definitions. |
| IA-02 | **Shared contract clarification.** The external parser rejects unpaired UTF-16 surrogate escapes at parse stage, while the local standard JSON decoder accepts them as strings and later token/key checks may reject at another stage. Resolved in schema revision 0.3 and local wire source: reject unpaired surrogate escapes as wire errors (case parse, vector vector, etc.); valid paired Unicode escapes still decode, then ASCII token constraints apply. No valid scheduled row changes. Add auxiliary regression controls outside the original 42-label manifest, record exact revised parser/spec and test scope at FREEZE. |
| IA-03 | **Manifest review limitation.** Independent fixture-document inspection uses an ID dictionary that can overwrite duplicate named labels and does not enforce global uniqueness of all named/invalid row IDs. It is not a fail-closed manifest checker. Require unique labels, exact independent row-by-row materialized-byte reconciliation, canonical escape choices (including quoted raw invalid payloads), and durable close/reopen digests. The original pinned fixture counts remain unchanged. |
| IA-04 | **Boundary scope.** Independent validate_vector accepts a width argument; use only the width from the validated graph, never an arbitrary untrusted claimed width. Its accepted response is status ok, not decoded bits; transport accepts separate map dicts, so the evaluator must adapt the typed exact maps without dropping fields or invoking inference. Non-bytes calls and impossible width metadata are host-interface misuse, not members of the byte-payload test domain. |
| IA-05 | **Independence and rights.** Separately authored code is valuable but does not by itself qualify anything. Source repair must come from separate author context and be pinned. Obtain an explicit compatible redistribution/modification grant or owner rights confirmation before publishing. Keep local A as extra check and external A as required separate path; do not silently fall back to local A if blocked. |

The external review found no mathematical defect in the intersection argument. The concrete defect above concerns conformance at invalid public inputs, not the least-closure theorem. The original author consistency checks and all received source hashes remain historical evidence; any revised bytes need new identifiers. No lab execution undertaken to reproduce IA-01; the defect follows directly from Python's unhashable list/dict membership lookup.

## Next work

Prepare evaluator-only orchestration against an injected, separately pinned independent interface; no copying external source and no automatic fallback. Freeze exact source, materialization and transport validation, numeric/structural controls, rejection stages, resource caps, durable receipts and explicit L2 permission separately. #31 stays open. See [L1-BUILD](L1_BUILD.md) and [independent source request](L1_BUILD_INDEPENDENT_REQUEST.md).


Revision 0.2 intake addendum: [harness preparation](L1_BUILD_HARNESS.md) includes R01–R06 regression definitions separate from the 42 original invalid rows, and the exact local wire clarification. No original external source bytes uploaded; external correction and rights disposition remain open.

## Recovery follow-up — 2026-12-08

The owner supplied a superseding Apache-2.0 grant for the original and revised files. The original sources are now archived byte-for-byte. The reported revised files are unavailable; local recovery derivatives carry distinct hashes and modification notices. The earlier rights hold and missing-source repair request above are historical; review of actual local repairs remains outstanding. See [recovery disposition](L1_BUILD_EXTERNAL_RECOVERY.md) and [license/follow-up](reviews/L1_BUILD_GROK_ORIGINAL/LICENSE_AND_FOLLOWUP.md).
