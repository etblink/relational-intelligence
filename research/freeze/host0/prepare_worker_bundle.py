"""Plan the isolated, offline HOST-0 package configuration task."""

import argparse
import gzip
import hashlib
import json
import re
import stat
import tarfile
from pathlib import Path, PurePosixPath

LOCK_SHA256 = "d6208f824a6a31decdf34b10b994ed4f3816bb3993ad06da00a36af551214c11"
CAPS = [
    "CAP_CHOWN", "CAP_DAC_OVERRIDE", "CAP_FOWNER", "CAP_FSETID",
    "CAP_KILL", "CAP_SETGID", "CAP_SETUID", "CAP_SYS_CHROOT",
]
NAMESPACES = ("pid", "network", "ipc", "uts", "mount", "cgroup")
PREP_ID = re.compile(r"ri-host0-prep-[0-9a-f]{32}")


def _digest(stream):
    digest = hashlib.sha256()
    while chunk := stream.read(256 * 1024):
        digest.update(chunk)
    return digest.hexdigest()


def _hash(path):
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("expected a regular input file")
    with path.open("rb") as stream:
        return _digest(stream)


def _base_path(name):
    path = PurePosixPath(name)
    if path.is_absolute() or path == PurePosixPath(".") or ".." in path.parts:
        raise ValueError("unsafe base-layer path")
    return path


def audit_base_layer(layer, base):
    """Check both pinned byte identities and the accepted tar member types."""
    if (layer.stat().st_size != base["layer"]["size"]
            or "sha256:" + _hash(layer) != base["layer"]["digest"]):
        raise ValueError("base layer compressed identity mismatch")
    with gzip.open(layer, "rb") as stream:
        if "sha256:" + _digest(stream) != base["diff_id"]:
            raise ValueError("base layer diff ID mismatch")
    entries = {}
    with tarfile.open(layer, mode="r:gz") as archive:
        for member in archive:
            path = _base_path(member.name)
            if path in entries or member.pax_headers:
                raise ValueError("duplicate path or unexpected base-layer metadata")
            if member.islnk():
                target = _base_path(member.linkname)
                original = entries.get(target)
                if original is None or not original.isfile():
                    raise ValueError("invalid base-layer hard link")
            elif not (member.isfile() or member.isdir() or member.issym()):
                raise ValueError("unsupported base-layer member")
            entries[path] = member
    for path in entries:
        for parent in path.parents:
            if parent != PurePosixPath(".") and (parent not in entries or not entries[parent].isdir()):
                raise ValueError("base-layer member has unsafe ancestor")
    return len(entries)


def _status_rows(raw):
    rows = {}
    for paragraph in raw.decode("utf-8").strip().split("\n\n"):
        fields = dict(line.split(": ", 1) for line in paragraph.splitlines()
                      if re.match(r"^[A-Za-z0-9-]+: ", line))
        key = (fields["Package"], fields["Architecture"])
        if key in rows or fields["Status"] != "install ok installed":
            raise ValueError("unexpected baseline package status")
        rows[key] = (fields["Version"], "installed")
    return rows


def _readonly_bind(source, destination):
    return {
        "destination": destination, "type": "bind", "source": str(source),
        "options": ["bind", "ro", "rprivate", "nodev", "nosuid", "noexec"],
    }


def preparation_unit_cgroup(task_id):
    if type(task_id) is not str or not PREP_ID.fullmatch(task_id):
        raise ValueError("invalid preparation task identity")
    return f"/system.slice/{task_id}.service"


