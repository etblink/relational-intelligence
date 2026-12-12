"""P0-R1 preview evidence predicates. Pure checks; never execute or authorize.

Normalized service observations require independently reviewed raw capture and
parser for the actual guest systemd version. A self-assessment cannot confer
external acceptance or HOST-1 qualification.
"""
import re

from preview_startup import _keys, _hex, read_record, TASK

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
