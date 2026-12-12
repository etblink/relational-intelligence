# HOST-0 final bounded diff review

Dec 12, 2026 · @Evan Kotler

## Scoped disposition

**No source defect remains that blocks separately authorized guest staging.** Five of the six areas you named hold at `8e1b828`. The sixth, the external procedure, needs the clarifications below. Execution is still blocked, for reasons that sit outside source development. The preview stop (`PREVIEW_SOURCE_READY=False`) was not touched.

| Readiness | Verdict | Basis |
| --- | --- | --- |
| Source, for staging | ACCEPT\_SCOPED\_SOURCE | The new bootstrap, the extraction-independent layer pin, same-attempt preservation, mutation classes and controller check all reproduced. No indispensable source repair remains. |
| Guest | NOT\_EVALUATED | Nothing observed on the guest. Owner base-image trust decision (J06) is outstanding and is not mine to make. |
| Execution | BLOCKED | Stop intact. Needs the enabling revision, live observations, one replay of `launch()` past the stop against fakes, and one-attempt owner authority. |

Six items remain: five procedure clarifications (P1 to P5) and one test (E1) to run when the enabling revision is reviewed. The defects section lists each with the failure it prevents. None needs a new verification subsystem.

## Revisions and evidence inspected

I reviewed the exact range from `5543637850c58d45d1ff796588f7c5a1066f3a10` to `8e1b8286e100e709360e172f9b0cbe4e784b0eb7` (12 commits, `5543637` is an ancestor) plus the checkpoint commit `769cde22dbca15cbee8561cc77a7d29c848eaea0`, which sits on top of `8e1b828` and adds only the checkpoint record (37 lines).

| Item | What I checked | Result |
| --- | --- | --- |
| Executable diff | `git diff --stat` over the range | Two source files changed (`launch_worker_preview.py`, `preview_startup.py`), plus the new unit template, three test files and one CI line. `layer_correspondence.py`, `preview_evidence.py`, `prepare_worker_bundle.py`, `rootfs_inventory.py`, `prepare_worker_inside.sh` and the package lock show 0 diff lines. |
| Blob identities | `git hash-object` on my extracted tree against the checkpoint table | All seven table rows match, plus the unchanged files. |
| Full suite | `python3.12 -B -m unittest discover -v` | 109 run, 108 pass, 1 environmental error (see verification section). |
| CI run 48957345776 | Run page opened | Workflow `ri-host0-source-tests.yml`, head `8e1b828`, conclusion success, job "source-only" 6 s. The page shows no test count, so 109/109 rests on the checkpoint. |
| Other runs in the checkpoint table | 48956948518, 48957088760, 48957299784 (red) | Not opened. The red run is preserved in the checkpoint and I treat it as reported. |
| Records read | Final repair checkpoint, external procedure, joint reassessment, `preview-unit.service.in`, full source and test diffs | Read. I did not re-read the two earlier reviewer reports or issue #32. |

Paths in the controls below are my own sandbox paths, not guest paths.

## Regression review of the six areas

Areas 1 to 5 are resolved at source level. Area 6 is sufficient with the clarifications in the defects section. Live observations are named where they remain.

### 1. Isolated bootstrap retaining -I -S -B: resolved

I ran the real `preview_startup.py` as a script, using the argv from `preview-unit.service.in` itself (paths relocated, task id substituted), under `-I -S -B`. Well-formed records reached `launch()` and were refused with the stop message. Thirty-one bootstrap runs matched expectation:

- **Flags.** `-E -s -S -B`, `-I -B` and `-I -S` were each refused by `verify_flags` (isolated, no\_site, dont\_write\_bytecode).
- **Source set.** A planted `json.py`, a `__pycache__`, an extra file, one appended byte, a group-writable, hardlinked or symlinked source file, and a world-writable control directory were each refused before any project module was imported. The shadow module never ran.
- **Environment.** A hostile `PYTHONPATH` and `PYTHONSTARTUP` holding shadow `json`, `hashlib`, `argparse` and `pathlib` were ignored under `-I`.
- **Loaded set.** After the bootstrap, the local modules are exactly the six `.py` files of the seven-file set. There are 70 stdlib modules and four native extensions (`_bz2`, `_hashlib`, `_json`, `_lzma`). `sys.path` is the three stdlib entries with the verified directory appended.

