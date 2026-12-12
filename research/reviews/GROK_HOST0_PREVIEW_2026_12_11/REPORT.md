**REVISE_REQUIRED** for the read-only preparation preview. A `preview-passed` receipt would not authenticate the base filesystem, would not enforce two launch controls the review record claims, and would not be independent evidence. No preview, configuration, HOST-1, or LAB-0 authorization follows.

Reviewer: Grok, xAI, Grok Build (April 2026). Date: 2026-12-11 (America/Los_Angeles). This sandbox only. No guest, no runc, no OCI launch, no package configuration, no repository change. Draft PR #51 was not used as local evidence.

## Pins actually inspected

| Role | Revision |
|---|---|
| Canonical baseline M | `f2345cab9bf73d3da8bc57a0e703161693b917a3` |
| Local executable S | `72e651e9662bb674289e31a359c042ad1842f079` |
| Route reconciliation | `24fb0013c605d242efe3d731270b7828c88a7c26` |

M is not an ancestor of S. `lab0/runner.py` is the same blob at both: `40b77e0b843f10fddfc8d0b2cf8fe6164ad9a1ad`.

Git blobs at S, confirmed with `git rev-parse`:

| File | Git blob | Content SHA-256 |
|---|---|---|
| `prepare_worker_bundle.py` | `72968751590d252d077fa016268f1bd4219f3bcc` | `4fc2c01abfa65e59412c938e61151684a57b33f8a1b11bc7387c46329a487ef0` |
| `prepare_worker_inside.sh` | `e7f6de51a2ef5539c97d1a1e93a7d33a758ad7bd` | `7abb1801f45a8aa1fa3b5429da0c119f47e31026febd790e80b516f1a8792bd9` |
| `rootfs_inventory.py` | `00084c14e3d6f12885f79d4ec331befd8d2ca929` | `99714a0a65c8a28cc84f5982fb077b1dcc2e024a4e44700b1f92ff2a60936e00` |
| `launch_worker_preview.py` | `ce699ae1e51e23c1bd0a88e708e87f4d3f64e0de` | `b00a1ce29fcb0e6fb68fef0020b05e3ee3bd147e21431baf0bd1ef096fd11151` |
| `test_launch_worker_preview.py` | `4b31260fe5adccd3b03f22edcaa637353809edc7` | — |
| `test_prepare_worker_bundle.py` | `1742da443ac0dff613b692c463310331cd50f3b6` | — |
| `test_rootfs_inventory.py` | `0b52097d7e32cd4ae6b22e7f53bb275cd3971701` | — |
| `worker-packages.lock.json` | `faed5e2fad35d2b188278b1c61beddeef4119234` | `d6208f824a6a31decdf34b10b994ed4f3816bb3993ad06da00a36af551214c11` |
| `worker_probe.py` | `4f2a13258b0a7f2cf95cff5fb79232e140bf8f6e` | — |
| `host_process_observer.py` | `10747fac5f57be2b1e0699095a32fc089e97a8c5` | — |
| `worker_binding.py` | `bc1da155ab9c249261f2bbe16f5b4c766154663d` | — |

The lock content hash matches `LOCK_SHA256` in `prepare_worker_bundle.py`. That is a binding to this file, not a signature check.

Also read at S: `LOCAL_GUEST_INTAKE.md` `1d5c154f…`, `WORKER_INPUTS.md` `8de80452…`, `WORKER_ASSEMBLY.md` `58772790…`, `PREPARATION_TASK_REVIEW.md` `2819cf29…`, `PREVIEW_LAUNCHER_REVIEW.md` `4df53236…`, `OCI_RUNTIME_CANDIDATE.md` `0d1703f1…`, and `registry/manifest.json`. The manifest hash and layer digest in the lock match that git copy. The layer bytes are not in git. I did not download them.

Also read: `ROUTE_RECONCILIATION.md` blob `8ba2cdf4b9b42f46d80ee739ff72e6ceebec6039`; `research/L1_ACTIVATION.md`; `research/L1_BUILD_BOUNDARY.md` blob `bb608f0a…`; `research/freeze/network-isolation-review-disposition.md` blob `a85e7c64…`; `lab0/runner.py` lines 1–65 and 159–277. Issue #32 is open. I did not re-read every line of `oci_preflight.py` or `supervisor_preflight.py`; their tests were executed.

`AGENTS.md` at M: L1 is open, LAB-0 is not authorized, and a checklist is not qualification. The approved T2 text is a direction. It did not replace the runner.

## What the procedure actually is

