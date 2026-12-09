# L1-BUILD — source preparation checkpoint 0.2

2026-12-08. [Work issue #31](https://github.com/etblink/relational-intelligence/issues/31). IN_PROGRESS; no LAB-0 suite, generator materialization, arithmetic candidate, or validation fixture execution. No formal kernel check or scientific qualification. Schema baseline `f2d97881b9be14772204cae876c092a46661b0bd`. [Schema](https://github.com/etblink/relational-intelligence/blob/f2d97881b9be14772204cae876c092a46661b0bd/research/L1_SCHEMA.md), [manifest recipe](https://github.com/etblink/relational-intelligence/blob/f2d97881b9be14772204cae876c092a46661b0bd/research/L1_SCHEMA_MANIFEST.md), [fixtures](https://github.com/etblink/relational-intelligence/blob/f2d97881b9be14772204cae876c092a46661b0bd/research/L1_SCHEMA_FIXTURES.json). No dependencies beyond Python standard library.

## Prepared computational paths

| File | Role | Boundary |
|---|---|---|
| [wire.py](../lab0/wire.py) | Strict raw UTF-8 JSON parser, graph and admission binding, seed/vector validation, canonical bytes and index association | No inference. Graph/manifest validation precedes seed handling; NumberToken preserves lexical numeric distinctions. |
| [reference.py](../lab0/reference.py) | Provisional A: intersection of all closed supersets containing seeds | No forward chaining; same author and shared wire parser, not sufficient independent authorship. |
| [worklist.py](../lab0/worklist.py) | B: FIFO pending-count indexed incidence processing | No A or C call. Zero-premise rules fire once; enqueue/pop and incidence processing once. |
| [circuit.py](../lab0/circuit.py) | C: fixed unrolled sparse arithmetic DAG | Compile accepts only graph/admission, then input seed/vector at separate boundary. No A/B/answer access. |
| [audit.py](../lab0/audit.py) | Structural occurrence and reported primitive trace checker | No import of candidate, A or B; separate code in same authoring context, not yet independent verification. |
| [transport.py](../lab0/transport.py) | Typed map bijection and whole-record signature check | Both cases validate; compare normalized semantic records, not ID order or membership alone. |
| [manifest.py](../lab0/manifest.py) | Deterministic evaluator-only manifest recipe and invalid request expansion | No A/B/C import. No materialized files or digests yet. |
| [controls.py](../lab0/controls.py) | Two deliberately wrong arithmetic artifacts | Isolated negative controls; never accepted as ordinary candidates. |

Library functions have no automatic execution on import. Public case membership adapters receive raw bytes and return the schema's success/error records. Rejected catches only recognized public validation defects; unexpected implementation failures (including a computed non-Boolean output) propagate and cannot count as expected rejection. Raw compile request is canonical or noncanonical JSON object containing only graph and admission. The public compile adapter returns canonical artifact bytes on success or a structured validation error; the seed adapter returns vector bytes or a structured validation error. Internal helpers may raise Rejected; unexpected artifact failures propagate. The private artifact parser is bounded and canonical, shared by outer binding and execution; compilation enforces its output byte cap. It is not a public untrusted-program parser. The candidate execution path receives the exact audited artifact bytes and vector bytes; outer decoding verifies graph/admission hash and fact index binding. The separate case convenience wrapper compiles per request; the eventual suite harness must use the compile-once interface instead. No labels or expected outputs in compiler input.

## Explicit artifact and structural contract

Program schema ri-c0-dag-v1: graph_sha256, admission_sha256, facts (ASCII ordered), rules (ASCII ordered), inputs, unit (null if no zero-premise rule), nodes, rounds and outputs. Node number is list position; a primitive reads only preceding node positions. Node grammar:

- ["input", index] — validated Boolean binary64 input.
- ["const", 1] — one shared literal for all empty AND roots if needed.
- ["add", x, y], ["shift", sum, -1], ["relu", shifted], ["sub", sum, activation] — explicit ordered scalar operations. AND uses first three; OR uses all four. Coefficients are fixed, no trained weights.
- Singleton trees and no-incoming-rule state are aliases, not new primitive nodes. Each round records all edge_roots (ordered by rule ID) and state (ordered by fact ID). Separate leaf occurrences are retained even if they point at the same wire.

Compile round k uses only previous state for every rule's premise roots and target's previous bit. Contiguous sorted leaves split at floor(length/2), left subtree then right, primitive postorder. All premise roots built before new state. No constant folding, cross-tree deduplication, deleted rounds or seed-dependent compilation. The artifact private cap is 2 MiB; wire requests retain 131072 bytes and bounded nesting. Exact compiler/environment caps and platform enforcement not yet executed or frozen.

Let A=n*sum_e max(|U_e|-1,0) and O=nm denote unrolled logical occurrences. Add, shift and ReLU counts each A+O; sub count O. Input count n; literal count one iff any zero-premise rule. Primitive operand occurrences: 4A+6O. Affine coefficient occurrences: 3A+5O; bias count A+O; literal constant count separate. These count the stated sparse program, not a dense parameter tensor. Round state slots n*n, edge-root slots n*m, input and output slots n each; metadata slots are aliases/associations, not extra arithmetic joins. Audit reports exact artifact and original graph/admission byte sizes. All counts analytical until execution. B time O(n+m+L) under bounded-index assumptions; A enumerates subsets and checks all rules, for correctness rather than performance. Measure actual compilation/validation/encoding/execution/decode and auxiliary audit costs separately at FREEZE.

Structural checker consumes primitive occurrences in required order from artifact, checking exact canonical JSON types (not Python's bool/int equality), previous-layer leaves, per-rule root associations, graph binding and no extra/unconsumed nodes. It independently reconstructs the expected tree structure from graph; it does not call compiler. Runtime receipts bind exact program and vector bytes and report every primitive value and final wires. Trace checker compares with integer arithmetic and checks identity, ranges and final association; the harness must first obtain the structural report from these exact bytes. This is verification of an instrumented reported trace, not a cryptographic attestation of an unobserved program or hardware. Separate authorship/review and execution integrity remain required.

## Negative controls and manifest

For C07a, rebind the one-surviving-rule C07b program to the original graph/admission hashes and original rule IDs, duplicate the declared root aliases but do not add the missing OR leaf. Both shapes yield the same membership for the fixture seed; the wrong artifact must fail the structural audit, even when aliases are equal. For C03a, replace the rule root and OR add's incoming operand for c and d in every round with the same-round b and c state wires, respectively. This is topologically executable but breaks synchronous schedule; final seeded closure is still the same. Both are source-level mutations only, not executed evidence. FREEZE must explicitly authorize an isolated L2 negative-control path that expects structural failure and checks output equivalence separately; never allow a failed audit to enter normal evaluation. Truth tables (8 entries) remain auxiliary required checks.

Materializer implements 66,020 exhaustive labels and 25 named labels by declarative recipe, with independent presentation factors. For n=3 generate the cardinality-at-most-two masks via combinations and sort numeric masks rather than scanning 2^24 excluded masks. Manifest streams canonical JSONL and hashes bytes supplied to the stream; no short writes accepted. FREEZE must close, reopen and verify the actual materialized byte digest and row count, including unique keys and expected compile-group counts. The stream receipt alone is not durable storage evidence. It expands all 42 invalid definitions to raw bytes/typed transport requests without reparsing invalid raw JSON. No materialized hash, actual count or validator receipt claimed.

## Independence and outstanding obligations

Same authoring context for all local modules, shared schema/parser and canonical serialization; explicitly not independent implementation qualification. The earlier L1-PROOF external derivations support the math only. Obtain an externally authored A/validation path against the pinned schema before showing local candidate code; [independent source request](L1_BUILD_INDEPENDENT_REQUEST.md). Compare it against schema and fixtures, preserve exact artifacts and provenance, inspect licensing for repository integration. Keep provisional A as named additional check, not sole oracle. Independent manifest interpretation and transport/structural audit review still required. Source-only checking may identify flaws; no execution of LAB-0 before separate L2 authorization.

Remaining #31 work: integrate independent source path, reconcile exact interface, build the fail-closed orchestration/receipt plan (including invalid stage checks for A/B/C where applicable, transport, numeric and negative controls), and review executable source. #32 freezes actual program versions, manifest identity, environment, resource controls, exact commands, independent adjudication and failure criteria; no L2 execution without owner approval. No candidate experiments, architecture selection, models or CI in this checkpoint.

## Static source review

[BUILD-RV1](https://github.com/etblink/relational-intelligence/pull/37#pullrequestreview-6251732279) reviewed the exact source checkpoint in the same authoring context. Revision 0.2 tightens artifact caps before parsing, explicit compile/seed error adapters and manifest persistence obligations. No executable check, syntax check or independent source acceptance has occurred. Normal evaluation must inspect exact artifact bytes before execution, validate trace and membership, enforce row completeness, and distinguish expected input rejection from unexpected failures. #31 remains OPEN.


## Independent source intake and orchestration preparation

See [intake disposition](L1_BUILD_INDEPENDENT_INTAKE.md) and [harness checkpoint](L1_BUILD_HARNESS.md). The supplied independent sources remain off-repository pending rights and correction; no source import or fallback. Schema revision 0.3 clarifies wire scalar/escape behavior without changing original scheduled rows. Evaluator-only orchestration is prepared, not executed. Freeze still requires verified manifest stream binding, independent source identity, failure receipts, resource isolation, measurement and explicit L2 authorization.

## External source recovery follow-up

The original external files and supplied Apache-2.0 grant are archived. Missing author-revised bytes are documented, not reconstructed as original evidence. Local derivative repairs are prepared with distinct identities, pending independent review. See [recovery disposition](L1_BUILD_EXTERNAL_RECOVERY.md). Earlier statements about the rights hold are historical.
