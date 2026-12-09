I'll start by fetching the proposal.

I read the proposal (24 lines, commit c3168f6). I could not read the linked diagnostic, inspection or BUILD-boundary documents because the fetch tool was rate-limited, so this review covers the proposal text alone. I ran nothing, touched no repository or host, and sent no traffic. Kernel details below are from memory and should be confirmed on the target host.

## Verdict

The three-way split is sound as a way to separate claims, but the three are not independent layers.

- **State** (inactive fallback interface): an observation at one moment.
- **Usable path:** the property you actually care about, which is semantic and spans link, address, route and rule.
- **Authority:** what can change the state or path afterward.

The proposal's own wording ("conservative topology proxy", "snapshots do not prove continuity") is correct. Two refinements are needed.

1. **Authority is relational.** A capability snapshot says what a process holds, not over which objects. CAP_NET_ADMIN in a userns that owns only a fresh empty netns is close to harmless. The same capability in the init userns is not. The dangerous cases are cross-namespace handles: inherited fds, `/run/netns/*` bind mounts, same-uid processes that can be ptraced, and `pidfd_getfd`. The spec should define retained authority as (capability, reachable object) pairs.
2. **For a freshly created netns, sit0 is mostly a distraction.** A UP, addressed sit0 still encapsulates over the same netns's IPv4 stack, which has only lo. Namespace provenance, inherited handles and non-IP channels matter more than fallback-device parsing. The sit0 variant is reasonable as defense in depth, but it should not be presented as the main control.

## Counterexamples

**To "lo-only implies no external path":**
- Existing filesystem channels. Pathname AF_UNIX sockets (dbus, systemd, docker.sock, ssh-agent) are not netns-scoped. Network filesystems keep using the mounter's netns: NFS, CIFS, 9p, FUSE and virtiofs I/O works from inside an isolated netns.
- AF_VSOCK is global by default on older kernels, so a VM guest-to-host channel survives. WSL-style interop is the same class.
- Inherited fds. A socket created before `unshare` keeps working. This includes stdin, stdout and stderr if they are sockets.
- `/sys/class/net` shows the netns of whoever mounted sysfs. A worker in a new netns can read a stale host listing, which makes it bad evidence.
- A device named `lo` that is not loopback. Check ARPHRD_LOOPBACK, IFF_LOOPBACK, ifindex 1, and the absence of LINKINFO, IFLA_LINK and IFLA_LINK_NETNSID.

**To "inactive fallback is stable":**
- Fallback devices appear when the module is loaded. Pernet registration populates existing namespaces, so a lo-only netns can gain sit0, tunl0, ip6tnl0, gre0 and similar after an autoload. This is drift without any worker action.
- The sit0-only allowance is narrow. Other fallback devices belong to the same class, and the spec should either generalize or state that it rejects them deliberately.
- Admin DOWN is the right criterion (the proposal correctly rejects carrier and operstate). Retained addresses on a down device are still a separate check.

**To "dropped authority":**
- Euid ≠ 0 alone is insufficient. Check real, effective, saved and fs uid and gid, plus supplementary groups (`setgroups([])`), since a group like `docker` is authority.
- A pre-exec capability check does not describe the worker. `execve` recomputes capabilities, and file capabilities on the interpreter can reintroduce them unless no_new_privs is already set. Verification must be post-exec.
- Ptrace and `pidfd_getfd` are not stopped by a netns. A same-uid host process can be reached when Yama ptrace_scope is 0, which yields a host-netns socket.
- Unprivileged-userns mode hands the creator full capabilities inside its own userns. If the uid maps to 0, they survive `exec`. Mapping to a nonzero uid avoids this.
- `.pth` files, `sitecustomize` and `PYTHON*` environment variables run code before "lab imports". An in-worker gate placed after `site` is too late.
- Setsid or double-fork escapees outlive the watchdog and make the post-snapshot misleading.

**To the snapshot pair:** two snapshots miss transient up/down changes. Netlink dumps can also be interrupted (NLM_F_DUMP_INTR) or truncated, and a retry can return a different answer.

## Missing requirements

