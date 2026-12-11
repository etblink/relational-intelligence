# HOST-0 — offline worker assembly and filesystem inventory

2026-12-10 Pacific. L1-FREEZE / [#32](https://github.com/etblink/relational-intelligence/issues/32). **OFFLINE REPLAY CHECKED / ASSEMBLY OPEN / HOST-0 INCOMPLETE / FZ-PRECHECK BLOCKED.** Baseline [03af72c](https://github.com/etblink/relational-intelligence/commit/03af72ce3d47222ab4c3496675141bee8162d7f0). Use the [verified inputs](WORKER_INPUTS.md) and [exact package lock](worker-packages.lock.json).

## Offline replay

APT 3.0.3 simulated installation against the verified layer's dpkg status, with empty source and index inputs, and the 32 exact local package files as explicit arguments. Flags were `--simulate --no-download --no-install-recommends --no-remove`. Rechecked the size and SHA-256 of every package against the lock. The replay returned **12 upgrades, 20 additions and zero removals**. All 32 selected package names, new versions and previous versions matched the lock. The installed APT in the base still needs to reproduce the transaction in the actual preparation root. [APT simulation and download controls](https://manpages.debian.org/unstable/apt/apt-get.8.en.html).

An inert local Bubblewrap check with all namespaces private stopped at loopback setup because the scratch environment denied the netlink socket. This establishes an assembly limitation for that environment. No package script ran in this check. Use a reviewed preparation container in the existing [disposable VirtualBox guest](LOCAL_GUEST_INTAKE.md).

## Review checklist for the preparation container

The [preparation task source review](PREPARATION_TASK_REVIEW.md) supplies the current draft OCI phases, entrypoint and source checks for this checklist.

1. Verify the input archive and package-lock digests outside the preparation container. Extract the verified base layer into a fresh supervisor-owned staging root with ownership, mode, and link semantics preserved. Bind only the verified package directory read-only, separately from APT's cache. Use the existing Ubuntu service policy in the base, which returns 101 from `/usr/sbin/policy-rc.d`. The setup environment needs fresh private namespaces, an isolated network, minimal temporary proc/device mounts, a bounded lifetime, and no host service sockets or credentials. The exact preparation spec and timeout handling need review.
2. Before configuration, preseed `iproute2 iproute2/setcaps boolean false` in the **staging root's** debconf database. The verified package template defaults to false. The verified postinstall script can add file capabilities when this setting is enabled. Check the actual file after configuration. This makes the preparation independent of any behavior that ignores file capabilities at worker exec. [Linux file capabilities](https://man7.org/linux/man-pages/man7/capabilities.7.html).
3. Replay the local-only APT simulation in the preparation root and compare the selected versions and prior versions to the lock. For the reviewed configuration step, use the same explicit archive paths and phase flags apart from simulation. Keep source and index inputs empty. Configure noninteractively and retain output and status under the bounded supervisor. Require clean dpkg audit and all 32 exact version records in installed state. Preserve a failed staging tree for inspection before considering a fresh attempt.
4. Stop and reap the preparation task, remove all temporary mounts below the staging root, then inventory the quiescent root from the trusted host. Check the [payload digests](WORKER_INPUTS.md#byte-evidence) against the resolved interpreter, loader and `ip` paths. Check that the resolved `ip` file carries no `security.capability` xattr. Seal the complete inventory and its digest outside the root. Use the measured tree as input to later worker configuration review.

The preparation task runs Ubuntu package configuration before screening. The worker runs the separate read-only observation probe after its own review and authority. The apt simulation, script inspection and code fixtures below did not execute either task.

## Inventory and host reads

[rootfs_inventory.py](rootfs_inventory.py) records sorted paths, content digests, permissions, ownership, modification times, xattrs and link identities. Its completeness record is emitted after traversal and mount checks. Preserve it with the inventory hash. Root-relative link resolution stays within the recorded guest paths, including absolute symlink targets. The helper rejects nested mounts, external hard links and special files. This binds the measured staged output. Independent package configurations can generate different times and bytes.

A temporary file-only replay of the verified payloads and recorded symlinks resolved `/usr/bin/python3`, `/usr/sbin/ip` and `/lib64/ld-linux-x86-64.so.2` to their three locked byte digests. The replay exercised the resolver with the actual candidate payloads. It left the configured-rootfs checks open.

[host_process_observer.py](host_process_observer.py) adds actual proc reads to the prior [receipt-binding design](OCI_RUNTIME_CANDIDATE.md#source-only-receipt-binding). The caller supplies the task PID from the trusted runtime and keeps the same pidfd and proc directory open. The observer checks pidfd identity and liveness, bounds proc reads, records status and namespace links, and samples the start-time field around the reads. It can independently read descriptor targets for host-only adjudication. The next integration needs actual containerd task binding, cross-UID observations, channel policy, cgroup and topology checks, outer timeout and cleanup, and sealing. [Linux pidfd semantics](https://man7.org/linux/man-pages/man2/pidfd_open.2.html).

**42/42 tests passed**, including five inventory fixtures and three read-only tests against a same-UID inert child. These tests do not attest to cross-UID reads, T2 isolation, a configured worker rootfs or HOST-1. HOST-1 remains undispatched.