My earlier suggestion (`-E -s -S -B`) is withdrawn. Keeping `-I` and appending the verified directory is stronger, and `-E -s -S -B` is now refused by design. Residual: the importer re-reads source after it was hashed. That is the quiescent-trusted-operator assumption the procedure already states.

### 2. Deterministic layer pin and same-attempt preservation: resolved

The pin is now `sha256(reference_bytes(reference_rows(layer)))`, a property of the verified tarball alone. It was identical across two fixture stages whose gzip headers differ.

- Two honest GNU tar extractions made 1.2 s apart were both accepted under one pin, with different raw observed digests (root mtime).
- The operator can no longer re-measure after tampering. All nine substitution variants were refused: replaced `cmp` with setuid file and chown, content, mode, file mtime, extra directory, missing file, symlink retarget, hardlink pair, xattr.
- Supplying the observed digest as the pin, the old habit, is refused with "layer reference differs from reviewed pin".
- A Python `tarfile` extraction of the same layer is refused at the `bin` symlink mtime. The extraction method therefore matters, and the procedure now names GNU tar.
- Raw pre/post equality still includes root mtime. Touching only the root directory mtime between the two measurements gives FAIL.

Residual: I could not reproduce `dca88efa…` or the 3,443 entries from the real layer, because the registry is not reachable from this session. That replay and the real extraction remain stages 2 and 3 of the path.

### 3. Classification of definite mutations: resolved

I drove `verify_inputs` and `record_post_measurement` on real fixture trees with the real comparator, no runc.

| Mutation after the run | preservation | Would `preview_passed`? |
| --- | --- | --- |
| none | PASS (12 before/after snapshot files retained) | yes |
| rootfs file added, content changed, dpkg status changed | FAIL | no |
| plan `changes.tsv`, `config.json`, a package, the lock, the runc binary, the entrypoint | FAIL | no |
| root directory mtime only | FAIL | no |
| base layer truncated | FAIL (identity mismatch) | no |
| base layer removed (unreadable) | INDETERMINATE | no |

In the previous revision the plan, config, package and dpkg-status cases were INDETERMINATE. That negative finding is closed. My expectation for the truncated layer was INDETERMINATE and was wrong, since a hash mismatch is a definite difference. The observed FAIL is the correct class.

### 4. Available versus enabled controllers: resolved at source, live observation owed

I ran `_enable` against a simulated kernel (regular files, no real cgroup). It writes `+cpu +memory +pids` once and requires the readback to equal exactly that set. It refuses before any write when an extra controller such as `io` is already enabled, when a required controller is unavailable, or when the parent holds processes. Extra available controllers are accepted. The repo's two new tests cover two of these cases with mocks, and mine cover eight.

Not observed: whether systemd 255.4 leaves the unit's `cgroup.subtree_control` empty or exactly the three controllers under `Delegate=cpu memory pids` with `DelegateSubgroup=observer`. Any other state refuses closed, and under the one-attempt policy that consumes the attempt.

### 5. Noncircular authorization and unit binding: resolved, with external obligations

The unit text holds the digest file's path and the task id, never a digest. The digest file holds the hash of `authorization.json`. The authorization holds the hash of the unit text, the source manifest, the runtime inventory, the base trust record and the three pins. There is no cycle, and a regex found no 64-hex value in the unit text.

The property set derived from the template passes `verify_systemd_readback`. I synthesized that set from the template text, so it is not systemd output. The receipt now embeds the startup context, which links it to one attempt.

By design the process neither reads nor hashes the unit file (two different `unit_sha256` values both reached the stop). It also does not consume the authorization (the same records reached the stop twice). The unit bytes and the single attempt are the observer's to bind, as the procedure says.

