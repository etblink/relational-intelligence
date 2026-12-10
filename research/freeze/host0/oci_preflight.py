"""Source-only checks on the exact OCI bundle selected for HOST-0."""

from pathlib import PurePosixPath

from host_plan import CPU_COUNT, HEX64, LOADER_ENV, MEMORY_MIB, PID_LIMIT, PROBE_TARGET, WORKER_USER
from supervisor_preflight import _document, _expect_fields

PRIVATE_NAMESPACES = {"pid", "network", "ipc", "uts", "mount", "cgroup"}
CAPABILITY_SETS = {"bounding", "effective", "inheritable", "permitted", "ambient"}
PROBE_MOUNT_OPTIONS = {"bind", "ro", "rprivate", "nosuid", "nodev", "noexec"}


def _verify_namespaces(namespaces):
    if type(namespaces) is not list or len(namespaces) != len(PRIVATE_NAMESPACES):
        raise ValueError("expected exactly six fresh namespace declarations")
    if any(type(row) is not dict or row.keys() != {"type"} or type(row["type"]) is not str
           for row in namespaces):
        raise ValueError("namespace joins or malformed declarations")
    if {row["type"] for row in namespaces} != PRIVATE_NAMESPACES:
        raise ValueError("unexpected namespace declarations")


def _verify_probe_mount(mounts, probe_source):
    if type(mounts) is not list or any(type(row) is not dict for row in mounts):
        raise ValueError("invalid mount declarations")
    matches = [row for row in mounts if row.get("destination") == PROBE_TARGET]
    if len(matches) != 1:
        raise ValueError("expected exactly one probe mount")
    mount = matches[0]
    _expect_fields(mount, {"type": "bind", "source": probe_source}, "probe_mount")
    options = mount.get("options")
    if (type(options) is not list or len(options) != len(PROBE_MOUNT_OPTIONS)
            or any(type(option) is not str for option in options)
            or set(options) != PROBE_MOUNT_OPTIONS):
        raise ValueError("unexpected probe mount options")


def verify_oci_bundle(raw, spec_sha256, *, probe_source, cgroups_path):
    """Check reviewed bytes and selected source invariants before task start.

    The caller supplies an authorized digest, staging source and owned cgroup
    path. Filesystem identity, runtime selection, full spec review and live
    enforcement are separate checks.
    """
    if type(spec_sha256) is not str or not HEX64.fullmatch(spec_sha256):
        raise ValueError("unresolved OCI spec digest")
    if type(probe_source) is not str:
        raise ValueError("invalid probe source")
    source = PurePosixPath(probe_source)
    if (source.anchor != "/" or len(source.parts) < 2
            or source.as_posix() != probe_source or ".." in source.parts):
        raise ValueError("probe source must be an absolute, canonical path")
    if type(cgroups_path) is not str or not cgroups_path or cgroups_path.strip() != cgroups_path:
        raise ValueError("expected an owned task cgroup path")
    cgroup = PurePosixPath(cgroups_path)
    if (cgroups_path in (".", "/", "//") or cgroup.as_posix() != cgroups_path
            or ".." in cgroup.parts):
        raise ValueError("expected an owned task cgroup path")

    spec = _document(raw, "sha256:" + spec_sha256)
    if type(spec) is not dict or spec.get("hooks", {}) != {}:
        raise ValueError("invalid OCI specification or hooks")
    _expect_fields(spec.get("root"), {"path": "rootfs", "readonly": True}, "root")
    process = spec.get("process")
    _expect_fields(process, {
        "noNewPrivileges": True,
        "cwd": "/",
        "args": ["/usr/bin/python3", "-I", "-S", "-B", PROBE_TARGET],
        "env": [LOADER_ENV, "LC_ALL=C", "HOME=/"],
    }, "process")
    if process.get("terminal", False) is not False:
        raise ValueError("unexpected process terminal")
    uid, gid = (int(value) for value in WORKER_USER.split(":"))
    user = process.get("user")
    _expect_fields(user, {"uid": uid, "gid": gid}, "user")
    if user.get("additionalGids", []) != []:
        raise ValueError("expected empty supplementary groups")
    caps = process.get("capabilities")
    if (type(caps) is not dict or caps.keys() - CAPABILITY_SETS
            or any(values != [] for values in caps.values())):
        raise ValueError("expected explicit empty capability sets")

    linux = spec.get("linux")
    _expect_fields(linux, {"cgroupsPath": cgroups_path}, "linux")
    _verify_namespaces(linux.get("namespaces"))
    if linux.get("netDevices", {}) != {}:
        raise ValueError("unexpected network device assignment")
    _expect_fields(linux.get("seccomp"), {"defaultAction": "SCMP_ACT_ERRNO"}, "seccomp")
    resources = linux.get("resources")
    if type(resources) is not dict or resources.get("unified", {}) != {}:
        raise ValueError("missing resource limits or unexpected unified overrides")
    memory = MEMORY_MIB * 1024 * 1024
    _expect_fields(resources.get("memory"), {"limit": memory, "swap": memory}, "memory")
    _expect_fields(resources.get("pids"), {"limit": PID_LIMIT}, "pids")
    _expect_fields(resources.get("cpu"), {"period": 100_000, "quota": CPU_COUNT * 100_000}, "cpu")
    _verify_probe_mount(spec.get("mounts"), probe_source)
