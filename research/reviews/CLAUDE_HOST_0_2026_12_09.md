# HOST-0 independent review — owner-relayed report, 2026-12-09

Normalized record of the review supplied in conversation, not original file bytes or independently authenticated test evidence. Reviewed PR #51 head c45641e28f5e92808e62455dfa7774ef6ee82f2e against T2 rev 0.2 and hosted design. Verdict: not suitable as submitted; short repair and re-review before HOST-1. No dispatch, repository modification or LAB-0.

Reported exact source hashes matched HOST_0.md; both Python sources parse under 3.12; manual trigger, contents read, 15-minute job timeout and environment input binding confirmed; /usr/sbin/ip on noble confirmed via symlink. Synthetic tests in reviewer's scratchpad rejected spoof lo, sit0, gateway/nexthop, stray rule, saved UID/fsGID, groups, capability bounding set, NNP/seccomp off, bridge/host PID/added caps/writable root. Missing container_removed or None evidence blocked. Test source not supplied.

Blocking findings:
- B1: cross-UID /proc/<pid>/ns reads denied in reviewer toy test; status, limits and cgroup readable. Live namespace binding becomes None. Current pass path likely unavailable on standard runner. Reviewer proposed explicitly owner-approved narrow sudo -n readlink or accepting INDETERMINATE.
- B2: worker check dictionaries not required to have exact keys; missing checks can vacuously pass.
- B3: initial rlimits not recorded, Docker supported ulimits unset, no host verification.

Additional findings: self-reported worker credentials/limits; repeated Docker config not independent live evidence; config gaps (Tmpfs, UsernsMode, CgroupnsMode, sysctls, custom Runtime, VolumesFrom, OomKillDisable, env/entrypoint/healthcheck); image probe bytes not independently copied; skipped job can appear green; workflow SHA/ref, actor and runner provenance missing; provisioning logs discarded; coarse probe errors; cgroup actual limits unverified, missing NOFILE/NPROC, 1800 CPU vs 45 wall; deadline measured after fact, no SIGTERM path, captured output cap after allocation; snapshots not stable process binding. Large log line no digest/summary/seal, manual retention; no persistent attempt registry acknowledged; earlier 27 assertions not committed.

Minimum repair: choose namespace observer with owner; cross-check status/limits/cgroup; exact inventories; record initial rlimits, set Docker-supported limits and read host /proc limits; extend config checks and reword config recheck; digest and job summary/provenance/SIGTERM partial receipt; commit tests. pidfd/starttime, drift, quota and custody retained HOST-2/3; no inference.

Not verified: Docker/containerd image-store ID, fd types, IPv6 route/rule JSON, swap/pids warnings; checkout pin and base digest unavailable due to access restrictions; doc-only edits not reviewed. Reviewer did not dispatch, modify repo or execute LAB-0. Reviewer's first-person reported findings are not local reproduction.
