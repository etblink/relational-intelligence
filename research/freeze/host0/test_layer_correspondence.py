"""Inert, independently reconstructed controls for joint findings J01/J02."""
import gzip
import hashlib
import io
import json
import os
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import layer_correspondence as lc
import launch_worker_preview as preview


class LayerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.layer = self.root / "layer.tar.gz"
        with tarfile.open(self.layer, "w:gz") as tar:
            for name, typ, payload, mode in (
                ("usr", tarfile.DIRTYPE, None, 0o755),
                ("usr/bin", tarfile.DIRTYPE, None, 0o755),
                ("usr/bin/cmp", tarfile.REGTYPE, b"inert cmp fixture", 0o755),
                ("usr/bin/cmp-alias", tarfile.LNKTYPE, "usr/bin/cmp", 0o755),
                ("bin", tarfile.SYMTYPE, "usr/bin", 0o777),
            ):
                item = tarfile.TarInfo(name)
                item.type, item.mode, item.mtime = typ, mode, 1700000000
                if typ == tarfile.REGTYPE:
                    item.size = len(payload)
                    tar.addfile(item, io.BytesIO(payload))
                else:
                    if payload is not None:
                        item.linkname = payload
                    tar.addfile(item)
        raw = self.layer.read_bytes()
        self.pin = {"layer": {"size": len(raw), "digest": "sha256:" + hashlib.sha256(raw).hexdigest()},
                    "diff_id": "sha256:" + hashlib.sha256(gzip.decompress(raw)).hexdigest()}
        # Independent expected rows. No reference implementation used to
        # fabricate the input inventory. No real root privileges required.
        base = {"mode": 0o755, "uid": 0, "gid": 0, "mtime_ns": 1700000000000000000, "xattrs": {}}
        self.rows = [dict(base, path=".", type="directory", mtime_ns=11),
                     dict(base, path="bin", type="symlink", mode=0o777, target="usr/bin"),
                     dict(base, path="usr", type="directory"),
                     dict(base, path="usr/bin", type="directory")]
        for name in ("usr/bin/cmp", "usr/bin/cmp-alias"):
            self.rows.append(dict(base, path=name, type="file", size=17,
                                  sha256=hashlib.sha256(b"inert cmp fixture").hexdigest(),
                                  hardlink_group="usr/bin/cmp"))

    def check(self, rows, retain=None):
        def write(_root, sink):
            for row in [{"schema": "ri.host0.rootfs-inventory.v1-draft"}, *rows,
                        {"entries": len(rows), "status": "complete"}]:
                sink.write(json.dumps(row).encode() + b"\n")
            return len(rows)
        with patch.object(lc, "write_rootfs_inventory", side_effect=write):
            return lc.compare_layer(self.layer, self.pin, self.root, retain)

    def test_independent_expected_rows_match(self):
        result, ref, raw = self.check(self.rows)
        self.assertEqual(result["entries"], 6)
        self.assertEqual(result["reference_sha256"], hashlib.sha256(ref).hexdigest())
        self.assertEqual(result["observed_sha256"], hashlib.sha256(raw).hexdigest())

    def test_only_root_mtime_normalized(self):
        first, _, _ = self.check(self.rows)
        self.rows[0]["mtime_ns"] = 22
        second, _, _ = self.check(self.rows)
        self.assertEqual(first["reference_sha256"], second["reference_sha256"])
        self.assertNotEqual(first["observed_sha256"], second["observed_sha256"])

    def test_reference_pin_accepts_two_honest_root_times(self):
        first, _, _ = self.check(self.rows)
        approved = {"layer_reference_sha256": first["reference_sha256"]}
        preview.verify_reference_pin(first, approved)
        self.rows[0]["mtime_ns"] = 22
        second, _, _ = self.check(self.rows)
        preview.verify_reference_pin(second, approved)
        with self.assertRaises(lc.LayerMismatch):
            preview.verify_reference_pin(second, {"layer_reference_sha256": "0" * 64})
        self.assertNotEqual(first["observed_sha256"], second["observed_sha256"])

    def test_remeasured_substitution_rejected_and_retained(self):
        self.rows[-2]["sha256"] = hashlib.sha256(b"different").hexdigest()
        saved = {}
        with self.assertRaisesRegex(lc.LayerMismatch, "layer-to-tree mismatch"):
            self.check(self.rows, saved.__setitem__)
        self.assertEqual(set(saved), {"layer-reference", "rootfs"})

    def test_missing_extra_metadata_and_link_controls(self):
        for rows in (self.rows[:-1], self.rows + [dict(self.rows[-1], path="extra")],
                     [*self.rows[:-1], dict(self.rows[-1], uid=99)],
                     [*self.rows[:-1], dict(self.rows[-1], xattrs={"user.fixture": "eA=="})],
                     [*self.rows[:-1], dict(self.rows[-1], hardlink_group="other")],
                     [dict(self.rows[0], mode=0o777), *self.rows[1:]],
                     [self.rows[0], dict(self.rows[1], target="/wrong"), *self.rows[2:]]):
            with self.subTest(rows=rows), self.assertRaises(lc.LayerMismatch):
                self.check(rows)

    def test_bad_archive_identity(self):
        pin = dict(self.pin, diff_id="sha256:" + "0" * 64)
        with self.assertRaisesRegex(ValueError, "diff ID"):
            lc.reference_rows(self.layer, pin)

    def test_duplicate_observation_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate observed"):
            self.check(self.rows + [self.rows[-1]])


