# L1-BUILD reference A — provenance and review note

Status: authored source returned for later review. This note is not an independent qualification, not a scientific GREEN, and not evidence that the implementation is correct or independent of the pinned public specifications. Authorship separation from the project's existing laboratory code is a procedure for later evaluation. It is not itself a proof of independence or of correctness.

No LAB-0 execution was performed. Baseline B and candidate C were not implemented. No manifest JSONL was materialized and no manifest hash was computed. Fixture design labels were not reconciled with `infer`.

## Author and date

- Authoring system: Grok Build, xAI, April 2026 release. Finer build identifier unknown.
- Session date supplied with the request: 2026-12-08. The sandbox clock during writing read 2026-12-09 UTC.
- Both Python files were written in this session by the same author. The manifest interpreter does not import reference A, and reference A does not import the interpreter. That split follows the request. It is not a second author and not an independent check of A.

## Sources actually read

Fetched as raw bytes from GitHub. Commit signatures were not verified.

Request pin `b627204011982d3825f7b94361e964cabbbd9ab0`:

| File | SHA-256 |
|---|---|
| `research/L1_BUILD_INDEPENDENT_REQUEST.md` | `ebddc550fe8fcdb0125e87de74c1312de376fc9c87fbfee9ac6c52223538dd4e` |

Specification pin `f2d97881b9be14772204cae876c092a46661b0bd`:

| File | SHA-256 |
|---|---|
| `research/L1_SCHEMA.md` | `0d46d503e68533430d657331f7d5c59cbd0b2d47d80bfb924739941957fe88dd` |
| `research/L1_SCHEMA_MANIFEST.md` | `2561330fd03e5642531475bd93fdf5f7ecce3979f781b7f86cc43b2bf7dec88d` |
| `research/L1_SCHEMA_FIXTURES.json` | `81ae7c0e609c34a9817445f5c64c10b5c8f4a768782e98bf381298fafc759883` |
| `research/L1_PROOF_DISPOSITION.md` | `2b150bba41ccc7bace05864be0fc43663618a7019b8fcbf9af7ad3d7462aa3cc` |
| `research/LAB_0_PROTOCOL.md` | `47674edcd2ad676dbc7468cb2cbabc1216dcbc334cd75d90eb842b9f4d7596d8` |

Not read, despite being linked from those files: the proof dossier, F1–F5, the L0 external-review disposition, issue bodies beyond the text quoted inside the pins, and any local laboratory implementation. A pre-existing directory `/workspace/l1_build_independent` was present and was not opened.

The closure definition used here is the one stated in LAB-0 protocol section 3 and required again by the build request: intersect the closed supersets. No other semantics file was consulted.

## Files returned

| File | Role | SHA-256 |
|---|---|---|
| `reference_a.py` | Public case, vector, and transport boundary, plus membership oracle A | `9c576d9149e2c8d7b153852c61b621a06a8ee2f9c530ef9df188feb49bf8a759` |
| `manifest_interpretation.py` | Evaluator-only counts, keys, generation strategy, and fixture-structure reading | `172e8d558f7470fcd8928abdd83bcc8b820593610c2dfc8a8ec831c77688b000` |
| `PROVENANCE.md` | This note | not a code artifact |

`reference_a.py` entry points:

- `infer(raw_case: bytes) -> dict` is the membership boundary.
- `validate_vector(raw: bytes, width: int) -> dict` is the separate vector boundary. `infer` does not call it.
- `validate_transport(origin_case: bytes, image_case: bytes, vertex_map: dict, edge_map: dict) -> dict` is the separate transport boundary. `infer` does not call it.

Success from `infer` is exactly `{"status": "ok", "membership": [...]}` with distinct fact-carrier ids in ASCII order. Every public failure is exactly `{"status": "error", "stage": ..., "reason": ...}`. Transport success is exactly `{"status": "ok"}`. Vector success is exactly `{"status": "ok"}` under the assumption recorded below. Unexpected faults, including a non-`bytes` payload, propagate. They are not converted into rejections. Importing either module does not parse fixtures, generate rows, or call `infer`.

Standard library only. Reference A does not import `json`; it has its own bounded parser so duplicate keys, depth, and numeric lexemes are visible. No network calls, no third-party packages, no project imports, no fixture literals, and no expected-label table.

