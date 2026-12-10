"""HOST-0/1 inert screening only; no laboratory imports, inputs or execution."""
import hashlib
import json
import os
from pathlib import Path
import platform
import resource
import subprocess
import sys
import time

UID = 65534
LIMITS = {"as": (resource.RLIMIT_AS, 536870912),
          "cpu": (resource.RLIMIT_CPU, 1800),
          "fsize": (resource.RLIMIT_FSIZE, 536870912),
          "core": (resource.RLIMIT_CORE, 0),
          "nofile": (resource.RLIMIT_NOFILE, 128),
          "nproc": (resource.RLIMIT_NPROC, 32)}
IP = "/usr/sbin/ip"
CHECK_KEYS = frozenset(("nonroot_ids", "no_supplementary_groups", "zero_capability_sets",
    "no_new_privs", "seccomp_filter", "genuine_lo_only", "loopback_addresses_only",
    "loopback_routes_only", "simple_policy_rules_observed", "exact_rlimits",
    "isolated_python", "pid_one", "descriptor_screen", "known_channel_screen", "root_read_only",
    "initial_rlimits"))

def complete_checks(checks):
    return type(checks) is dict and set(checks) == CHECK_KEYS and all(v is True for v in checks.values())


def status():
    return dict(line.split(":", 1) for line in Path("/proc/self/status").read_text().splitlines() if ":" in line)


def ip(*args):
    p = subprocess.run([IP, "-j", *args], capture_output=True, timeout=5, check=False)
    if p.returncode or len(p.stdout) > 65536:
        raise RuntimeError("ip observation incomplete: " + repr((args, p.returncode, p.stderr[:1024])))
    rows = json.loads(p.stdout)
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise ValueError("unexpected ip JSON shape")
    return rows


def topology():
    return {"links": ip("-details", "link", "show"),
            **{f"{family}_{kind}": ip(family, *args) for family in ("-4", "-6")
               for kind, args in (("addr", ("addr", "show")),
                                  ("route", ("route", "show", "table", "all")),
                                  ("rule", ("rule", "show")))}}


def topology_checks(t):
    # Strict lo-only screening; not a general netlink semantics proof.
    links = t["links"]
    lo = len(links) == 1 and links[0].get("ifname") == "lo" and links[0].get("ifindex") == 1 and links[0].get("link_type") == "loopback" and "LOOPBACK" in links[0].get("flags", []) and not any(k in links[0] for k in ("linkinfo", "link_index", "link_netnsid"))
    import ipaddress
    def address_ok(r):
        return r.get("ifname") == "lo" and all(ipaddress.ip_address(a["local"]).is_loopback for a in r["addr_info"])
    def route_ok(r):
        # Only simple local loopback destinations; no gateways, nexthops or default routes.
        if r.get("dev") != "lo" or any(k in r for k in ("gateway", "via", "multipath", "nexthops", "nhid", "encap")):
            return False
        return ipaddress.ip_network(r["dst"], strict=False).subnet_of(ipaddress.ip_network("127.0.0.0/8" if ":" not in r["dst"] else "::1/128"))
    def rules_ok(rows):
        allowed = {0: "local", 32766: "main", 32767: "default"}
        return {r.get("priority") for r in rows} in ({0, 32766}, {0, 32766, 32767}) and all(set(r) <= {"priority", "src", "table", "protocol"} and r.get("src") == "all" and allowed.get(r.get("priority")) == r.get("table") and r.get("priority") in allowed for r in rows) and len({r["priority"] for r in rows}) == len(rows)
    try:
        return {"genuine_lo_only": lo,
                "loopback_addresses_only": all(address_ok(r) for f in ("-4", "-6") for r in t[f+"_addr"]),
                "loopback_routes_only": all(route_ok(r) for f in ("-4", "-6") for r in t[f+"_route"]),
                "simple_policy_rules_observed": all(rules_ok(t[f+"_rule"]) for f in ("-4", "-6"))}
    except (KeyError, TypeError, ValueError):
        return {"topology_parse": False}


def credentials(s):
    try:
        return {"nonroot_ids": all(s[k].split() == [str(UID)]*4 for k in ("Uid", "Gid")),
                "no_supplementary_groups": not s["Groups"].split(),
                "zero_capability_sets": all(int(s[k], 16) == 0 for k in ("CapInh", "CapPrm", "CapEff", "CapBnd", "CapAmb")),
                "no_new_privs": s["NoNewPrivs"].strip() == "1",
                "seccomp_filter": s["Seccomp"].strip() == "2"}
    except (KeyError, ValueError):
        return {"credentials_complete": False}


