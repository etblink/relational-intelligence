**ACCEPT_SCOPED** as a review boundary. **NOT_READY** on the guest. **BLOCKED** for execution. `PREVIEW_SOURCE_READY` is false, and `launch()` raises before any preview. That stop was not bypassed.

The P0-R1 predicates close the original substitution and delegation holes at the source level. They do not need another verification subsystem. What remains is an owner trust decision, one real extraction comparison, and ordinary external adjudication.

Reviewed head `5543637850c58d45d1ff796588f7c5a1066f3a10` (2026-12-12). Consolidation record `71e0881320a6ea6b1cfac476218164d334e43dd5`, blob `9c0f21b172d9a72ab8cf62997150169f9666dba7`. Prior executable pin `72e651e9662bb674289e31a359c042ad1842f079`. This sandbox: CPython 3.10.22, not the guest’s 3.12.3. No guest command, no runc, no package install, no repository change.

## What was checked

Source read: `layer_correspondence.py` `fb6fbbec…`, `preview_startup.py` `9c4a16b3…`, `preview_evidence.py` `2d21f291…`, `launch_worker_preview.py` `5cb01baf…`, plus the joint disposition, guest inventory, archive note, and runtime-binding checkpoint. Unchanged beneath them: the package lock, `prepare_worker_bundle.py`, `prepare_worker_inside.sh`, and `rootfs_inventory.py`.

`python3 -m unittest discover` in `research/freeze/host0`: **102 tests, OK**. That includes the substitution, post-mutation, delegation, transaction, custody, and disabled-launch tests. It is not the CI’s targeted 32/55/61/65 counts, and it is not an end-to-end guest run.

A separate inert tree with hardlinks `a/b` and `z` matched `compare_layer`. Rewriting `a/b` while restoring its timestamp raised `LayerMismatch` at `'a/b'`. Calling `launch()` returned `P0-R1 source preparation incomplete: guest preview unauthorized`.

CI, taken from the committed logs, not re-executed: layer tests `48948562681`; startup `48949267356` (55); systemd grammar `48952111144` (61); archive `48952556727` green after red `48952485844` (trailing xz bytes, predicate not relaxed); composition `48952921324` (65) after red `48952872632` (fixture still used an unauthenticated interpreter hash); pinned layer replay `48953473566`, reference `dca88efab951b5c66305c96089826465fc03758872411a55ef2131e1dd5dd64f`, 3,443 entries, two calls on the same bytes, **no extraction**. Those greens are not guest enforcement.

On this 3.10, `python3 -I -S -B script.py` does not put the script directory on `sys.path`. The guest’s 3.12 observation reports `safe_path=True` under the same flags. Sibling imports therefore do not happen until some reviewed code inserts the staged directory after the checks.

## J01–J09

| ID | Disposition |
|---|---|
| J01 Layer correspondence | **Source-resolved. Live extraction outstanding.** `compare_layer` builds the reference from the tar, including bytes, mode, owner, symlink text, hardlink identity, and second-resolution mtime. Only the synthetic root’s mtime is ignored, and the root must be `0755` `0:0`. The caller’s inventory digest is an additional pin, not a substitute. The old attack — replace the tree and supply its new digest — now fails `LayerMismatch` before that pin is consulted. Run `48953473566` replayed the reference only. It did not extract. |
| J02 Preservation | **Source-resolved for the stated counterexample. Not a continuous-immutability claim.** After an armed run, `record_post_measurement` remeasures and requires the whole input record to match. A mutated tree is `FAIL`. An unreadable remeasure is `INDETERMINATE`. Either blocks `preview-passed`. A change that is undone before the second snapshot still passes. That residual is the trusted quiescent operator, and it is acceptable under T2. |
| J03 Startup | **Predicates exist and are tested. Not on the process that would launch.** `verify_flags` demands `isolated`, `ignore_environment`, `no_user_site`, `no_site`, and `dont_write_bytecode`. `launch()` never calls it. Under `-I`, the seven-file directory is also not importable until a bootstrap inserts it. Do not build a resolver for this. The failure mode left is: the stop is lifted, `ExecStart` forgets `-I`, and the other unit properties still match. |
| J04 Unit | **Source-resolved against the guest’s systemd 255 names. The prospective unit has not been observed.** Raw readback requires `DelegateControllers` exactly `cpu memory pids`, `DelegateSubgroup=observer`, `User=root`, `LimitCORE=0`, the two ancestor `ReadOnlyPaths`, and 120s/15s. Containerd’s wider set is rejected by test. `infinity` does not parse. This is configured-property coherence, not kernel enforcement. |
| J05 Custody | **Source-resolved as a self-report. Acceptance stays external.** `assess_internal` always sets `external_state` to `INDETERMINATE`. Nonzero exit is `FAIL`; a missing command status is `INDETERMINATE`. `verify_custody_record` binds a file set; it does not certify its issuer. No further custody format is useful. |
| J06 Base trust | **Not a code defect. Owner decision still open.** Historical snapshot `20261210T200000Z` authenticated three indexes, seven payloads, and interpreter member `6aadb2fd…`, matching the owner-relayed hash. The layer chain was replayed from Docker Hub. Neither step is a Canonical signature over that digest. |
| J07 Runtime defaults | **Reviewed limitation. No repair under T2.** Pinned runc still appends its default device rules, including wildcard `mknod` and `tun`, and still does not fill in omitted masked paths or seccomp. The preview capability set still lacks `CAP_MKNOD`, `CAP_NET_ADMIN`, and `CAP_SYS_ADMIN`. Adding seccomp or those capabilities would be a new threat model, not preparation evidence. |
| J08 APT | **External comparator is in source. Production apt output is not.** `verify_transaction` accepts only `Inst … local-deb [amd64\|all]` and rejects removals. If the base apt prints a different origin, acceptance stays `INDETERMINATE`. Do not widen the grammar before a captured line exists. Read-only apt behavior inside the real rootfs remains untested. |
| J09 Lifecycle | **Synthetic cleanup still holds. Live terminal state is external.** The statvfs check was already not a defect. `KillMode=control-group` is unchanged. The outer 120s limit still does not guarantee a receipt. |

