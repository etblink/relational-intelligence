# L1-BUILD — durable runner source checkpoint (revision 0.1)

2026-12-08 Pacific. Related to #31 and #32. Status: SOURCE_PREPARED / NOT RUN. [L1 authority](L1_ACTIVATION.md); [schema](L1_SCHEMA.md); [manifest recipe](L1_SCHEMA_MANIFEST.md); [Claude disposition](L1_BUILD_CLAUDE_DISPOSITION.md); [LAB-0 design](LAB_0_PROTOCOL.md). Source checkpoint `fccf47c5ad188b1d0f35aa9d0298986d02cf39fe`; no actual pin, manifest hashes, L2 authorization or scientific qualification. No Python source imported, syntax-checked, materialized or executed by Project Lead in this checkpoint.

## 1. Prepared sources and architecture

| Source | Exact Git blob at checkpoint | Role |
|---|---|---|
| lab0/runner.py | `ed2797990964e4a5c0316625f4fd4ca07cbb8d78` | Supervisor, bounded worker, exact source/environment/protocol pins, manifest preparation and authorized evaluation |
| lab0/ledger.py | `621f497ae95c0e19b3ff36bf48c215235a4b63de` | Hash-linked receipt sink, exact event schedule, close/reopen reconciliation |
| lab0/harness.py | `66f72502f1e14adff7e378a77716e7aedef2f063` | Separate reference/local A/B/C observations, exact program identity, transport/structural/numeric controls, timing and memory passes |
| lab0/external/reference_a.py | `74b6288bccca55a3e80eafd057af0ad5d76b2dcb` | External-derived reference and validation-only entry, exact post-Claude repair pending independent reassessment |
| lab0/external/manifest_interpretation.py | `4890f6d0a7e4c124fea96737f37934c5a7f855fe` | Restored external serializer and raw pinned fixture gate, exact post-Claude repair pending independent reassessment |
| research/L1_SCHEMA_FIXTURES.json | `18ca9970b53c15c802f171f37952dadd86b59b53` | Unchanged original inventory |

The exact fixture SHA-256 `81ae7c0e609c34a9817445f5c64c10b5c8f4a768782e98bf381298fafc759883` matches the external gate. Checked by hashing retrieved UTF-8 bytes, using a SHA-256 implementation checked against the abc test vector. Static fixture reading confirms 25 named rows, 22 contiguous named compile groups, 10 original vector-invalid rows, one named transport; C08a and C08b share group C08. No graph inference, full enumeration or materialization.

## 2. Manifest-only preparation and actual evaluation

Two distinct launch phases. The public command line is through the supervisor, never the private worker directly. On a future clean, reviewed Linux checkout, the authorized operator supplies exact trusted pin digest, protocol bytes and a new output directory outside the source tree. The pin record has exact fields schema=ri-lab0-runner-pin-v1, phase, scope=C0, sources (SHA-256 inventory of every file under lab0/ plus fixture), environment, manifest_sha256, protocol_sha256. Preparation uses manifest_sha256=null. Evaluation requires all three frozen digest entries valid/invalid/supplement. Environment records exact CPython version/executable digest, unshare binary digest, machine, kernel release and binary64 descriptors. Final host details and exact freeze pin are later records; no fabricated placeholder digest is acceptable.

