# RI-HOST0 — read-only guest inventory, continuation

Owner relayed three VirtualBox terminal screenshots after P0-R1 startup/evidence checkpoint cb24b8161e620025fe2aaff057cb1eaa3779ca03. **OWNER_RELAYED_OBSERVATION / NOT_INDEPENDENTLY_ATTESTED / PREVIEW_DISABLED.** No guest operation by Project Lead. No sudo, installation, service creation, configuration change or task launch reported in the supplied command transcript.

| Command | Transcribed observation |
|---|---|
| hostname | ri-host0 |
| uname -r | 6.8.0-155-generic |
| systemctl --version | systemd 255 (255.4-1ubuntu8.18); default-hierarchy=unified |
| python3 --version | Python 3.12.3 |
| readlink -f /usr/bin/python3 | /usr/bin/python3.12 |
| sha256sum /usr/bin/python3 | 6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410 |
| cat /sys/fs/cgroup/cgroup.controllers | cpuset cpu io memory hugetlb pids rdma misc |
| cat /sys/fs/cgroup/cgroup.subtree_control | cpuset cpu io memory pids |

Screenshot SHA256 identities (original supplied WebP bytes inspected locally; images not uploaded to repository):
- image(8).webp: d1b9a20bcae139a64bec68dd337ce549e75620452cafb103d6009ae72043ea7e
- image(9).webp: 38c98f62dc05a507c78f7c26cca7ba75237094d9e657deec896aa67d32a36d9d
- image(10).webp: e110c26a5fac47b7326f693a91cf02e1042ba56f97c5d49148b2f16e32c85ba9

CPU, memory and pids are available and enabled at the hierarchy root. This is not evidence of exact delegation to a dedicated prospective preparation service. Other enabled controllers at the root are not themselves a violation of the exact task delegation contract. Python version matches the targeted CI runtime version, not necessarily the same binary or dependency set. The owner-relayed interpreter digest has not yet been independently checked against the Ubuntu package payload; startup dependency closure, boot identity, actual service properties and runtime attestation remain open.

Next read-only intake: installed Python/systemd package versions, existing service's observable delegation property names/values (containerd.service as a reference, not the prospective service), and system.slice controller availability/readback. Missing/unavailable properties are not inferred. No new unit or workload authorized. FZ-PRECHECK remains BLOCKED.

## Second read-only intake — Python package versions and delegation readback

Owner supplied one additional terminal screenshot (PNG SHA256 `e2f7e8db88d02def6fb2fd237ef637db19112ad95815ad39baf735d901316a95`, locally computed; image not committed).

| Command / field | Owner-relayed observation |
|---|---|
| libpython3.12-minimal:amd64 | 3.12.3-1ubuntu0.18 |
| libpython3.12-stdlib:amd64 | 3.12.3-1ubuntu0.18 |
| python3.12-minimal | 3.12.3-1ubuntu0.18 |
| containerd.service Delegate | yes |
| containerd.service DelegateControllers | cpu cpuset io memory pids |
| containerd.service DelegateSubgroup | empty value |
| system.slice/cgroup.controllers | cpuset cpu io memory pids |
| system.slice/cgroup.subtree_control | cpuset cpu io memory pids |

The installed systemd 255 exposes all three requested delegation property names. Existing containerd service shows a broader controller set and no configured subgroup; it is a reference observation, not the planned preparation service and not a failure of the guest. A future reviewed preparation unit must have exactly cpu, memory, pids and observer subgroup, not inherit containerd's values. Availability/enabled at system.slice corroborates the prerequisites but does not prove per-unit delegation, mount protection, or cleanup. Exact Python package versions now identify the intended package provenance checks; no independently authenticated archive or complete dependency measurement claimed. Next read-only checks: actual isolated interpreter flags and sys.path, local package verification (not independent archive authentication), and reference service watchdog property readback. No preview authorization or guest changes.

## Third read-only intake — isolated interpreter and local package check

Owner supplied terminal screenshot, original PNG SHA256 `08486c42de6e2b92ecadcba3e65b7f101d964b2880ad18e6111dc86f68970700`, locally hashed, not committed. Observations from `python3 -I -S -B -c 'import sys; print(sys.flags); print(sys.path)'`:
- isolated=1, ignore_environment=1, no_user_site=1, no_site=1, dont_write_bytecode=1, safe_path=True.
- sys.path in order: /usr/lib/python312.zip, /usr/lib/python3.12, /usr/lib/python3.12/lib-dynload. No repository, current directory or user site reported.
- `dpkg -V python3.12-minimal libpython3.12-minimal libpython3.12-stdlib` returned to prompt without visible output. No discrepancies reported by this local database check; exit code not recorded. Not independently authenticated package bytes, complete filesystem inventory, or pre-start trust. -B does not prohibit reading existing bytecode. The listed ZIP path must be checked for existence/identity; sys.path alone does not establish that every listed object exists or is trusted.

