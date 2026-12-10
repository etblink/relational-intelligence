"""Small filesystem fixtures for HOST-0 rootfs hashing."""

import hashlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from rootfs_inventory import resolve_guest_file, write_rootfs_inventory


class RootfsInventoryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.scratch = Path(temporary.name)
        self.root = self.scratch / "rootfs"
        self.root.mkdir()

    def inventory(self):
        sink = io.BytesIO()
        write_rootfs_inventory(self.root, sink)
        return sink.getvalue()

    def test_records_bytes_metadata_and_symlinks_without_following(self):
        executable = self.root / "interpreter"
        executable.write_bytes(b"binary fixture")
        executable.chmod(0o755)
        os.setxattr(executable, "user.ri-test", b"test")
        (self.root / "alias").symlink_to("/guest-only/interpreter")
        first = self.inventory()
        self.assertEqual(first, self.inventory())
        rows = {row["path"]: row for row in map(json.loads, first.splitlines()) if "path" in row}
        self.assertEqual(rows["interpreter"]["sha256"], hashlib.sha256(b"binary fixture").hexdigest())
        self.assertEqual(rows["interpreter"]["mode"], 0o755)
        self.assertEqual(rows["interpreter"]["xattrs"], {"user.ri-test": "dGVzdA=="})
        self.assertEqual(rows["alias"]["target"], "/guest-only/interpreter")
        executable.chmod(0o644)
        self.assertNotEqual(first, self.inventory())

    def test_records_only_closed_hardlink_groups(self):
        (self.root / "data").write_bytes(b"fixture")
        os.link(self.root / "data", self.root / "copy")
        raw = self.inventory()
        rows = {row["path"]: row for row in map(json.loads, raw.splitlines()) if "path" in row}
        self.assertEqual(rows["data"]["hardlink_group"], "copy")
        self.assertEqual(rows["copy"]["hardlink_group"], "copy")
        os.link(self.root / "data", self.scratch / "outside")
        with self.assertRaisesRegex(ValueError, "outside staging root"):
            self.inventory()

    def test_rejects_special_files(self):
        os.mkfifo(self.root / "unexpected-fifo")
        with self.assertRaisesRegex(ValueError, "special file"):
            self.inventory()

    def test_resolves_usrmerge_and_absolute_links_within_guest(self):
        (self.root / "usr/bin").mkdir(parents=True)
        (self.root / "usr/sbin").mkdir()
        executable = self.root / "usr/bin/ip"
        executable.write_bytes(b"guest executable")
        (self.root / "bin").symlink_to("usr/bin")
        (self.root / "sbin").symlink_to("usr/sbin")
        (self.root / "usr/sbin/ip").symlink_to("/../../bin/ip")
        (self.root / "loop").symlink_to("loop")
        rows = {row["path"]: row for row in map(json.loads, self.inventory().splitlines())
                if "path" in row}
        self.assertEqual(resolve_guest_file(rows, "/sbin/ip")["path"], "usr/bin/ip")
        with self.assertRaisesRegex(ValueError, "too many guest symlinks"):
            resolve_guest_file(rows, "/loop")

    def test_rejects_nested_mounts_including_escaped_paths(self):
        mount = os.fsencode(self.root) + b"/private\\040cache"
        row = b"23 22 0:1 / " + mount + b" rw - tmpfs tmpfs rw\n"
        with patch("rootfs_inventory.open", return_value=io.BytesIO(row), create=True):
            with self.assertRaisesRegex(ValueError, "mount remains below"):
                self.inventory()
