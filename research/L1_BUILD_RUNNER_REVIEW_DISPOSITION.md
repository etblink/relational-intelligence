# L1-BUILD — final runner review disposition (revision 0.1)

2026-12-09 Pacific. #31 remains OPEN; no LAB-0 execution, independent acceptance of the new patch, or L2 authorization.

## Evidence

External review of `96f10cf55cd6b7c0a59f612fd005cffb7e93474c`: [complete submitted review](reviews/CLAUDE_L1_RUNNER_2026_12_09.md), exact 21,312 bytes, CRLF, no trailing newline; SHA-256 `dea1d646e5fba7367bf3d2af71d72ffb5cee5d2d7dbef726ffa393e47b3a593d`, Git blob `983536d64b884981821d5c40f6a8669ba0b2e576`. Original archived at `89ecdb6cb897cb85af9640c67676ee9b92d96292`. Owner supplied the review in the context of the Claude Sonnet 5.5 High request; precise model/build not separately attested.

Accept the reported production-path resolutions B1/B2, static counts (66,045 valid, 9,314 valid compile groups, 66,021 transport observations, 48 invalid, 9,340 total compiler calls, 424,470 events), exact event order and control premises. Reviewer reports all 14 Python files parse under 3.10/3.12 grammars, clean pyflakes, matching six blob IDs and fixture SHA-256, 67-row subset digest corroboration with a shared json.dumps encoder, and independent schedule derivation. Reviewer also reports toy subprocess signal/orphan and site-initialization probes, not execution of LAB-0 modules. The toy reproduced orphaning under SIGTERM. Neither the newly authored patches in this disposition nor LAB-0 were executed by the Project Lead. Earlier reported dynamic reference tests remain separate historical evidence. No full manifest hashes or environmental feasibility receipt.

## Blocking findings — source-level repairs, pending exact-diff review

| Finding | Action |
|---|---|
| BL-1 direct worker entry | Require recorded command, matching phase/pin/authority, actual live parent PID and namespace, session/group leader, outside-source working directory and absolute monotonic deadline. The worker still checks namespace and caps. This establishes launch custody for a trusted operator; a malicious operator can forge the host/record. |
| BL-2 orphan and deadline | Supervisor catches INT/TERM/HUP/QUIT by recording signal and polling its child with bounded wait; terminate process group and reap on interruption or deadline. Worker uses default SIGALRM termination and ITIMER_REAL for the **remaining** recorded absolute deadline, rather than an additional 1800 seconds. SIGKILL of supervisor cannot be caught; worker backstop and missing terminal receipt guard against a false completion. Hard total-host deadline and signal/cap probes still required. |
| BL-3 interpreter pin | Require -I -S -B, no active sitecustomize/usercustomize or site package paths; append verified checkout after stdlib. Require project import origins, actual validation callback module. Record loaded module/file-backed mappings at begin/end, preload tracemalloc in both phases. Preparation pin runtime_files=null; evaluation requires a nonempty absolute-path SHA-256 allowlist, validates all listed bytes before launch and every observed file at start/end. This inventory is not proof of all transient loads, interpreter build dependencies or host integrity; freeze an immutable trusted environment and actual inventory. |
| BL-4 dropped returned objects | Bounded diagnostics in _bytes, _ok, _members and _reject retain unexpected returned values, including compile, vector, transport, audit and measurement boundary rejections. Full already-recorded observations remain intact. A diagnostic is capped at 2048 characters; an exception without returned output cannot preserve an output. No generic exception becomes a valid rejection. |

## Additional findings

