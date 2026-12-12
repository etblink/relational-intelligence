"""Run the reviewed read-only preparation preview under a dedicated guest unit."""

import argparse
import hashlib
import io
import json
import os
import re
import selectors
import signal
import stat
import subprocess
import sys
import time
from pathlib import Path

from prepare_worker_bundle import LOCK_SHA256, _hash, preparation_files, preparation_unit_cgroup
from rootfs_inventory import _reject_nested_mounts, write_rootfs_inventory, _identity, _file_digest, _xattrs
from layer_correspondence import compare_layer, LayerMismatch
from preview_evidence import assess_internal, SYSTEMD_PROPERTIES, verify_systemd_readback
from preview_startup import verify_flags, PIN_NAMES

RUNC = Path("/usr/sbin/runc")
RUNC_SHA256 = "bdce4d45b2dd217491db8a98c8484b161e225ce49c15ebc1ba42077fb7c07d50"
CGROUP = Path("/sys/fs/cgroup")
CONTROLLERS = {"cpu", "memory", "pids"}
ENVIRONMENT = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C", "HOME": "/root"}
OUTPUT_LIMIT = 256 * 1024
# Source work is incomplete. Do not arm any real preview during P0-R1.
PREVIEW_SOURCE_READY = False
SHA256 = re.compile(r"[0-9a-f]{64}")
MOVE_AND_EXEC = 'printf "%s\\n" "$$" > "$1" || exit 125; shift; exec "$@"'
WATCHDOG = {
    "Type": "exec", "Delegate": "yes", "Restart": "no", "KillMode": "control-group",
    "SendSIGKILL": "yes", "RuntimeMaxUSec": "2min", "TimeoutStopUSec": "15s",
}


def _sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _publish(directory, name, value):
    pending = directory / (name + ".partial")
    with pending.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    pending.rename(directory / name)
    _sync_directory(directory)


def _protected_directory(path):
    if not path.is_absolute():
        raise ValueError("expected an absolute staging path")
    if path.resolve(strict=True) != path:
        raise ValueError("expected a canonical staging path")
    for directory in (*reversed(path.parents), path):
        info = directory.lstat()
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != 0 or info.st_mode & 0o022:
            raise ValueError(f"unprotected directory {directory}")


def _protected_file(path):
    info = path.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != 0
            or info.st_nlink != 1 or info.st_mode & 0o022):
        raise ValueError(f"unprotected input {path}")


class _InventoryDigest:
    def __init__(self):
        self.digest = hashlib.sha256()

    def write(self, data):
        self.digest.update(data)


def verify_reference_pin(correspondence, approved):
    """Pin semantic reference; raw observations remain same-attempt evidence."""
    if correspondence["reference_sha256"] != approved["layer_reference_sha256"]:
        raise LayerMismatch("layer reference differs from reviewed pin")


