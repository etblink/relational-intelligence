# HOST-0 preparation preview: independent referee report

Dec 11, 2026 · @Evan Kotler

## Verdicts

**REVISE\_REQUIRED.** The preview launcher failed closed in every failure case I could exercise, but two gaps stop its evidence from being interpretable: nothing binds the staged root filesystem to the pinned Ubuntu layer, and a passing receipt cannot show that the preview left that filesystem unchanged. Both repairs are small. This report grants no scientific qualification and no operational authorization.

| Disposition | Verdict | Reason |
| --- | --- | --- |
| Source readiness to request authorization for the read-only preview | REVISE\_REQUIRED | Repairs R1 to R5 (section 7). The lifecycle code (capture, reconciliation, identity checks) is ACCEPT\_SCOPED\_SOURCE for preview scope. The rootfs binding is not. |
| Guest-side prerequisites before execution | NOT\_EVALUATED | No guest evidence exists beyond owner-relayed observations. Prerequisites are listed in section 8. |
| Evidence required to accept a completed preview | REVISE\_REQUIRED | The receipt has two states only, no timestamps, no source identity and no link to an authorization. Acceptance checklist in section 8. |
| Readiness for subsequent worker configuration | BLOCKED | No preview receipt, no configuration launcher, a writable root, and 27 of 32 packages run maintainer scripts. |
| Readiness for HOST-1 screening | BLOCKED | No worker supervisor and no live observation. The project's own map leaves T2 evidence families 2 to 5 INDETERMINATE and family 1 only partly recorded. |

What held up: all 32 locked packages and the guest runc and containerd binaries match Ubuntu archive bytes I fetched independently. The launcher rejected every incomplete, stale, signalled, oversized and mis-bound case I built. The pinned runc source confirms that the read-only ancestor mounts do what the launcher assumes.

## Reviewer, revisions and files inspected

Reviewer: Claude Sonnet 5.5 (model ID claude-sonnet-5-5), an AI model, working in a cloud sandbox on 2026-12-11 (America/Los\_Angeles; the sandbox clock read 2026-12-12 UTC). The project's earlier network-isolation and BUILD reassessments were also Claude reviews, so this is not a blind or model-independent review. A human or non-Claude second reviewer remains advisable before P0 is closed, as the BUILD boundary record already says.

| Role | Revision |
| --- | --- |
| Canonical baseline (lab0 runner, T2 disposition) | `f2345cab9bf73d3da8bc57a0e703161693b917a3` |
| Executable source under review (host0) | `72e651e9662bb674289e31a359c042ad1842f079` |
| Route reconciliation and review request | `24fb0013c605d242efe3d731270b7828c88a7c26` (differs from the executable revision only by `ROUTE_RECONCILIATION.md` and one README line) |
| Upstream runc read for claims about cgroups, devices, masking | v1.3.4 = `d6d73eb8c60246978da649ffe75ce5c8bca8f856` |

Git blob IDs at `72e651e` (from `git ls-tree`; the four files I executed were also re-hashed with `git hash-object` and matched):

| File | Blob |
| --- | --- |
| `prepare_worker_bundle.py` | `72968751590d252d077fa016268f1bd4219f3bcc` |
| `prepare_worker_inside.sh` | `e7f6de51a2ef5539c97d1a1e93a7d33a758ad7bd` |
| `rootfs_inventory.py` | `00084c14e3d6f12885f79d4ec331befd8d2ca929` |
| `launch_worker_preview.py` | `ce699ae1e51e23c1bd0a88e708e87f4d3f64e0de` |
| `test_launch_worker_preview.py` | `4b31260fe5adccd3b03f22edcaa637353809edc7` |
| `test_prepare_worker_bundle.py` | `1742da443ac0dff613b692c463310331cd50f3b6` |
| `test_rootfs_inventory.py` | `0b52097d7e32cd4ae6b22e7f53bb275cd3971701` |
| `worker-packages.lock.json` | `faed5e2fad35d2b188278b1c61beddeef4119234` |
| `worker_probe.py` | `4f2a13258b0a7f2cf95cff5fb79232e140bf8f6e` |
| `host_process_observer.py` | `10747fac5f57be2b1e0699095a32fc089e97a8c5` |
| `worker_binding.py` | `bc1da155ab9c249261f2bbe16f5b4c766154663d` |
| `lab0/runner.py` at `f2345ca` | `40b77e0b843f10fddfc8d0b2cf8fe6164ad9a1ad` |

