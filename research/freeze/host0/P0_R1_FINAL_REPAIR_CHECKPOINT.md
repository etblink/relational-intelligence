# P0-R1 — final bounded source/procedure repair checkpoint

2026-12-12 Pacific. **FULL_HOST0_SOURCE_SUITE_GREEN / FOCUSED_DIFF_REVIEW_PENDING / PREVIEW_DISABLED / FZ-PRECHECK_BLOCKED.** Owner directed Project Lead to proceed with the bounded revision. No guest operations or execution authorized, no source qualification. Baseline reviewed by Claude and Grok 5543637850c58d45d1ff796588f7c5a1066f3a10; [joint disposition](P0_R1_JOINT_REASSESSMENT.md). Exact final source [8e1b8286e100e709360e172f9b0cbe4e784b0eb7](https://github.com/etblink/relational-intelligence/commit/8e1b8286e100e709360e172f9b0cbe4e784b0eb7), main f2345cab9bf73d3da8bc57a0e703161693b917a3 unchanged.

| Source or procedure | Git blob |
|---|---|
| preview_startup.py | 2993a7c94459c2f041c7b6b4b89d03d2bc49a13d |
| launch_worker_preview.py | 76b185f05607226d6898aaed3ecbd2b8dc9c631c |
| test_preview_evidence.py | 10b98a6218eb553365eaaf319a89cf8030d4a3f3 |
| test_layer_correspondence.py | 158a31c240459cd669289baa47ca6f4043b55261 |
| test_launch_worker_preview.py | 8d3b2b4c4526ad56b7a3bf9055e08c9b425dcfae |
| preview-unit.service.in | 17fe37dffb7336c6428bdb5dd2cd6ed96cc59240 |
| P0_R1_EXTERNAL_PROCEDURE.md | a614eefe165fbe69b90469069d3bddd26931f8cc |

## What changed

- Existing preview_startup module is the isolated bootstrap. Exact source manifest/file-set and source/interpreter identities checked before adding only the verified directory at the end of sys.path. Retain -I -S -B, exact guest Python path/version/hash, absent ZIP; launcher checks flags and requires startup context after false guard. Actual copied source imports under isolated interpreter and then refuses in the test. Shadow json.py rejected before source admission. This exercises real isolated imports, not the full guest-bound bootstrap path. Pre-start independent authentication remains external. Direct legacy launcher CLI replaced with refusal; draft unit references bootstrap.
- Authorization v2 replaces extraction-dependent rootfs_sha256 with layer_reference_sha256; semantic reference pin checked independently of raw extraction-time root mtime. Same-attempt raw observed inventories still compared including root mtime. Old records retained, not retroactively reinterpreted. Actual pinned base reference replay remains 3,443 entries and dca88efab951b5c66305c96089826465fc03758872411a55ef2131e1dd5dd64f; no actual extraction performed in this revision.
- Reorder snapshot measurements ahead of semantic plan/locked-package validation; known post-measured difference classified FAIL even if subsequent validation errors, unavailable observation still INDETERMINATE. Explicit known lock, runc and entrypoint identity mismatches fail. Actual local-file mutation fixtures cover package, plan and config using real inventory reads with mocked planner/layer/privilege predicates; not end-to-end H7 or a real runc launch.
- Exact configured delegation and actual subtree-control readback retained. Distinguish available controllers (superset may be present) from already enabled and final enabled controllers (must exclude extras and equal cpu/memory/pids after enable). Synthetic mocked kernel file readback, no real cgroup writes.
- Noninstalled [unit template](preview-unit.service.in) and [bounded external procedure](P0_R1_EXTERNAL_PROCEDURE.md) define the review path. Avoid authorization/unit circular hash by fixed authority-digest file path (authority binds exact materialized unit, independent observer binds digest file). Exact digest record format, task/boot/stage/source/time pins and startup context in receipt. Pre-arm validity check. Independent observer/adjudicator remains indispensable, no inferred external acceptance. Trusted root supervisor capability scope requires review; no new cap grants or change to OCI worker cap policy. Exact unit bytes and paths materialized only after review and separately authorized staging.
- Bounded actual used-file/runtime inventory and existing external custody checks, no resolver or new receipt schema. Existing historical draft helpers not silently promoted to authoritative runtime closure or required parallel format. No package lock, actual base reference comparator, preparation worker script, LAB-0 or operative precheck changes.

## Verification record

| Run | Exact head | Result |
|---|---|---|
| [48956948518](https://github.com/etblink/relational-intelligence/actions/runs/48956948518) | 79dc7fdb7956e6830db63bbb69b5be327707b165 | 69/69 targeted |
| [48957088760](https://github.com/etblink/relational-intelligence/actions/runs/48957088760) | f338b0441e9f20b403cc7847390ee4687ee360f8 | 71/71 targeted |
| [48957299784](https://github.com/etblink/relational-intelligence/actions/runs/48957299784) | ede24cc804a748b98e34bdde8da5400f4d58eebb | RED, 109 run, 1 error: overescaped LF in digest regex rejected the valid digest fixture |
| [48957345776](https://github.com/etblink/relational-intelligence/actions/runs/48957345776) | 8e1b8286e100e709360e172f9b0cbe4e784b0eb7 | **109/109 full discovery suite**, job 150578323598 |

Final run includes the same-UID inert host process observer tests that errored in Claude's hybrid cgroup environment; success in this runner does not erase Claude's environment limit. Seven additional methods relative to reviewers' reported 102-method suite. Actual regression fixture import, pin, partial/real file mutation, controller and digest checks all green. No production guest, full actual bootstrap, end-to-end fake-runc H7 replay, OCI task, or external receipt adjudication. Exact final test command python3 -B -m unittest discover -v. Prior red preserved; final fix checks exact 65 bytes (64 lowercase hex and LF), not acceptance relaxation. Artifact 16609536378, provider SHA256 99f7b462c228aa978c1b6f674740a60a00ab169eead19362b2e53dd83746959b, 3995 bytes, expires 2027-03-12T09:22:55Z. Red artifact 16609831685, provider SHA256 44bfc7b6cac37aafbe0dedec838630f5eceb1e39908d0c21c0ad994068bd66a6, 4258 bytes, expires 2027-03-12T09:22:23Z. Earlier green artifacts 16609596463 (ec9dafb2324b8c0d393993d190056f4c72ff94aca13579e676a0b9116bdc6d48), 16609276323 (d232fa60f3988ff478db4ba47566e24cdba2ab143ae17ab118df79c12936abc3). Provider metadata and decoded logs verified; bytes not independently downloaded/rehashed.

## Stop condition

Request focused separate-context diff review at exact final head, not another broad architecture audit. Source/procedure boundary implemented; actual guest staging, concrete unit materialization, runtime inventory, independent observer and terminal evidence, explicit owner base-image trust record and one-attempt authority remain prerequisites. The owner's general delegation is source-continuation authority; do not infer explicit J06 acceptance or operational authority. No preview ready flag change. No LAB-0, configuration, HOST-1 or qualification. Science remains the acquisition, transfer and selective revision of relational knowledge.