def verify_inputs(stage, task_id, approved, evidence=None, label="before", measured=None):
    """Recompute the preview plan and verify the reviewed input identities."""
    source = Path(__file__).resolve().parent
    _protected_directory(source)
    _protected_directory(RUNC.parent)
    bundle = stage / "bundle"
    inputs = stage / "inputs"
    for path in (bundle, bundle / "ri-plan", inputs, inputs / "registry", inputs / "packages"):
        _protected_directory(path)
    _reject_nested_mounts(stage)
    _protected_file(RUNC)
    if _hash(RUNC) != RUNC_SHA256:
        raise LayerMismatch("unexpected guest runc binary")
    script = source / "prepare_worker_inside.sh"
    _protected_file(script)
    if _hash(script) != approved["entrypoint_sha256"]:
        raise LayerMismatch("entrypoint differs from reviewed bytes")
    _protected_file(inputs / "worker-packages.lock.json")
    _protected_file(inputs / "registry/base-layer.tar.gz")
    for package in (inputs / "packages").iterdir():
        _protected_file(package)
    plan = bundle / "ri-plan"
    snapshots = {} if measured is None else measured
    def retain(name, raw):
        snapshots[name] = hashlib.sha256(raw).hexdigest()
        if evidence is not None:
            with (evidence / f"{label}-{name}.json").open("xb") as stream:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            _sync_directory(evidence)

    # Full measured inputs and plan metadata, not just supplied pins. The
    # raw snapshots are retained outside the measured trees.
    for name, tree in (("inputs", inputs), ("plan", plan)):
        sink = io.BytesIO()
        write_rootfs_inventory(tree, sink)
        retain(name, sink.getvalue())
    for name, path in (("config", bundle / "config.json"), ("entrypoint", script)):
        info = path.lstat()
        record = {"mode": stat.S_IMODE(info.st_mode), "uid": info.st_uid, "gid": info.st_gid,
                  "mtime_ns": info.st_mtime_ns, "size": info.st_size,
                  "xattrs": _xattrs(path), "sha256": _file_digest(path, info)}
        if _identity(path.lstat()) != _identity(info):
            raise ValueError("measured input changed during read")
        retain(name, json.dumps(record, sort_keys=True).encode("ascii") + b"\n")
    if _hash(inputs / "worker-packages.lock.json") != LOCK_SHA256:
        raise LayerMismatch("unapproved package lock")
    lock = json.loads((inputs / "worker-packages.lock.json").read_bytes())
    correspondence, _, _ = compare_layer(
        inputs / "registry/base-layer.tar.gz", lock["base"], bundle / "rootfs", retain)
    verify_reference_pin(correspondence, approved)
    expected = preparation_files(inputs, bundle, task_id, "preview")
    if {path.name for path in plan.iterdir()} != {Path(path).name for path in expected if "/" in path}:
        raise ValueError("unexpected preview plan directory contents")
    for relative, contents in expected.items():
        path = bundle / relative
        _protected_file(path)
        with path.open("rb") as stream:
            actual = stream.read(len(contents) + 1)
        if actual != contents:
            raise ValueError(f"unexpected preview file {relative}")
    if hashlib.sha256(expected["config.json"]).hexdigest() != approved["config_sha256"]:
        raise ValueError("config differs from reviewed bytes")

    return {"inventory_entries": correspondence["entries"],
            "observed_rootfs_sha256": correspondence["observed_sha256"],
            "layer_reference_sha256": correspondence["reference_sha256"],
            "publisher_authentication": "NOT_ESTABLISHED_BY_THIS_PROCESS",
            "runc_sha256": RUNC_SHA256, "package_lock_sha256": LOCK_SHA256,
            "entrypoint_sha256": _hash(script),
            "snapshot_sha256": snapshots,
            "plan_files": {name: hashlib.sha256(data).hexdigest() for name, data in expected.items()}}


def _owned_unit(task_id):
    name = preparation_unit_cgroup(task_id)
    if Path("/proc/self/cgroup").read_text() != f"0::{name}/observer\n":
        raise ValueError("expected this task's dedicated systemd observer subgroup")
    unit = CGROUP / name.lstrip("/")
    # The expected cgroup v2 kernel controls must be present on the unit.
    if not (unit / "cgroup.kill").is_file() or (unit / "cgroup.type").read_text().strip() != "domain":
        raise ValueError("expected a cgroup v2 domain")
    return unit


def _protected_ancestors():
    # The pinned runc walks ancestors when enabling cgroup v2 controllers.
    # Require read-only views of controller switches outside the delegated unit.
    controls = (CGROUP / "cgroup.subtree_control", CGROUP / "system.slice/cgroup.subtree_control")
    if any(not os.statvfs(path).f_flag & os.ST_RDONLY for path in controls):
        raise ValueError("cgroup ancestor controller switches must be read-only in this unit")
    return [str(path) for path in controls]


