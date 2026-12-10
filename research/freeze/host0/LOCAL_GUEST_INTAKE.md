# HOST-0 — local guest intake and Ubuntu package source check

2026-12-10 Pacific. L1-FREEZE / [#32](https://github.com/etblink/relational-intelligence/issues/32). **CANDIDATE HOST IDENTIFIED / HOST-0 INCOMPLETE / FZ-PRECHECK BLOCKED.** Baseline [d42a1af](https://github.com/etblink/relational-intelligence/commit/d42a1af9f127cd9254269979495e4e63c784a746). The [explicit OCI design](OCI_RUNTIME_CANDIDATE.md) remains prospective.

## Guest observations

The owner set up a local VirtualBox guest named `RI-HOST0`, signed in to it, and reported a read-only inventory. The shell identified Ubuntu 24.04.5 LTS, hostname `ri-host0`, x86-64, Linux `6.8.0-155-generic`, and a `cgroup2fs` mount at `/sys/fs/cgroup`. The operator belongs to the `sudo` group. The root filesystem on the nominal 30 GB virtual disk had 22 GB available. This evidence is owner-relayed. Effective administrator policy, cgroup controller delegation, live cross-UID reads and runtime behavior remain unverified.

## Archive candidates

The VM's cached `apt-cache policy` listed both packages as uninstalled, with `noble-updates/main` amd64 candidates:

| Ubuntu package | Candidate version | Inspected upstream source |
| --- | --- | --- |
| containerd | `2.2.1-0ubuntu1~24.04.4` | [v2.2.1 / dea7da5](https://github.com/containerd/containerd/tree/dea7da592f5d1d2b7755e3a161be07f43fad8f75) |
| runc | `1.3.4-0ubuntu1~24.04.1` | [v1.3.4 / d6d73eb](https://github.com/opencontainers/runc/tree/d6d73eb8c60246978da649ffe75ce5c8bca8f856) |

Containerd 2.2.1 retains the explicit [WithSpec](https://github.com/containerd/containerd/blob/dea7da592f5d1d2b7755e3a161be07f43fad8f75/client/container_opts.go#L315-L326) and [shim Wait](https://github.com/containerd/containerd/blob/dea7da592f5d1d2b7755e3a161be07f43fad8f75/cmd/containerd-shim-runc-v2/task/service.go#L577-L597) paths. Runc 1.3.4 uses the numeric OCI [additional-group list](https://github.com/opencontainers/runc/blob/d6d73eb8c60246978da649ffe75ce5c8bca8f856/utils_linux.go#L76-L82) and [applies it with setgroups when allowed](https://github.com/opencontainers/runc/blob/d6d73eb8c60246978da649ffe75ce5c8bca8f856/libcontainer/init_linux.go#L464-L499). This supports evaluating these distribution versions for the same design, with empty effective supplementary groups still mandatory.

The packaging archives matched the SHA-256 entries in their corresponding Ubuntu source descriptors: containerd `bcd4f512b411a75f5815d1aaaa6277b43e1bbe1966071a1d5022801303ceb107`, runc `172dce51723d51c9d08759d8ca8f48f7cb4b1cfac80dc7e17b9f360833f38055`. The containerd patch queue touches other parts of the client options and OCI helpers, and its hunks leave the inspected explicit-spec and wait functions intact. The runc patch queue touches test files only. This check covers the cited upstream functions and published packaging patch scope. It does not authenticate the source descriptors' signatures, replay the distribution build, or identify any installed binaries. [Ubuntu containerd source descriptor](https://archive.ubuntu.com/ubuntu/pool/main/c/containerd-app/containerd-app_2.2.1-0ubuntu1~24.04.4.dsc), [Ubuntu runc source descriptor](https://us.archive.ubuntu.com/ubuntu/pool/main/r/runc-app/runc-app_1.3.4-0ubuntu1~24.04.1.dsc).

## Next boundary

Preview the dependency changes for these exact candidate versions using APT simulation. Before installation, reconcile the preview, current archive policy and package authenticity. After separately authorized setup, record installed package names, versions and exact daemon, shim and runtime hashes and inspect the local service. Confirm live worker requirements only in a separately reviewed and authorized inert screen. Kernel controller support and live observation remain open. The host packages are separate from the prepared worker rootfs and package-snapshot obligation. No runtime package installation, daemon start, host screening or LAB-0 execution is evidenced by this checkpoint.