- M-1: strengthened ledger schedule with manifest-derived case, compile input, seed vector and group hashes. Bind compile_artifact to compile/audit digest and observed/completed program and vector identity; compare completed reference/candidate answer and trace payloads to observations. No new events. This is payload custody for valid cases, not a second scientific checker; auxiliary and invalid expansion semantics still need independent review.
- M-2: single attempt per exact authority digest in a persistent operator-owned registry, explicit `attempt_registry` field in authorization. Exclusive-create and sync a consumed marker before launching; copy and bind it in the worker and terminal receipt. No automatic retries; each further attempt requires a new owner authorization, preserving all failed attempts and their original evidence. This is not cryptographic authentication or resistance to a malicious operator deleting records. Fail-fast stops at first failure, not all possible failures. Keep the observed failure and missing remainder, not a claim of exhaustive failures. Supervisor's BLOCKED_OR_INCOMPLETE is an execution/custody status, not a scientific verdict. F4 adjudicator distinguishes valid counterevidence/RED from infrastructure BLOCKED using original evidence. No waiver, no selective rerun or erasure of negative evidence.
- M-3: **OPEN for freeze**: independent invalid expansion, compare exact raw request bytes or per-input SHA-256 maps for all 42 original and six supplemental definitions against local expansion; separately specify X control. Original reviewer did not independently verify the new expander. No inferred success.
- M-4: supervisor independently reopens and reconciles actual ledger against manifest streams, compares worker reconciliation and exact count. Same reviewed code, different process, not independent checker authorship. This adds cost included in wall budget. Actual feasibility unmeasured.
- M-5: **OPEN for freeze**: unshare capability, hard limits, host watchdog (preflight/launch/final sync, including supervisor), resource feasibility, aggregate disk availability/cap and receipt sizes. 512 MiB per file is not total storage; 0.2 GB reviewer estimate not measured. No privilege escalation or fallback.
- M-6: explicitly retain one trusted worker, separate algorithmic APIs not security sandbox; memory passes are traced Python allocations not per-path RSS. Whole worker RSS separately reported. Fail-fast and retry policy must be incorporated prospectively into final protocol; owner review of scope. No claims of efficiency.
- M-7: **OPEN for freeze**: exact pin builder, CPython version/environment (3.12.3 is a candidate based on review; not yet chosen/frozen), hash randomization/order analysis, actual non-inference checks. Python grammar parsing is not runtime validation. Regressions under frozen version at authorized scope.
- M-8: restrict external module exports to gate/serializer interfaces and bind callback module. Helper functions remain ordinary Python attributes; production path not an adversarial sandbox.

## Source identities and handoff

Exact repair commit `a575bd3663a0203e947273172b4390497a95a1e4`:
- runner.py: `984db2300c7bc1564492d40b4f44f00654dfc794`
- harness.py: `9b997829d554f20233145bd048448f324a1640d1`
- ledger.py: `875e192c65bb83ebe0ddb15902f6c8f5aaf0616f`
- external manifest interpreter: `e167eee29118b42e248ba8e07d9d1faa5d6bf98e` (exports only).
Reference A, original fixtures, circuit, audit, transport, and scientific schedule unchanged. The preceding runner record describes the prior reviewed checkpoint; these revisions supersede its launch, runtime pin, receipt and attempt details. Actual patched source is not the reviewer's proposed exact diff: stronger parent/deadline binding, signal flag handling, inventory allowlist, attempt registry, payload cross-check and supervisor reconciliation were local design choices. Require separate exact-diff review and non-inference regressions, not another whole-repo speculative review. Missing mandatory evidence remains BLOCKED. #31 OPEN until accepted; #32 still requires actual environment, preparation/manifest pins, independent checks and final protocol. No L2 authority.

## Targeted reassessment accepted — 2026-12-09

[Exact reassessment](reviews/CLAUDE_L1_BUILD_REASSESSMENT_2026_12_09.md) found no remaining BUILD blocker. See [BUILD boundary and FREEZE handoff](L1_BUILD_BOUNDARY.md). This supersedes the pending exact-diff source review status, not actual runtime or scientific verification. H-1–H-4 and M-3/5/6/7 remain FREEZE obligations. No LAB-0 execution or L2 authority.