def _enable(parent):
    available = set((parent / "cgroup.controllers").read_text().split())
    enabled = set((parent / "cgroup.subtree_control").read_text().split())
    if not CONTROLLERS <= available or not enabled <= CONTROLLERS or (parent / "cgroup.procs").read_text().strip():
        raise ValueError("expected an empty parent with cpu, memory and pids controllers")
    (parent / "cgroup.subtree_control").write_text(" ".join("+" + name for name in sorted(CONTROLLERS)))
    if CONTROLLERS != set((parent / "cgroup.subtree_control").read_text().split()):
        raise ValueError("controller delegation readback mismatch")


def _populated(group):
    rows = [line.split() for line in (group / "cgroup.events").read_text().splitlines()]
    values = [row[1:] for row in rows if row and row[0] == "populated"]
    if values not in ([["0"]], [["1"]]):
        raise ValueError("invalid cgroup population state")
    return values == [["1"]]


def _quiesce(group):
    """Wait for an owned subtree to empty and report whether killing was needed."""
    needed_kill = _populated(group)
    if needed_kill:
        (group / "cgroup.kill").write_text("1")
    deadline = time.monotonic() + 4
    while _populated(group):
        if time.monotonic() >= deadline:
            raise TimeoutError("owned cgroup is still populated")
        time.sleep(0.05)
    return needed_kill


def capture(command, directory, label, timeout, interrupted):
    """Persist bounded stdout and stderr even if exec fails or times out."""
    result = {"returncode": None, "interrupted": False, "timed_out": False, "overflow": False}
    deadline = time.monotonic() + timeout
    with (directory / f"{label}.stdout").open("xb", buffering=0) as out, \
            (directory / f"{label}.stderr").open("xb", buffering=0) as err:
        sizes = {out: 0, err: 0}
        process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, cwd="/", env=ENVIRONMENT, close_fds=True)
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(process.stdout, selectors.EVENT_READ, out)
                selector.register(process.stderr, selectors.EVENT_READ, err)
                while selector.get_map() or process.poll() is None:
                    remaining = deadline - time.monotonic()
                    result["interrupted"] = interrupted()
                    result["timed_out"] = remaining <= 0
                    if result["interrupted"] or result["timed_out"]:
                        break
                    wait = min(remaining, 0.05)
                    if not selector.get_map():
                        time.sleep(wait)
                        continue
                    for key, _ in selector.select(wait):
                        chunk = os.read(key.fd, 16384)
                        if not chunk:
                            selector.unregister(key.fileobj)
                            continue
                        sink = key.data
                        available = OUTPUT_LIMIT - sizes[sink]
                        kept = chunk[:available]
                        if sink.write(kept) != len(kept):
                            raise OSError("incomplete command evidence write")
                        sizes[sink] += len(kept)
                        result["overflow"] |= len(chunk) > available
                    if result["overflow"]:
                        break
        finally:
            try:
                if process.poll() is None:
                    process.kill()
                result["returncode"] = process.wait(timeout=1)
            finally:
                process.stdout.close()
                process.stderr.close()
                os.fsync(out.fileno())
                os.fsync(err.fileno())
    result["stdout_sha256"] = _hash(directory / f"{label}.stdout")
    result["stderr_sha256"] = _hash(directory / f"{label}.stderr")
    return result


def _successful(command):
    return command["returncode"] == 0 and not any(command[key] for key in (
        "interrupted", "timed_out", "overflow",
    ))


def _check_watchdog(directory, command, task_id):
    if not _successful(command) or (directory / "systemd.stderr").stat().st_size:
        raise ValueError("systemd did not return clean watchdog evidence")
    return verify_systemd_readback(
        (directory / "systemd.stdout").read_bytes(), task_id, os.getpid())


