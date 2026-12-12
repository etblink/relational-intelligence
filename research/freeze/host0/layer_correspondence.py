"""P0-R1 candidate: compare a measured tree to a pinned single tar layer.

No extraction or execution. Strict admitted tar subset, synthetic root policy,
target inode metadata for hardlinks, only root mtime normalized. A matching
digest chain is not an external publisher signature.
"""
import hashlib
import io
import json
import os
import stat
import tarfile

from prepare_worker_bundle import audit_base_layer, _base_path, _digest
from rootfs_inventory import write_rootfs_inventory


def _order(path):
    return tuple(os.fsencode(part) for part in path.split("/"))


def reference_rows(layer, base):
    audit_base_layer(layer, base)
    rows = {".": {"path": ".", "type": "directory", "mode": 0o755,
                  "uid": 0, "gid": 0, "xattrs": {}}}
    groups = {}
    with tarfile.open(layer, "r:gz") as archive:
        for member in archive:
            path = str(_base_path(member.name))
            if (path in rows or member.pax_headers or member.sparse is not None
                    or member.type not in (tarfile.REGTYPE, tarfile.AREGTYPE,
                                           tarfile.DIRTYPE, tarfile.SYMTYPE, tarfile.LNKTYPE)
                    or type(member.mtime) is not int or member.mtime < 0
                    or member.uid < 0 or member.gid < 0
                    or (not member.isfile() and member.size != 0)):
                raise ValueError("unsupported layer reference metadata")
            row = {"path": path, "mode": stat.S_IMODE(member.mode),
                   "uid": member.uid, "gid": member.gid,
                   "mtime_ns": member.mtime * 1_000_000_000, "xattrs": {}}
            if member.isfile():
                with archive.extractfile(member) as stream:
                    digest = _digest(stream)
                row.update(type="file", size=member.size, sha256=digest)
            elif member.isdir():
                row["type"] = "directory"
            elif member.issym():
                if row["mode"] != 0o777 or not member.linkname:
                    raise ValueError("unsupported symlink metadata")
                row.update(type="symlink", target=member.linkname)
            else:
                target = str(_base_path(member.linkname))
                original = rows.get(target)
                if original is None or original["type"] != "file" or target in {
                    alias for aliases in groups.values() for alias in aliases
                }:
                    raise ValueError("unsupported hardlink target")
                # A hardlink header has no independent inode. Require mode
                # and ownership agreement; original regular header owns mtime.
                if any(row[key] != original[key] for key in ("mode", "uid", "gid")):
                    raise ValueError("ambiguous hardlink metadata")
                row = dict(original, path=path)
                groups.setdefault(target, []).append(path)
            rows[path] = row
    for target, aliases in groups.items():
        paths = [target, *aliases]
        first = min(paths, key=_order)
        for path in paths:
            rows[path]["hardlink_group"] = first
    return rows


def measured_rows(raw):
    records = [json.loads(line) for line in raw.splitlines()]
    if (len(records) < 3
            or records[0] != {"schema": "ri.host0.rootfs-inventory.v1-draft"}
            or records[-1] != {"entries": len(records) - 2, "status": "complete"}):
        raise ValueError("incomplete observed inventory")
    rows = {}
    for row in records[1:-1]:
        path = row["path"]
        if path in rows:
            raise ValueError("duplicate observed inventory path")
        rows[path] = row
    if "." not in rows or type(rows["."]["mtime_ns"]) is not int:
        raise ValueError("missing synthetic root timestamp")
    # Do not change the raw bytes or their digest. Normalize only for reference.
    del rows["."]["mtime_ns"]
    return rows


def reference_bytes(rows):
    return (json.dumps({"schema": "ri.host0.layer-reference.v1-draft", "rows": rows},
                       ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


class LayerMismatch(ValueError):
    """Observed inventory is complete but differs from the layer reference."""


def compare_layer(layer, base, root, retain=None):
    expected = reference_rows(layer, base)
    sink = io.BytesIO()
    entries = write_rootfs_inventory(root, sink)
    raw = sink.getvalue()
    ref = reference_bytes(expected)
    if retain is not None:
        retain("layer-reference", ref)
        retain("rootfs", raw)
    measured = measured_rows(raw)
    if measured != expected:
        for path in sorted(set(measured) | set(expected), key=_order):
            if measured.get(path) != expected.get(path):
                raise LayerMismatch("layer-to-tree mismatch at " + repr(path))
    return {
        "entries": entries,
        "reference_sha256": hashlib.sha256(ref).hexdigest(),
        "observed_sha256": hashlib.sha256(raw).hexdigest(),
    }, ref, raw
