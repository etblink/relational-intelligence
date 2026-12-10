# HOST-0 — exact-source review and host feasibility

**Subsequent design.** [Explicit OCI task and host observer candidate](OCI_RUNTIME_CANDIDATE.md) evaluates a prospective runtime path under the existing worker contract.

2026-12-10 Pacific. L1-FREEZE / [#32](https://github.com/etblink/relational-intelligence/issues/32). **SOURCE_DRAFT / HOST-0 INCOMPLETE / FZ-PRECHECK BLOCKED.** The reviewed baseline is [a341cdb](https://github.com/etblink/relational-intelligence/commit/a341cdb20afc8558e88c816611cd78e4000cab24). The [T2 contract](../network-isolation-review-disposition.md) and [hosted feasibility design](../hosted-execution-design.md) control. The review used a separate AI context with shared tools. The reviewer independently matched the baseline blobs and reproduced its 16 inert tests. Actual host behavior and independent final acceptance remain pending.

## Hosted Docker decision

**Do not select conventional rootful Docker 28.0.4 for screening under the present worker contract.** Its implementation supplies the worker's primary group as an OCI additional group even when inspect reports empty `HostConfig.GroupAdd`. When rootful runc can call `setgroups`, its implementation includes that OCI value in the supplementary group list. A worker started as `65532:65532` is thus expected to report `Groups: 65532` even without any other group. The current contract requires a literally empty list. This is a version-scoped source deduction. No selected runner or worker has been observed. [Moby OCI user construction](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/daemon/oci_linux.go#L181-L209), [runc OCI conversion](https://github.com/opencontainers/runc/blob/v1.2.5/utils_linux.go#L83-L85), [runc group application](https://github.com/opencontainers/runc/blob/v1.2.5/libcontainer/init_linux.go#L510-L529).

The live observation path is a second selection requirement. Linux applies cross-process access checks to namespace and FD links. The worker and ordinary runner supervisor have distinct identities. No existing observer with the required read access has been established on the candidate host. A daemon-bound netns object can help verify network identity if readable, but it cannot supply the worker's other namespace identities or descriptor inventory. [Linux namespace access](https://man7.org/linux/man-pages/man2/ptrace.2.html), [FD access](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html), [Moby inspect network fields](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/daemon/inspect.go).

| Obligation | Candidate evidence under existing permissions | Selection limit |
| --- | --- | --- |
| Live worker identity | Exact container ID, daemon PID, host starttime, `NSpid` and pidfd liveness, checked around observations | Missing binding data or process exit during the check is indeterminate. A pidfd carries identity, without conferring procfs read access. |
| Process authority and limits | Host proc status and limits where readable, reconciled with worker receipt | Empty supplementary groups, capability and seccomp checks stay literal. Actual proc visibility depends on host/runtime configuration. |
| Namespace and descriptor identity | Host namespace and FD link checks; trusted daemon sandbox identity as supplementary netns evidence | An inaccessible mandatory link or inventory leaves a gap. PID and config alone do not establish these observations. |
| Cleanup | Daemon exit state, pidfd readiness, and a bound cgroup membership and population check under the outer watchdog | Require evidence tied to the exact live cgroup. Missing path or CLI exit alone is insufficient. |

[Linux proc entries](https://github.com/torvalds/linux/blob/v6.8/fs/proc/base.c#L3248-L3315), [pidfd behavior](https://man7.org/linux/man-pages/man2/pidfd_open.2.html), [cgroup v2 population](https://docs.kernel.org/admin-guide/cgroup-v2.html#un-populated-notification).

## Source review disposition

| Finding at a341cdb | Disposition |
| --- | --- |
| `SecurityOpt` alone misses `systempaths=unconfined` because Docker CLI maps it to empty lists | Pre-start source now requires Docker 28.0.4's default masked and read-only paths and allows the corresponding host-dependent CPU thermal masks. Empty lists, missing defaults and overrides are rejected. |
| Runtime, userns, cgroup parent, mount options, resource overrides and running network fields could drift | Candidate explicitly names `runc`. Pre-start checks both bind request and registered mount summary, forbids the reviewed override cases, and requires no pre-existing sandbox or published ports. Daemon defaults, actual runtime binary identity, staging and live verification remain prerequisites. |
| Config digest does not identify the bare launch argument across Docker image stores | Candidate config-ID launch is scoped to the classic store. Require independently observed backend and local image resolution before any launch. A containerd-backed candidate needs its own mapping of launch target, platform manifest and config before review. |
| `Config.Env` omits runtime-added environment | `Config.Env` binds the configured PATH. The trusted supervisor must account for Docker-generated values such as `HOSTNAME` before `env -i`, and verify the post-clear worker state. |
| Docker attach can return normally on partial frame EOF, and local stream caps do not bound Docker CLI's internal frame allocation | Full supervisor transport remains open. Require a bounded capture boundary and strict framed or application-record completeness, plus container exit and cleanup reconciliation independent of the CLI. Treat any truncation and missed observation as indeterminate. |
| Platform uniqueness ignored additional descriptor qualifiers | Registry verifier now detects overlapping Linux amd64 descriptors even if they carry qualifiers, and requires explicit review of qualifiers on the chosen descriptor. |

[Docker CLI path override](https://github.com/docker/cli/blob/v28.0.4/cli/command/container/opts.go#L951-L968), [Moby installed path defaults](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/daemon/create_unix.go#L35-L43), [classic resolver](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/daemon/images/image.go#L200-L213), [containerd resolver](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/daemon/containerd/image.go#L132-L166), [daemon environment](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/container/container.go#L767-L798), [attach demultiplexer](https://github.com/moby/moby/blob/6430e49a55babd9b8f4d08e70ecb2b68900770fe/pkg/stdcopy/stdcopy.go#L104-L160).

## Registry provenance

The [live Docker Hub tag API](https://hub.docker.com/v2/namespaces/library/repositories/ubuntu/tags/noble-20261120.1) corroborated the exact index and platform digests. A direct metadata-only registry request using [registry_metadata.py](registry_metadata.py) recovered all three exact bodies. Each matched its pin and the verifier bound the unique Linux amd64 index descriptor to the platform manifest and the manifest to the base image config. The direct manifest body declares OCI media type. The generated report used a Docker schema-2 media label, so use the media type recorded in the verified body for replay.

| Exact response | Bytes | SHA-256 |
| --- | ---: | --- |
| [OCI index](registry/index.json) | 6688 | `168a88cc61bdd95c8f871e3903d4e0a525e340c2b28a70dadd6d1503ecc7c391` |
| [Linux amd64 OCI manifest](registry/manifest.json) | 424 | `b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486` |
| [Base OCI config](registry/config.json) | 2052 | `c847a562cd51fccc7a4a756c7afe6fba01e5249a7c8d611e7501137f4bcbb7bd` |

The config establishes the published base identity. The compressed layer, signed package snapshot and dependency closure, local prepared image ID and runtime file identities remain unresolved. For snapshot candidate `20261210T080000Z`, the `noble` and `noble-updates` signed index requests returned HTTP 500 and 502, and the `noble-security` request timed out. A `20261203T080000Z` fallback snapshot request returned HTTP 503, while the regular mutable archive returned an unverified signed envelope. No snapshot or package versions have been selected. The metadata command uses an ephemeral public pull token and requests only the three pinned bodies. No image layers or packages were pulled. [Ubuntu Snapshot Service](https://snapshot.ubuntu.com/), [Ubuntu archive verification](https://documentation.ubuntu.com/security/software-integrity/archive-verification/).

```sh
timeout 60s python3 -E -s -B registry_metadata.py ./verified-base-metadata
```

The source uses per-request timeouts and bounded reads. The command supplies an overall deadline. Targeted reassessment found that automatic urllib redirects drained the redirect body before following it. The revised client only follows HTTPS redirects for the config blob, caps the redirect count, closes the redirect body without reading it, and drops the bearer. Inert fixtures cover these behaviors. A second live metadata retrieval with the corrected client returned the same three verified bodies.

## Boundary and test record

All five Python files compiled under CPython 3.12.16 and passed the Python 3.10 grammar check. **21/21 non-inference test methods passed**, including the original bounded worker helper checks, configuration drift controls, overlapping platform descriptors, the public metadata transport fixtures and an offline replay of the three verified registry bodies. [Reproduction command](PRESTART_REVIEW.md#pre-start-predicates-and-controls). No Docker command, workflow dispatch or laboratory execution took place.

Retain the empty supplementary group requirement and seek an existing eligible runtime/operator combination that can meet both it and the observation requirement. A future alternative may warrant a narrowly authorized permission-only diagnostic. Fix the candidate, source revision, expected effective identities, required reads and outcomes before any such attempt. A prospective change to the supplementary group criterion would require its own review and owner decision, and would leave the independent observation blocker open.

The host transport, watchdog, reaping, and sealing source depends on the selected observation mechanism. This checkpoint does not qualify a host. HOST-1 remains undispatched.