class PreservationTests(unittest.TestCase):
    def report(self):
        return {"inputs": {"snapshot": "before"}, "errors": [], "signal": None,
                "commands": {"preview": {"returncode": 0, "interrupted": False,
                                          "timed_out": False, "overflow": False}},
                "reconciliation": {"complete": True, "stopped_task_seen": True, "forced_kill": False}}

    def check(self, result=None, error=None):
        report = self.report()
        with patch.object(preview, "verify_inputs", return_value=result, side_effect=error):
            preview.record_post_measurement(report, Path("unused"), "unused", {}, Path("unused"))
        return report

    def test_equal_snapshots_satisfy_internal_predicate_only(self):
        report = self.check({"snapshot": "before"})
        self.assertEqual(report["preservation"], "PASS")
        self.assertTrue(preview.preview_passed(report))

    def test_post_mutation_fails(self):
        report = self.check({"snapshot": "after"})
        self.assertEqual(report["preservation"], "FAIL")
        self.assertFalse(preview.preview_passed(report))

    def test_layer_mismatch_fails(self):
        report = self.check(error=lc.LayerMismatch("fixture mutation"))
        self.assertEqual(report["preservation"], "FAIL")
        self.assertFalse(preview.preview_passed(report))

    def test_missing_post_evidence_is_indeterminate(self):
        report = self.check(error=OSError("fixture unavailable"))
        self.assertEqual(report["preservation"], "INDETERMINATE")
        self.assertFalse(preview.preview_passed(report))

    def test_definite_partial_snapshot_difference_is_failure(self):
        report = self.report()
        report["inputs"]["snapshot_sha256"] = {"inputs": "old"}
        def failed(*args, measured=None):
            measured["inputs"] = "new"
            raise ValueError("locked package mismatch")
        with patch.object(preview,"verify_inputs",side_effect=failed):
            preview.record_post_measurement(report,Path("unused"),"unused",{},Path("unused"))
        self.assertEqual(report["preservation"],"FAIL")
        self.assertFalse(preview.preview_passed(report))

    def test_real_file_snapshot_detects_locked_input_and_plan_mutation(self):
        # Adapt the reviewers' H7 controls: actual local file inventories,
        # inert synthetic input bytes, no runtime or launcher invocation.
        with tempfile.TemporaryDirectory() as tmp:
            stage = Path(tmp)
            inputs = stage/"inputs"
            bundle = stage/"bundle"
            plan = bundle/"ri-plan"
            source = stage/"source"
            evidence = stage/"evidence"
            for d in (inputs/"registry",inputs/"packages",plan,bundle/"rootfs",source,evidence):
                d.mkdir(parents=True,exist_ok=True)
            script = source/"prepare_worker_inside.sh"
            script.write_bytes(b"inert script")
            runc = stage/"inert-runc"
            runc.write_bytes(b"inert")
            lock = inputs/"worker-packages.lock.json"
            lock.write_text('{"base":{}}')
            (inputs/"registry/base-layer.tar.gz").write_bytes(b"inert layer")
            package = inputs/"packages/a.deb"
            package.write_bytes(b"package")
            config = bundle/"config.json"
            config.write_bytes(b"config")
            changes = plan/"changes.tsv"
            changes.write_bytes(b"changes")
            reference = "a"*64
            approved = {"config_sha256":hashlib.sha256(b"config").hexdigest(),
                        "entrypoint_sha256":hashlib.sha256(b"inert script").hexdigest(),
                        "layer_reference_sha256":reference}
            def compare(layer,base,root,retain):
                sink = io.BytesIO()
                preview.write_rootfs_inventory(root,sink)
                raw = sink.getvalue()
                retain("rootfs",raw)
                retain("layer-reference",b"reference")
                return {"entries":1,"observed_sha256":hashlib.sha256(raw).hexdigest(),
                        "reference_sha256":reference},b"reference",raw
            def planner(*args):
                if package.read_bytes() != b"package":
                    raise ValueError("locked package identity mismatch")
                return {"config.json":b"config","ri-plan/changes.tsv":b"changes"}
            with patch.object(preview,"__file__",str(source/"launch_worker_preview.py")), \
                 patch.object(preview,"RUNC",runc), \
                 patch.object(preview,"RUNC_SHA256",hashlib.sha256(b"inert").hexdigest()), \
                 patch.object(preview,"LOCK_SHA256",hashlib.sha256(lock.read_bytes()).hexdigest()), \
                 patch.object(preview,"_protected_directory"), \
                 patch.object(preview,"_protected_file"), \
                 patch.object(preview,"compare_layer",side_effect=compare), \
                 patch.object(preview,"preparation_files",side_effect=planner):
                for i,(path,before,after) in enumerate(((package,b"package",b"mutated"),
                                                       (changes,b"changes",b"mutated"),
                                                       (config,b"config",b"mutated"))):
                    with self.subTest(path=path):
                        receipt = evidence/str(i)
                        receipt.mkdir()
                        report = self.report()
                        report["inputs"] = preview.verify_inputs(stage,"inert",approved,receipt,"before")
                        path.write_bytes(after)
                        preview.record_post_measurement(report,stage,"inert",approved,receipt)
                        self.assertEqual(report["preservation"],"FAIL")
                        self.assertFalse(preview.preview_passed(report))
                        path.write_bytes(before)

    def test_missing_preservation_never_passes(self):
        self.assertFalse(preview.preview_passed(self.report()))

    def test_real_launch_is_disabled(self):
        with self.assertRaisesRegex(ValueError, "source preparation incomplete"):
            preview.launch(Path("unused"), "unused", {})


if __name__ == "__main__":
    unittest.main()
