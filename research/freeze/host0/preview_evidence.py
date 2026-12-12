"""P0-R1 preview evidence predicates. Pure checks; never execute or authorize.

Normalized service observations require independently reviewed raw capture and
parser for the actual guest systemd version. A self-assessment cannot confer
external acceptance or HOST-1 qualification.
"""
import hashlib
import re
from pathlib import Path

from preview_startup import _keys, _hex, _hash_file, _identity, _protected_dir, read_record, TASK, BOOT

CONTROLLERS = ("cpu", "memory", "pids")
READONLY = ("/sys/fs/cgroup/cgroup.subtree_control",
            "/sys/fs/cgroup/system.slice/cgroup.subtree_control")
FIXED = {"type": "exec", "restart": "no", "kill_mode": "control-group",
         "send_sigkill": True, "runtime_max_seconds": 120, "stop_timeout_seconds": 15,
         "delegate_subgroup": "observer", "uid": 0, "core_limit": 0}


def _same(a, b):
    if type(a) is not type(b):
        return False
    if type(a) is list:
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    if type(a) is dict:
        return set(a) == set(b) and all(_same(a[k], b[k]) for k in a)
    return a == b


def _exact_set(actual, expected):
    return (type(actual) is list and all(type(x) is str for x in actual)
            and len(actual) == len(expected) and set(actual) == set(expected))


# Names confirmed by owner-relayed systemd 255.4-1ubuntu8.18 output.
# The reference service is containerd, not the future preparation service.
SYSTEMD_PROPERTIES = (
    "Id", "Slice", "User", "MainPID", "ControlGroup", "LimitCORE", "ReadOnlyPaths",
    "Type", "Restart", "KillMode", "SendSIGKILL", "RuntimeMaxUSec", "TimeoutStopUSec",
    "Delegate", "DelegateControllers", "DelegateSubgroup",
)


def _property_rows(raw, names):
    if type(raw) is not bytes or not 0 < len(raw) <= 65536:
        raise ValueError("invalid bounded systemd readback")
    rows = {}
    for line in raw.decode("ascii").splitlines():
        key, sep, value = line.partition("=")
        if not sep or key not in names or key in rows or value != value.strip():
            raise ValueError("unexpected, duplicate or malformed systemd property")
        rows[key] = value
    if set(rows) != set(names):
        raise ValueError("missing systemd property")
    return rows


def _seconds(value):
    # Narrow C-locale whole-minute/second format; unknown forms fail closed.
    match = re.fullmatch(r"(?:(0|[1-9][0-9]{0,5})min(?: (0|[1-9][0-9]?)s)?|(0|[1-9][0-9]{0,5})s)", value)
    if match is None:
        raise ValueError("unsupported finite systemd duration")
    minutes, remainder, seconds = match.groups()
    if remainder is not None and int(remainder) >= 60:
        raise ValueError("noncanonical duration remainder")
    return 60 * int(minutes or 0) + int(remainder or seconds or 0)


def verify_systemd_readback(raw, task, pid):
    """Check the raw configured unit properties, not actual kernel enforcement.

    Require explicit User=root (empty is not a numeric credential observation).
    Configured ControlGroup is the unit root; observer membership must be
    separately observed under it. Exact argv/capabilities and raw kernel
    observations remain separate. No unit is created or started here.
    """
    if not _hex(task, TASK) or type(pid) is not int or pid <= 0:
        raise ValueError("invalid observed task or PID")
    rows = _property_rows(raw, SYSTEMD_PROPERTIES)
    expected = {
        "Id": task + ".service", "Slice": "system.slice", "User": "root",
        "MainPID": str(pid), "ControlGroup": "/system.slice/" + task + ".service",
        "LimitCORE": "0", "Type": "exec", "Restart": "no",
        "KillMode": "control-group", "SendSIGKILL": "yes",
        "Delegate": "yes", "DelegateSubgroup": "observer",
    }
    for key, value in expected.items():
        if rows[key] != value:
            raise ValueError("systemd property mismatch: " + key)
    if (not _exact_set(rows["DelegateControllers"].split(), CONTROLLERS)
            or not _exact_set(rows["ReadOnlyPaths"].split(), READONLY)):
        raise ValueError("systemd exact delegation or read-only paths mismatch")
    if _seconds(rows["RuntimeMaxUSec"]) != 120 or _seconds(rows["TimeoutStopUSec"]) != 15:
        raise ValueError("systemd watchdog duration mismatch")
    return {"state": "PASS", "reason": "configured unit readback matches reviewed fixed properties",
            "raw_sha256": hashlib.sha256(raw).hexdigest(),
            "external_authentication": "REQUIRED", "kernel_enforcement": "NOT_EVALUATED"}


