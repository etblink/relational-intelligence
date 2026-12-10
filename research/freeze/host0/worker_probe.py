"""Prospective HOST-0 worker observation only. Not a LAB-0 runner or T2 verdict.

Run only in a separately authorized, reviewed disposable worker container.
No project imports, network traffic, credentials, model access, or host mutation.
"""
import json
import os
import resource
import stat
import subprocess
import sys

MAX_BYTES = 128 * 1024
IP = "/usr/sbin/ip"
CAPS = ("CapInh", "CapPrm", "CapEff", "CapBnd", "CapAmb")
STATUS_KEYS = ("Uid", "Gid", "Groups", *CAPS, "NoNewPrivs", "Seccomp",
               "Seccomp_filters", "NSpid")
LIMITS = {
    "AS": (resource.RLIMIT_AS, 512 * 1024 * 1024),
    "CPU": (resource.RLIMIT_CPU, 1800),
    "FSIZE": (resource.RLIMIT_FSIZE, 512 * 1024 * 1024),
    "CORE": (resource.RLIMIT_CORE, 0),
}
QUERIES = {
    "link": ["-j", "-d", "link", "show"],
    "address_v4": ["-j", "-4", "address", "show"],
    "address_v6": ["-j", "-6", "address", "show"],
    "route_v4": ["-j", "-4", "route", "show", "table", "all"],
    "route_v6": ["-j", "-6", "route", "show", "table", "all"],
    "rule_v4": ["-j", "-4", "rule", "show"],
    "rule_v6": ["-j", "-6", "rule", "show"],
}


def bounded_text(path):
    with open(path, "rb") as stream:
        value = stream.read(MAX_BYTES + 1)
    if len(value) > MAX_BYTES:
        raise ValueError("observation exceeds bound")
    return value.decode("utf-8", errors="strict")


def observe(function):
    try:
        return {"state": "OBSERVED", "value": function()}
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        # No success inference from missing/unsupported evidence.
        return {"state": "INDETERMINATE", "error_type": type(exc).__name__}


def proc_status():
    rows = {}
    for line in bounded_text("/proc/self/status").splitlines():
        key, sep, value = line.partition(":")
        if sep and key in STATUS_KEYS:
            if key in rows:
                raise ValueError("duplicate status field")
            rows[key] = value.strip()
    if not set(STATUS_KEYS).issubset(rows):
        raise ValueError("missing status field")
    return rows


def limit_readback():
    result = {}
    for label, (kind, target) in LIMITS.items():
        before = resource.getrlimit(kind)
        # Never request a higher hard limit, even if this process could.
        if before[1] != resource.RLIM_INFINITY and before[1] < target:
            result[label] = {"before": list(before), "target": target,
                             "state": "INDETERMINATE"}
            continue
        resource.setrlimit(kind, (target, target))
        after = resource.getrlimit(kind)
        result[label] = {"before": list(before), "after": list(after),
                         "target": target,
                         "state": "OBSERVED" if after == (target, target)
                         else "INDETERMINATE"}
    return result


def namespaces():
    return {name: os.readlink("/proc/self/ns/" + name)
            for name in ("user", "net", "pid", "ipc", "mnt", "uts", "cgroup")}


def descriptors():
    entries = {}
    # The enumeration itself may create a transient descriptor. Do not silently
    # count a disappeared descriptor as an inspected, safe open channel.
    for name in sorted(os.listdir("/proc/self/fd"), key=int):
        try:
            entries[name] = os.readlink("/proc/self/fd/" + name)
        except FileNotFoundError:
            entries[name] = {"state": "DISAPPEARED_DURING_OBSERVATION"}
    return entries


def mounts():
    result = []
    for line in bounded_text("/proc/self/mountinfo").splitlines():
        left, sep, right = line.partition(" - ")
        fields, tail = left.split(), right.split()
        if not sep or len(fields) < 6 or len(tail) < 3:
            raise ValueError("malformed mountinfo")
        # Record worker mount targets/options/types, not host backing paths.
        result.append({"mount_id": fields[0], "parent_id": fields[1],
                       "target_escaped": fields[4], "options": fields[5],
                       "optional": fields[6:], "fs_type": tail[0],
                       "super_options": [x for x in tail[2].split(",")
                                         if x in ("ro", "rw")]})
    return result


def query(args):
    # iproute2 read-only netlink observation; no traffic probes.
    try:
        completed = subprocess.run([IP, *args], stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin",
                                        "LC_ALL": "C"},
                                   cwd="/", close_fds=True, timeout=5, check=False)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {"state": "INDETERMINATE", "error_type": type(exc).__name__}
    if (completed.returncode != 0 or completed.stderr
            or len(completed.stdout) > MAX_BYTES):
        return {"state": "INDETERMINATE", "exit_code": completed.returncode,
                "stdout_bytes": len(completed.stdout),
                "stderr_bytes": len(completed.stderr)}
    try:
        value = json.loads(completed.stdout)
    except (ValueError, UnicodeError):
        return {"state": "INDETERMINATE", "error_type": "invalid_json"}
    if not isinstance(value, list) or not all(isinstance(row, dict) for row in value):
        return {"state": "INDETERMINATE", "error_type": "unexpected_json_shape"}
    return {"state": "OBSERVED", "value": value}


def main():
    # This script deliberately does not decide whether a host or channel is safe.
    receipt = {
        "schema": "ri.host0.worker-observation.v0-draft",
        "qualification": "NOT_EVALUATED",
        "python": sys.version,
        "executable": sys.executable,
        "kernel": os.uname().release,
        "machine": os.uname().machine,
        "pid": os.getpid(),
        "ppid": os.getppid(),
        "cwd": os.getcwd(),
        "environment_keys": sorted(os.environ),
        "limits": observe(limit_readback),
        "status": observe(proc_status),
        "namespaces": observe(namespaces),
        "descriptors_before_queries": observe(descriptors),
        "mounts": observe(mounts),
        "root_readonly": observe(lambda: bool(os.statvfs("/").f_flag & os.ST_RDONLY)),
        "stdin_type": observe(lambda: stat.S_IFMT(os.fstat(0).st_mode)),
        "queries": {name: query(args) for name, args in QUERIES.items()},
        "status_after_queries": observe(proc_status),
        "descriptors_after_queries": observe(descriptors),
    }
    print(json.dumps(receipt, sort_keys=True, ensure_ascii=True, allow_nan=False))


if __name__ == "__main__":
    main()