The ancestry note in the joint disposition is accepted: M is the merge-base of S, 18 ahead and 0 behind. The earlier “not an ancestor” statement was wrong.

## Do not add

A dependency resolver, a second unit parser, a publisher-signature client, a seccomp profile, or another receipt schema. T2 already trusts the operator, the supervisor, the kernel, and the initial Ubuntu userland. `BUILD`’s full runtime inventory belongs to later freeze work, not to this preview.

The proportionate pre-start check is: the seven staged files and no bytecode; `/usr/bin/python3.12` equals `6aadb2fd…`; `python3.12 -I -S -B` shows the five flags and the reported `sys.path`; `/usr/lib/python312.zip` is absent; `dpkg -V` on the seven named packages is recorded. `ldd` of the interpreter is already observed. `_hashlib`’s later link to `libssl` is inside the trusted OS boundary. Hashing a `find` listing is optional evidence, not a new program.

`ExecStart` text is unnecessary once `launch()` checks `sys.flags`. The raw `systemctl` capture is the lifecycle record. After the attempt, a different process reruns `verify_transaction` and `verify_systemd_readback` on those files and records that the unit is gone. `preview-passed` is not that adjudication.

## One indispensable edit, and only before the stop is lifted

Before `PREVIEW_SOURCE_READY` may become true, `launch()` must call `preview_startup.verify_flags(sys.flags)` and refuse otherwise. That is the concrete non-isolated-interpreter false pass. It is not needed for extraction or for the trust decision. No other source change is justified now.

## Base-image decision, not made

The pinned manifest `b7521181…`, config `c847a562…`, compressed layer `245c91b0…`, and diff ID `2dbe8c98…` are an adequate **proposal** for the initial rootfs anchor inside the trusted-host model. The pin is the anchor; the mutable Ubuntu tag is not. A separate publisher signature is not scientifically required for this preview, because a registry substitution that changes bytes would miss the pin, and the host operator is already inside the trust boundary.

Residual, which has to stay in the owner’s record: nobody has checked a Canonical signature over that digest; the Docker Hub operator and the historical pull are trusted; the reference hash is not an extracted tree. If the owner rejects that residual, the preview stays blocked. This review does not accept or reject it.

## Finite path

1. Owner writes the base-trust decision. No code.
2. Extract the pinned layer once with a non-following, owner-preserving tar into a root directory mode `0755`. Run `compare_layer`. Require reference `dca88efa…`. Record the observed inventory hash separately; root mtime may differ, any other inode may not. This is not a preview and does not start a unit.
3. Stage exactly the seven `SOURCE_NAMES` files. Record interpreter hash, isolated `sys.path`, absent zip, and `dpkg -V`. Use the existing startup functions. Do not write a resolver.
4. Review the unit text against `verify_systemd_readback` (`User=root`, exact controllers, `observer`, core limit 0, the two `ReadOnlyPaths`, 120s/15s, `Type=exec`, `KillMode=control-group`). Do not install or start it.
5. Only then add the `verify_flags` call, review that diff, and have the owner authorize one attempt. Only that commit may set `PREVIEW_SOURCE_READY`.
6. Run one attempt. External adjudication uses the saved stdout, the transaction comparator, the systemd capture, and a separate observation that the unit and cgroup are gone. A missing receipt is indeterminate.
7. Worker configuration is a new authorization. It includes the 27 maintainer scripts and must not gain `CAP_MKNOD` or `CAP_NET_ADMIN`.
8. HOST-1 remains blocked on the unprivileged worker, the live lo-only observation, and an explicit reconciliation with `lab0/runner.py`. A successful preview is not that evidence.

No scientific qualification follows from this reassessment.