- Prepare: verify source and protocol, call external load_checked_fixture_rows with exact raw fixture bytes and actual reference.validate_case, independently compare the strict fixture interpretation. Materialize local manifests, sync and reopen; compare every row against the external-derived generator and restored separate encoder, with exact label uniqueness/order, counts and digest. No membership calculation or candidate execution. R01–R06 are the local supplemental recipe, independently reviewed but not a second independent generator or encoder (including deliberate malformed Unicode). Keep that limitation separate. The 67-row historical subset digest is not a full manifest identity.
- Evaluate: requires a separately supplied pinned authorization record schema=ri-lab0-authorization-v1, gate=L2, scope=LAB-0 C0 execution, pin_sha256, owner_statement, adjudicator. Verify exact records, preserve copied pin/protocol/authorization in new run directory, use those copies in worker. Copy frozen manifest bytes exclusively, reopen and verify, reconcile all rows again with reference validation and separate generator; consume and hash the actual manifest streams during evaluation and subsequent receipt reconciliation. No automatic fallback to local A. The reference and candidate are different algorithms; source repairs and shared evaluator assumptions remain disclosed. The authorization record is a custody binding, not proof of owner identity: trusted operator must verify the real canonical authorization and review, not generate an artificial approval.
- No execute path authorized by this commit. No preflight performed now. Prepare launch and evaluate launch exact commands, real source/environment pins, manifest digests and protocol must be reviewed/frozen later; L2 requires separate explicit owner approval.

## 3. Evaluation schedule

| Scope | Cases / calls |
|---|---:|
| Valid rows (66020 exhaustive + 25 named) | 66045 |
| Valid compile labels, including presentation repeats | 9314 |
| Original invalid / supplemental invalid | 42 / 6 |
| Invalid vector auxiliary compilations | 11 |
| Primitive truth-table observations | 8 |
| Structural falsifiers (C07a and C03a) | 2 |
| Valid auxiliary compilations for structural controls | 3 |
| Wrong distinct-shape transport control | 1 |
| Timing repetitions (C03b, C07a, C08a; 3 each) | 9 |
| Separate Python allocation passes (same 3 named cases; 1 each) | 3 |
| Total compiler calls in completed schedule | 9340 |
| Exact receipt events in completed schedule | 424470 |

All counts are derived, not measured. Total compiler calls = 9314+11+3+9+3; numeric unit artifacts do not call the graph compiler. The original manifest and supplemental R01–R06 remain unchanged. Wrong-map X/nonparallel-edge-swap takes C03a as both origin/image, requires identity map acceptance and swapping e0/e1 rejection from both validators; distinct shapes remove the C14 parallel automorphism ambiguity. Timing and memory recompilations must match the earlier audited group artifact digest (C08a uses N/C08), not merely agree on membership.

Schedule receipt count = 5*66045 + 66021 transport observations + 3*9314 compilation events + 4*48 invalid events + 11 auxiliary invalid compile events + 3*8 numeric events + 2*3 structural compile events + 4*2 structural control events + 3 wrong-transport events + 3*9 timing events + 3*3 memory events + 2 run-boundary events. Ledger requires exact ordered kind/key sequence derived from actual manifest rows plus fixed controls; counts alone are not enough. Structural mutants remain isolated exceptions to normal pre-execution audit acceptance, with separate receipts and expected audit rejection before controlled wrong-artifact execution.

Timing measures fixed endpoint calls via perf_counter_ns, including explicitly named boundary overhead. Correctness schedule timing is observational; separate nine repetitions include validation, compile (including its validation), audit, encode, C primitive execution, decode and end-to-end A/local A/B. Memory measures peak traced Python allocation per declared boundary, in three separate untimed passes; not per-algorithm process RSS or total lifetime memory. Whole isolated worker peak RSS also recorded. Report raw timing distributions and median/variation after run, no efficiency threshold. Do not compare mismatched boundary totals as if equal work. No actual measurement.

## 4. Custody, failure and resource controls

Exclusive-create new output directory and files; copy/sync exact pin, protocol, authority and manifests. Manifest copies are read-only by convention plus before/after byte hashing; trusted operator/filesystem assumed, not protection against a malicious host or transient modification. Source file inventory/hash checks before imports and after run; no symlinks or cached bytecode in source tree; isolated CPython -I -B. Launch command/records and stdout/stderr are retained. Receipt sink canonical JSONL, monotonically numbered events, previous SHA-256 link plus event digest. Observations of compiled program before structural check, independent/local references and B, seed bytes, C primitive trace/output, transport and invalid responses before final acceptance comparisons. Failure event retains last event identity, exception/reason and traceback where sink is available. An exception before an observation is returned may have only the attempt/input and diagnostic, not a nonexistent result. Exact frozen inputs permit replay; no crash can be treated as valid rejection. Flush each line, fsync every 128 events and on failure/completion/close; directory entries synced. Abrupt process/storage failure can lose an unsynced tail; missing terminal receipt, truncated/extra/reordered events or digest mismatch never qualifies. No claim of adversarially tamper-proof or crash-proof storage.