Also read in full: `LOCAL_GUEST_INTAKE.md`, `WORKER_INPUTS.md`, `WORKER_ASSEMBLY.md`, `PREPARATION_TASK_REVIEW.md`, `PREVIEW_LAUNCHER_REVIEW.md`, `OCI_RUNTIME_CANDIDATE.md`, `ROUTE_RECONCILIATION.md`, host0 `README.md`, `AGENTS.md`, the T2 disposition (`network-isolation-review-disposition.md`) and the committed registry files. Read in part: `L1_ACTIVATION.md` and `L1_BUILD_BOUNDARY.md`. Not read: issue #32, PR #51 (kept separate as instructed), the charter, roadmap, open-questions file and knowledge index.

## Intended procedure, reconstructed from source

A preview pass means one thing: inside a read-only, offline, rootful runc task, the base image's own APT, given the 32 locked `.deb` files, plans exactly the 32 recorded changes and nothing else. It does not configure packages, qualify the host or touch T2.

**Operator (guest, root; steps not in source)**

1. Place the lock, base layer, 32 packages and registry documents under `stage/inputs`, and the reviewed source in a root-owned directory.
2. Extract the base layer into `stage/bundle/rootfs`. The source names no extraction tool or options.
3. Run `prepare_worker_bundle.py` to write `config.json` and `ri-plan/{baseline.sha256, changes.tsv, installed.tsv}`. It makes no runtime call.
4. Measure the tree with `rootfs_inventory.py` and pass three digests (config, entrypoint, rootfs) to the launcher.
5. Start a per-task systemd unit that runs the launcher. The unit's properties are described in `PREVIEW_LAUNCHER_REVIEW.md`; no unit file or `systemd-run` command exists in the repository.

**Supervisor (`launch_worker_preview.py`, root, inside the unit)**

1. Confirm `/proc/self/cgroup` is `<unit>/observer`, the unit is a cgroup v2 domain, and two ancestor `cgroup.subtree_control` files are mounted read-only.
2. Read eight unit properties plus `MainPID` with `systemctl show` and require exact values.
3. `verify_inputs`: protected directories and files, runc SHA-256, entrypoint SHA-256, recomputed plan files byte-equal to disk, config digest, and a fresh rootfs inventory digest.
4. Delegate cpu, memory and pids; create `task/` and `task/launcher`; create `/run/<task-id>`; publish `before-launch.json`.
5. Run `runc run --keep` for at most 45 s with bounded stdout and stderr.
6. Reconcile: kill any residue through `cgroup.kill`, list state, delete the stopped task, list again, remove the owned directories, publish `receipt.json`.

**Inside the task (`prepare_worker_inside.sh`)**

