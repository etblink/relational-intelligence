# HOST-0 — base image provenance and pre-start source review

**Subsequent disposition.** [Exact-source review and host feasibility](HOST_FEASIBILITY.md) verifies the raw registry bytes and records review findings against the source pinned below.

2026-12-10 Pacific. L1-FREEZE / [#32](https://github.com/etblink/relational-intelligence/issues/32). **SOURCE_DRAFT / HOST-0 INCOMPLETE / FZ-PRECHECK BLOCKED.** Baseline [b8dca8d](https://github.com/etblink/relational-intelligence/commit/b8dca8dd6cb488aa3ce85b67df29f95b44fb6955). This checkpoint covers the published base identity and source-only checks on registry and Docker inspect inputs. The [hosted feasibility design](../hosted-execution-design.md) and [T2 contract](../network-isolation-review-disposition.md) control. Screening dispatch requires separate authority.

## Base image metadata

Docker Official Images publishes three distinct identities for the `ubuntu:noble-20261120.1` candidate. The `linux/amd64` platform digest matches the prefix reported at the previous checkpoint. The tag is a discovery label.

| Object | Published SHA-256 digest |
| --- | --- |
| OCI index | `sha256:168a88cc61bdd95c8f871e3903d4e0a525e340c2b28a70dadd6d1503ecc7c391` |
| Linux amd64 manifest | `sha256:b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486` |
| Base image config | `sha256:c847a562cd51fccc7a4a756c7afe6fba01e5249a7c8d611e7501137f4bcbb7bd` |

Source: [Docker Official Images generated registry metadata at 5244026](https://github.com/docker-library/repo-info/blob/5244026bcd643e47c30afffa988454cd6532e225/repos/ubuntu/remote/noble-20261120.1.md#L1-L33), Git blob `a265e3a1504557026ed221724cece5f51e36a7d2`. The raw registry documents were unavailable in this environment. The published metadata provides a prospective pin. Independently hash the exact index, platform manifest and config bytes and verify their descriptor relationships before materializing the base. Preserve the registry response bytes and distinguish metadata evidence from direct verification. No image was pulled, built or published.

For the prepared image, prefer an explicit Ubuntu snapshot with signed repository metadata and the complete dependency closure for CPython and iproute2. Start by reviewing `python3` and `iproute2` without recommended extras. The snapshot, package versions and hashes, custody, derived config ID and runtime file identities are unresolved. Include `/usr/bin/env`, its loader, CPython dependencies, standard-library files and the inspection binary's dependencies in the review. The base config ID is a separate field from the prepared image's local config ID.

## Pre-start predicates and controls

The acceptance criterion for these source-only checks is that exact bounded inputs bind the expected identities and configuration, while changed, malformed, ambiguous and missing evidence is rejected. A successful check permits the next supervisor validation stage after all prerequisites are met.

- `verify_base_documents` checks exact byte digests, the unique platform descriptor, sizes, media types and base architecture. It consumes supplied documents without opening a registry connection. The positive test replaces the three trusted digests with digests of inert synthetic documents. The published documents have yet to be replayed.
- `verify_created_container` checks the full ID returned by create, exact name, pinned image and command, created state, identity, namespaces, read-only bind, loader environment, healthcheck, stdin and TTY, privilege requests, resource settings and network configuration. It returns the bound ID only. It does not verify staging immutability, effective security settings or live worker behavior. The pinned daemon/API must supply actual inspect output for comparison.
- The candidate argv explicitly disables the image healthcheck and Docker init wrapper and supplies a minimal loader PATH. Before `env -i` takes effect, inherited image environment would reach `/usr/bin/env` and its loader. The inspect predicate checks the full configured environment against the single explicit PATH entry. The live probe and trusted supervisor must still reconcile runtime-generated environment and namespaces.

| Source | Git blob | SHA-256 |
| --- | --- | --- |
| [host_plan.py](host_plan.py) | `8cd9915ed710cdb72d49106aefed7ac263a8ed09` | `1562ab59e360789f4461252dda4ed9216c0fe14cbaebc360c46ea5e8d83d46c5` |
| [supervisor_preflight.py](supervisor_preflight.py) | `419614b811a9499f464b751a17e15c49384d242c` | `9ce61dcc315db9850869d8e0a371a8556746e7292fc786734fbe023d343da37e` |
| [test_supervisor_preflight.py](test_supervisor_preflight.py) | `ea4c1534ee646952c7e68d766e2a0c2b72340d4b` | `aabe336224ea518288b690ff05832349601347e2ed553f9f0661c6010a3c4fcc` |
| [worker_probe.py](worker_probe.py) | `4f2a13258b0a7f2cf95cff5fb79232e140bf8f6e` | `5151d781a9250d8c371d94cdab2c38f4fd8045b8462509d77cd1e831f1a2f58a` |

CPython 3.12.16 accepted all four files under the Python 3.10 grammar and compiled them. **16/16 unittest methods passed**, including 32 configuration-drift subcases, invalid inspect inputs, exact byte binding, registry relationship controls, worker parser cases, capped streams, a timeout and a simulated uncertain cleanup. Only the bounded capture helper started local inert Python children. No Docker commands, worker entry point, iproute2 calls, workflow dispatch or LAB-0 execution.

From this directory, reproduce the inert suite with:

```sh
python3 -I -B -c 'import sys, unittest; sys.path.insert(0, "."); unittest.main(module="test_supervisor_preflight", verbosity=2)'
```

## Review handoff and remaining requirements

1. Review the pinned four source blobs and this record in a separate context. Challenge the registry descriptor assumptions, Docker inspect field coverage and omission rules, option/inspect correspondence, effective environment, mount identity and the validity of the negative controls. Record findings against the exact commit. Docker 28.0.4 was consulted as a source reference because the Ubuntu 24.04 runner inventory listed that version. The actual runner revision and API remain unpinned. [Runner inventory](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md), [Docker container config](https://github.com/moby/moby/blob/v28.0.4/api/types/container/config.go), [host config](https://github.com/moby/moby/blob/v28.0.4/api/types/container/hostconfig.go), [bind propagation defaults](https://github.com/moby/moby/blob/v28.0.4/volume/mounts/linux_parser.go).
2. Resolve the local prepared image and runtime identities. Select the supported host-side evidence mechanism before wiring the start path. Linux applies ptrace credential checks to `/proc/<pid>/ns/*` and `/proc/<pid>/fd/*`. A normal runner account inspecting a worker running as a distinct UID/GID may be denied even when Docker reports its PID. Establish the available independent evidence under existing permissions. Treat unreadable mandatory evidence as indeterminate. [ptrace access checks](https://man7.org/linux/man-pages/man2/ptrace.2.html), [descriptor link access](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html).
3. Complete and review the runtime-dependent supervisor. The Docker 28.0.4 CLI source connects the output stream before start with `docker start --attach` and leaves stdin unattached absent `--interactive`. On the selected runtime, verify complete bounded output with the none log driver and preserve cleanup independently of the attached CLI. Reconcile exact container and live process identity, namespace and resource evidence, worker exit, absence of remaining work, and sealed records on failure. A missed observation window or uncertain cleanup blocks the result. [Docker start implementation](https://github.com/docker/cli/blob/v28.0.4/cli/command/container/start.go), [start reference](https://docs.docker.com/reference/cli/docker/container/start/).

Review is pending. The host transport, live adjudication, watchdog/reaping, evidence sealing and manual workflow are still open. HOST-0 remains incomplete and HOST-1 is undispatched.
