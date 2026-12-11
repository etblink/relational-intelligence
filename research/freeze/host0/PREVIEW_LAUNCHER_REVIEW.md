# HOST-0 — read-only preparation launcher

2026-12-10 Pacific. L1-FREEZE / [#32](https://github.com/etblink/relational-intelligence/issues/32). **SOURCE REVIEW PENDING / FZ-PRECHECK BLOCKED.** Baseline [76c2291](https://github.com/etblink/relational-intelligence/commit/76c2291fdc76fd267151c32aebe6bea4b96761ee). This launcher covers the [offline APT preview](PREPARATION_TASK_REVIEW.md). Configuration of the worker filesystem and the HOST-1 screening have separate execution boundaries.

## Input and service checks

[launch_worker_preview.py](launch_worker_preview.py) expects an exclusive root-owned staging directory with mode `0700`. The signed package inputs belong under `inputs/`. The prepared config, package plan and complete extracted base belong under `bundle/`. Install the reviewed Python and shell source in a protected, independently checked location. Keep the entire staging tree, runtime package and installed source quiescent between verification and use.

Generate the preview configuration for a fresh `ri-host0-prep-<32 lowercase hex>` identity at its final absolute path. Independently check the guest extraction against the pinned base layer, including content, ownership, modes, directory metadata, link topology and xattrs. Measure the verified tree with [rootfs_inventory.py](rootfs_inventory.py). Supply that inventory digest and the reviewed entrypoint and OCI configuration digests to the launcher. The launcher computes a fresh inventory and derives the four exact config and plan files again from the base archive, status file and all 32 locked package payloads. It rechecks the installed runc against the [archive-authenticated guest binary](LOCAL_GUEST_INTAKE.md).

The intended outer service uses the following properties. The launcher reads back the service identity and watchdog properties and checks its live cgroup membership. The two ancestor controls must be mounted read-only in the service mount namespace. Pinned runc attempts to enable controllers along the cgroup path, including at the hierarchy root and in `system.slice`. The launcher checks both read-only mount flags before invoking runc. [Pinned runc cgroup creation](https://github.com/opencontainers/runc/blob/d6d73eb8c60246978da649ffe75ce5c8bca8f856/vendor/github.com/opencontainers/cgroups/fs2/create.go#L71-L150), [systemd mount restrictions](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#ReadWritePaths=).

| Property | Reviewed launch value |
|---|---|
| Unit and slice | `<task-id>.service` in `system.slice` |
| Unit type and restart | `Type=exec`, `Restart=no` |
| Delegation | `Delegate=cpu memory pids`, `DelegateSubgroup=observer` |
| Outer timeout | `RuntimeMaxSec=120s`, `TimeoutStopSec=15s` |
| Outer cleanup | `KillMode=control-group`, `SendSIGKILL=yes` |
| Ancestor controller views | `ReadOnlyPaths=/sys/fs/cgroup/cgroup.subtree_control /sys/fs/cgroup/system.slice/cgroup.subtree_control` |
| Supervisor invocation | Root, absolute Python and script paths, Python environment and user site disabled, core limit zero |

## Task and evidence

The supervisor stays in the unit's `observer` subgroup. The runc commands enter the owned `task/launcher` subgroup before exec. The OCI preparation process belongs to `task/worker`, so both fall under the same task cgroup. The preview command uses a private runc state directory, a 45-second deadline, clean environment and closed inherited descriptors. Separate stdout and stderr files retain up to 256 KiB each per command. The supervisor records a timeout, signal or overflow as an incomplete preview. [Systemd delegation](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html#Delegate=).

After the direct child exits, the supervisor checks the task cgroup and kills any remaining population through `cgroup.kill`. It compares runc's listing with the private state directory before deleting an exact stopped task. It then checks absence of runtime state, checks that the cgroup is empty and removes the owned directories. A pass requires the exact preview to exit successfully, a stopped task to be observed, successful deletion and reconciliation, and an empty cgroup without forced cleanup. Ambiguous state yields incomplete evidence and leaves runtime state available for review. The outer service is the watchdog if the supervisor cannot complete its own cleanup. [Kernel cgroup v2 control interface](https://docs.kernel.org/admin-guide/cgroup-v2.html).

The evidence directory is `receipts/<task-id>/` under staging. It contains a durable attempt record, a record written before runc can start, bounded raw command outputs and an atomic final receipt if the supervisor reaches sealing. A missing final receipt or missing cleanup record is incomplete. After a guest attempt, check the systemd exit status, any watchdog event and absence of the unit's cgroup independently before accepting the receipt or advancing preparation.

## Source-check evidence

All **57 HOST-0 tests passed**. New checks exercise separate stream capture, output overflow, timeouts after both descriptors close, interruption, stopped-state reconciliation, ambiguous state, cgroup population parsing, required read-only switches, and watchdog properties. The shell regression check covers the extra argument that had slipped into each of the APT and dpkg-query commands. The Python files parse under the Python 3.10 grammar.

A disposable scratch extraction covered **3,442 archived members** and the staging root. The verification path matched all **32 locked packages**, the four generated config and plan files, and the **3,443-entry** scratch inventory. It rejected changed plan bytes and an unexpected filesystem entry. This fixture used unprivileged extraction, stubbed privileged path checks and a file of synthetic runc bytes. These results cover source and inert fixture behavior. The scratch environment lacks a usable systemd guest and the live delegation, mount restrictions, runc cleanup and read-only APT behavior still require verification on `RI-HOST0`.

Before preview execution, independently review the source commit, guest service properties and mounted ancestor controls, and attest the guest base inventory and exact input hashes. Review the resulting preview receipt before evaluating the configuration phase.