1. Something outside this launcher extracts the pinned base layer into `bundle/rootfs` and writes `config.json` plus `ri-plan/*` for one `ri-host0-prep-<32 hex>` id.
2. As root, in systemd unit `<id>.service`, subgroup `observer`, `launch_worker_preview.py` checks the unit, recomputes the plan from the lock, the layer archive, the staged `dpkg` status, and the 32 package files, and hashes the rootfs inventory.
3. It compares that inventory to `--rootfs-sha256`, and the entrypoint and config to the other two CLI digests.
4. It runs pinned `/usr/sbin/runc` with a private state directory. The container is a new pid, net, ipc, uts, mount, and cgroup namespace, uid 0, no user namespace, read-only root, and the fixed capability list. There is no seccomp profile.
5. `prepare_worker_inside.sh` checks the status digest, runs `apt-get --simulate`, and compares the parsed transaction to the plan. Preview exits before `debconf-set-selections` and `apt-get install`.
6. The supervisor then requires a stopped runc record, deletes it, and requires an empty cgroup without `cgroup.kill`. Only then may it set `preview-passed`.

That is an offline transaction comparison under a rootful container. It is not worker configuration, not T2, and not HOST-1.

## Findings

### F-01 — Required. Isolated Python is claimed and not checked

`PREVIEW_LAUNCHER_REVIEW.md` says the supervisor runs with the Python environment and user site disabled. `launch_worker_preview.py` never reads `sys.flags`. This process had `sys.flags.isolated == 0`.

`sitecustomize` or `PYTHONPATH` runs before `main`. It can wrap `preparation_files`, `capture`, or `hashlib` and still emit `preview-passed`. Refusing `sys.flags.isolated != 1` closes the accidental path. It does not identify `sys.executable`. A substituted interpreter remains an outside measurement.

### F-02 — Required. `Delegate=yes` is not the documented controller set

The review table says `Delegate=cpu memory pids`. The checker expects the string `Delegate=yes` plus `Type=exec`, `Restart=no`, the kill settings, `RuntimeMaxUSec=2min`, `TimeoutStopUSec=15s`, and `MainPID` equal to this process. `DelegateControllers` does not appear.

A unit with `Delegate=yes` (every controller) satisfies the check. `_enable` then only tests that `cpu`, `memory`, and `pids` are present, not that they are the only ones. This was not run against systemd. systemd is absent here, so the exact property spelling still has to be taken from one real `systemctl show` on the guest and then pinned. Do not invent that spelling in the repair.

The read-only ancestor check is not this bug. See the negative result below.

### F-03 — A matching digest is not provenance

These are different statements:

- The layer archive’s compressed digest and diff ID match the lock.
- The staged `var/lib/dpkg/status` hash is `946ee91b4c3038af731e525078907b94b9b0172e75736b0f8d1e0d6e9ca26e03`.
- The inventory hash equals the caller’s `--rootfs-sha256`.

Nothing derives the inventory from the tar. `audit_base_layer` allows symlink targets without constraining them. `rootfs_inventory.py` records owner, mode, xattrs, symlink targets, and closed hard-link groups, then hashes that JSONL. It does not compare them to the archive.

Counterexample, from the source, not from a live extract: keep the genuine `base-layer.tar.gz` and a status file with the pinned hash; change any other inode; inventory the result; pass that digest on the command line. `verify_inputs` accepts it. A later reader who treats `preview-passed` as “this is the Ubuntu base” is wrong.

The same hole applies to `/usr/bin/apt-get` and `/bin/sh`. They are trusted only because they live in that tree. A substituted tree with a matching self-hash can print the expected `Inst` lines. The shell script’s `cmp` does not detect that.

The lock’s Ubuntu fingerprint and index hashes are not rechecked on the launch path. I did not repeat the 2026-12-10 signature verification. Prior intake remains prior intake.

Tar-member audit and extraction can also disagree. The audit rejects pax headers, devices, and unsafe ancestors. It does not extract. Safety of the tree depends on a non-following extractor plus a separate inventory. That inventory is the caller-supplied digest above.

### F-04 — The receipt cannot witness itself

`attempt.json` is published first and is never updated, so it stays `status: incomplete`. `before-launch.json` is pre-runc. `receipt.json` is an atomic rename by the same root process.

`preview-passed` requires no errors, no signal, a successful preview command, `reconciliation.complete`, `stopped_task_seen`, and `forced_kill == false`. I did not find a path where a caught cleanup failure, a running task, a kill, an overflow, a timeout, or a missing runc record becomes a pass. Empty runc state is not a pass, because `stopped_task_seen` is required. `runc run` at commit `d6d73eb` exits with the container status (`run.go`); `--keep` only retains state. That was source inspection, not an execution.

What the pass does not include:

- hashes of the three Python modules or the interpreter
- a second inventory immediately before `exec`
- post-exit `systemctl` result, watchdog, or cgroup absence
- proof the executed bytes were the reviewed blobs

