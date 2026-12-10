"""Prospective HOST-0 worker observation only. Not a LAB-0 runner or T2 verdict.

Run only in a separately authorized, reviewed disposable worker container.
No project imports, network traffic, credentials, model access, or host mutation.
"""
import json
import math
import os
import resource
import selectors
import stat
import subprocess
import sys
import time

MAX_BYTES = 128 * 1024
MAX_RECEIPT_BYTES = 2 * 1024 * 1024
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
        # Never raise an existing stricter soft or hard limit.
        if any(value != resource.RLIM_INFINITY and value < target for value in before):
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
    names = os.listdir("/proc/self/fd")
    if len(names) > 128:
        raise ValueError("descriptor inventory exceeds bound")
    for name in sorted(names, key=int):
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


def bounded_capture(argv, *, timeout=5, cap=MAX_BYTES):
    """Collect at most cap bytes per stream, with one shared deadline.

    Only fixed trusted iproute2 commands are used by the probe. A process
    group is not a containment guarantee; the host must bound/clean the
    complete container lifecycle. No shell or unbounded communicate().
    """
    deadline = time.monotonic() + timeout
    child = subprocess.Popen(argv, stdin=subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin",
                                  "LC_ALL": "C"},
                             cwd="/", close_fds=True)
    captured = {"stdout": bytearray(), "stderr": bytearray()}
    try:
        with selectors.DefaultSelector() as sel:
            sel.register(child.stdout, selectors.EVENT_READ, "stdout")
            sel.register(child.stderr, selectors.EVENT_READ, "stderr")
            while sel.get_map():
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(argv, timeout)
                for key, _ in sel.select(remaining):
                    data = os.read(key.fd, min(8192, cap + 1 - len(captured[key.data])))
                    if not data:
                        sel.unregister(key.fileobj)
                    else:
                        captured[key.data].extend(data)
                        if len(captured[key.data]) > cap:
                            raise ValueError("child stream exceeds bound")
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise subprocess.TimeoutExpired(argv, timeout)
        return child.wait(timeout=remaining), bytes(captured["stdout"]), bytes(captured["stderr"])
    finally:
        try:
            if child.poll() is None:
                child.kill()
                try:
                    child.wait(timeout=1)
                except subprocess.TimeoutExpired as exc:
                    # Abort the worker observation, rather than proceed after
                    # uncertain cleanup. Host must still enforce its deadline.
                    raise RuntimeError("child cleanup incomplete") from exc
        finally:
            child.stdout.close()
            child.stderr.close()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON member")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("non-finite JSON constant")


def finite_float(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("non-finite JSON number")
    return result


def parse_observation(raw):
    value = json.loads(raw.decode("utf-8", errors="strict"),
                       object_pairs_hook=unique_object,
                       parse_constant=reject_constant, parse_float=finite_float)
    if not isinstance(value, list) or not all(isinstance(row, dict) for row in value):
        raise ValueError("unexpected JSON shape")
    return value


def query(args):
    # iproute2 read-only netlink observation; no traffic probes.
    try:
        code, stdout, stderr = bounded_capture([IP, *args])
        if code != 0 or stderr:
            return {"state": "INDETERMINATE", "exit_code": code,
                    "stdout_bytes": len(stdout), "stderr_bytes": len(stderr)}
        value = parse_observation(stdout)
        return {"state": "OBSERVED", "value": value}
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {"state": "INDETERMINATE", "error_type": type(exc).__name__}


def main():
    # This script deliberately does not decide whether a host or channel is safe.
    limits = observe(limit_readback)
    limits_ok = (limits["state"] == "OBSERVED" and
                 all(row["state"] == "OBSERVED" for row in limits["value"].values()))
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
        "limits": limits,
        "status": observe(proc_status),
        "namespaces": observe(namespaces),
        "descriptors_before_queries": observe(descriptors),
        "mounts": observe(mounts),
        "root_readonly": observe(lambda: bool(os.statvfs("/").f_flag & os.ST_RDONLY)),
        "stdin_type": observe(lambda: stat.S_IFMT(os.fstat(0).st_mode)),
        "queries": {name: (query(args) if limits_ok else
                           {"state": "INDETERMINATE", "error_type": "limits_unverified"})
                    for name, args in QUERIES.items()},
        "status_after_queries": observe(proc_status),
        "descriptors_after_queries": observe(descriptors),
    }
    encoded = json.dumps(receipt, sort_keys=True, ensure_ascii=True, allow_nan=False)
    if len(encoded) > MAX_RECEIPT_BYTES:
        encoded = json.dumps({"schema": receipt["schema"], "qualification": "NOT_EVALUATED",
                              "state": "INDETERMINATE", "error_type": "receipt_oversized"})
    print(encoded, flush=True)
    # Bounded observation window for trusted host-side PID/starttime checks.
    # No stdin, control socket, writable rendezvous file or release of work.
    # This is an observation-only worker; a missed window is INDETERMINATE.
    time.sleep(20)


if __name__ == "__main__":
    main()