## License and provenance of the text

No third-party implementation was copied. The algorithms are a direct reading of the pinned schema and of the intersection definition in the pinned LAB-0 protocol. The published count table was transcribed into `PUBLISHED` only as a disagreement check against the derived integers. No external code, paper, or library routine was used as a source of lines.

This is original work product for the pinned request. No restrictive license is asserted against the receiving repository, and none is granted here beyond permission to read and review the returned files. This statement is not a scientific endorsement, a copyright opinion, or a qualification.

## What reference A computes

Let V be the fact carrier and R the admitted rules. Each rule is a pair (U, v) with U a subset of V and v in V. A set Q is R-closed when, for every rule, U ⊆ Q implies v ∈ Q. For a seed set S ⊆ V, F is the family of all R-closed subsets of V that contain S. V is always in F, so F is finite and nonempty. L = ∩ F contains S, is R-closed, and is contained in every member of F, so L is the least R-closed superset of S.

`_least_closed` enumerates every subset mask of V, keeps the masks in F, and intersects them. Empty premise sets force the target into every closed mask. A self-loop never removes a mask. Duplicate admitted shapes are tested separately and do not change the family. Citations and nonadmitted rules are not members of R. Resources are not members of V and are not returned.

The same L is also the least fixpoint of the monotone operator T(Q) = Q ∪ {v | some (U, v) has U ⊆ Q}. Iteration from S stays inside every member of F, and the fixpoint is R-closed, so the fixpoint equals L. That equivalence is only an argument that the intersection is the closure named by the protocol. The code does not iterate T, use a worklist, or evaluate gates. Integer masks are an enumeration device. They are not the candidate's binary64 vector.

## Shared assumptions with the schema

These are part of the reading, not extra theorems.

1. The fact carrier is exactly vertices of kind `fact` or `signed`. "Fact ids" in the seed and membership sentences include signed vertices. Kind `fact` alone would reject a signed seed. The protocol's C15 design admits signed seeds and returns signed ids, which is why this reading was taken. Resources are outside V.
2. Only edges that appear in `admitted_ids` and have kind `rule` constrain closure. The manifest must match those records, but a nonadmitted rule, even a valid one, does not.
3. Premises are sets. Duplicates are rejected rather than interpreted as bags. Parallel rules with distinct ids are kept as distinct records; for membership they are redundant implications.
4. Output order is ASCII order of the fact-carrier ids. Python's code-point ordering is used. On the token alphabet it matches ASCII order.
5. Set-valued admission equality is semantic after sorting `premises`, `vrefs`, and `erefs`. It is not raw byte equality and does not require the input lists to be pre-sorted.
6. Top-level case-key failures are stage `parse`. Exact-key and type failures inside the graph are stage `graph`. Manifest structure and binding failures are stage `admission`, and only after the graph has passed. Seed failures are stage `seed`, and only after admission has passed. One defect inside a stage is enough. The particular reason is this file's fixed order, not a frozen string.
7. `seed_ids`, `admitted_ids`, `premises`, `vrefs`, and `erefs` are all capped at 32 elements. `admitted_ids` is also under the explicit admitted-instance cap of 32. Vertex records are capped at 16, fact-carrier vertices at 8, edges at 32, and raw request bytes at 131072.
8. The size cap is the input byte length, checked before UTF-8 decoding. A leading UTF-8 BOM is rejected even though those three bytes are valid UTF-8. Nesting counts simultaneously open objects and arrays. The root container has depth 1. Depth 16 is allowed and depth 17 is not. An empty container counts.
9. Duplicate object keys are a parse failure even when the two values are equal, at every depth. For a vector request the same class of wire failure uses stage `vector`.
10. Numbers inside a case are ordinary JSON values and then fail the token or object checks at the structural stage. `NaN` and `Infinity` are not JSON numbers and fail at the wire stage. Vector elements are accepted only when the lexeme is exactly `0` or `1`. Booleans, `0.0`, `-0`, exponent forms, strings, and null are rejected before any numeric conversion. No binary64 value is produced.
11. A citation has exactly one premise, may name any vertex kind, and is never a legal `admitted_ids` entry. That last failure is stage `graph`.
12. Each signed claim token has exactly one `plus` vertex and one `minus` vertex. Polarity strings are exactly those two words. Fact and resource records must carry JSON null for both `claim` and `polarity`.
13. Transport is compared by mapped id, not by record-list position. Kind, context, semantic, claim, polarity, and source are unchanged. Source and claim text are never passed through the id maps. Set fields are compared after sorting their images. Both cases must already validate; an invalid origin is reported at its own stage and the image is not inspected. A valid pair with a bad map or a changed invariant is stage `transport`. Success is not a membership result.
14. The vector and transport functions are included because the schema defines those public boundaries and the invalid-fixture stages name them. They are not the membership oracle. The schema freezes transport success as `{"status": "ok"}` and does not freeze a vector success object. This reference therefore returns the same object for an accepted vector and does not add a `bits` field.
15. B and the arithmetic circuit are named in the proof-disposition BUILD handoff. The pinned request asked for reference A and a separate manifest interpretation, and it forbade executing the laboratory. B and C are absent for that reason, not because the handoff was rejected.
16. Direct graph-only or admission-only endpoints are not separate functions. Their caps and key checks run when those objects occur inside a case, a vector request, or a transport case.

