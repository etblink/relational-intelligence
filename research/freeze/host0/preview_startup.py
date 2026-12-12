"""P0-R1 source-only startup/authorization checks. Never launch a task.

Deploy the exact source subset in a dedicated protected directory; the repo
checkout itself is not that directory. The observer must authenticate this
bootstrap and Python/runtime dependency inventory BEFORE interpreter startup.
These checks corroborate that external evidence, not authenticate themselves.
"""
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

SOURCE_NAMES = frozenset((
    "preview_startup.py", "preview_evidence.py", "launch_worker_preview.py",
    "prepare_worker_bundle.py", "prepare_worker_inside.sh",
    "rootfs_inventory.py", "layer_correspondence.py",
))
PIN_NAMES = frozenset(("config_sha256", "entrypoint_sha256", "rootfs_sha256"))
HEX64 = re.compile(r"[0-9a-f]{64}")
TASK = re.compile(r"ri-host0-prep-[0-9a-f]{32}")
BOOT = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
COMMIT = re.compile(r"[0-9a-f]{40}")
MAX_RECORD_BYTES = 65536


def _hex(value, regex=HEX64):
    return type(value) is str and regex.fullmatch(value) is not None


def _keys(record, expected):
    if type(record) is not dict or set(record) != set(expected):
        raise ValueError("unexpected or missing record fields")


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError("nonfinite JSON value")


def read_record(raw, expected_sha256):
    if (type(raw) is not bytes or not 0 < len(raw) <= MAX_RECORD_BYTES
            or not _hex(expected_sha256)
            or hashlib.sha256(raw).hexdigest() != expected_sha256):
        raise ValueError("record identity mismatch")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique,
                      parse_constant=_invalid_constant)


def canonical_path(value):
    if type(value) is not str or not value.startswith("/") or value == "/":
        raise ValueError("expected absolute non-root path")
    p = Path(value)
    if str(p) != value or ".." in p.parts or value.startswith("//"):
        raise ValueError("noncanonical path")
    return p


def validate_authorization(raw, digest, task_id, boot_id, stage, now):
    """Validate a claimed external record against separately supplied pins.

    Digest must be obtained independently from owner; this function never
    creates or grants authorization. Explicit boot/task/path/time binding.
    """
    record = read_record(raw, digest)
    _keys(record, ("schema", "phase", "task_id", "boot_id", "stage",
                   "source_commit", "source_manifest_sha256", "unit_sha256",
                   "runtime_manifest_sha256", "base_trust_record_sha256",
                   "valid_from", "valid_until", "pins"))
    if record["schema"] != "ri.host0.preview-authorization.v1-draft" or record["phase"] != "preview":
        raise ValueError("wrong authority scope")
    if (not _hex(task_id, TASK) or not _hex(boot_id, BOOT)
            or record["task_id"] != task_id or record["boot_id"] != boot_id
            or canonical_path(record["stage"]) != canonical_path(stage)):
        raise ValueError("authorization context mismatch")
    for name in ("valid_from", "valid_until"):
        if type(record[name]) is not int or record[name] < 0:
            raise ValueError("invalid authorization interval")
    if (type(now) is not int or not record["valid_from"] <= now < record["valid_until"]):
        raise ValueError("authorization outside validity interval")
    if not _hex(record["source_commit"], COMMIT):
        raise ValueError("invalid reviewed commit")
    for name in ("source_manifest_sha256", "unit_sha256", "runtime_manifest_sha256",
                 "base_trust_record_sha256"):
        if not _hex(record[name]):
            raise ValueError("invalid external evidence digest")
    _keys(record["pins"], PIN_NAMES)
    if not all(_hex(pin) for pin in record["pins"].values()):
        raise ValueError("invalid reviewed input pin")
    return record


def verify_flags(flags):
    for name in ("isolated", "ignore_environment", "no_user_site", "no_site", "dont_write_bytecode"):
        if getattr(flags, name, None) != 1:
            raise ValueError("required isolated Python startup flag absent: " + name)


def _identity(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_uid, info.st_gid,
            info.st_nlink, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def _protected_dir(path, uid):
    info = path.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != uid or info.st_mode & 0o022:
        raise ValueError("unprotected source directory")
    return info


def _hash_file(path, uid):
    info = path.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != uid or info.st_nlink != 1
            or info.st_mode & 0o022):
        raise ValueError("unprotected source file")
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        if _identity(os.fstat(stream.fileno())) != _identity(info):
            raise ValueError("source identity changed before read")
        digest = hashlib.sha256()
        while chunk := stream.read(256 * 1024):
            digest.update(chunk)
        if _identity(os.fstat(stream.fileno())) != _identity(info):
            raise ValueError("source identity changed during read")
    if _identity(path.lstat()) != _identity(info):
        raise ValueError("source path identity changed")
    return digest.hexdigest()


def verify_source_subset(root, raw, digest, *, uid=0):
    """Exact flat staged source set. uid parameter supports nonroot fixtures.

    Caller must separately check protected ancestor paths and quiescence.
    No imports from root, no execution, no bytecode/cache/symlink allowed.
    """
    manifest = read_record(raw, digest)
    _keys(manifest, ("schema", "source_commit", "files"))
    if (manifest["schema"] != "ri.host0.preview-source.v1-draft"
            or not _hex(manifest["source_commit"], COMMIT)):
        raise ValueError("invalid source manifest")
    _keys(manifest["files"], SOURCE_NAMES)
    if not all(_hex(pin) for pin in manifest["files"].values()):
        raise ValueError("invalid source pin")
    root = Path(root)
    before = _protected_dir(root, uid)
    if {p.name for p in root.iterdir()} != SOURCE_NAMES:
        raise ValueError("unexpected source set, including cache or bytecode")
    actual = {name: _hash_file(root / name, uid) for name in sorted(SOURCE_NAMES)}
    if (actual != manifest["files"] or _identity(root.lstat()) != _identity(before)
            or {p.name for p in root.iterdir()} != SOURCE_NAMES):
        raise ValueError("source manifest mismatch")
    return manifest


def verify_startup(source_root, source_raw, authority, runtime_python, python_sha256):
    """Read-only corroboration; never add source_root to sys.path or launch.

    Runtime/stdlib and unit pins must be externally verified before startup.
    This checks actual flags, resolved interpreter bytes and exact source set.
    """
    verify_flags(sys.flags)
    root = canonical_path(str(source_root))
    if root.resolve(strict=True) != root:
        raise ValueError("noncanonical source root")
    for parent in reversed(root.parents):
        _protected_dir(parent, 0)
    python = canonical_path(runtime_python)
    if python.resolve(strict=True) != python or Path(sys.executable).resolve(strict=True) != python:
        raise ValueError("interpreter path mismatch")
    for parent in reversed(python.parents):
        _protected_dir(parent, 0)
    if not _hex(python_sha256) or _hash_file(python, 0) != python_sha256:
        raise ValueError("interpreter identity mismatch")
    manifest = verify_source_subset(root, source_raw, authority["source_manifest_sha256"])
    if manifest["source_commit"] != authority["source_commit"]:
        raise ValueError("source commit mismatch")
    if manifest["files"]["prepare_worker_inside.sh"] != authority["pins"]["entrypoint_sha256"]:
        raise ValueError("entrypoint/source binding mismatch")
    return {"source_manifest_sha256": authority["source_manifest_sha256"],
            "source_commit": manifest["source_commit"],
            "python_path": str(python), "python_sha256": python_sha256,
            "source_files": manifest["files"], "external_authentication": "REQUIRED"}