### 6. External preparation and adjudication procedure: sufficient with five clarifications

Each of the five evidence families has an external step, nothing relies on the supervisor's self-report, unknown is INDETERMINATE and a known mismatch is FAIL. It adds no schema and no resolver. The gaps are wording and ordering, not mechanisms.

## Independent verification results and limits

These are my own runs on my own copy of the source. Raw logs and scripts are in the controls archive.

| Check | Command | Result |
| --- | --- | --- |
| Full source suite | `python3.12 -B -m unittest discover -v` in `research/freeze/host0` | 109 run, 108 pass, 1 error: `test_host_process_observer` `test_collects_two_matching_samples_from_live_task` ("expected one cgroup v2 membership"). It is the same error as in my previous review, caused by this sandbox's cgroup layout. The checkpoint reports it passing on the GitHub runner, which does not erase this. |
| Predicate controls | `controls_final.py` | 72 of 73 expectations matched. The one mismatch is my wrong expectation for the truncated layer (see the mutation table), and the observed behavior is the better one. |
| Real bootstrap controls | `controls_bootstrap.py` | 31 of 31 matched. |

**Environment.** Ubuntu 24.04.5, kernel 6.18.44, root, GNU tar 1.35. `/usr/bin/python3.12` is 3.12.3-1ubuntu0.18 with sha256 `6aadb2fd…`, identical to the hash the owner relayed for the guest, and its `-I -S -B` `sys.path` is identical. So the guest's interpreter pins were exercised unmodified, though on this sandbox and not the guest.

**Not the guest.** Several packages differ from the guest's list: libc6 2.39-0ubuntu8.12 (guest .13), libexpat1 2.6.1-2ubuntu0.8 (guest .9), systemd 255.4-1ubuntu8.19 (guest .18), and zlib here is a zlib-ng build under `/usr/local`.

**What these controls do not show.**

- They are isolated predicates and a real bootstrap run to the stop. They are not an end-to-end replay of `launch()`, because enabling that would bypass the stop. No test or control anywhere runs `launch()` past the stop, even against fakes.
- No runc, container, real cgroup, service or guest state was touched. A placeholder file stands in for runc so that it can be hashed; it is never executed.
- The fixture layer is synthetic (about 20 entries), not the real 3,443-entry layer.
- The unit-template check uses properties I derived from the template, not `systemctl show` output.
- I did not open runs 48956948518, 48957088760 or 48957299784, and I did not download or rehash the CI artifacts.

## Remaining defects that block guest staging

**None.** I found no counterexample in source or procedure that stops separately authorized staging. Six items remain, five of them text and one a test, each tied to a failure I could name. P1 and P5 belong inside the staging stage itself. The rest gate the single preview attempt.

| ID | Item | Failure it prevents | Needed before |
| --- | --- | --- | --- |
| P1 | Write the literal extraction command and the `tar --version` into the staging record. My control used `tar --numeric-owner -xpf base-layer.tar.gz -C <fresh empty 0755 root directory>` with GNU tar 1.35 as root. | Python `tarfile` already fails at the symlink mtime. A different option set could produce a tree the comparator rejects. A refusal here costs the staging step only, since extraction and comparison happen before any attempt. | Staging |
| P2 | Generate `config.json` and `ri-plan` with the copy of `prepare_worker_bundle.py` staged at its final path. | The config embeds the absolute path of the directory that generated it (the `/run/ri-prepare.sh` bind source). A config generated from a checkout fails `verify_inputs` at "before", which under the one-attempt policy consumes the attempt. | The attempt |
| P3 | Add three observer captures: `systemctl cat` (or the fragment file hash) against `unit_sha256` at start; polling or journal capture through to terminal state; the raw `cgroup.controllers` and `cgroup.subtree_control` of `system.slice`, the unit and the task group. | The process never hashes the unit, so drift between the observer's check and the start goes unseen. An inactive unit can be unloaded, losing its terminal status. Controller state would otherwise rest on the supervisor's own report. | The attempt |
| P4 | Exercise the three hand-written records (source manifest, authorization v2, digest file) once against the disabled source before the attempt. Off-guest is enough. Running the disabled source on the guest is the owner's call. | No tool produces these records and the formats live only in code. Under the one-attempt policy, a malformed record spends the owner's authorization. My `controls_bootstrap.py` builds all three in about 25 lines and may be reused. | The attempt |
| P5 | In the off-guest reference replay, also print the reference rows for `proc`, `dev` and `run`. | The OCI config mounts at `/proc`, `/dev` and `/run`. If the real layer lacked one, runc would be expected to create the mount point inside the rootfs, and the post-run comparison would report an extra directory. The preview could then never PASS. | Staging |
| E1 | When the enabling revision is reviewed, run `launch()` once past the stop against a fake runc, a synthetic cgroup directory and fixture trees. Patch the flag in the test only. Cover success, runc nonzero exit, interruption and post-run mutation. | About 110 lines of root sequencing code have never run as a whole, even against fakes. Without this test their first execution is on the guest. No production code changes. | The attempt, not staging |