## Manifest interpretation

`manifest_interpretation.py` is evaluator-only.

Analytical derivation, before any row is built:

- Shapes for n vertices: n · 2^n. Values 0, 2, 8, 24.
- Rule subsets: all 2^(n·2^n) masks for n < 3, and C(24,0)+C(24,1)+C(24,2) = 301 for n = 3. Total 562.
- Base cases: subsets · 2^n. Values 1, 8, 1024, 2408. Total 3441.
- Permutations: n!, with 0! = 1. Graph variants multiply by the two binary presentation factors: subsets · n! · 4. Values 4, 16, 2048, 7224. Total 9292.
- Scheduled exhaustive rows: variants · 2^n. Values 4, 32, 8192, 57792. Total 66020.
- Vertex permutations before the two presentation factors: 1+8+2048+14448 = 16505. Times 4 is 66020.
- Named rows 25 and named compile groups 22 are counts stated by the manifest and checked against the fixture document, not inferred from the exhaustive formula. Combined labels: 66045 valid rows and 9314 compilation labels. Invalid labels: 42.

Shape ordinal j = n·u + t, with target index t in 0..n-1 and premise mask u. Bit i of u selects vertex i. Selected ordinals in increasing order receive ids `e0`, `e1`, … Source text is `se` plus the original ordinal, not the compact index. Semantic and source on a base vertex are both `sv` plus the original index and stay on that record under transport.

Row keys:

- Exhaustive: `E/n/M/pi/a/b/s`
- Origin: `E/n/M/identity/0/0/s`
- Exhaustive compile key: drop `/s`
- Named: `N/` plus the fixture id; compile key `N/` plus `compile_group`
- Named origin, only when a transport is declared: `N/` plus the declared origin id. The row's `transport` object then has exactly `vertex_map` and `edge_map`.
- Invalid: `I/` plus the fixture id, with `definition` the unmodified fixture object.

`n`, `M`, `a`, `b`, and `s` are canonical decimal integers with no leading zero. `pi` is the concatenation of the permutation indices, or `x` when n = 0. The identity slot uses that same encoding of `(0,1,...,n-1)`, not the literal word `identity` and not a comma-separated tuple. For n = 0 the four presentation variants share empty maps and identical case bytes and still have distinct keys. Edge-label reversal is the identity map when there are fewer than two edges; those variants remain in the schedule.

Nested emission order is n, then increasing mask, then lexicographic permutation, then edge factor, then list-reversal factor, then seed mask. For n = 3 the mask generator builds the 301 combinations and sorts them as integers. Emitting all 1-bit masks before any 2-bit mask would be wrong, because mask 3 is smaller than mask 4. The first exhaustive key under this reading is `E/0/0/x/0/0/0`. The last is `E/3/12582912/210/1/1/7`, where 12582912 is bits 22 and 23.

List reversal reverses both record lists after the id maps are applied. It does not resort them. Admission rules and `admitted_ids` are then sorted by destination edge id. Set-valued fields are sorted by destination id. Expected membership on exhaustive rows is null. `named_row` copies a supplied design label and does not compute one. Nothing in this module calls `infer`.

