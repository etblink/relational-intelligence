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

## Preview and runtime installation

The owner ran the APT simulation and then installed the two exact packages above inside the guest. The preview and install reported two additions, zero upgrades and zero removals. Post-install inventory reported the exact package versions, `containerd.service` active, and available root cgroup v2 controllers `cpuset cpu io memory hugetlb pids rdma misc`. Runc's feature report showed seccomp enabled. Controller delegation, outcome of process policy enforcement and live observation remain unverified.

The guest reported the following file digests. Comparison with the payloads from the matching Ubuntu packages confirmed all three byte identities.

| Binary | SHA-256 |
| --- | --- |
| `/usr/bin/containerd` | `98c9cd5187f7ab79faaaa77b22beb552176ce92c23714c1658f7f2e9e4a3a789` |
| `/usr/bin/containerd-shim-runc-v2` | `829872308fa6e53307352057df6f8d493e5d0ad8ed44c458c05af7eb91d50243` |
| `/usr/sbin/runc` | `bdce4d45b2dd217491db8a98c8484b161e225ce49c15ebc1ba42077fb7c07d50` |

Verified the signature on the Ubuntu `noble-updates` InRelease dated 2026-12-10 06:06:05 UTC against the separately published [2018 archive-key fingerprint](https://lists.ubuntu.com/archives/foundations-bugs/2020-June/423313.html), `F6ECB3762474EDA9D21B7022871920D1991BC93C`. The InRelease SHA-256 was `64532e02286998b00efd02e824c8a4c90212906649fc3fc48d68c365079d1023`. Its signed SHA-256 table bound the [amd64 main Packages.xz](https://us.archive.ubuntu.com/ubuntu/dists/noble-updates/main/binary-amd64/by-hash/SHA256/9cce6ba8ae7f848cb83daaf2fc181f02ad8ac0d223b44052065ac57f74093bae) to `9cce6ba8ae7f848cb83daaf2fc181f02ad8ac0d223b44052065ac57f74093bae`. The exact version and architecture records gave the following package SHA-256 hashes, independently matched. This authenticates the recorded archive payloads. The mirror retrieval may change as the archive advances.

| Verified Ubuntu archive payload | SHA-256 |
| --- | --- |
| [containerd amd64](https://us.archive.ubuntu.com/ubuntu/pool/main/c/containerd-app/containerd_2.2.1-0ubuntu1~24.04.4_amd64.deb) | `213089e5957d1ea6554b312f8e69869229017fc962ef4f6950228d7160fef2e9` |
| [runc amd64](https://us.archive.ubuntu.com/ubuntu/pool/main/r/runc-app/runc_1.3.4-0ubuntu1~24.04.1_amd64.deb) | `6ddd64ed7ef1693dd95620a2b1148a4187ef4fe0819c3c3049fad9385ecfd5dc` |

The downloaded archive bytes were inspected without executing the payloads. VM-side evidence came from the owner and was compared to the independently authenticated package payloads. The service being active and the build exposing seccomp are host intake evidence.

## Local daemon response

The owner reported a successful administrative `ctr version` query addressed to `/run/containerd/containerd.sock`. The socket reported mode `0660` and owner/group `root:root`. The client and server both reported 2.2.1. Systemd reported the daemon command as `/usr/bin/containerd` and PID 1337 at that observation. The PID is transient. The binary provenance above, rather than the blank upstream revision in the version output, identifies the Ubuntu binaries. This confirms a responsive local endpoint under the existing operator path. An actual screen must still rebind the live daemon and its configuration under the reviewed supervisor.

## Next boundary

The host runtime packages are separate from the worker rootfs and package-snapshot obligation. [OCI pre-start checks](OCI_RUNTIME_CANDIDATE.md#source-only-oci-bundle-checks) are prepared for adapter review. Complete the exact worker preparation and live supervisor source before requesting authority for the inert screen. HOST-0 remains incomplete, FZ-PRECHECK remains blocked, and HOST-1 is undispatched.
