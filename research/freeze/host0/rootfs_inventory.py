"""Inventory a prepared HOST-0 rootfs after its setup mounts are removed."""

import argparse
import base64
import hashlib
import json
import os
import re
import stat
import sys
from collections import deque
from pathlib import Path


def _reject_nested_mounts(root):
    prefix = os.fsencode(root) + b"/"
    with open("/proc/self/mountinfo", "rb") as stream:
        for line in stream:
            fields = line.split(b" ")
            if len(fields) < 6:
                raise ValueError("malformed mount inventory")
            mountpoint = re.sub(rb"\\([0-7]{3})", lambda match: bytes([int(match[1], 8)]), fields[4])
            if mountpoint.startswith(prefix):
                raise ValueError("mount remains below staging root")


def _identity(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_uid, info.st_gid,
            info.st_nlink, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def _xattrs(path):
    names = sorted(os.listxattr(path, follow_symlinks=False))
    return {name: base64.b64encode(os.getxattr(path, name, follow_symlinks=False)).decode("ascii")
            for name in names}


def _file_digest(path, info):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        if _identity(os.fstat(stream.fileno())) != _identity(info):
            raise ValueError("file changed before hashing")
        digest = hashlib.sha256()
        while chunk := stream.read(256 * 1024):
            digest.update(chunk)
        if _identity(os.fstat(stream.fileno())) != _identity(info):
            raise ValueError("file changed while hashing")
    return digest.hexdigest()


def resolve_guest_file(entries, path):
    """Resolve an absolute guest path entirely within inventory records."""
    if type(path) is not str or not path.startswith("/"):
        raise ValueError("expected an absolute guest path")
    pending = deque(path.split("/"))
    parents = []
    link_count = 0
    while pending:
        name = pending.popleft()
        if name in ("", "."):
            continue
        if name == "..":
            if parents:
                parents.pop()
            continue
        candidate = "/".join([*parents, name])
        row = entries.get(candidate)
        if row is None:
            raise ValueError("guest path missing from inventory")
        if row["type"] == "symlink":
            link_count += 1
            if link_count > 40:
                raise ValueError("too many guest symlinks")
            target = row["target"]
            if target.startswith("/"):
                parents.clear()
            pending.extendleft(reversed(target.split("/")))
        elif row["type"] == "directory":
            parents.append(name)
        elif row["type"] == "file" and not pending:
            return row
        else:
            raise ValueError("guest path does not resolve to a regular file")
    raise ValueError("guest path does not resolve to a regular file")


def write_rootfs_inventory(root, output):
    """Write sorted JSONL records and return the number of inventoried entries.

    Use an output outside the staging root. Read-only traversal rejects
    nested mounts, special files and hard links extending beyond the root.
    The caller keeps the tree immutable from inventory through later use.
    """
    supplied = Path(root)
    if not stat.S_ISDIR(supplied.lstat().st_mode):
        raise ValueError("expected a real staging directory")
    root = supplied.resolve(strict=True)
    if root == Path("/"):
        raise ValueError("refusing to inventory the host root")
    _reject_nested_mounts(root)
    root_info = root.lstat()
    hardlinks = {}
    entry_count = 0

    def emit(value):
        output.write(json.dumps(value, ensure_ascii=True, sort_keys=True,
                                separators=(",", ":")).encode("ascii") + b"\n")

    def visit(path, relative):
        nonlocal entry_count
        info = path.lstat()
        if info.st_dev != root_info.st_dev:
            raise ValueError("unexpected filesystem below staging root")
        row = {"path": relative, "mode": stat.S_IMODE(info.st_mode), "uid": info.st_uid,
               "gid": info.st_gid, "mtime_ns": info.st_mtime_ns, "xattrs": _xattrs(path)}
        if stat.S_ISDIR(info.st_mode):
            row["type"] = "directory"
        elif stat.S_ISLNK(info.st_mode):
            row.update(type="symlink", target=os.readlink(path))
        elif stat.S_ISREG(info.st_mode):
            row.update(type="file", size=info.st_size, sha256=_file_digest(path, info))
        else:
            raise ValueError("special file in staging root")
        if row["type"] != "directory" and info.st_nlink > 1:
            key = (info.st_dev, info.st_ino)
            group = hardlinks.setdefault(key, {
                "first": relative, "seen": 0, "links": info.st_nlink, "info": _identity(info),
            })
            if group["info"] != _identity(info):
                raise ValueError("hard link changed while reading")
            group["seen"] += 1
            row["hardlink_group"] = group["first"]
        emit(row)
        entry_count += 1

        if row["type"] == "directory":
            for child in sorted(path.iterdir(), key=lambda item: os.fsencode(item.name)):
                child_relative = child.name if relative == "." else f"{relative}/{child.name}"
                visit(child, child_relative)
        if _identity(path.lstat()) != _identity(info):
            raise ValueError("staging entry changed while reading")

    emit({"schema": "ri.host0.rootfs-inventory.v1-draft"})
    visit(root, ".")
    if _identity(root.lstat()) != _identity(root_info):
        raise ValueError("staging root changed while reading")
    for group in hardlinks.values():
        if group["seen"] != group["links"]:
            raise ValueError("hard link points outside staging root")
    _reject_nested_mounts(root)
    emit({"entries": entry_count, "status": "complete"})
    return entry_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    write_rootfs_inventory(args.root, sys.stdout.buffer)


if __name__ == "__main__":
    main()