The projection predicate used for `exhaustive_projected_overlap` forgets metadata, resources, citations, nonadmitted rules, and the particular string ids. It does not collapse duplicate admitted incidences. The projection is inside the scheduled domain exactly when the fact-carrier cardinality is at most 3, the admitted shapes are duplicate-free, n = 3 has at most two of them, and the seed ids are a subset of that carrier. Every seed mask is scheduled once the carrier and shape set are in domain, so the seed does not remove any further valid case.

Canonical row bytes are ASCII JSON, keys sorted by code point, no insignificant whitespace, arrays left in their existing order, and one final LF. The SHA-256 function over those bytes is present and was not applied to a materialized manifest. If a string ever needs an escape, this encoder uses the short JSON escapes and lowercase `\u00xx`, and it does not escape `/`. The checked-in fixtures did not require escapes. That escape choice is not frozen by the schema and must be settled before a hash is treated as an identity.

## Checks actually run

These checks are author consistency checks. They are not LAB-0, not the inference suite, and not qualification.

- `python3 -m py_compile` on both modules. Python 3.10.22.
- `analytical_schedule()` agreed with the published table: 562, 3441, 9292, 66020, 16505, then 66045 and 9314.
- Mask enumeration produced 1, 4, 256, and 301 masks.
- Exhaustive key iteration produced 66020 strings, first and last as above. Case objects for those keys were not built, except one empty n = 0 transport and two base-case shape assertions (n = 1, mask bit 0; n = 2, ordinal 7).
- `interpret_fixture_document` on the pinned fixture file, loaded with the standard-library JSON loader rather than the case parser. The report's finding lists were empty: 25 named rows, 22 compile groups, 17 declared overlaps, 42 invalid rows, no projection disagreements, no admission-association failures, no compile-group byte conflicts, and the C14 map from C07a preserved field-by-field under the set-sorted reading. Design labels were checked only to be sorted unique strings. Their contents were not printed and were not compared with a closure.
- Hand-built calls to `infer`, `validate_vector`, and `validate_transport` covered the empty carrier, a zero-premise rule, a self-loop, a conjunctive rule, a chain in ASCII order, a two-cycle, a nonadmitted rule, a citation, duplicate shapes, a resource, signed seeds, an unpaired claim, duplicate keys, UTF-8, BOM, the 131072/131073 size boundary, depth 16 versus 17, caps of 8/9 facts, 16/17 vertices, and 32/33 edges, admission binding, seed duplicates, vector lexemes, a reversed transport with unsorted image sets, a non-injective map, and a changed semantic token. Stage priority was checked for a graph fault ahead of a bad admission and a bad seed. A `str` passed to `infer` and a Boolean width passed to `validate_vector` raised `TypeError`.

Not run: the 66020-row schedule through A, B, or C; named-label reconciliation; invalid-edit expansion; truth tables; structural DAG audits; manifest hashes; timing; any claim that the hand-built examples substitute for the laboratory.

## Unresolved points

- Reason text is not specified beyond being a nonempty string. Another correct implementation can reject the same stage with different text, and, when several defects share a stage, it can name a different defect.
- The identity-tuple spelling is the concatenated `pi` spelling. A comma-separated or parenthesized spelling would be a different key language. The schema's phrase "actual tuple string" is what makes this a reading rather than a quotation.
- Vector success has no frozen object. Returning only `{"status": "ok"}` drops the decoded bits on purpose.
- Unpaired UTF-16 surrogate escapes are rejected as malformed JSON.
- `e10` would sort in ASCII order, not numeric order. This schedule never mints `e10` (at most eight edges for n = 2, and at most two for n = 3). Concatenated `pi` keys would become ambiguous for n ≥ 10. The schedule stops at n = 3.
- The generated exhaustive cases were not passed through `infer`. Agreement between `transport_base` and `validate_transport` was checked structurally for the named C14 declaration and for one hand-built reversed pair, not for the 9292 variants.
- The fixture document was not reparsed with the duplicate-key parser. `json.loads` keeps the last duplicate if one existed. None was looked for beyond the structural load.
- Same-author coupling remains between the two files wherever they both read "set," "fact carrier," and "ASCII sort." A later reviewer should treat that as a shared assumption, not as independent confirmation.
- No float environment was pinned. Reference A does not use binary64. The candidate's float contract is untouched.