def fd_inventory():
    out = {}
    for p in Path("/proc/self/fd").iterdir():
        try:
            out[p.name] = os.readlink(p)
        except FileNotFoundError:
            pass  # ephemeral descriptor used to list the directory
    return out


def snapshot(initial):
    s = status()
    print("PARTIAL " + json.dumps({"stage": "status", "fields": {k:s.get(k) for k in ("Uid", "Gid", "Groups", "CapInh", "CapPrm", "CapEff", "CapBnd", "CapAmb", "NoNewPrivs", "Seccomp")}}, sort_keys=True), flush=True)
    t = topology()
    ns = {k: os.readlink("/proc/self/ns/"+k) for k in ("net", "pid", "ipc", "mnt", "user")}
    limits = {k: resource.getrlimit(r) for k, (r, n) in LIMITS.items()}
    fd = fd_inventory()
    mounts = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        left, right = line.split(" - ", 1)
        mounts.append({"mountpoint": left.split()[4], "options": left.split()[5], "type": right.split()[0]})
    channels = {p: os.path.lexists(p) for p in ("/var/run/docker.sock", "/run/docker.sock", "/run/netns", "/dev/vsock", "/dev/kvm", "/run/dbus/system_bus_socket")}
    checks = {**credentials(s), **topology_checks(t),
              "exact_rlimits": all(limits[k] == (n, n) for k, (r, n) in LIMITS.items()),
              "initial_rlimits": all(initial[k] == (n, n) for k, (r, n) in LIMITS.items() if k != "as"),
              "isolated_python": bool(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode),
              "pid_one": os.getpid() == 1,
              "descriptor_screen": set(fd) == {"0", "1", "2"} and fd.get("0") == "/dev/null" and all(not x.startswith("socket:") for x in fd.values()),
              "known_channel_screen": not any(channels.values()) and not any(m["type"] in {"nfs", "nfs4", "cifs", "9p", "virtiofs", "fuse", "fuse.sshfs"} for m in mounts),
              "root_read_only": any(m["mountpoint"] == "/" and "ro" in m["options"].split(",") for m in mounts)}
    return {"checks": checks, "status_fields": {k:s.get(k) for k in ("Uid", "Gid", "Groups", "CapInh", "CapPrm", "CapEff", "CapBnd", "CapAmb", "NoNewPrivs", "Seccomp", "NSpid")}, "namespaces": ns, "limits": limits, "initial_limits": initial, "fds": fd, "mounts": mounts, "channels": channels, "topology": t, "package_versions": subprocess.check_output(["/usr/bin/dpkg-query", "-W", "-f=${Package}=${Version}\n"], text=True, timeout=5).splitlines(), "python": platform.python_version(), "executable_sha256": hashlib.sha256(Path(sys.executable).read_bytes()).hexdigest(), "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    # Print bounded ready snapshot, remain alive briefly for host PID inspection,
    # then observe again. These two snapshots do NOT prove continuous isolation.
    try:
        initial = {k: resource.getrlimit(r) for k, (r, n) in LIMITS.items()}
        print("PARTIAL " + json.dumps({"stage": "initial_limits", "limits": initial}, sort_keys=True), flush=True)
        for kind, n in LIMITS.values():
            resource.setrlimit(kind, (n, n))
        before = snapshot(initial)
        print("READY " + json.dumps(before, sort_keys=True), flush=True)
        time.sleep(15)
        after = snapshot(initial)
        stable = all(before[k] == after[k] for k in ("topology", "namespaces", "limits", "status_fields", "mounts", "channels"))
        result = {"checks": after["checks"], "stable_observation": stable, "after": after,
                  "scope": "LIMITED_NON_INFERENCE_SCREENING_ONLY"}
        print("RESULT " + json.dumps(result, sort_keys=True), flush=True)
        return 0 if stable and complete_checks(before["checks"]) and complete_checks(after["checks"]) else 1
    except Exception as exc:
        print("ERROR " + json.dumps({"error": type(exc).__name__, "reason": str(exc)[:2048]}), flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
