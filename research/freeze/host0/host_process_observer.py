"""Read an already identified task through a live pidfd and proc directory."""

import os
import select
from contextlib import ExitStack, contextmanager

from worker_binding import NAMESPACES, HostObservation, proc_start_ticks
from worker_probe import MAX_BYTES, STATUS_KEYS


def _bounded_read(path, *, dir_fd=None):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=dir_fd)
    with os.fdopen(fd, "rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if not 0 < len(raw) <= MAX_BYTES:
        raise ValueError("invalid proc file size")
    return raw


def _verify_live_pidfd(pid, pidfd):
    poller = select.poll()
    poller.register(pidfd, select.POLLIN)
    if poller.poll(0):
        raise ValueError("task pidfd is no longer live")
    data = _bounded_read(f"/proc/self/fdinfo/{pidfd}")
    pids = [row.partition(b":")[2].strip() for row in data.splitlines()
            if row.startswith(b"Pid:")]
    if pids != [str(pid).encode()]:
        raise ValueError("pidfd and task PID differ")


@contextmanager
def open_task_proc(pid):
    """Pin the independently supplied PID and release both handles on exit."""
    if type(pid) is not int or pid <= 1:
        raise ValueError("unresolved task PID")
    with ExitStack() as handles:
        pidfd = os.pidfd_open(pid)
        handles.callback(os.close, pidfd)
        _verify_live_pidfd(pid, pidfd)
        proc_dir = os.open(f"/proc/{pid}", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        handles.callback(os.close, proc_dir)
        _verify_live_pidfd(pid, pidfd)
        yield pidfd, proc_dir


def _process_status(raw):
    result = {}
    for row in raw.decode("utf-8").splitlines():
        key, sep, value = row.partition(":")
        if sep and key in STATUS_KEYS:
            if key in result:
                raise ValueError("duplicate proc status field")
            result[key] = value.strip()
    if result.keys() != set(STATUS_KEYS):
        raise ValueError("missing proc status field")
    return result


def read_host_observation(pid, pidfd, proc_dir):
    """Sample live identity. The caller supplies its trusted task PID."""
    _verify_live_pidfd(pid, pidfd)
    start = proc_start_ticks(_bounded_read("stat", dir_fd=proc_dir), pid)
    status = _process_status(_bounded_read("status", dir_fd=proc_dir))
    namespaces = {name: os.readlink(f"ns/{name}", dir_fd=proc_dir) for name in sorted(NAMESPACES)}
    rows = _bounded_read("cgroup", dir_fd=proc_dir).decode("utf-8").splitlines()
    if len(rows) != 1 or not rows[0].startswith("0::/"):
        raise ValueError("expected one cgroup v2 membership")
    if start != proc_start_ticks(_bounded_read("stat", dir_fd=proc_dir), pid):
        raise ValueError("task start time changed during collection")
    _verify_live_pidfd(pid, pidfd)
    return HostObservation(pid, start, True, rows[0][3:], status, namespaces)


def read_host_descriptors(pid, pidfd, proc_dir):
    """Read descriptor targets for trusted host-side channel review."""
    _verify_live_pidfd(pid, pidfd)
    start = proc_start_ticks(_bounded_read("stat", dir_fd=proc_dir), pid)
    fd_dir = os.open("fd", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=proc_dir)
    try:
        names = os.listdir(fd_dir)
        if len(names) > 128 or any(not name.isascii() or not name.isdecimal() for name in names):
            raise ValueError("invalid descriptor inventory")
        targets = {name: os.readlink(name, dir_fd=fd_dir) for name in sorted(names, key=int)}
        if set(os.listdir(fd_dir)) != set(names):
            raise ValueError("descriptor inventory changed during collection")
    finally:
        os.close(fd_dir)
    if start != proc_start_ticks(_bounded_read("stat", dir_fd=proc_dir), pid):
        raise ValueError("task start time changed during descriptor collection")
    _verify_live_pidfd(pid, pidfd)
    return targets