def validate_unit_observation(unit_raw, authority, observed, pid):
    """Bind a prospective normalized unit contract and live normalized values.

    No systemctl spelling, parsing or delegation enforcement claim. Raw source
    and terminal evidence must be adjudicated independently. Missing fields
    cannot pass, even if prior watchdog checks succeeded.
    """
    contract = read_record(unit_raw, authority["unit_sha256"])
    keys = ("schema", "task_id", "exec_argv", "capability_bounding", *FIXED,
            "delegate_controllers", "readonly_paths")
    _keys(contract, keys)
    _keys(observed, (*keys, "main_pid", "cgroup_path", "raw_sha256",
                     "controller_readback", "readonly_control_views"))
    task = authority["task_id"]
    if (not _hex(task, TASK) or contract["task_id"] != task
            or contract["schema"] != "ri.host0.preview-unit.v1-draft"):
        raise ValueError("unit identity mismatch")
    for key, val in FIXED.items():
        if not _same(contract[key], val):
            raise ValueError("unit contract violates required property: " + key)
    if (not _exact_set(contract["delegate_controllers"], CONTROLLERS)
            or not _exact_set(contract["readonly_paths"], READONLY)):
        raise ValueError("unit contract delegation or readonly scope mismatch")
    argv, caps = contract["exec_argv"], contract["capability_bounding"]
    if (type(argv) is not list or len(argv) < 5 or any(type(x) is not str or not x for x in argv)
            or not argv[0].startswith("/") or argv[1:4] != ["-I", "-S", "-B"]
            or not argv[4].startswith("/")):
        raise ValueError("unit contract lacks isolated absolute invocation")
    # Capabilities are an independently reviewed exact candidate set;
    # this check does not select a capability policy.
    if (type(caps) is not list or not all(type(x) is str and re.fullmatch(r"CAP_[A-Z0-9_]+", x)
                                        for x in caps) or len(caps) != len(set(caps))):
        raise ValueError("invalid reviewed bounding set")
    for key in keys:
        match = (_exact_set(observed[key], contract[key])
                 if key in ("delegate_controllers", "readonly_paths", "capability_bounding")
                 else _same(observed[key], contract[key]))
        if not match:
            raise ValueError("unit readback mismatch: " + key)
    if (type(pid) is not int or pid <= 0 or not _same(observed["main_pid"], pid)
            or observed["cgroup_path"] != "/system.slice/" + task + ".service/observer"
            or not _hex(observed["raw_sha256"])
            or not _exact_set(observed["controller_readback"], CONTROLLERS)
            or not _exact_set(observed["readonly_control_views"], READONLY)):
        raise ValueError("missing or mismatched observed unit binding")
    return {"state": "PASS", "reason": "normalized values match reviewed unit contract",
            "raw_sha256": observed["raw_sha256"], "external_authentication": "REQUIRED"}


def validate_unit_with_raw(unit_raw, authority, observed, pid, systemd_raw):
    """Combine distinct configured readback and normalized observer records.

    Their shared digest must refer to the actual raw bytes. This is coherence,
    not authentication of the observer or independently verified argv/kernel
    evidence. A matching record never establishes T2.
    """
    raw_check = verify_systemd_readback(systemd_raw, authority["task_id"], pid)
    normalized = validate_unit_observation(unit_raw, authority, observed, pid)
    if normalized["raw_sha256"] != raw_check["raw_sha256"]:
        raise ValueError("normalized unit observation is not bound to raw readback")
    return {"state": "PASS", "configured_readback": raw_check, "normalized": normalized,
            "external_authentication": "REQUIRED", "t2_state": "NOT_EVALUATED"}


def result(state, reason):
    return {"state": state, "reason": reason}


def assess_internal(report):
    """Three-state self-report; explicit adverse vs unavailable observation.

    No inference of external acceptance. Legacy fields remain for historical
    comparison; this does not establish raw evidence completeness.
    """
    cmd = report.get("commands", {}).get("preview")
    if (type(cmd) is not dict or type(cmd.get("returncode")) is not int
            or any(type(cmd.get(k)) is not bool for k in ("timed_out", "interrupted", "overflow"))):
        execution = result("INDETERMINATE", "missing complete command status")
    elif any(cmd[k] for k in ("timed_out", "interrupted", "overflow")):
        execution = result("FAIL", "observed timeout, interruption or overflow")
    elif cmd["returncode"] != 0:
        execution = result("FAIL", "observed nonzero command exit")
    else:
        execution = result("PASS", "command reports clean exit")
    cleanup = report.get("reconciliation", {})
    if cleanup.get("forced_kill") is True:
        lifecycle = result("FAIL", "forced cleanup observed")
    elif (cleanup.get("complete") is True and cleanup.get("stopped_task_seen") is True
          and cleanup.get("forced_kill") is False):
        lifecycle = result("PASS", "reported complete cleanup of known stopped task")
    else:
        lifecycle = result("INDETERMINATE", "missing complete stopped-task or cleanup evidence")
    preservation_state = report.get("preservation")
    preservation = result(preservation_state, "reported pre/post measurement verdict") if preservation_state in (
        "PASS", "FAIL", "INDETERMINATE") else result("INDETERMINATE", "no post measurement")
    signal = report.get("signal")
    interrupted = result("FAIL", "supervisor signal observed") if type(signal) is int else (
        result("PASS", "no supervisor signal reported") if "signal" in report and signal is None
        else result("INDETERMINATE", "signal observation absent"))
    predicates = {"execution": execution, "cleanup": lifecycle,
                  "preservation": preservation, "supervisor_signal": interrupted}
    states = {p["state"] for p in predicates.values()}
    internal = ("FAIL" if "FAIL" in states else
                "INDETERMINATE" if "INDETERMINATE" in states or report.get("errors") else "PASS")
    return {"predicates": predicates, "internal_state": internal,
            "external_state": "INDETERMINATE", "external_reason":
            "independent startup, unit, authority, terminal and custody adjudication required",
            "t2_state": "NOT_EVALUATED"}