def preparation_spec(task_id, action, package_names, packages, plan, entrypoint):
    if action not in ("preview", "configure"):
        raise ValueError("invalid preparation task identity or phase")
    return {
        "ociVersion": "1.2.1",
        "hostname": "ri-host0-preparation",
        "root": {"path": "rootfs", "readonly": action == "preview"},
        "process": {
            "user": {"uid": 0, "gid": 0, "additionalGids": []},
            "terminal": False,
            "cwd": "/",
            "args": ["/bin/sh", "/run/ri-prepare.sh", action,
                     *("/run/ri-inputs/" + name for name in package_names)],
            "env": ["PATH=/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL=C", "HOME=/root",
                    "TZ=Etc/UTC", "DEBIAN_FRONTEND=noninteractive"],
            "noNewPrivileges": True,
            "capabilities": {"bounding": CAPS, "effective": CAPS, "permitted": CAPS,
                             "inheritable": [], "ambient": []},
            "rlimits": [{"type": "RLIMIT_CORE", "soft": 0, "hard": 0}],
        },
        "mounts": [
            {"destination": "/proc", "type": "proc", "source": "proc",
             "options": ["nosuid", "nodev", "noexec", "ro"]},
            {"destination": "/dev", "type": "tmpfs", "source": "tmpfs",
             "options": ["nosuid", "noexec", "mode=755", "size=4m"]},
            {"destination": "/run", "type": "tmpfs", "source": "tmpfs",
             "options": ["nosuid", "nodev", "noexec", "mode=755", "size=32m"]},
            _readonly_bind(packages, "/run/ri-inputs"),
            _readonly_bind(plan, "/run/ri-plan"),
            _readonly_bind(entrypoint, "/run/ri-prepare.sh"),
        ],
        "linux": {
            "cgroupsPath": preparation_unit_cgroup(task_id) + "/task/worker",
            "namespaces": [{"type": name} for name in NAMESPACES],
            "resources": {"memory": {"limit": 805306368, "swap": 805306368},
                          "cpu": {"period": 100000, "quota": 100000}, "pids": {"limit": 64}},
        },
    }


def preparation_files(inputs, bundle, task_id, action):
    """Derive the exact file bytes from the pinned inputs and the staging paths."""
    inputs, bundle = (Path(path).resolve(strict=True) for path in (inputs, bundle))
    root = bundle / "rootfs"
    if not stat.S_ISDIR(root.lstat().st_mode):
        raise ValueError("expected a real staging root")
    lock_path = inputs / "worker-packages.lock.json"
    if _hash(lock_path) != LOCK_SHA256:
        raise ValueError("unapproved package lock")
    lock = json.loads(lock_path.read_bytes())
    audit_base_layer(inputs / "registry/base-layer.tar.gz", lock["base"])
    for relative in ("var", "var/lib", "var/lib/dpkg"):
        if not stat.S_ISDIR((root / relative).lstat().st_mode):
            raise ValueError("unsafe staged dpkg status path")
    stage_status = root / "var/lib/dpkg/status"
    if _hash(stage_status) != lock["base"]["dpkg_status_sha256"]:
        raise ValueError("unexpected staged dpkg baseline")
    status = _status_rows(stage_status.read_bytes())
    packages = inputs / "packages"
    if not stat.S_ISDIR(packages.lstat().st_mode):
        raise ValueError("expected a real package directory")
    names, changes = [], []
    for row in lock["packages"]:
        name = PurePosixPath(row["filename"]).name
        file = packages / name
        if file.stat().st_size != row["bytes"] or _hash(file) != row["sha256"]:
            raise ValueError("locked package identity mismatch")
        key = (row["package"], row["architecture"])
        old = status.get(key)
        previous = row.get("replaces_version", "-")
        if (old[0] if old else "-") != previous:
            raise ValueError("locked package replacement disagrees with base")
        status[key] = (row["version"], "installed")
        changes.append("\t".join((*key, previous, row["version"])))
        names.append(name)
    if len(set(names)) != 32 or set(path.name for path in packages.iterdir()) != set(names):
        raise ValueError("unexpected package directory contents")

    plan = bundle / "ri-plan"
    entrypoint = Path(__file__).resolve().with_name("prepare_worker_inside.sh")
    _hash(entrypoint)
    spec = preparation_spec(task_id, action, names, packages, plan, entrypoint)
    installed = sorted("\t".join((*key, *value)) for key, value in status.items())
    return {
        "config.json": (json.dumps(spec, indent=2) + "\n").encode("utf-8"),
        "ri-plan/baseline.sha256": (lock["base"]["dpkg_status_sha256"]
                                     + "  /var/lib/dpkg/status\n").encode("utf-8"),
        "ri-plan/changes.tsv": ("\n".join(sorted(changes)) + "\n").encode("utf-8"),
        "ri-plan/installed.tsv": ("\n".join(installed) + "\n").encode("utf-8"),
    }


def prepare_bundle(inputs, bundle, task_id, action):
    """Write the exact launch configuration and package comparisons. Never launch."""
    bundle = Path(bundle).resolve(strict=True)
    files = preparation_files(inputs, bundle, task_id, action)
    if (bundle / "config.json").exists():
        raise ValueError("bundle configuration already exists")
    (bundle / "ri-plan").mkdir()
    for relative, content in files.items():
        with (bundle / relative).open("xb") as stream:
            stream.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("task_id")
    parser.add_argument("action", choices=("preview", "configure"))
    options = parser.parse_args()
    prepare_bundle(options.inputs, options.bundle, options.task_id, options.action)