Check the dpkg status hash, write an APT config with empty sources, run `apt-get --simulate --no-download --no-install-recommends --no-remove install` on the 32 files, parse `Inst`, `Remv` and `Purg` lines with awk, sort, and `cmp` against `changes.tsv`. The container uses a read-only root, six fresh namespaces, eight capabilities, no seccomp profile, no user namespace and no network interface beyond a loopback that runc brings up (runc 1.3.4 \`specconv\` adds a loopback network to every private network namespace).

`preview-passed` requires: runc exit 0, no timeout, overflow or signal, a stopped task seen and deleted, no forced kill, an empty cgroup, removed directories and no recorded error.

## Findings

One finding is HIGH: the staged root filesystem is not bound to the pinned layer. Severity scale: HIGH = repair before requesting preview authorization; MEDIUM = repair before a receipt can be accepted, or state the assumption explicitly; LOW = improve when convenient; PASS = a control that held. Line numbers refer to the files at `72e651e`.

| ID | Severity | Finding | Where |
| --- | --- | --- | --- |
| PV-01 | HIGH | The rootfs digest is supplied by the operator and nothing compares the extracted tree with the pinned layer. `audit_base_layer` checks the tarball itself; the only tree-to-lock link is the hash of `var/lib/dpkg/status`. A tree with a replaced `cmp`, an added setuid file and changed ownership was accepted once its owner re-measured it (control C2). The authors acknowledge the gap in `PREPARATION_TASK_REVIEW.md` and `ROUTE_RECONCILIATION.md` but no source closes it. | `prepare_worker_bundle.py` 42-68, 147-153; `launch_worker_preview.py` 112-115 |
| PV-02 | MEDIUM | The inventory digest cannot be reproduced by an independent party. The root row records the staging directory's own mtime, which is the extraction time. Symlink and hard-link mtimes depend on the extractor (GNU tar and Python `tarfile` disagree, C4). So "independently attest the digest" has no defined meaning. | `rootfs_inventory.py` 114, 143-144 |
| PV-03 | MEDIUM | The base image's root of trust is a registry-served manifest digest. The committed chain is self-consistent (index, manifest, config, diff ID and layer all verified here), but no signature or Canonical-signed checksum anchors the top digest. `WORKER_INPUTS.md` names the pinned digest chain as the trust anchor, and the host0 README says the top digest's prefix surfaced through a web search. The base is hash-pinned, not authenticated. I could not reach Docker Hub from this sandbox to re-fetch it. | `registry/`, `WORKER_INPUTS.md`, `host0 README section 2` |
| BD-01 | MEDIUM | A passing receipt does not show the preview was read-only. The launcher never re-measures the rootfs, config, plan or inputs after the run. With a fake runc that edits the rootfs and exits 0, the receipt said `preview-passed` (H7). The enforcement is `root.readonly` plus read-only binds; that is an assumption about runc, not an observation. | `launch_worker_preview.py` 342-379 |
| BD-02 | MEDIUM | The checks run on the filesystem under test: `sha256sum`, `cmp`, `sort`, `awk` and `apt-get` all come from the rootfs. A wrong rootfs can print what the comparison expects. Only PV-01 breaks the circle. The awk parser was exercised here against APT 2.8.4 and by the authors against APT 3.0.3; the base's own APT version is unverified. | `prepare_worker_inside.sh` 12, 30-51 |
| LC-01 | MEDIUM | The outer service is described, not defined. No unit file or `systemd-run` command is in the repository. The launcher reads eight properties and `MainPID`. It does not read the delegated controller list, `DelegateSubgroup`, `ReadOnlyPaths`, `ExecStart`, `User` or capability bounding; it infers the first two from `/proc/self/cgroup` and `statvfs`. The two read-only ancestor views stop runc from changing host-wide controllers, but a root supervisor can remount them, so they are a guard, not a boundary. | `launch_worker_preview.py` 26-29, 120-137, 228-234 |
| EV-01 | MEDIUM | The receipt has two states, `incomplete` and `preview-passed`. A definite failure with clean cleanup (runc exit 3, H4) and missing evidence (timeout, killed supervisor) both read `incomplete`. The project's T2 contract requires PASS, FAIL or INDETERMINATE per predicate. | `launch_worker_preview.py` 294, 375-377 |
| EV-02 | MEDIUM | The receipt carries no identity of the code that produced it: no hashes of the launcher, `prepare_worker_bundle.py`, `rootfs_inventory.py`, the interpreter or `systemctl`; no timestamps; no boot ID, kernel, systemd or runc version; no link to an owner authorization. `lab0/runner.py` already rejects `__pycache__` and checks an exact source inventory; the preview launcher does neither. | receipt keys (H1); `lab0/runner.py` `check_sources` |
| PV-04 | LOW | The lock's index pins for `noble-updates` and `noble-security` (Dec 10) cannot be re-fetched: by-hash returned 404 and `snapshot.ubuntu.com` is not reachable from this sandbox. Payload hashes and today's signed indexes still agree (section 6). | `worker-packages.lock.json` `archive_indexes` |
| PV-05 | LOW | `_reject_nested_mounts` only rejects mounts below the root. A mount exactly at `bundle/rootfs` passes (C10), and the staging filesystem's mount options are not checked. | `rootfs_inventory.py` 15-24 |
| BD-03 | LOW | The OCI config leans on runc defaults it does not state. There is no explicit device deny rule, `maskedPaths`, seccomp or AppArmor setting, and no user namespace. Container root holds eight capabilities, including `CAP_DAC_OVERRIDE`, `CAP_FOWNER`, `CAP_CHOWN`, `CAP_KILL` and `CAP_SETUID`. Within the trusted-code model this is acceptable for a dry run, but it is the same set the configure phase gets. | `prepare_worker_bundle.py` 13-16, 96-133 |
| LC-02 | LOW | `systemctl stop` sends SIGTERM to the whole control group, runc and container included. Reconciliation can take about 20 s and `TimeoutStopSec` is 15 s, so a stop can end in SIGKILL before the receipt is written. This fails closed but loses evidence. | `launch_worker_preview.py` 28, 258-275 |
| EV-03 | LOW | Nothing lists or hashes the evidence directory as a set. `attempt.json` and `before-launch.json` are not hashed anywhere; raw outputs are hashed only inside the receipt they describe. The documents already assign external sealing to the adjudicator. | `launch_worker_preview.py` 40-48, 217-218 |
| PV-06 | PASS | The package binding held. Substituted bytes, a stale digest, a duplicate lock row and an unexpected directory entry were all rejected; the 32 payloads match archive bytes (section 6). | C3, C6 |
| BD-04 | PASS | Pinned runc source confirms: ancestor `cgroup.subtree_control` write failures are ignored; a private network namespace gets a loopback brought up; default devices are an allowlist of null, zero, full, random, urandom, tty and pty rules with mknod permission. | runc v1.3.4 `fs2/create.go`, `specconv` |
| LC-03 | PASS | Fail-closed behavior held for: no state after exit 0, state surviving delete, wrong bundle in state, output overflow, SIGTERM mid-run, reused receipt directory, stale runtime directory, a detached grandchild holding the pipe, and malformed cgroup population. | H2, H3, H5, H6, H8, H9, H10, C9, C12 |

## Counterexamples and negative controls

Two controls produced false passes (C2 and H7). Every other case failed closed. All fixtures are synthetic: a 21-entry layer, 32 random-payload packages and a lock I generated, with the pinned lock hash and runc hash patched in memory. The real Ubuntu layer was not available to me, and no real runc, Docker, APT installation or worker ran. The launcher cases call the real `verify_inputs`, `capture`, `reconcile` and `_stopped_state` code against a 30-line shell script standing in for runc. Cgroup file operations, `systemctl` and the cgroup move step are stubbed, so cgroup behavior itself is untested.

**Provenance and parser controls**

| Case | Setup | Observed |
| --- | --- | --- |
| C1 | Honest GNU tar extraction; digest measured from the same tree | Accepted (positive control) |
| C2 | Replaced `usr/bin/cmp`, added setuid `usr/bin/backdoor`, changed `etc/owned` ownership; operator re-measures and supplies the new digest | **Accepted.** `preparation_files` also accepted it, because `var/lib/dpkg/status` was untouched |
| C3 | Same tampered tree, original reviewed digest | Rejected, `root filesystem differs from reviewed base inventory` |
| C4 | Same layer extracted twice with GNU tar, 1.2 s apart; then with Python `tarfile` | Digests differ. Run to run: only the root row's mtime. GNU tar against `tarfile`: five rows (root, two symlinks, the shared hard-linked inode and its alias) |
| C5 | Prototype `layer_reference.py` derives expected inventory rows from the tarball alone | Zero differences against the honest tree once root mtime is ignored; four rows flagged on the tampered tree (`etc/owned` uid and gid, `usr/bin` mtime, the extra `backdoor`, `cmp` hash and size) |
| C6 | 33-row lock with a duplicated row | Rejected, `locked package replacement disagrees with base` |
| C7 | Real APT 2.8.4 `--simulate` with the entrypoint's flags and `APT_CONFIG` on two new and two upgrade synthetic `.deb` files | Output lines read `Inst pkg [old] (new local-deb [arch])`; the entrypoint's awk produced the four expected tuples. `Remv`, `Purg`, a foreign architecture and a malformed `Inst` give exit 1. An empty preview or `Conf` lines alone give exit 0 with no rows, so only `cmp` catches them |
| C7b | Same simulation with `/var/lib/dpkg`, `/var/lib/apt` and `/var/cache/apt` bind-mounted read-only in a private mount namespace | Succeeded, exit 0, no lock or write error |
| C9 | Child exits 0 while a detached grandchild keeps the output pipe open | `timed_out` true, not successful, after 1 s |
| C10 | `mountinfo` row whose mountpoint equals the staging root | Not rejected; a mountpoint below the root is rejected |
| C11 | `security.capability` set on a fixture file | Recorded in the inventory |
| C12 | `cgroup.events` with missing, repeated or out-of-range `populated` | `ValueError` each time |

**Launcher cases with fake runc (`launch()` end to end)**

| Case | Fake runc behavior | `launch()` result | Receipt status |
| --- | --- | --- | --- |
| H1 | Normal | True | `preview-passed` |
| H2 | Exit 0, never creates state | False | `incomplete` (no stopped task seen) |
| H3 | `delete` exits 0 but leaves state | False | `incomplete`, fallback kill sent |
| H4 | `run` exits 3 | False | `incomplete`, `errors` empty |
| H5 | State records a different bundle path | False | `incomplete`, state mismatch error |
| H6 | 300 KB of output | False | `incomplete`, runc killed (-9) |
| H7 | Writes a file into the rootfs, then exits 0 | **True** | `preview-passed`; the post-run rootfs digest no longer equals the approved one |
| H8 | SIGTERM sent to the supervisor mid-run | False | `incomplete`, `signal` 15 |
| H9 | Receipt directory for the task already exists | raises `FileExistsError` | no new files, old evidence kept |
| H10 | `/run/<task-id>` already exists | False | `incomplete`, error recorded, no `before-launch.json` |

The scripts, fake runc and raw logs are in the attached archive `ri-host0-review-controls.tar.gz`.

## Actual test results and limitations

**Environment.** Linux sandbox, Python 3.12.3 and 3.13.18, real APT 2.8.4, no VirtualBox guest, no runc execution, cgroup v1/hybrid layout. Commands and raw outputs are in `logs/ENVIRONMENT.txt` and `logs/tests_existing.txt` in the attached archive. Nothing in the repository was modified; four executed files were re-hashed with `git hash-object` and match the blob IDs in section 2.

**Existing tests (`python3 -B -m unittest discover` in `research/freeze/host0`)**

| Run | Result |
| --- | --- |
| Python 3.12.3 | 57 run, 56 pass, 1 error |
| Python 3.13.18 | Same: 57 run, 56 pass, 1 error |
| The error | `test_host_process_observer.test_collects_two_matching_samples_from_live_task`: "expected one cgroup v2 membership". This sandbox has several rows in `/proc/self/cgroup`, so the observer's strict one-row check fires as designed. I count it as an environment limitation, not a source defect, and the test remains unperformed here |
| Syntax at Python 3.10 grammar | 17 files, 0 failures |
| `py_compile` with warnings as errors | Passed |
| `dash -n` on the entrypoint | Passed |
| `shellcheck` | Not installed; unperformed |

The repository's claim of 57 tests is reproduced.

**Independent payload and provenance checks**

- The 32 locked `.deb` files downloaded from `archive.ubuntu.com` all match the lock's SHA-256 and size.
- All 32 (package, version, architecture) rows appear in today's `noble`, `noble-updates` and `noble-security` indexes with the same hash, size and filename. Today's InRelease signatures verify against the sandbox's Ubuntu archive keyring, and that key's fingerprint is the one in the lock.
- The `noble` InRelease hash and `Packages.xz` hash match the lock. The Dec 10 `noble-updates` and `noble-security` index objects returned 404 and `snapshot.ubuntu.com` was refused by the proxy, so those two index hashes were **not** independently re-verified (PV-04).
- The committed registry chain is consistent: manifest hash `b7521181…`, config hash `c847a562…`, diff ID `2dbe8c98…`, and the index entry for amd64.
- The runc and containerd packages match the digests recorded in `LOCAL_GUEST_INTAKE.md`, and so do the three extracted binaries.
- Maintainer scripts: by extracting each package's control files, 27 of the 32 carry a `preinst`, `postinst`, `prerm`, `postrm`, `triggers` or `config` file (a first count of 0 was a parsing error of mine and was discarded). The `iproute2` `postinst` can call `setcap` on `/bin/ip`. Because `apt-get --simulate` runs none of them, a passing preview says nothing about them; they first execute in the configure phase, which I did not review.

**Not performed**

- The real Ubuntu base layer was unreachable (Docker Hub is blocked here), so the 3,442-member audit, the 3,443-entry inventory digest, and the 12 replacement rows against the base's dpkg status are not reproduced by me.
- Any guest-side check: the VirtualBox guest, its kernel, systemd version, cgroup layout, and the guest's APT 2.7.x behavior.
- Any real runc run, real cgroup delegation or real systemd unit execution.
- A real extraction of the production layer with the operator's tool, so the reproducibility finding (PV-02) is shown on a synthetic layer only.
- The configure phase, `installed.tsv` (112 records) and `dpkg --audit` path.
- Issue #32, PR #51, the charter and the roadmap were not read.

A result in this section is evidence about source behavior and about my fake-runc harness. It is not evidence that the guest enforces anything.

## Required repairs and optional improvements

None of the repairs loosens an existing predicate. Each adds a check or a record.

**Required before requesting preview authorization (source changes)**

| ID | Repair | Closes | Acceptance test |
| --- | --- | --- | --- |
| R1 | Compare the staged tree with the pinned layer. Derive the expected inventory rows from the verified layer tarball (as `layer_reference.py` does in prototype), or have the tool perform the extraction itself with fixed options, and fail on any difference. Define the root row without the extraction-time mtime. Record the reference digest, not only the measured one. | PV-01, PV-02 | Control C2 is rejected even with a re-measured digest; two extractions an hour apart give the same digest; a real layer reproduces the committed 3,443-entry inventory |
| R2 | After `reconcile`, re-measure the rootfs, `config.json`, plan files and mounted inputs; require equality with the pre-launch values, and record both digests. | BD-01 | Control H7 gives `incomplete` (or the new FAIL) instead of `preview-passed` |
| R3 | Extend the receipt: start and end timestamps, boot ID, kernel, systemd, runc and interpreter versions, SHA-256 of the launcher, `prepare_worker_bundle.py`, `rootfs_inventory.py`, `systemctl` and the entrypoint, and the authorization digest the run claims to be under. Report each predicate as PASS, FAIL or INDETERMINATE with a reason (a runc exit 3 with clean cleanup is FAIL; missing evidence is INDETERMINATE). | EV-01, EV-02 | H4 and H2 yield different statuses; the receipt can be matched to a unit definition and an authorization |
| R4 | Commit the exact unit definition or `systemd-run` command, pin its SHA-256 in the review, and check in the launcher the properties that carry its guarantees (delegation, `DelegateSubgroup`, `ReadOnlyPaths`, `User`, capability bounding, `ExecStart`, `KillMode`). | LC-01 | A unit with a missing or different property is rejected before launch |
| R5 | Reject `__pycache__` and `.pyc` in the supervisor's source directory and run with `-B -s -E`; hash every imported module. `-I` would break the sibling imports. Borrow the exact source-inventory check from `lab0/runner.py`. | EV-02 | A planted `.pyc` or extra module aborts before any input is read |

**Required before accepting a completed preview as evidence (operator and adjudicator actions, no source change)**

- An external record of the unit's terminal state and timestamps, taken by someone other than the supervisor.
- A listing and SHA-256 of every file in the evidence directory, sealed outside the guest.
- Confirmation that no unit cgroup and no `/run/<task-id>` remains.

**Optional improvements**

- Add an explicit device deny-all rule and a smaller capability set for the preview phase (BD-03).
- Recompute the expected `Inst` rows host-side from the raw `preview.stdout`, so the verdict does not rest on the container's own `sort`, `cmp` and `awk` (BD-02).
- Use `KillMode=mixed` so a stop signals only the supervisor first (LC-02).
- Reject a mount exactly at the staging root and record the staging mount options (PV-05).
- Put a deadline on `verify_inputs` (LC-04, LOW: it has none beyond the outer 120 s).
- `preparation_files` computes `_hash(entrypoint)` and discards the result; remove the call or use it.
- A host-side unprivileged `apt-get -s` plan check on the staged dpkg status before any runc step. The preview is mostly a shakedown of the supervision machinery, since the configure phase repeats the same simulate-and-`cmp` gate.

LC-04 (LOW) is not in the findings table; it is recorded here.

## What each party must establish, acceptance evidence and reconciliation with LAB-0

**Separate roles.** The same party must not both produce and vouch for a fact.

| Role | Must establish | Cannot establish |
| --- | --- | --- |
| Trusted operator | Which tool extracted the layer and with what options; the digests it supplied (config, entrypoint, rootfs); the unit definition actually installed; the authorization record naming this attempt; protections on the staging tree | That its own rootfs digest is the pinned base (PV-01) |
| Supervisor (launcher) | The receipt: raw outputs with hashes, runc state evidence, cleanup facts, recomputed plan files, inventory before the run | Its own source identity, the unit it ran under, or that the rootfs was unchanged afterward (BD-01, EV-02) |
| Independent observer | The unit's terminal state, result and timestamps; absence of the unit cgroup and `/run/<id>`; a sealed listing and hashes of every evidence file; host kernel, systemd and runc versions | Anything about the inside of the container beyond what the supervisor recorded |
| Adjudicator | The expected `Inst` rows recomputed from the lock against raw `preview.stdout`; the rootfs against a layer-derived reference (R1); that receipt, source hashes, unit definition and authorization refer to the same attempt; the PASS, FAIL or INDETERMINATE verdict | Scientific qualification, operational authorization, HOST-1 status |

**Evidence required to accept a completed preview.** Accept only when all of these hold; otherwise record INDETERMINATE and keep the negative knowledge.

1. The receipt says `preview-passed` or its replacement PASS, and R2 post-run digests equal pre-run digests.
2. The unit definition matches the pinned copy (R4) and the externally observed terminal state is a clean exit.
3. Source hashes in the receipt match the reviewed blobs (R3, R5).
4. `preview.stdout` recomputes to exactly the 32 rows of `changes.tsv`, with no `Remv` or `Purg` line.
5. The evidence directory's sealed listing equals what the supervisor claimed.
6. The authorization digest in the receipt matches the owner's separate record.
7. The rootfs digest matches an independently derived reference (R1).

**Reconciliation with `lab0/runner.py` and the T2 direction.** The preview's predicates are weaker in kind than LAB-0's because the preview runs no worker and no model. None of the points below are demands for the preview. Each is something a later OCI worker adapter must preserve or explicitly reconcile before it can claim equivalence; none may be dropped silently.

| LAB-0 predicate | Under runc |
| --- | --- |
| Launch record whose argv begins `/usr/bin/unshare --net --` and equals `sys.orig_argv` | Replace with an explicit record of the runc command, bundle digest and config digest; argv equality needs a new definition, not removal |
| Supervisor is the live parent (`getppid`) | Bind to the task's PID, pidfd or cgroup via `worker_binding`; the parent relation changes under runc and must be stated |
| Worker net namespace differs from the parent's | `worker_binding` already compares; a fresh private net namespace satisfies it |
| Process-group and session leader | Unknown for a runc init process; test it, do not assume or weaken |
| Deadline `0 < remaining <= WALL_SECONDS` with an `ITIMER_REAL` backstop | LAB-0 allows 1800 s; the preview allows 45 s. The backstop needs an equivalent in the supervisor, not only runc's outer timeout |
| Loopback only (`set(interfaces) == {"lo"}`), rlimits AS, CPU, FSIZE, CORE | A fresh network namespace gives loopback only; rlimits map to cgroup memory and CPU and need `LimitCORE` or an rlimit entry in the config |
| Runtime-file inventory from `/proc/self/maps` | Pin to the rootfs inventory after R1; the inventory must then cover every mapped file |
| `check_sources` rejects `__pycache__` and `.pyc` | The same rule applies to the supervisor source (R5) and to the worker tree |
| Authority record and one-attempt registry, with consume-before-launch (H-2) | Not present in the preview launcher; the exclusive creation of the receipt directory prevents reuse of a task ID but is not an authority record |

The T2 contract's five evidence families map as follows: provenance and topology (PV-01 to PV-05, R1), authority and launch (EV-02, R3, R4), declared channels (BD-03; network isolation by construction only, not observed), lifecycle and observation (LC-01 to LC-03, BD-01), custody (EV-03, external sealing).

## Assumptions, unresolved obligations and smallest next milestone

**Assumptions this review rests on**

- Preview code is trusted, as the T2 tier states; T3 hostile-code containment is out of scope, and I make no demand for it.
- The blobs listed in section 2 are what will run. I hashed the four executed files; I did not verify what the guest holds.
- runc v1.3.4 behavior was read from upstream source, not observed on the guest. The guest's runc matches the intake digest only by the packaged-binary hash.
- The guest kernel supports the cgroup v2 features the launcher expects; unverified.
- Upstream Ubuntu archive content today matches the lock for 32 payloads and the `noble` index; the two moving-pocket index hashes are unverified.

**Unresolved obligations**

1. PV-01 and PV-02: bind the extracted tree to the pinned layer reproducibly (R1).
2. PV-03: an authenticated anchor for the base image digest, or an explicit statement that the base is hash-pinned only and accepted on that basis by the owner.
3. BD-01, EV-01, EV-02, LC-01: R2 to R5.
4. Guest staging attestation: kernel, systemd, cgroup layout, runc and containerd digests, protections on the staging tree. NOT\_EVALUATED here.
5. The configure phase, including 27 packages' maintainer scripts and triggers, has not been reviewed by me.
6. The real base layer audit and APT 2.7.x behavior on the guest remain unreproduced.
7. Issue #32, PR #51 and the charter were not read; I make no claim about their consistency with this review.

**What this review does not grant.** It grants no scientific qualification and no operational authorization, and it does not authorize launching the preview, configuring the worker or starting HOST-1 screening. "Source readiness" means only that the source may be revised and resubmitted; the lifecycle code that I could exercise held up well, and the rootfs binding did not.

**Smallest justified next milestone.** Land R1 to R5 as one revision of `research/freeze/host0`, with the negative controls in the attached archive (C2, C4, H4, H7 and a planted `.pyc`) added as tests that must fail on the old source and pass on the new. Then request an independent re-review of that revision and the guest staging attestation, and only after both are accepted ask the owner for a separate authorization of one preview attempt, with external observation and receipt reconciliation by the adjudicator. Worker configuration and HOST-1 stay behind that.