Root can still write every “protected” file. The mode check blocks group and other write, not the owner and not ACLs or an immutable flag. There is no read-only mount check on the bundle. The quiescent-tree rule is an operator assumption.

Missing `receipt.json` is indeterminate. It is not a fail and not a pass. Deleting `receipts/<id>` or `/run/<id>` to retry destroys that distinction. The code will not overwrite an existing receipt directory.

### F-05 — Pinned runc adds device authority the spec cannot turn off

At `d6d73eb` `libcontainer/specconv/spec_linux.go`, `AllowedDevices` is always appended. The comment says the caller cannot disable it. The list includes wildcard `mknod` for every char and block device, `rwm` on `/dev/null`, `zero`, `full`, `random`, `urandom`, `tty`, pts major 136, ptmx `5:2`, and `/dev/net/tun` `10:200`. Nodes with a path are created even when `linux.devices` is absent. Omitted `maskedPaths` and `readonlyPaths` are copied through as nil. Omitted seccomp stays omitted.

The preview capability set has no `CAP_MKNOD`, `CAP_NET_ADMIN`, or `CAP_SYS_ADMIN`, and the spec requests a new network namespace. I did not demonstrate a host channel. This is latent runc policy, not a T2 boundary. Do not add those capabilities to make apt work.

### F-06 — Read-only apt behavior is untested

The script is supposed to simulate on a read-only root with an apt config that empties lists and disables the package caches. It does not redirect `Dir::State`, `Dir::Cache`, or `Dir::Log`.

Unperformed: that command inside the actual rootfs under the actual spec. A local apt 2.6.1 run against a fixture status, not a chroot, exited 0 with “already the newest version” and no `Inst` lines. That does not answer the read-only question. If the guest apt cannot run on a read-only root, the repair is to point its writable state at `/run`, not to clear `root.readonly`. A failed preview is not a reason to enter the configure phase.

Parser controls, using this sandbox’s mawk on synthetic lines, not on a captured noble preview:

- `Inst libc6 [2.39-0ubuntu8.4] (2.39-0ubuntu8.6 Ubuntu:24.04/noble-security [amd64])` becomes `libc6 amd64 2.39-0ubuntu8.4 2.39-0ubuntu8.6`.
- `arm64` and a `Remv` line make awk exit 1.
- Non-`Inst` text is ignored. `cmp` is the real gate. The launcher does not parse apt output itself, and nonzero preview stderr does not by itself fail `_successful`.

The base image’s apt, not the lock’s apt 3.0.3, is what will run. Format skew should fail closed. That is still unperformed.

### F-07 — Configure is in the same script

`prepare_bundle.py` can emit either phase. `launch()` regenerates only `preview` and requires the on-disk config to match. I did not find a silent promotion from preview to configure inside `launch()`. The shell script will configure if the phase argument is `configure` and the root is writable. Preview authorization does not cover that phase, that capability set, or the 27 maintainer scripts already noted in `WORKER_ASSEMBLY.md`.

### F-08 — Checked non-defect

`not flags & os.ST_RDONLY` is `not (flags & os.ST_RDONLY)` in this Python. A writable cgroup mount of this machine (`statvfs` `0x100e`: nosuid, nodev, noexec, relatime, not readonly) makes `_protected_ancestors` raise. Both paths readonly passes. The unit test only uses `f_flag` 0 and `ST_RDONLY`; the implementation still held for the realistic flag word. This does not prove the guest’s `ReadOnlyPaths` mounts are the real cgroup files. It only rejects a writable mount.

`resolve_guest_file` is not used by the launcher. Its handling of `/../../bin/ip` matches POSIX (`..` at the guest root stays there) and stays inside the inventory. I do not treat that as an escape.

## Tests actually run

Host: Linux 6.12.8, CPython 3.10.22, uid 0. Not Ubuntu 24.04 and not kernel `6.8.0-155-generic`.

`python3 -m unittest discover` in `research/freeze/host0`: **57 tests, OK**, 2026-12-11. That includes capture bounds, reconciliation, the narrow statvfs fixture, tar rejection, inventory hard-link and mount fixtures, observer, binding, OCI preflight, and supervisor preflight. These are the same counts the review notes claim. They do not exercise systemd, runc, apt-in-rootfs, or extraction.

Not performed: OCI/runc/containerd, guest commands, Ubuntu signature replay, layer download, `systemctl show`, a read-only chroot apt run, cross-UID proc, and any HOST-1 or LAB-0 command.

## Required repairs

These are source repairs before a preview authorization request. They are small on purpose.

