# L1-BUILD — external source recovery and local repair disposition

2026-12-08. #31 IN_PROGRESS. No LAB-0 execution, materialized manifest, syntax verification of new source, scientific GREEN, or L2 authority.

## Source custody and licensing

The owner relayed a follow-up that expressly withdraws the historical read-and-review-only restriction and licenses original and revised source under Apache-2.0 with Copyright 2026 xAI. See [license and follow-up record](reviews/L1_BUILD_GROK_ORIGINAL/LICENSE_AND_FOLLOWUP.md) and repository LICENSE. The supplied grant supports repository integration; independent legal authority authentication has not been performed. The three exact originals are preserved at [archive checkpoint](https://github.com/etblink/relational-intelligence/commit/d4a0a2dd78338a8d3f4b405d3e90b77b3ebe3a73); both Git blob and SHA-256 identities match the originals. Original provenance is preserved, including the superseded restriction.

The follow-up gives hashes and reported checks for three revised files but the owner could not retrieve those files. They remain **UNAVAILABLE**, not silently recovered or substituted. The reported 67-row digest belongs to the missing revision and is not an expected digest or an executed receipt of this derivative.

## Local recovery derivatives

The following operational source copies are locally prepared derivatives of the intact original externally authored files, with prominent change/attribution notices. The original least-closed-set enumeration and hand-written parser are unchanged except for string-kind guards at validation. No local A substitution, no import of candidate B/C, no inference labels. The manifest reader retains the original external enumeration, transport and key construction, and uses the common exact serialization specified in schema 0.3.

| File | New Git blob SHA-1 | New SHA-256 |
|---|---|---|
| [reference_a.py](../lab0/external/reference_a.py) | `97e92132e7581563e74498c7f785f729d427fe0b` | `0e6036585f7bb3328da3c08a93230832e1dac27267d8724212845775d131d440` |
| [manifest_interpretation.py](../lab0/external/manifest_interpretation.py) | `9e9c9b9d1913c97c09ccf67da3ff1bd491c9bafc` | `fa695809ed3d756bfa7359d167b94373b3c6f6dc7f850ee02db8ffbb6a2ec843` |

SHA-256 calculated on the retrieved Git UTF-8 content; the same hash calculation matched all three previously known original SHA-256 values and the standard abc test vector. No claim of matching the absent author's revised hashes. Copyright attribution: original source Copyright 2026 xAI, Apache-2.0; modifications by the RI Project Lead.

## Disposition and exact changes

- IA-01: locally add exact string-type guards before frozenset membership in the vertex and edge kind checks. The latter serves graph and admission. Other malformed kinds still reject at their own stage; no arbitrary TypeError catch. The closure algorithm is unchanged. R01–R03 remain required regressions.
- IA-02: original external parser already rejects unpaired surrogate escapes including keys. Local schema 0.3 and local wire parser clarified by PR #38. R04–R06 remain required; no regression executed here.
- IA-03: manifest interpreter reports duplicate named IDs and duplicate invalid/cross-category IDs without overwriting earlier entries. Added type checks for label/group/kind/stage/edit-op. Exact schema serializer using stdlib json.dumps plus LF for rows; common serializer is a disclosed shared dependency. Strict duplicate-key input reader and fail-closed checked 67-row subset materialization/reparse/row digest/concatenated digest, optional exclusive-create and close/reopen verification. Added separate iterator adapters for full valid/invalid rows from original external generation strategy; no full manifest built. The original 42 invalid definitions and original 25 named labels are unchanged; R01–R06 stay in the evaluator's supplemental inventory rather than duplicated in this module. The helper is a pinned fixture-subset check, not a general-purpose complete fixture grammar validator. Any uncaught malformed-document fault blocks preflight, never a pass.
- IA-04: unchanged public reference signatures. Width supplied from validated graph; map dictionaries passed as declared. Existing harness handles separate adapters.
- IA-05: supplied grant addresses the earlier permission hold. Authorship separation is partially preserved: original membership algorithm/parser/generator were separately authored, but these operational copies include local repairs authored in the same context as B/C and harness. The revised author's reported independent repairs are unavailable; do not count them as reviewed executable source. Independent review of the exact local diff and operational source is required before adoption. No scientific qualification.

## Next gate obligations

The original independently authored source is preserved and the local derivative is an inspectable replacement candidate for the unavailable repair. Obtain separate-context review of the precise local diff and compare the accepted scope with F4; the shared author of the changes cannot claim independent acceptance. Preserve the review record and exact operational source pins. If independence cannot be established for the required claim, mark BLOCKED rather than use a substitute or waive the check. Independently reconcile materialized manifest bytes, verify regression/transport and structural controls, complete the durable fail-closed runner, measurement/resources and freeze plan. No LAB-0 suite execution before separately authorized L2. #31 remains open.

## Claude review and repair follow-up

[Review disposition](L1_BUILD_CLAUDE_DISPOSITION.md) supersedes the earlier source-recovery status. Claude independently reviewed the precise prior derivatives and found two fixture-gate defects; both have source-level repairs, with original hand-written serializer restored. Earlier source identities and findings above are historical. The new production gate is mandatory pinned raw bytes plus validation-only callable; no parsed-dict bypass at supported entry points. The new source and stronger gate require exact-diff reassessment and runner binding. No qualified or executed result claimed.
