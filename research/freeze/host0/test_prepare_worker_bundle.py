"""Inert checks on the source-only rootfs preparation plan."""

import gzip
import hashlib
import io
import shlex
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

from prepare_worker_bundle import audit_base_layer, preparation_spec


class PreparationTests(unittest.TestCase):
    def make_layer(self, directory, members):
        path = Path(directory) / "layer.tar.gz"
        with tarfile.open(path, mode="w:gz") as archive:
            for name, kind, link in members:
                item = tarfile.TarInfo(name)
                item.type = kind
                item.linkname = link
                if kind == tarfile.REGTYPE:
                    item.size = 1
                    archive.addfile(item, io.BytesIO(b"x"))
                else:
                    archive.addfile(item)
        compressed = path.read_bytes()
        pin = {"layer": {"size": len(compressed),
                         "digest": "sha256:" + hashlib.sha256(compressed).hexdigest()},
               "diff_id": "sha256:" + hashlib.sha256(gzip.decompress(compressed)).hexdigest()}
        return path, pin

    def test_base_accepts_regular_paths_symlinks_and_owned_hardlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            layer, pin = self.make_layer(directory, (
                ("usr", tarfile.DIRTYPE, ""), ("usr/bin", tarfile.DIRTYPE, ""),
                ("usr/bin/file", tarfile.REGTYPE, ""),
                ("usr/bin/copy", tarfile.LNKTYPE, "usr/bin/file"),
                ("bin", tarfile.SYMTYPE, "usr/bin"),
            ))
            self.assertEqual(audit_base_layer(layer, pin), 5)
            pin["diff_id"] = "sha256:" + "0" * 64
            with self.assertRaisesRegex(ValueError, "diff ID"):
                audit_base_layer(layer, pin)

    def test_base_rejects_escapes_special_files_and_unsafe_ancestors(self):
        for members in (
            (("../escape", tarfile.REGTYPE, ""),),
            (("device", tarfile.CHRTYPE, ""),),
            (("link", tarfile.LNKTYPE, "outside"),),
            (("link", tarfile.SYMTYPE, "/outside"), ("link/file", tarfile.REGTYPE, "")),
            (("file", tarfile.REGTYPE, ""), ("./file", tarfile.REGTYPE, "")),
        ):
            with self.subTest(members=members), tempfile.TemporaryDirectory() as directory:
                layer, pin = self.make_layer(directory, members)
                with self.assertRaises(ValueError):
                    audit_base_layer(layer, pin)

    def test_preview_and_configure_are_separate_policy_inputs(self):
        for phase in ("preview", "configure"):
            spec = preparation_spec("ri-host0-prep-" + "1" * 32, phase, ["fixture.deb"],
                                    Path("/inputs"), Path("/plan"), Path("/entrypoint"))
            self.assertIs(spec["root"]["readonly"], phase == "preview")
            self.assertEqual(spec["process"]["args"][-2:], [phase, "/run/ri-inputs/fixture.deb"])
            self.assertIn({"type": "network"}, spec["linux"]["namespaces"])
            self.assertEqual(spec["linux"]["cgroupsPath"],
                             "/system.slice/ri-host0-prep-" + "1" * 32 + ".service/task/worker")
            self.assertNotIn("CAP_SYS_ADMIN", spec["process"]["capabilities"]["bounding"])
            self.assertTrue(all("ro" in mount["options"] for mount in spec["mounts"]
                                if mount["type"] == "bind"))
        with self.assertRaisesRegex(ValueError, "task identity"):
            preparation_spec("preexisting", "configure", [], Path("/inputs"),
                             Path("/plan"), Path("/entrypoint"))

    def test_entrypoint_shell_syntax(self):
        script = Path(__file__).with_name("prepare_worker_inside.sh")
        subprocess.run(["/bin/sh", "-n", str(script)], check=True)

    def test_entrypoint_redirections_preserve_package_arguments(self):
        script = Path(__file__).with_name("prepare_worker_inside.sh")
        commands = script.read_text().replace("\\\n", "").splitlines()
        apt = next(line for line in commands if line.startswith("/usr/bin/apt-get --simulate"))
        query = next(line for line in commands if line.startswith("/usr/bin/dpkg-query"))
        self.assertEqual(shlex.split(apt)[-4:], ["install", "$@", ">", "/run/ri-prepare/preview"])
        self.assertEqual(shlex.split(query)[-3:], [
            "-f=${Package}\\t${Architecture}\\t${Version}\\t${db:Status-Status}\\n",
            ">", "/run/ri-prepare/installed.unsorted",
        ])