1. In the process that calls `launch`, refuse to continue unless `sys.flags.isolated` is set. Add a test that a non-isolated interpreter cannot reach a pass. Keep an outside hash of `sys.executable` as a guest prerequisite; do not pretend the flag is that hash.
2. Stop treating `Delegate=yes` as proof of `Delegate=cpu memory pids`. Take one real `systemctl show` from the guest’s systemd, pin those exact lines, and reject a wider controller set. Add that negative fixture. Until the sample exists, the checker must not be described as enforcing the table.
3. State in the receipt, in a field the pass logic does not invent, that rootfs provenance is `NOT_ESTABLISHED_BY_THIS_PROCESS`. Do not add a launcher-side digest and call it authentication.

Do not clear `root.readonly`, do not add capabilities, and do not change `lab0/runner.py` in this repair.

## Assumptions that remain assumptions

Trusted operator, trusted supervisor, and a trusted kernel. Another root process can change inputs after the checks. The code does not freeze the tree.

`/usr/sbin/runc` hash `bdce4d45…` matches `LOCAL_GUEST_INTAKE.md`. I did not re-hash a binary. The constant is only as good as that earlier comparison.

The ancestor `statvfs` check works only if those two paths are actually read-only mounts in the service’s mount namespace. The code does not read the controller text.

New netns, no `CAP_NET_ADMIN`, and `close_fds=True` are the offline argument. They were not observed live. Host sockets are absent only if runc actually pivots away from the host mount namespace.

## Separate dispositions

| Question | Verdict |
|---|---|
| Source ready to request preview authorization | **REVISE_REQUIRED** (F-01, F-02, and the receipt must not imply F-03) |
| Guest prerequisites before any preview command | **BLOCKED** |
| A completed preview’s receipt, by itself | **NOT_EVALUATED**; insufficient even after a pass |
| Worker configuration | **BLOCKED** |
| HOST-1 / T2 / FZ-PRECHECK | **BLOCKED**. All five T2 families stay live-INDETERMINATE |
| LAB-0 / L2 / scientific qualification | Not granted |

Guest prerequisites, each still open:

- Reviewed bytes installed on a root-owned, non-group-writable path. External content hashes for the interpreter, `launch_worker_preview.py`, `prepare_worker_bundle.py`, `rootfs_inventory.py`, and the shell script (`7abb1801…`).
- Unit text and live `systemctl show` for the exact delegation, `DelegateSubgroup=observer`, 120s / 15s, control-group kill, `ReadOnlyPaths` on the two ancestor files, and isolated Python. No `PYTHONPATH`.
- Staging mode `0700`; fresh task id; no leftover `/run/<id>` or receipt directory.
- Layer file matches the lock digest and diff ID. Extraction method recorded. Owners, modes, xattrs, and links preserved. Inventory digest computed and sealed by someone other than the launcher, and tied to that layer digest. Status hash `946ee91b…`.
- The 32 package bytes match the lock. Signature replay is either repeated or explicitly marked as not re-established.
- One inert read-only apt trial whose failure mode is recorded before anyone proposes a writable root.
- Written owner authorization that names preview only.

Accepting a future attempt would require, from outside the supervisor: `attempt.json`, `before-launch.json`, `receipt.json`, and the raw command outputs with recomputed hashes; preview stdout containing the 32-package transaction and no removal; `errors == []`, `signal == null`, `forced_kill == false`, `stopped_task_seen == true`; then a separate `systemctl show` with a successful main status and a gone unit cgroup; and the pre-registered source and rootfs attestation. The supervisor’s own `preview-passed` is a claim, not this set.

## Runner obligations that preview does not meet

Operative `cap_worker` and `check_launch` still require `argv` to begin `/usr/bin/unshare --net --`, `sys.orig_argv` to match the remainder, a live parent in the recorded net namespace, session and process-group leadership, a remaining monotonic deadline with `ITIMER_REAL`, interface set exactly `{lo}`, and rlimits of 512 MiB address space, 1800 CPU seconds, 512 MiB per file, and no core (`runner.py` 159–187 and 263–277).

A later OCI adapter has to preserve those observations or get an explicit predicate change. Replacing `unshare` with a container while keeping the old argv check would be a false pass. Dropping the lo-only check to fit the container would weaken the operative gate. Neither belongs in the preview repair. `worker_binding.py` still requires a dedicated user, empty groups, zero capability sets, `NoNewPrivs=1`, `Seccomp=2`, and a live pidfd. The preview establishes none of that.

## Smallest next milestone

A source-only patch to `launch_worker_preview.py` and `test_launch_worker_preview.py`: isolated-interpreter refusal, no over-claim on delegation until a real `systemctl` sample is pinned, and an explicit non-provenance field on the receipt. Then a second desk review of that diff only.

No guest command in that milestone. The read-only preview stays unauthorized.