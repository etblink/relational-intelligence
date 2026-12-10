"""Reconcile a HOST-0 worker receipt with independent live host observations."""

import re
from dataclasses import dataclass
from pathlib import PurePosixPath

from host_plan import WORKER_USER
from supervisor_preflight import _expect_fields
from worker_probe import CAPS, MAX_BYTES, STATUS_KEYS

NAMESPACES = {"user", "net", "pid", "ipc", "mnt", "uts", "cgroup"}


@dataclass(frozen=True)
class HostObservation:
    pid: int
    start_ticks: int
    pidfd_alive: bool
    cgroup_path: str
    status: dict
    namespaces: dict


def proc_start_ticks(raw, pid):
    """Read field 22 of /proc/PID/stat without splitting the process name."""
    if type(pid) is not int or pid <= 1:
        raise ValueError("unresolved task PID")
    if type(raw) is not bytes or not 0 < len(raw) <= MAX_BYTES:
        raise ValueError("invalid proc stat size or type")
    head, close, tail = raw.rpartition(b") ")
    if not close or not head.startswith(f"{pid} (".encode()):
        raise ValueError("proc stat PID or name mismatch")
    fields = tail.split()
    if (len(fields) <= 19 or len(fields[0]) != 1
            or not re.fullmatch(rb"[1-9][0-9]{0,19}", fields[19])):
        raise ValueError("invalid proc stat start time")
    return int(fields[19])


def _verify_status(status, expected_pids):
    if type(status) is not dict or set(status) != set(STATUS_KEYS):
        raise ValueError("incomplete process status")
    if any(type(value) is not str for value in status.values()):
        raise ValueError("invalid process status value")
    uid, gid = WORKER_USER.split(":")
    for key, expected in (("Uid", uid), ("Gid", gid)):
        if status[key].split() != [expected] * 4:
            raise ValueError("unexpected process identity")
    if status["Groups"] != "":
        raise ValueError("unexpected supplementary groups")
    if any(status[key] != "0" * 16 for key in CAPS):
        raise ValueError("unexpected or malformed capability set")
    if status["NoNewPrivs"] != "1" or status["Seccomp"] != "2":
        raise ValueError("missing no-new-privileges or seccomp filter")
    if not re.fullmatch(r"[1-9][0-9]{0,8}", status["Seccomp_filters"]):
        raise ValueError("invalid seccomp filter count")
    if status["NSpid"].split() != [str(pid) for pid in expected_pids]:
        raise ValueError("unexpected PID namespace mapping")


def _verify_namespaces(namespaces):
    if type(namespaces) is not dict or set(namespaces) != NAMESPACES:
        raise ValueError("incomplete namespace inventory")
    for name, link in namespaces.items():
        if type(link) is not str or not re.fullmatch(rf"{name}:\[[1-9][0-9]{{0,19}}\]", link):
            raise ValueError("invalid namespace link")


def verify_worker_binding(receipt, before, after, guest_namespaces, *, task_pid, cgroup_path):
    """Check identity only. The trusted collector must open and poll a pidfd.

    The caller binds the task PID and resolved host cgroup to the already
    inspected task. Both host samples must be collected independently of the
    worker while the same pidfd is live, around reading the worker receipt.
    """
    if type(task_pid) is not int or task_pid <= 1 or type(cgroup_path) is not str:
        raise ValueError("unresolved task identity")
    cgroup = PurePosixPath(cgroup_path)
    if (cgroup.anchor != "/" or len(cgroup.parts) < 2 or cgroup.as_posix() != cgroup_path
            or ".." in cgroup.parts):
        raise ValueError("unresolved task identity")
    for host in (before, after):
        if (type(host.pid) is not int or host.pid != task_pid
                or type(host.start_ticks) is not int or host.start_ticks <= 0
                or host.pidfd_alive is not True or host.cgroup_path != cgroup_path):
            raise ValueError("host process binding mismatch")
        _verify_status(host.status, (task_pid, 1))
        _verify_namespaces(host.namespaces)
    if before != after:
        raise ValueError("host process observation changed")
    _verify_namespaces(guest_namespaces)
    for name in NAMESPACES:
        if (before.namespaces[name] == guest_namespaces[name]) != (name == "user"):
            raise ValueError("unexpected guest-relative namespace identity")

    _expect_fields(receipt, {
        "schema": "ri.host0.worker-observation.v0-draft",
        "qualification": "NOT_EVALUATED",
        "pid": 1,
    }, "worker")
    for key in ("status", "status_after_queries"):
        report = receipt.get(key)
        _expect_fields(report, {"state": "OBSERVED"}, key)
        _verify_status(report.get("value"), (1,))
        if report["value"]["Seccomp_filters"] != before.status["Seccomp_filters"]:
            raise ValueError("worker and host filter counts differ")
    report = receipt.get("namespaces")
    _expect_fields(report, {"state": "OBSERVED"}, "worker_namespaces")
    if report.get("value") != before.namespaces:
        raise ValueError("worker and host namespace observations differ")
