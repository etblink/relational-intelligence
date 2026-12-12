# HOST-0 review disposition — revision 0.2

2026-12-09 Pacific. PR #51 remains DRAFT; no dispatch or LAB-0. [Owner-relayed reviewer report](../../reviews/CLAUDE_HOST_0_2026_12_09.md) is a normalized record, not exact original file bytes or independent test artifact. Reviewer considered original exact head c45641e28f5e92808e62455dfa7774ef6ee82f2e; verdict not suitable as submitted. Reported syntax/synthetic checks and cross-UID toy are external evidence, not reproduced locally.

## Repairs at source checkpoint 5caab3b968b7a0b5230630b969fd4c663420b7c8

| Path | Git blob |
|---|---|
| hosted/host.py | f780cb0b8a8ec838a3aad26eb52fbde5dea66345 |
| hosted/probe.py | 7baf524c776dcd05bf5e44ee90b263646c99b254 |
| hosted/test_synthetic.py | 2cdb897c2283e0a9871641252d2dd3898bb390f8 |
| external review record | 0aa612e4af7b14a6478fa15a7788f2ee00a82090 |

B2 repaired at source level: exact worker and host key inventories, strict boolean True, before and after check agreement, source hash/exit/stability binding. Synthetic tests cover missing/extra/null/false checks. B3: record initial limits before lowering; Docker --ulimit cpu=1800, fsize=536870912, core=0, nofile=128, nproc=32 soft/hard; original AS=512 MiB lowered in worker. Host /proc/<pid>/limits compared to worker and declared limits, host status cross-check, actual cgroup v2 readback for memory, zero swap, CPU quota/period, pids limit. CPU 1800 is original laboratory contract, 45 seconds screening wall deadline; NOFILE/NPROC new screening-only caps, not yet frozen evaluation policy. No cgroup v1 fallback.

Expanded stored config checks for reviewed runtime runc, private cgroup namespace, no host userns, OOM kill enabled, no sysctls/tmpfs/volumes-from/extra mounts, exact image env/entrypoint/Cmd, no healthcheck and exact ulimits. Stored config recheck is not independent live evidence. Docker cp from created container before start independently hashes probe bytes; host status/limits/cgroup and PID starttime before/after observations complement stored config. No pidfd or continuous drift proof.

Host command execution polls file-backed output sizes and deadlines; no pipe accumulation, but polling permits bounded-time overshoot, not a strict disk quota. SIGTERM/INT/HUP flag, stop process group on command timeout/interruption, finally cleanup known container ID and partial receipt where possible. Cannot guarantee terminal receipt after SIGKILL or a Docker create request completing after interrupted CLI before ID received; disposable VM backstop only. 45-second worker deadline includes start/observation/wait/receipt collection but cleanup may extend beyond it. Full watchdog/process-tree/custody and aggregate staging enforcement remain HOST-2/3. Worker emits partial initial limits and credentials before later errors. Provisioning output digests/length and bounded tails recorded; not complete apt transcripts. Workflow provenance includes workflow SHA/ref, actor, run attempt, runner identity. Canonical JSON receipt hash (without LF) and step summary; logs are not sealed permanent evidence. A skipped/green workflow without matching full receipt never establishes pass.

Tests: committed reproducible stdlib unittest source, no Docker/ip/LAB-0 invocation. Proposed command from checkout: python3 -I -S -B research/freeze/hosted/test_synthetic.py. New exact revision has not been syntax-checked or test-executed by Project Lead: local environment cannot fetch raw GitHub files (DNS failure), connector reads and static source preparation only. Earlier 27 assertions refer to original checkpoint; no claim new test results. Independent exact diff and executable synthetic test review required. No actual Docker run. Existing workflow/Dockerfile and lab0/runner.py/precheck.py unchanged.

## B1 remains a decision blocker

Linux /proc/PID/ns symbolic-link reads are subject to PTRACE_MODE_READ_FSCREDS ([namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html)); cross-UID failure is credible. GitHub documents passwordless sudo on standard hosted Linux VMs ([hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)). Recommend a narrowly scoped **trusted host observer only**: on an owner-authorized disposable GitHub-hosted VM, read the fixed set net,pid,ipc,mnt,user of /proc/<validated live container PID>/ns links with sudo -n /usr/bin/readlink, after unprivileged read fails with permission denied. Validate numeric PID from exact container inspect, bind before/after process starttime and running identity, record exact command and read results, fail closed on error. Do not grant any worker capabilities, use privileged containers, run lab code as root, change sudoers/security settings, or use a privileged shell. This is a proposed explicit exception to prior no-elevation policy for read-only trusted host inspection, not yet implemented or authorized. No command has been invoked. If owner declines, retain INDETERMINATE and seek another compliant observer/host; do not spend a dispatch just to reproduce predictable blocker. B1 remains open. Neither scope approval nor this document constitutes dispatch approval.

## Remaining review

After owner decision, prepare exact minimal namespace-observer diff, verify source hashes and reproducible synthetic tests, obtain targeted independent re-review (including potential benign Docker false rejects, exact runtime/image pin and actual /proc/cgroup semantics). Source fixes are not execution verification. HOST-1 not yet ready; PR #51 remains draft. No T2 qualification or L2 authority.