**Live observations, not defects.** These can only be seen on the guest or the real layer: the unit's controller state under `Delegate=cpu memory pids`; the spelling of `systemctl show` output; the staging mount identity; the 3,443-entry reference; runc's mount behavior; total runtime against the 120 s limit; and real APT output for the 32-package transaction. The owner's J06 base-image decision is also open.

**Do not add.** In-process unit hashing, an in-process attempt ledger, new record schemas, a dependency resolver, a seccomp profile for the preview, or a package-by-package archive proof. Each would duplicate an external step or answer a threat T2 excludes.

## Negative findings preserved

- **Closed since `5543637`.** The `-I -S -B` import failure; the extraction-dependent pin; INDETERMINATE for definite plan, config, package and dpkg-status changes; the receipt lacking authorization, source and unit identity; the missing unit text and controller exactness.
- **Still true.** No test or control runs `launch()` past the stop. The bootstrap does not read the unit or consume the authorization, by design. I did not reproduce the real layer reference. The guest was not observed.
- **Dead helpers remain.** `verify_runtime_record` (with its seven-package `GUEST_PACKAGES`), `verify_runtime_startup`, `bind_startup_records` and `verify_startup_context` stay in `preview_startup.py` but the bootstrap does not call them. The seven-package list is not a closure. In this sandbox the bootstrap maps `libcrypto`, `libbz2` and `liblzma`, none of which are in that list. A later reader should not treat it as one, and the procedure already says so.
- **Controls I got wrong.** A harness artifact first made the repeat-extraction control fail. I had passed stage A's config pin to stage B. I fixed my script and the code was right. The truncated-layer expectation was mine and was wrong. Both are recorded here and in the archive logs.
- **Environment limit.** The 108 of 109 result is a sandbox limit on the observer test, not a code finding. It is also not erased by the CI run's success.
- **Reported, not observed by me.** The 109/109 count, the red run 48957299784 and its fix, and the artifacts' hashes come from the checkpoint. I read the success page for run 48957345776 only.
- **Not mine to settle.** J06, the owner's base-image trust decision, and the one-attempt authority.

## Defensible stopping condition for source development

**Stop source development at `8e1b828`, with P1 to P5 written into the procedure as text.** Every joint finding now has either a source-level resolution or a named external or live owner. The code gives no remaining reason to keep editing it before staging.

Reopen source work only for one of three evidence-driven reasons:

1. The real layer fails `compare_layer` after a correct GNU tar extraction, or the replayed reference differs from `dca88efa…`.
2. A live observation contradicts an assumption the code encodes: controller state, property spelling, mount identity, or runc touching the rootfs.
3. The enabling revision's diff, or the E1 replay, turns up a defect.

The ordered path, with what must hold before each step:

1. **Owner decision J06 on the base-image trust anchor.** It must exist as a written record before staging. In my assessment the pinned digest chain is adequate initial data under T2 and a publisher signature is not scientifically necessary. The decision is the owner's.
2. **Off-guest reference replay (P5).** From the pinned layer, reproduce `dca88efa…` and 3,443 entries independently of CI. Needs no guest.
3. **Separately authorized staging (P1).** A fresh root-owned tree, GNU tar extraction, `compare_layer` with zero differences. Config and plan are generated from the staged source (P2). Nothing from the layer is executed. A mismatch stops here and consumes no attempt.
4. **Observer pre-start verification (P3, P4).** Source set, interpreter, runtime inventory, unit bytes and the three records. All of it is done by the observer before Python starts.
5. **Reviewed enabling revision (E1).** A one-line flip of the stop, re-pinned through the source manifest, with the one replay of `launch()` against fakes.
6. **Owner authority for one attempt, the preview, external adjudication, stop.** The observer records PASS, FAIL or INDETERMINATE per predicate, and the supervisor never awards an external PASS.

Configuration, the worker adapter, LAB-0 reconciliation and HOST-1 screening may be deferred until step 6 is adjudicated, and none of them is needed for steps 1 to 6. A preview PASS is not scientific qualification, and CI success is not guest enforcement. Attention can return to acquisition, transfer and selective revision of relational knowledge once step 6 is adjudicated.

## Assumptions, unperformed checks and sources

**Assumptions.** The guest facts (interpreter hash, `sys.path`, systemd 255.4-1ubuntu8.18) are the owner's relayed screenshots, not attested by me. T2 holds: the operator, host and kernel are trusted, and the operator is quiescent between the observer's checks and the start. The one-attempt policy is the Project Lead's, and I did not argue for changing it.

**Unperformed.**

- Any guest observation, any staging, extraction or comparison on the real layer.
- Reproducing the real layer reference. The registry is not reachable from this session (connection refused by the proxy), and I did not probe further.
- An end-to-end `launch()` replay. It would require enabling the flag, which I did not do.
- Opening CI runs 48956948518, 48957088760 and 48957299784, or downloading CI artifacts.
- The observer's live-child test in a unified cgroup v2 environment.
- Review of the configure phase, the worker adapter, LAB-0 and HOST-1.
- Issue #32, and the two earlier reviewer reports in the repository.

**Deliverables outside this doc.** The controls archive (`controls_final.py`, `controls_bootstrap.py`, the earlier fixture, and raw logs) is attached in chat. Run them only on a disposable sandbox: they use fixed `/root/ri_ctl` paths and delete their own work directories.

**Sources.** Repository files were read from a local clone at the stated commits, not through the web.

- [Exact diff, `5543637` to `8e1b828`](https://github.com/etblink/relational-intelligence/compare/5543637850c58d45d1ff796588f7c5a1066f3a10...8e1b8286e100e709360e172f9b0cbe4e784b0eb7)
- [Final repair checkpoint at `769cde2`](https://github.com/etblink/relational-intelligence/blob/769cde22dbca15cbee8561cc77a7d29c848eaea0/research/freeze/host0/P0_R1_FINAL_REPAIR_CHECKPOINT.md)
- [External preparation procedure at `8e1b828`](https://github.com/etblink/relational-intelligence/blob/8e1b8286e100e709360e172f9b0cbe4e784b0eb7/research/freeze/host0/P0_R1_EXTERNAL_PROCEDURE.md)
- [Unit template at `8e1b828`](https://github.com/etblink/relational-intelligence/blob/8e1b8286e100e709360e172f9b0cbe4e784b0eb7/research/freeze/host0/preview-unit.service.in)
- [Joint reassessment at `8e1b828`](https://github.com/etblink/relational-intelligence/blob/8e1b8286e100e709360e172f9b0cbe4e784b0eb7/research/freeze/host0/P0_R1_JOINT_REASSESSMENT.md)
- [CI run 48957345776](https://github.com/etblink/relational-intelligence/actions/runs/48957345776), the only run page I opened