Linux supervisor launches one serial worker in a separate network namespace using pinned /usr/bin/unshare --net, checks namespace differs and only loopback interface, then sets/verifies hard RLIMIT_AS=512 MiB, RLIMIT_CPU=1800 s, RLIMIT_FSIZE=512 MiB per file, RLIMIT_CORE=0. Supervisor starts 1800-second aggregate wall budget before preflight/launch, kills worker process group on timeout/interruption and refuses successful receipt when verification time exceeds deadline. Final sync/cleanup may finish after the deadline; require external host deadline/accounting if necessary at freeze. The memory cap is worker address space, not aggregate process RSS. Supervisor is trusted control plane, not another experimental worker. No privilege elevation or fallback if namespace/limits unavailable. No proof of environmental feasibility: actual unshare capability, filesystem sync, disk availability and budget need non-inference verification and external review. No network namespace or resource probes executed here. Network namespace isolates IP interfaces, not all IPC or host filesystem; the evaluator and trusted A/B/C run in the same worker interpreter with explicit APIs and separate computation, not adversarial code sandboxing. Source review is required for information isolation; a hash or self-reported trace is not hardware attestation.

Close/reopen receipt reconciliation derives schedule independently of event emission from the exact verified manifests. It checks chain, order, event count and completion, not a second scientific checker of every result. Supervisor verifies worker terminal record, file identities, archive record digests, source pins, exit and deadline; records BLOCKED_OR_INCOMPLETE on failure where output storage is available. If even output creation/sync fails, missing valid terminal receipt itself blocks. The only completion statuses are MANIFEST_PREPARATION_COMPLETE and EXECUTION_COMPLETE_NOT_ADJUDICATED. No self-adjudication.

## 5. Review and handoff

Same-context source inspection reconciled event kinds, actual C08 group identity, external gate and encoder binding, counts, and source-level resource/authorization/custody paths. The C08 group naming mismatch was corrected before integration. This is not Python syntax/executable verification or independent acceptance. Remaining L1-BUILD task: exact-source independent review of post-Claude B1/B2 gate/serializer, harness, runner and ledger, including entry-path reachability, pin/auth/source custody, event order/failure evidence, resource and timing limits and possible counterexamples; repair and re-review. L1-FREEZE: non-inference syntax and environment/cap checks, manifest-only preparation and independent byte reconciliation, actual exact environment/source/protocol/manifest pins, ledger/replay checks, resource feasibility and adjudicator/owner authorization. No actual LAB-0 evaluation before separate L2. No model access, CI or scientific GREEN. #31 OPEN; #32 OPEN pending dependencies.

## Independent final-runner review follow-up

[Disposition](L1_BUILD_RUNNER_REVIEW_DISPOSITION.md) supersedes this checkpoint's launch flags, runtime pin, receipt payload, retry and supervisor reconciliation details. B1/B2 and counts were independently supported; BL-1–4 source repairs and M-1/2/4/8 hardening are prepared, not executed or independently re-reviewed. M-3/5/6/7 remain freeze obligations. No laboratory execution.

## BUILD boundary accepted

[Scoped BUILD boundary and FREEZE handoff](L1_BUILD_BOUNDARY.md) records the final exact-diff review, accepts source-preparation completion only, and transfers all remaining checks and hazards to FREEZE. This historical runner record must not be used as the current launch specification; FREEZE will consolidate the actual current protocol. No actual laboratory execution.
