# L1-FREEZE — FZ-PRECHECK initial host screening (revision 0.1)

2026-12-09 Pacific. [#32](https://github.com/etblink/relational-intelligence/issues/32); [BUILD boundary](L1_BUILD_BOUNDARY.md). **BLOCKED on available sandbox network-namespace capability; target host not selected.** This is a non-inference environment receipt, not scientific RED, L1 completion, or L2 authorization.

## Exact probe and receipt

The Project Lead executed the standalone [precheck.py](freeze/precheck.py) with the available sandbox CPython using `python3 -I -S -B precheck.py sandbox-receipt.json` (new output path). No lab0 imports, graph/closure evaluation, candidate compilation, manifest materialization, paid compute, or authority record. No privilege escalation attempted. Both original files archived byte-for-byte; Git blob identities verified against local git hash-object.

| Artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| Probe | 25e130113bb425a7eefbde61a54b90351897af74 | b702f144470b2a4601fabe2aeea718709c1199194f8c10bc7c5aa81712139166 |
| [Sandbox receipt](freeze/sandbox-receipt.json) | b5f8071ec55d6c2685a95657dc11e7f7a43b38f3 | 363000e586b749f30d5e17f244f239a15f0515ed72f796359ea885eef70455df |

Actual host: Linux 6.18.64 x86_64, CPython 3.13.5, sandbox uid 0 (not a chosen target operator). Probe exit 1. Six limited checks pass, one fails. Binary64 descriptors match runner contract. In isolated toy child, RLIMIT_AS=536870912, RLIMIT_CPU=1800, RLIMIT_FSIZE=536870912, RLIMIT_CORE=0 set and read back; this is not a stress test of enforcement. Toy default SIGALRM terminates with -14, not a subprocess wait timeout. Exclusive-create/fsync/directory sync/reopen test succeeds. Available filesystem bytes 32029646848 at receipt; provisional 4 GiB screening threshold passes, not aggregate quota guarantee. Actual `/usr/bin/unshare --net -- ...` returns exit 1, stderr "unshare: unshare failed: Operation not permitted". Namespace worker never reached its checks. Do not substitute an unisolated worker, run privileged, weaken limits, or treat missing capability as laboratory counterevidence.

## H-3 source repair

One source change in lab0/runner.py: terminal timeout classification becomes `timed_out or exit_code == -int(signal.SIGALRM)`. Previous exact blob 984db2300c7bc1564492d40b4f44f00654dfc794; revised blob 40b77e0b843f10fddfc8d0b2cf8fe6164ad9a1ad. The isolated toy alarm exit supplies supporting non-inference evidence for the classification rule. Actual runner terminal-receipt path has not been executed; targeted review and synthetic custody regression remain required. Scientific logic and all manifests unchanged.

## Next preflight on intended host

Use a trusted Linux environment with existing permission for the exact unshare command, Python 3.11+ for this standalone screening utility (actual version remains to be selected and pinned; CPython 3.12.3 remains a candidate, not a requirement established by this probe). Run as the intended operator with a new output path on the intended evidence filesystem. Example, from a clean repository checkout:

```sh
python3 -I -S -B research/freeze/precheck.py /path/to/new/host-precheck.json
```

Do not run with elevated privileges simply to make this test pass. Return the complete JSON receipt including failure. Successful screening is only LIMITed probes PASS (literal status LIMITED_PROBES_PASS), not approval to execute LAB-0. The probe's short bounded child operations test limited premises, not the runner's full watchdog or process-group cleanup. The script uses temporary files only under the receipt's parent directory; receipt exclusive-created, no overwrite. An unexpected exception or missing receipt is incomplete evidence, not success.

FZ-PRECHECK remains OPEN/BLOCKED for selected target host and non-inference hard deadline/cleanup probes, actual runtime file inventory and host watchdog, aggregate disk budget and immutable source/environment/pin feasibility. FZ-CUSTODY test source may be prepared, but complete host-specific prechecks must precede manifest materialization. FZ-MANIFEST, FZ-PIN, FZ-BOUNDARY remain pending. No actual inference regression or L2 authorization. No authority consumed.

The decision to use a 4 GiB screening floor is a conservative provisional engineering choice, not a frozen resource limit or measured storage need. Any host choice, final aggregate cap and resource policy require prospective documented review. Preserve this sandbox failure even if another host succeeds.

## External attempt and compatibility repair — revision 0.2

The owner returned Grok's reported unmodified probe attempt under CPython 3.10.22: [reported failure](freeze/grok-precheck-python310-failure.md). Exit 1, no JSON, AttributeError on hashlib.file_digest before environment probes. This is a compatibility failure, not evidence about the external namespace. Original probe required 3.11+ as documented above; the new version broadens screening to 3.10 without changing its requirements. No actual target interpreter has been selected.

Replace only sha(path)'s implementation with incremental hashlib.sha256 updates over 1 MiB blocks. Exact new Git blob 51d0ca914e25be9ca1f6c5db70611d08eb5cfa9f; SHA-256 ae9c233ecca29209065d35c82b51c6e6f5c282e3b090459a8c466576dd5ba3bb. Historical original remains at PR #44. Local Python 3.13.5 parsed the revised source with the Python 3.10 grammar and tested the extracted helper against hashlib.sha256 for empty, three-byte, and multi-block files (all matched). Not execution under 3.10.22. Full revised standalone probe, run in the same sandbox, again produced [BLOCKED receipt](freeze/sandbox-receipt-v2.json), exact Git blob f847f24fc3e0b675b94b53d08267a4fe23f4ab9f, exit 1, six passing checks and namespace EPERM. No inference, privilege changes, runner execution or authorization. Request a rerun of the revised exact source in Grok's available environment, using a fresh receipt path. All previous resource/isolation requirements and freeze obligations retained. Missing JSON remains an incomplete attempt; no fabricated external receipt.

## External revised probe result — 2026-12-09

Owner relayed Grok's completed revised probe: [reported receipt](freeze/grok-precheck-v2-reported.json). JSON reconstructed from the supplied response, not original receipt-file bytes or independently authenticated execution evidence. Process exit 1; no parent exception, no elevation, no LAB-0. Reported CPython 3.10.22, Linux 6.12.8+, x86_64, uid 0; six limited checks passed. This corroborates the Python 3.10 compatibility repair in the reported environment. Namespace child exit 1, elapsed 0.037824 s, AssertionError at line 1. Unlike the local sandbox EPERM, the child reached Python; the compact command has multiple assertions and the report does not identify which condition failed (parent namespace binding, distinct namespace/loopback-only interfaces, session/group identity). Do not infer absence of namespace capability or weaken checks. No target environment selected or qualified.

Owner proposed screening the local machine. Use the exact revised precheck.py with Python 3.10+ on an existing Linux environment as ordinary intended operator, no sudo, privilege/capability changes, or isolation workaround. On Windows, first identify an existing WSL2 distribution or Linux VM; native Windows Python is not supported by this Linux-specific probe. Run from a dedicated ordinary user-writable scratch folder on the intended filesystem, with a new receipt path. A regular user may not have CAP_SYS_ADMIN needed by the present unshare --net invocation; record failure rather than grant it. Screening only, no inference or authority consumption. A passing result does not establish full runner suitability. No installation or host change authorized by this record.

## Namespace diagnostic follow-up — 2026-12-09

[Owner-relayed diagnostic](freeze/grok-sit0-diagnostic.md) resolves the original assertion ambiguity: distinct namespace and parent/session binding passed; interface inventory was lo plus sit0, violating exact lo-only predicate. Linux fallback tunnel behavior provides a plausible explanation, not proof of no external network path. Diagnostic exit 0 is not a probe PASS. Original BLOCKED status and both executable predicates remain unchanged. Obtain read-only link/type/address/route/rule/capability evidence before considering any prospective reviewed isolation specification. No host changes, elevation, inference, or authority consumption. Local WSL installation deferred.

## Inactive fallback and process authority — 2026-12-09

[Detailed external inspection](freeze/grok-sit0-inspection.md) supports inactive sit0, no assigned addresses and no observed usable routes; rule dumps unsupported, full effective/permitted/bounding capabilities present. Evidence is a reported snapshot, not durable isolation. [Prospective isolation specification](freeze/network-isolation-proposal.md) separates topology, state and enforcement, proposes reviewed least-privilege worker and strict fallback variant. Not operative; no predicate, host or capability change authorized. Independent design review and owner decision pending. FZ-PRECHECK remains BLOCKED.

## External isolation review — 2026-12-09

[Review disposition and revised prospective contract](freeze/network-isolation-review-disposition.md) records authority as relational, non-IP channels, post-exec checks, strict topology evidence, lifecycle/custody scope, and tiered claims. Review covered proposal only, no execution. Owner decision required before operative gate changes; prefer established host/runtime rather than custom sandbox. Both existing predicates unchanged. FZ-PRECHECK BLOCKED.

## T2 direction accepted — 2026-12-09

Owner approved T2 direction. [Hosted execution feasibility design](freeze/hosted-execution-design.md) prioritizes standard Ubuntu hosted VM plus restricted Docker worker over custom namespace launcher. No workflow dispatched or host qualified; all original blockers, exact pins and resource limits retained. FZ-PRECHECK remains BLOCKED pending actual reviewed host screening.

## Hosted screening source prepared

[HOST-0 record](freeze/hosted/HOST_0.md) documents exact source, manual workflow, 27 local synthetic/static assertions, and independent review obligation. No actual hosted screening or LAB-0. FZ-PRECHECK remains BLOCKED.