def _stopped_state(directory, command, label, runtime, task_id, bundle):
    if not _successful(command) or (directory / f"{label}.stderr").stat().st_size:
        raise ValueError("runc list did not return clean state evidence")
    listed = json.loads((directory / f"{label}.stdout").read_bytes())
    entries = set(runtime.iterdir())
    state = runtime / task_id
    # runc can encode an empty result as null. Check the private directory too,
    # since a missing or unreadable state record can be omitted by list.
    if not entries and listed in (None, []):
        return False
    if entries != {state} or not stat.S_ISDIR(state.lstat().st_mode):
        raise ValueError("unexpected entries in private runtime state")
    if not isinstance(listed, list) or len(listed) != 1 or not isinstance(listed[0], dict):
        raise ValueError("expected one exact stopped preparation task")
    row = listed[0]
    if (row.get("id") != task_id or row.get("bundle") != str(bundle)
            or row.get("status") != "stopped" or type(row.get("pid")) is not int or row["pid"] != 0):
        raise ValueError("runc state disagrees with the owned stopped task")
    return True


def reconcile(invoke, group, launcher, directory, runtime, task_id, bundle, record):
    record["forced_kill"] = _quiesce(group)
    before = invoke("list-before-delete", ["list", "--format", "json"], 4)
    record["stopped_task_seen"] = _stopped_state(directory, before, "list-before-delete",
                                                 runtime, task_id, bundle)
    if record["stopped_task_seen"]:
        deleted = invoke("delete", ["delete", task_id], 4)
        if not _successful(deleted):
            raise ValueError("runc failed to delete the stopped task")
    after = invoke("list-after-delete", ["list", "--format", "json"], 4)
    if _stopped_state(directory, after, "list-after-delete", runtime, task_id, bundle):
        raise ValueError("task state remains after runc delete")
    if _populated(group):
        raise ValueError("owned cgroup became populated during reconciliation")
    launcher.rmdir()
    group.rmdir()
    runtime.rmdir()
    record["complete"] = True


def record_post_measurement(report, stage, task_id, approved, directory):
    """Compare complete snapshots; an unreadable measurement is not agreement."""
    measured = {}
    try:
        report["inputs_after"] = verify_inputs(stage, task_id, approved, directory, "after", measured=measured)
        if report["inputs_after"] != report["inputs"]:
            raise LayerMismatch("pre/post preparation inputs differ")
        report["preservation"] = "PASS"
    except LayerMismatch as error:
        report["preservation"] = "FAIL"
        report["errors"].append(f"post-measurement: {error}")
    except (OSError, ValueError, RuntimeError) as error:
        report["partial_post_snapshot_sha256"] = measured
        before = report.get("inputs", {}).get("snapshot_sha256", {})
        different = any(name in before and value != before[name] for name, value in measured.items())
        report["preservation"] = "FAIL" if different else "INDETERMINATE"
        report["errors"].append(f"post-measurement: {error}")


def preview_passed(report):
    preview = report["commands"].get("preview")
    cleanup = report["reconciliation"]
    return bool(not report["errors"] and report["signal"] is None and preview and _successful(preview)
                and cleanup.get("complete") and cleanup.get("stopped_task_seen") is True
                and cleanup.get("forced_kill") is False and report.get("preservation") == "PASS")


