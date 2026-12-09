# FZ-PRECHECK — external namespace diagnostic (2026-12-09)

Owner-relayed Grok report following the revised standalone probe. Normalized transcription of the supplied diagnostic, not original machine receipt bytes or independently authenticated host evidence.

Original probe remains BLOCKED. Diagnostic exit 0 and no timeout mean the diagnostic reported successfully, not that the original predicate passed. Outer PID 1112, SID/PGRP 1108, UID 0. Outer namespace net:[4026531840]. Child PID/SID/PGRP 1113. Child parent is the outer Python process, not a remaining unshare process. Executable argv prefix: /usr/bin/unshare --net -- /usr/local/bin/python3.10. No reported privilege or security changes and no LAB-0.

| Predicate | Observed values | Result |
|---|---|---|
| Parent namespace equals passed namespace | net:[4026531840] = net:[4026531840] | pass |
| Child namespace differs | net:[4026532250] != net:[4026531840] | pass |
| Interfaces exactly lo | lo, sit0 | FAIL |
| PID = SID = PGRP | 1113 = 1113 = 1113 | pass |

Reported child stdout (normalized JSON):

```json
{
  "assert_child_ns_ne_parent_ns": true,
  "assert_interfaces_exactly_lo": false,
  "assert_parent_ns_eq_argv1": true,
  "assert_pid_eq_pgrp": true,
  "assert_sid_eq_pid": true,
  "assert_sid_eq_pid_eq_pgrp": true,
  "child_comm": "python3.10",
  "child_net_ns": "net:[4026532250]",
  "child_pid": 1113,
  "interfaces": [
    "lo",
    "sit0"
  ],
  "parent_cmdline": "python3 -I -S -B -",
  "parent_comm": "python3",
  "parent_net_ns": "net:[4026531840]",
  "parent_pid": 1112,
  "passed_parent_net_ns_argv1": "net:[4026531840]",
  "pgrp": 1113,
  "proc_net_dev": "Inter-|   Receive                                                |  Transmit\n face |bytes    packets errs drop fifo frame compressed multicast|bytes    packets errs drop fifo colls carrier compressed\n    lo:       0       0    0    0    0     0          0         0        0       0    0    0    0     0       0          0\n  sit0:       0       0    0    0    0     0          0         0        0       0    0    0    0     0       0          0\n",
  "sid": 1113
}
```

Reported stderr empty. Interface counters are zero; this is not proof of absence of connectivity.

## Interpretation and prospective investigation

Linux documents automatic creation of fallback tunnels including sit0 in network namespaces, conditional on kernel configuration. SIT is an IPv6-over-IPv4 tunneling driver. References: [Linux kernel sysctl network documentation](https://docs.kernel.org/admin-guide/sysctl/net.html), [kernel SIT implementation](https://github.com/torvalds/linux/blob/master/net/ipv6/sit.c). These support a plausible explanation, not identification of this exact host's device or connectivity.

The exact predicate in both precheck.py and runner.py remains unchanged. Do not whitelist by interface name, remove the device, modify kernel settings, grant capabilities, or treat the diagnostic as a pass. No host selected. A prospective specification may distinguish verified inactive fallback devices from usable external network paths, but must explicitly define and independently review evidence of isolation under the trusted-operator model. An interface name or zero counters alone is insufficient.

Next: read-only observations inside a fresh namespace under the same launch conditions: detailed link type/flags (administrative UP, not just operational state), tunnel parameters, IPv4/IPv6 addresses, all routing tables and rules, effective capabilities; report any unavailable command. No network traffic, mutation, elevation or lab execution. If the evidence supports a narrower, more meaningful predicate, document its threat model, counterexamples and negative controls, and seek prospective review/owner agreement before changing either gate. Retain the historical BLOCKED result. No WSL installation needed at this point.