1. **A formal predicate.** Define P_path(ns) as "no non-loopback IPv4 or IPv6 route, address or UP link exists", then define a three-valued result (PASS / FAIL / INDETERMINATE) per sub-check. INDETERMINATE must never collapse to PASS. This is what EOPNOTSUPP handling needs: without multiple tables there are only the implicit rules, and that must be established from evidence, not assumed.
2. **Evidence provenance.** Use a netlink socket created inside the target netns (sockets stay bound to their creating netns). Do not use sysfs or a mismatched probe. Compare `/proc/self/ns/net` inodes. Use a pidfd and `/proc/<pid>/stat` starttime to avoid pid reuse.
3. **Strict netlink parsing.** Check NLMSG_DONE, NLMSG_ERROR and NLM_F_DUMP_INTR, with bounded retries and a large enough receive buffer. Classify attributes as ignorable or semantic and reject unknown semantic ones. Record the kernel version, because new IFLA attributes will otherwise cause false rejects. Both address families, all route tables, and any nexthop-object, RTA_VIA or multipath fields must be covered.
4. **Continuous drift detection.** Subscribe to RTMGRP link, address and route events on that socket. Treat ENOBUFS as failure. This is stronger than two snapshots, though it still relies on the trusted-host assumption.
5. **An fd and environment policy.** Close everything except a whitelist (control pipe, launcher-owned redirects for 0/1/2), run with `env={}`, and set rlimits, `PR_SET_DUMPABLE=0` and a minimal cwd.
6. **A non-IP channel inventory,** read-only: `/proc/self/mountinfo` filesystem types, `/run/netns`, reachable sockets, `/dev/vsock`, `/proc/modules`, the Yama ptrace_scope value, and uid/gid and groups.
7. **A process-tree guarantee.** Use `PR_SET_CHILD_SUBREAPER` or a PID namespace, plus a leftover-process check at the end.
8. **Evidence integrity.** The evidence directory should be unwritable by the worker uid, with hashes recorded in order.
9. **A hardening option, not a requirement.** A seccomp filter denying `socket()` for everything except AF_UNIX, and denying `setns`, `unshare` and `pidfd_getfd`, would be an enforcement layer independent of topology. It needs hand-built BPF via ctypes. Treat it as optional.

## Launcher design (Python 3.10+, no iproute2 or capsh)

**Stdlib constraints.**
- `os.unshare` and `os.setns` only exist from 3.12, so 3.10 needs `ctypes` for `unshare`, `prctl` and the capability syscalls.
- glibc has no `capset` wrapper, so use `syscall()` with arch-specific numbers or avoid `capset`.
- Netlink is available through `socket.AF_NETLINK`. `/proc/self/status` supplies the CapInh/Prm/Eff/Bnd/Amb, NoNewPrivs and Uid/Gid/Groups fields. A missing field must fail closed.

**Two modes, both needing host support.**
- **A: privileged launcher.** `unshare(CLONE_NEWNET)` in a forked child.
- **B: unprivileged launcher via userns.** `CLONE_NEWUSER|CLONE_NEWNET`, mapping the caller's uid to a nonzero uid. Some distributions restrict this through AppArmor. If so, the result is BLOCKED, per the proposal.

**Sequence in the child.**
1. Record the netns inode, then drop the bounding set up to `cap_last_cap` (needs CAP_SETPCAP).
2. Set securebits NOROOT and clear ambient.
3. `setgroups([])`, then `setresgid`, then `setresuid` to a nonzero id.
4. Set NNP.
5. Exec `python -I -S -E bootstrap`, which blocks on a control pipe.

**Verification and release.**
- The parent verifies after exec, from outside: `/proc/<pid>/status`, `ns/net`, the `fd/` listing, and parent/child binding.
- Only then does it release the worker.
- It runs the isolation checks before and after the work. Failure of any check, including the process-tree check, produces BLOCKED.

## Non-inference tests

Each test pairs a forbidden inference with synthetic evidence that must not produce PASS. The tests use recorded fixtures and read-only inspection only.

| Forbidden inference | Test |
|---|---|
| Name `lo` means loopback | Device named `lo` with the wrong type or flags |
| Operstate or carrier DOWN means admin DOWN | IFF_UP set with carrier absent |
| Empty dump means no routes | EOPNOTSUPP, truncated, DUMP_INTR, or error-then-empty responses |
| Rule dump unsupported means no rules | EOPNOTSUPP without independent kernel evidence |
| Euid ≠ 0 means no authority | Saved uid 0; nonempty ambient; nonempty bounding set with NNP unset; privileged supplementary group |
| Pre-exec caps equal post-exec caps | File-capability interpreter fixture |
| Different netns inode means isolated | New netns holding an inherited external socket fd |
| Sysfs listing reflects the worker's netns | Stale sysfs from another netns |
| No IP path means no external path | fixtures for network-filesystem mounts, `/run/netns` entries, vsock presence, same-uid host processes with Yama 0 |
| Two clean snapshots mean continuous isolation | Transient up/down between snapshots; ENOBUFS on the event socket |
| Unknown attribute is harmless | Unknown semantic IFLA or IFLA_INFO_DATA attribute |
| Interface listing is stable | Module-autoload-adds-sit0 fixture between pre and post |
| Worker exited means no processes remain | Orphaned detached descendant |

The proposal's own test list already covers about half of these. The gaps are mostly the ones in the last column of the counterexamples above: the non-IP channels, the post-exec capability check, stale evidence sources, drift between snapshots, and orphaned descendants.

One policy point: the proposal rightly says to select another trusted Linux host rather than waive checks. I agree, and would add that the spec should record which tier of claim each host reaches (topology-only versus topology plus structural authority argument), so a weaker host can never silently satisfy the stronger claim.