def launch(stage, task_id, approved, *, startup_context=None):
    if not PREVIEW_SOURCE_READY:
        raise ValueError("P0-R1 source preparation incomplete: guest preview unauthorized")
    verify_flags(sys.flags)
    if (type(startup_context) is not dict or startup_context.get("task_id") != task_id
            or startup_context.get("stage") != str(stage) or startup_context.get("input_pins") != approved
            or type(startup_context.get("valid_until")) is not int
            or int(time.time()) >= startup_context["valid_until"]):
        raise ValueError("missing or mismatched verified startup context")
    if os.geteuid() != 0:
        raise ValueError("guest preview supervisor requires root")
    _protected_directory(stage)
    if stat.S_IMODE(stage.stat().st_mode) != 0o700:
        raise ValueError("staging directory must be private to root")
    if set(approved) != PIN_NAMES or any(not SHA256.fullmatch(pin) for pin in approved.values()):
        raise ValueError("expected full reviewed SHA-256 digests")
    unit = _owned_unit(task_id)

    receipts = stage / "receipts"
    receipts.mkdir(mode=0o700, exist_ok=True)
    _protected_directory(receipts)
    directory = receipts / task_id
    directory.mkdir(mode=0o700)
    _sync_directory(receipts)
    report = {"schema": "ri.host0.preparation-preview.v1-draft", "task_id": task_id,
              "approved": approved, "startup_context": startup_context, "commands": {}, "reconciliation": {}, "errors": [],
              "status": "incomplete"}
    _publish(directory, "attempt.json", report)

    runtime = Path("/run") / task_id
    group = unit / "task"
    launcher = group / "launcher"
    bundle = stage / "bundle"
    received_signal = None
    launch_armed = False
    owned_group = False
    owned_runtime = False

    def interrupt(signum, frame):
        nonlocal received_signal
        received_signal = signum

    def invoke(label, arguments, timeout):
        command = ["/bin/sh", "-c", MOVE_AND_EXEC, "ri-host0-cgroup", str(launcher / "cgroup.procs"),
                   str(RUNC), "--root", str(runtime), "--rootless=false", *arguments]
        result = capture(command, directory, label, timeout,
                         lambda: label == "preview" and received_signal is not None)
        report["commands"][label] = result
        return result

    signals = (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)
    previous = {signum: signal.signal(signum, interrupt) for signum in signals}
    try:
        report["readonly_ancestor_controls"] = _protected_ancestors()
        properties = ",".join(SYSTEMD_PROPERTIES)
        service = capture(["/usr/bin/systemctl", "show", "--no-pager", "--property=" + properties, unit.name],
                          directory, "systemd", 4, lambda: received_signal is not None)
        report["commands"]["systemd"] = service
        report["configured_unit_readback"] = _check_watchdog(directory, service, task_id)
        report["inputs"] = verify_inputs(stage, task_id, approved, directory, "before")
        _enable(unit)
        group.mkdir()
        owned_group = True
        _enable(group)
        launcher.mkdir()
        _protected_directory(runtime.parent)
        runtime.mkdir(mode=0o700)
        owned_runtime = True
        if (_populated(group) or received_signal is not None
                or int(time.time()) >= startup_context["valid_until"]):
            raise ValueError("launch cancelled, authority expired or fresh cgroup populated")
        _publish(directory, "before-launch.json", report)
        launch_armed = True
        invoke("preview", ["run", "--keep", "--bundle", str(bundle), task_id], 45)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        report["errors"].append(f"preview: {error}")
    finally:
        try:
            if launch_armed:
                reconcile(invoke, group, launcher, directory, runtime, task_id, bundle,
                          report["reconciliation"])
            elif owned_group:
                if _populated(group):
                    raise ValueError("unexpected population before runc launch")
                if launcher.exists():
                    launcher.rmdir()
                group.rmdir()
                if owned_runtime:
                    runtime.rmdir()
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            report["errors"].append(f"reconciliation: {error}")
            # The outer unit remains the fallback. Try the owned group now
            # even when its population record or runtime state was unreadable.
            if launch_armed and group.exists():
                try:
                    (group / "cgroup.kill").write_text("1")
                    report["reconciliation"]["fallback_kill_sent"] = True
                except OSError as kill_error:
                    report["errors"].append(f"cgroup kill: {kill_error}")
        finally:
            for signum, handler in previous.items():
                signal.signal(signum, handler)

    if launch_armed:
        record_post_measurement(report, stage, task_id, approved, directory)
    report["signal"] = received_signal
    report["assessment"] = assess_internal(report)
    if preview_passed(report) and report["assessment"]["internal_state"] == "PASS":
        report["status"] = "preview-passed"
    _publish(directory, "receipt.json", report)
    return report["status"] == "preview-passed"


if __name__ == "__main__":
    raise SystemExit("Use the independently verified isolated preview_startup.py entrypoint")
