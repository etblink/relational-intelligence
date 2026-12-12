"""Inert P0-R1 controls: exact records, startup, normalized service and receipt."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import preview_startup as startup
import preview_evidence as evidence
import launch_worker_preview as preview


def encoded(value):
    raw = json.dumps(value, sort_keys=True).encode("ascii")
    return raw, hashlib.sha256(raw).hexdigest()


TASK = "ri-host0-prep-" + "1" * 32
BOOT = "00000000-0000-0000-0000-000000000001"
COMMIT = "2" * 40
DIGEST = "3" * 64


def authority():
    return {"schema": "ri.host0.preview-authorization.v1-draft", "phase": "preview",
            "task_id": TASK, "boot_id": BOOT, "stage": "/fixture/stage",
            "source_commit": COMMIT, "source_manifest_sha256": DIGEST,
            "unit_sha256": DIGEST, "runtime_manifest_sha256": DIGEST,
            "base_trust_record_sha256": DIGEST, "valid_from": 100, "valid_until": 200,
            "pins": {k: DIGEST for k in startup.PIN_NAMES}}


class StartupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "source"
        self.root.mkdir(mode=0o700)
        self.manifest = {"schema": "ri.host0.preview-source.v1-draft",
                         "source_commit": COMMIT, "files": {}}
        for name in startup.SOURCE_NAMES:
            raw = ("inert fixture " + name).encode()
            (self.root / name).write_bytes(raw)
            self.manifest["files"][name] = hashlib.sha256(raw).hexdigest()

    def verify(self):
        raw, pin = encoded(self.manifest)
        return startup.verify_source_subset(self.root, raw, pin, uid=os.geteuid())

    def test_exact_source_subset(self):
        self.assertEqual(self.verify(), self.manifest)

    def test_mutation_and_extra_bytecode_rejected(self):
        for name in ("__pycache__", "unexpected.py", "launch_worker_preview.pyc"):
            p = self.root / name
            p.touch()
            with self.assertRaisesRegex(ValueError, "unexpected source set"):
                self.verify()
            p.unlink()
        (self.root / "preview_startup.py").write_text("changed")
        with self.assertRaisesRegex(ValueError, "source manifest mismatch"):
            self.verify()

    def test_symlink_hardlink_and_writable_mode_rejected(self):
        p = self.root / "preview_startup.py"
        raw = p.read_bytes()
        other = self.root.parent / "other"
        other.write_bytes(raw)
        p.unlink()
        p.symlink_to(other)
        with self.assertRaisesRegex(ValueError, "unprotected source file"):
            self.verify()
        p.unlink()
        os.link(other, p)
        with self.assertRaisesRegex(ValueError, "unprotected source file"):
            self.verify()
        p.unlink()
        p.write_bytes(raw)
        p.chmod(0o666)
        with self.assertRaisesRegex(ValueError, "unprotected source file"):
            self.verify()

    def test_missing_source_rejected(self):
        (self.root / "preview_evidence.py").unlink()
        with self.assertRaisesRegex(ValueError, "unexpected source set"):
            self.verify()

    def test_isolation_flags_exact(self):
        flags = dict.fromkeys(("isolated", "ignore_environment", "no_user_site",
                               "no_site", "dont_write_bytecode"), 1)
        startup.verify_flags(SimpleNamespace(**flags))
        for name in flags:
            with self.subTest(name=name), self.assertRaises(ValueError):
                startup.verify_flags(SimpleNamespace(**dict(flags, **{name: 0})))

    def test_actual_isolated_interpreter_flags(self):
        # Execute only the reviewed source module definition and flag check;
        # no host operation or import from the fixture staging tree.
        source = str(Path(startup.__file__).resolve())
        script = ("import runpy,sys; d=runpy.run_path(sys.argv[1]); "
                  "d['verify_flags'](sys.flags)")
        for flags, expected in ((["-I", "-S", "-B"], 0), (["-I", "-B"], 1),
                                (["-S", "-B"], 1)):
            with self.subTest(flags=flags):
                out = subprocess.run([sys.executable, *flags, "-c", script, source],
                                     capture_output=True, timeout=5)
                self.assertEqual(out.returncode, expected, out.stderr)

    def test_exact_authority_binding(self):
        a = authority()
        raw, pin = encoded(a)
        self.assertEqual(startup.validate_authorization(raw, pin, TASK, BOOT, "/fixture/stage", 150), a)
        for task, boot, stage, now in ((TASK+"0",BOOT,a["stage"],150),
                (TASK,BOOT.replace("1","2"),a["stage"],150),
                (TASK,BOOT,"/different",150),(TASK,BOOT,a["stage"],200),
                (TASK,BOOT,a["stage"],99)):
            with self.subTest(task=task,boot=boot,stage=stage,now=now), self.assertRaises(ValueError):
                startup.validate_authorization(raw,pin,task,boot,stage,now)

    def test_recomputed_wrong_scope_record_rejected(self):
        for changes in ({"phase":"configure"},{"valid_from":True},{"unit_sha256":"bad"},
                        {"stage":"/fixture/../fixture/stage"},{"extra":1}):
            raw, pin = encoded(dict(authority(), **changes))
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                startup.validate_authorization(raw,pin,TASK,BOOT,"/fixture/stage",150)

    def test_duplicate_and_wrong_digest_rejected(self):
        raw = b'{"phase":"preview","phase":"configure"}'
        with self.assertRaisesRegex(ValueError, "duplicate"):
            startup.read_record(raw, hashlib.sha256(raw).hexdigest())
        with self.assertRaisesRegex(ValueError, "record identity"):
            startup.read_record(raw, DIGEST)


class EvidenceTests(unittest.TestCase):
    def unit(self):
        contract = {"schema": "ri.host0.preview-unit.v1-draft", "task_id": TASK,
                    "exec_argv": ["/fixture/python", "-I", "-S", "-B", "/fixture/preview_startup.py"],
                    "capability_bounding": ["CAP_CHOWN"], **evidence.FIXED,
                    "delegate_controllers": list(evidence.CONTROLLERS),
                    "readonly_paths": list(evidence.READONLY)}
        observed = dict(contract, main_pid=123, raw_sha256=DIGEST,
                        cgroup_path="/system.slice/" + TASK + ".service/observer",
                        controller_readback=list(evidence.CONTROLLERS),
                        readonly_control_views=list(evidence.READONLY))
        return contract, observed

    def verify_unit(self, contract, observed):
        raw, pin = encoded(contract)
        return evidence.validate_unit_observation(raw, dict(authority(), unit_sha256=pin), observed, 123)

    def test_unit_normalized_exact(self):
        contract, observed = self.unit()
        self.assertEqual(self.verify_unit(contract, observed)["state"], "PASS")

    def test_unit_extra_controller_missing_field_and_wrong_pid(self):
        contract, observed = self.unit()
        for changes in ({"delegate_controllers":["cpu","memory","pids","io"]},
                        {"controller_readback":["cpu","memory","pids","io"]},
                        {"main_pid":True},{"main_pid":124},{"delegate_subgroup":"other"},
                        {"send_sigkill":1},{"readonly_control_views":[]},
                        {"exec_argv":["/fixture/python","-B","/fixture/preview_startup.py"]}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.verify_unit(contract,dict(observed,**changes))
        del observed["main_pid"]
        with self.assertRaises(ValueError):
            self.verify_unit(contract,observed)

    def test_misconfigured_unit_rejected_even_when_observation_agrees(self):
        contract, observed = self.unit()
        for changes in ({"runtime_max_seconds":121},{"delegate_controllers":["cpu","memory","pids","io"]},
                        {"exec_argv":["/fixture/python","-B","/fixture/preview_startup.py"]}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.verify_unit(dict(contract,**changes),dict(observed,**changes))

    def report(self, rc=0):
        return {"commands":{"preview":{"returncode":rc,"timed_out":False,"interrupted":False,"overflow":False}},
                "reconciliation":{"complete":True,"stopped_task_seen":True,"forced_kill":False},
                "preservation":"PASS","signal":None,"errors":[]}

    def test_clean_self_report_never_external_acceptance(self):
        verdict = evidence.assess_internal(self.report())
        self.assertEqual(verdict["internal_state"],"PASS")
        self.assertEqual(verdict["external_state"],"INDETERMINATE")
        self.assertEqual(verdict["t2_state"],"NOT_EVALUATED")

    def test_nonzero_vs_missing_stopped_task(self):
        self.assertEqual(evidence.assess_internal(self.report(3))["internal_state"],"FAIL")
        report = self.report()
        report["reconciliation"]["stopped_task_seen"] = False
        self.assertEqual(evidence.assess_internal(report)["internal_state"],"INDETERMINATE")

    def test_missing_and_malformed_command_never_pass(self):
        for command in ({}, {"returncode":False,"timed_out":False,"interrupted":False,"overflow":False}):
            report = self.report()
            report["commands"]["preview"] = command
            self.assertEqual(evidence.assess_internal(report)["internal_state"],"INDETERMINATE")

    def test_known_mutation_and_forced_cleanup_fail(self):
        report = self.report()
        report["preservation"] = "FAIL"
        self.assertEqual(evidence.assess_internal(report)["internal_state"],"FAIL")
        report = self.report()
        report["reconciliation"]["forced_kill"] = True
        self.assertEqual(evidence.assess_internal(report)["internal_state"],"FAIL")

    def transaction(self):
        expected = []
        lines = []
        for i in range(32):
            name = f"fixture-{i}"
            old = "1.0" if i % 2 else "-"
            arch = "amd64" if i % 3 else "all"
            expected.append(f"{name}\t{arch}\t{old}\t2.0")
            previous = "[1.0] " if old != "-" else ""
            lines.append(f"Inst {name} {previous}(2.0 local-deb [{arch}])")
        return ("\n".join(lines)+"\n").encode(), ("\n".join(expected)+"\n").encode()

    def test_exact_transaction_and_reordering(self):
        raw, plan = self.transaction()
        self.assertEqual(evidence.verify_transaction(raw,plan)["state"],"PASS")
        self.assertEqual(evidence.verify_transaction(b"\n".join(reversed(raw.splitlines())),plan)["state"],"PASS")

    def test_transaction_omission_duplicate_foreign_origin_removal(self):
        raw, plan = self.transaction()
        for changed in (b"\n".join(raw.splitlines()[1:]), raw+raw.splitlines()[0]+b"\n",
                        raw.replace(b"local-deb",b"local-deb extra-origin",1),
                        raw.replace(b"[all]",b"[arm64]",1),raw+b"Remv fixture-0\n",
                        raw+b"Purg\n",raw.replace(b"2.0",b"3.0",1)):
            with self.subTest(changed=changed[:50]), self.assertRaises(ValueError):
                evidence.verify_transaction(changed,plan)

    def test_launcher_remains_disabled(self):
        with self.assertRaisesRegex(ValueError,"source preparation incomplete"):
            preview.launch(Path("unused"),"unused",{})


class CustodyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.a = authority()
        self.record = {"schema":"ri.host0.preview-custody.v1-draft","task_id":TASK,
                       "boot_id":BOOT,"authorization_sha256":DIGEST,"unit_sha256":DIGEST,
                       "terminal_raw_sha256":DIGEST,"terminal_result":"clean-exit",
                       "runtime_absent":True,"cgroup_absent":True,"files":{}}
        for name in evidence.REQUIRED_EVIDENCE:
            raw = ("inert evidence " + name).encode()
            (self.root/name).write_bytes(raw)
            self.record["files"][name] = hashlib.sha256(raw).hexdigest()

    def verify(self):
        raw, pin = encoded(self.record)
        return evidence.verify_custody_record(self.root,raw,pin,DIGEST,self.a,uid=os.geteuid())

    def test_exact_custody_file_set(self):
        self.assertEqual(self.verify()["external_authentication"],"REQUIRED")

    def test_missing_and_extra_files_rejected(self):
        path = self.root/"unexpected"
        path.touch()
        with self.assertRaisesRegex(ValueError,"file set mismatch"):
            self.verify()
        path.unlink()
        (self.root/"receipt.json").unlink()
        with self.assertRaisesRegex(ValueError,"file set mismatch"):
            self.verify()

    def test_modified_receipt_rejected(self):
        (self.root/"receipt.json").write_text("altered")
        with self.assertRaisesRegex(ValueError,"identity mismatch"):
            self.verify()

    def test_wrong_context_or_unknown_terminal_rejected(self):
        for key,val in (("task_id",TASK+"0"),("authorization_sha256","4"*64),
                        ("terminal_result","unknown"),("runtime_absent",None),("cgroup_absent",1)):
            with self.subTest(key=key):
                old = self.record[key]
                self.record[key]=val
                with self.assertRaises(ValueError):
                    self.verify()
                self.record[key]=old


if __name__ == "__main__":
    unittest.main()