# Deliberately narrow grammar matching the locked local-deb fixture outputs.
# Actual production APT grammar requires guest review before use.
INST = re.compile(r"Inst ([a-z0-9][a-z0-9+.-]*) (?:\[([^\s\[\]]+)\] )?\(([^\s()]+) local-deb \[(amd64|all)\]\)")
MAX_OUTPUT = 256 * 1024


def verify_transaction(stdout, expected):
    """Independent raw output comparison; no APT call or package operation."""
    if type(stdout) is not bytes or len(stdout) > MAX_OUTPUT or type(expected) is not bytes:
        raise ValueError("invalid bounded transaction evidence")
    planned = expected.decode("ascii").splitlines()
    if (len(planned) != 32 or len(set(planned)) != 32
            or any(len(row.split("\t")) != 4 for row in planned)):
        raise ValueError("expected 32 unique planned rows")
    keys = [tuple(row.split("\t")[:2]) for row in planned]
    if len(set(keys)) != 32:
        raise ValueError("duplicate planned package/architecture")
    rows = []
    for line in stdout.decode("ascii").splitlines():
        words = line.split()
        if not words:
            continue
        if words[0] in ("Remv", "Purg"):
            raise ValueError("removal or purge in preview")
        if words[0] == "Inst":
            match = INST.fullmatch(line)
            if match is None:
                raise ValueError("unsupported Inst line")
            package, old, new, arch = match.groups()
            rows.append("\t".join((package, arch, old or "-", new)))
    if sorted(rows) != sorted(planned):
        raise ValueError("raw transaction differs from locked plan")
    return result("PASS", "32 exact transaction rows, no removal or purge")


REQUIRED_EVIDENCE = frozenset(("attempt.json", "before-launch.json", "receipt.json",
    "systemd.stdout", "systemd.stderr", "preview.stdout", "preview.stderr",
    "list-before-delete.stdout", "list-before-delete.stderr", "delete.stdout", "delete.stderr",
    "list-after-delete.stdout", "list-after-delete.stderr",
    *(f"{when}-{name}.json" for when in ("before", "after")
      for name in ("rootfs", "layer-reference", "inputs", "plan", "config", "entrypoint"))))


def verify_custody_record(directory, raw, digest, authority_digest, authority, *, uid=0):
    """Corroborate a separately authenticated external seal, not its issuer.

    The observer supplies raw terminal capture and a sealed listing from an
    independent store. This check binds the listing to bytes and the attempt;
    it does not infer terminal observations from a self-reported receipt.
    """
    record = read_record(raw, digest)
    _keys(record, ("schema", "task_id", "boot_id", "authorization_sha256",
                   "unit_sha256", "terminal_raw_sha256", "terminal_result",
                   "runtime_absent", "cgroup_absent", "files"))
    if (record["schema"] != "ri.host0.preview-custody.v1-draft"
            or not _hex(authority_digest)
            or record["authorization_sha256"] != authority_digest
            or not _hex(authority.get("task_id"), TASK)
            or not _hex(authority.get("boot_id"), BOOT)
            or record["task_id"] != authority["task_id"]
            or record["boot_id"] != authority["boot_id"]
            or not _hex(authority.get("unit_sha256"))
            or record["unit_sha256"] != authority["unit_sha256"]
            or not _hex(record["terminal_raw_sha256"])):
        raise ValueError("custody record context mismatch")
    if (record["terminal_result"] != "clean-exit" or record["runtime_absent"] is not True
            or record["cgroup_absent"] is not True):
        raise ValueError("terminal or cleanup evidence not established")
    files = record["files"]
    if (type(files) is not dict or set(files) != REQUIRED_EVIDENCE
            or not all(_hex(value) for value in files.values())):
        raise ValueError("incomplete or unexpected evidence manifest")
    root = Path(directory)
    before = _protected_dir(root, uid)
    if {p.name for p in root.iterdir()} != REQUIRED_EVIDENCE:
        raise ValueError("evidence file set mismatch")
    actual = {name: _hash_file(root / name, uid) for name in sorted(REQUIRED_EVIDENCE)}
    if (actual != files or _identity(root.lstat()) != _identity(before)
            or {p.name for p in root.iterdir()} != REQUIRED_EVIDENCE):
        raise ValueError("evidence file identity mismatch")
    return {"state": "PASS", "reason": "exact sealed file set and context match",
            "seal_sha256": digest, "external_authentication": "REQUIRED",
            "terminal_raw_sha256": record["terminal_raw_sha256"],
            "t2_state": "NOT_EVALUATED"}