Next narrow read-only intake: path metadata (including normally absent ZIP), dynamic dependency listing, existing containerd unit watchdog property names/values for reference. Do not start or create a service, install packages or grant privilege. All observations remain owner-relayed, not independent live attestation; preview disabled and FZ-PRECHECK blocked.

## Fourth read-only intake — Python library paths, direct dynamic dependencies, watchdog property readback

Owner supplied terminal screenshot, original PNG SHA256 `e3179a7eb75285e89f43f463e9c9b549ff23e13955fa0826458520c847d2a466` (computed from mounted original bytes; image not committed).

- `ls -ld /usr/lib/python312.zip /usr/lib/python3.12 /usr/lib/python3.12/lib-dynload`: ZIP absent; both directories root:root, drwxr-xr-x (0755). This is an endpoint metadata observation, not recursive verification of contents.
- `ldd /usr/bin/python3.12`: linux-vdso.so.1 (kernel-provided), libm.so.6 => /lib/x86_64-linux-gnu/libm.so.6; libz.so.1 => /lib/x86_64-linux-gnu/libz.so.1; libexpat.so.1 => /lib/x86_64-linux-gnu/libexpat.so.1; libc.so.6 => /lib/x86_64-linux-gnu/libc.so.6; /lib64/ld-linux-x86-64.so.2. No unresolved dependency visible. Addresses omitted as irrelevant. Direct interpreter dependencies only, not a complete dynamic closure of imported extension modules or independently authenticated package provenance.
- Existing containerd.service observed via systemctl show:

| Property | Observed value |
|---|---|
| Type | notify |
| Restart | always |
| TimeoutStopUSec | 1min 30s |
| RuntimeMaxUSec | infinity |
| KillMode | process |
| SendSIGKILL | yes |

These values establish the available property names and examples of systemd's formatting in the installed guest; they are reference measurements of containerd only. They do not specify or attest the future preview unit. Retain exact preview constraints from PREVIEW_LAUNCHER_REVIEW.md (Type=exec, Restart=no, KillMode=control-group, SendSIGKILL=yes, 120 s runtime and 15 s stop timeout). No reason to modify containerd. Next last minimal inventory batch: dependency package versions and reference unit identity/core/path property names. Then desk-review actual property parsing and trusted startup requirements; no creation/start of service or task, sudo or LAB-0 implied. Evidence remains owner-relayed, PREVIEW_DISABLED, FZ-PRECHECK_BLOCKED.

## Fifth read-only intake — dependency package versions and service identity properties

Owner supplied terminal screenshot, original PNG SHA256 `ae252d07a535cd6fb1e9740532accbb8e9783f711e1683b32ea07920c26e8ba2`, computed from mounted uploaded bytes. Image not committed.

| Package | Reported installed version |
|---|---|
| libc6:amd64 | 2.39-0ubuntu8.13 |
| libexpat1:amd64 | 2.6.1-2ubuntu0.9 |
| systemd | 255.4-1ubuntu8.18 |
| zlib1g:amd64 | 1:1.3.dfsg-3.1ubuntu2.3 |

Existing containerd.service reference observations:

| Property | Observed value |
|---|---|
| MainPID | 686 |
| Slice | system.slice |
| ControlGroup | /system.slice/containerd.service |
| LimitCORE | infinity |
| User | empty |
| ReadOnlyPaths | empty |
| Id | containerd.service |

The guest exposes the requested identity, slice, cgroup, core limit and path property names. Empty User is a literal observation, not an observed numeric UID; empty ReadOnlyPaths does not establish the required protected ancestor views. PID 686 is a momentary reference observation only. The prospective preparation unit must satisfy its own contract; do not copy these containerd values or modify that service.

**Initial read-only inventory complete for desk-review purposes.** This is sufficient to resume source preparation, not sufficient for independent runtime authentication or authorization. Next source work: normalize reviewed systemd 255 property output without conflating requested configuration, live kernel readback and terminal evidence; bind exact interpreter and authenticated runtime/source dependencies before startup; preserve explicit absent/indeterminate cases. Package versions identify candidate archive records, not authenticated installed bytes. Full dependency closure and production layer-to-tree attestation remain open, as do exact preparation-unit observation, external custody, owner base-trust decision and independent review. No further routine guest commands requested at this checkpoint; no sudo, service creation, package operations, preview or LAB-0 authorized. FZ-PRECHECK BLOCKED.
