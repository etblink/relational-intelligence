# External sit0 inspection — owner-relayed diagnostic, 2026-12-09

Normalized transcription of the report supplied by the owner, not original machine-output bytes. No independent authentication of execution. Fresh network namespace under the previously reported launch: unshare --net; python3 -I -S -B; new session; PATH=/usr/bin:/bin, LC_ALL=C, TZ=UTC. Child net:[4026532250]; parent net:[4026531840]. Reported no packets sent or interface, route, sysctl or capability change.

## Collection and unavailable evidence

ip, capsh, getpcaps unavailable; eight requested ip calls returned [Errno 2] No such file or directory: 'ip'. Alternative read-only RTM_GET* netlink dumps, /proc/net, SIOCGIFFLAGS and SIOCGETTUNNEL. Initial direct SIOCGETTUNNEL on ip_tunnel_parm returned EFAULT (14); repeat via ifreq.ifr_data succeeded. AF_INET and AF_INET6 RTM_GETRULE both returned -95 EOPNOTSUPP. No rule entries returned; rule configuration is UNKNOWN, not proven empty.

## Reported link and tunnel observations

- /proc/net/dev lists lo and sit0 only; counters zero. lo index 1, type loopback, flags 0x8 LOOPBACK (not UP), operstate DOWN, mtu 65536, qdisc noop.
- sit0 index 2, ARPHRD_SIT 776, linkinfo kind sit, flags 0x80 NOARP only (SIOCGIFFLAGS corroborates). UP, BROADCAST, LOOPBACK, POINTOPOINT, RUNNING, PROMISC, ALLMULTI, MULTICAST, LOWER_UP, DORMANT and ECHO absent. Operstate DOWN (2), qdisc noop, mtu 1480, min 1280/max 65555, txqueuelen 1000, link 0, address and broadcast 0.0.0.0, proto_down 0, group/promiscuity 0/0, one tx and one rx queue, carrier attribute 1, carrier changes/up/down 0/0/0, statistics zero. Carrier alone does not establish administrative UP.
- RTM_GETLINK IFLA_IPTUN_* and SIOCGETTUNNEL agree: name sit0, link 0, local and remote 0.0.0.0, ttl 64, tos 0, protocol 41, pmtudisc 0, IPv4 header version 4, ihl 5, frag_off 0 (DF/MF clear), i_flags/o_flags 0, i_key/o_key 0, fwmark 0, encap type/flags/sport/dport all 0. No 6rd prefix, encap limit or collect-metadata attribute present. /proc/net/dev_snmp6/sit0 counters zero; /proc/net/sit absent.
- IPv4/IPv6 RTM_GETADDR empty; /proc/net/if_inet6 empty. No assigned addresses.
- IPv4 RTM_GETROUTE empty; /proc/net/route header only; fib_trie empty and fib_triestat reports zero leaves/prefixes in Main and Local.
- IPv6 RTM_GETROUTE empty; /proc/net/ipv6_route contains one reported kernel null entry (destination/source ::/0, next hop ::, metric 0xffffffff, refcount 1, use 0, flags 0x00200200 RTF_REJECT | RTF_NONEXTHOP, lo):

```text
00000000000000000000000000000000 00
00000000000000000000000000000000 00
00000000000000000000000000000000
ffffffff 00000001 00000000 00200200 lo
```

## Process authority

```text
Uid: 0 0 0 0
Gid: 0 0 0 0
CapInh: 0000000000000000
CapPrm: 000001ffffffffff
CapEff: 000001ffffffffff
CapBnd: 000001ffffffffff
CapAmb: 0000000000000000
NoNewPrivs: 0
Seccomp: 0
Seccomp_filters: 0
```

All 41 bits 0–40 in effective, permitted and bounding sets, including CAP_NET_ADMIN, CAP_NET_RAW, CAP_SYS_ADMIN. Namespace ownership and actual outer platform sandbox boundary not established by this report. No privilege change reported.

## Disposition

Original v2 probe remains BLOCKED under exact lo-only inventory. The observations support the inference that sit0 is an inactive fallback tunnel, not a currently configured route. They are not proof of durable no-network enforcement. Zero traffic counters are not a connectivity test. Unknown routing rules remain unknown. Full privileges add a distinct design concern. No executable change, host selection, qualification or authorization follows.
