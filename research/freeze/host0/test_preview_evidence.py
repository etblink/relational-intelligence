"""Inert P0-R1 controls: exact records, startup, normalized service and receipt."""
import hashlib
import json
import os
import subprocess
import shutil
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
    return {"schema": "ri.host0.preview-authorization.v2-draft", "phase": "preview",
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

    def test_real_isolated_sibling_import_and_disabled_launch(self):
        # Copy exact repository source bytes to an exclusive inert fixture.
        for name in startup.SOURCE_NAMES:
            shutil.copyfile(Path(startup.__file__).with_name(name), self.root / name)
            self.manifest["files"][name] = hashlib.sha256((self.root / name).read_bytes()).hexdigest()
        raw, pin = encoded(self.manifest)
        manifest = self.root.parent / "source.json"
        manifest.write_bytes(raw)
        code = ("import runpy,sys,os; from pathlib import Path; "
                "root=Path(sys.argv[1]); d=runpy.run_path(str(root/'preview_startup.py')); "
                "m=d['import_verified_launcher'](root,Path(sys.argv[2]).read_bytes(),sys.argv[3],uid=os.geteuid()); "
                "assert m.PREVIEW_SOURCE_READY is False; m.launch(Path('/unused'),'unused',{})")
        command = [sys.executable,"-I","-S","-B","-c",code,str(self.root),str(manifest),pin]
        out = subprocess.run(command,capture_output=True,timeout=10)
        self.assertNotEqual(out.returncode,0)
        self.assertIn(b"source preparation incomplete",out.stderr)
        self.assertNotIn(b"ModuleNotFoundError",out.stderr)
        (self.root/"json.py").write_text("raise RuntimeError('shadow executed')")
        out = subprocess.run(command,capture_output=True,timeout=10)
        self.assertNotEqual(out.returncode,0)
        self.assertIn(b"unexpected source set",out.stderr)
        self.assertNotIn(b"shadow executed",out.stderr)

    def test_exact_external_authority_digest(self):
        self.assertEqual(startup.read_authority_digest((DIGEST+"\n").encode()),DIGEST)
        for raw in (b"",DIGEST.encode(),(DIGEST+"\n\n").encode(),b" "*64+b"\n",b"0"*63+b"\n"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                startup.read_authority_digest(raw)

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


class GuestReadbackTests(unittest.TestCase):
    def raw_unit(self):
        rows = {"Id": TASK+".service", "Slice":"system.slice", "User":"root",
                "MainPID":"123", "ControlGroup":"/system.slice/"+TASK+".service",
                "LimitCORE":"0","ReadOnlyPaths":" ".join(evidence.READONLY),
                "Type":"exec","Restart":"no","KillMode":"control-group","SendSIGKILL":"yes",
                "RuntimeMaxUSec":"2min","TimeoutStopUSec":"15s","Delegate":"yes",
                "DelegateControllers":"cpu memory pids","DelegateSubgroup":"observer"}
        return rows

    def raw(self, rows):
        return ("\n".join(f"{k}={v}" for k,v in rows.items())+"\n").encode("ascii")

    def test_exact_readback_and_time_normalization(self):
        rows = self.raw_unit()
        for value in ("2min","120s"):
            rows["RuntimeMaxUSec"] = value
            check = evidence.verify_systemd_readback(self.raw(rows),TASK,123)
            self.assertEqual(check["state"],"PASS")
            self.assertEqual(check["kernel_enforcement"],"NOT_EVALUATED")
        self.assertEqual(evidence._seconds("1min 30s"),90)

    def test_reference_containerd_values_do_not_satisfy_preview(self):
        rows = self.raw_unit()
        rows.update(Id="containerd.service", User="", MainPID="686",
                    ControlGroup="/system.slice/containerd.service",
                    LimitCORE="infinity", ReadOnlyPaths="", Type="notify",
                    Restart="always", KillMode="process", RuntimeMaxUSec="infinity",
                    TimeoutStopUSec="1min 30s", DelegateControllers="cpu cpuset io memory pids",
                    DelegateSubgroup="")
        with self.assertRaises(ValueError):
            evidence.verify_systemd_readback(self.raw(rows),TASK,123)

    def test_raw_adverse_and_missing_fields(self):
        rows = self.raw_unit()
        for changes in ({"DelegateControllers":"cpu cpuset io memory pids"},
                        {"DelegateControllers":"cpu memory pids pids"},
                        {"DelegateSubgroup":""},{"User":""},{"MainPID":"0123"},
                        {"ControlGroup":rows["ControlGroup"]+"/observer"},
                        {"RuntimeMaxUSec":"infinity"},{"TimeoutStopUSec":"1min 30s"},
                        {"RuntimeMaxUSec":"1min 60s"},{"ReadOnlyPaths":""},{"LimitCORE":"infinity"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                evidence.verify_systemd_readback(self.raw(dict(rows,**changes)),TASK,123)
        raw = self.raw(rows)
        for bad in (raw+b"Delegate=yes\n",raw+b"Other=1\n",raw.replace(b"User=root\n",b""),raw+b"\xff"):
            with self.subTest(bad=bad[-40:]), self.assertRaises(ValueError):
                evidence.verify_systemd_readback(bad,TASK,123)

    def test_normalized_observation_binds_actual_bytes(self):
        contract, observed = EvidenceTests().unit()
        raw, pin = encoded(contract)
        a = dict(authority(),unit_sha256=pin)
        systemd = self.raw(self.raw_unit())
        observed["raw_sha256"] = hashlib.sha256(systemd).hexdigest()
        self.assertEqual(evidence.validate_unit_with_raw(raw,a,observed,123,systemd)["state"],"PASS")
        observed["raw_sha256"] = DIGEST
        with self.assertRaisesRegex(ValueError,"not bound"):
            evidence.validate_unit_with_raw(raw,a,observed,123,systemd)

    def runtime(self):
        return {"schema":"ri.host0.preview-runtime.v1-draft","boot_id":BOOT,
                "python_path":startup.GUEST_PYTHON,"python_sha256":startup.GUEST_PYTHON_SHA256,
                "python_version":"3.12.3","sys_path":list(startup.GUEST_PYTHON_PATH),
                "zip_absent":True,"packages":dict(startup.GUEST_PACKAGES),
                "stdlib_inventory_sha256":DIGEST,"dynamic_inventory_sha256":DIGEST,
                "package_authentication_sha256":DIGEST}

    def check_runtime(self, record):
        raw,pin = encoded(record)
        return startup.verify_runtime_record(raw,dict(authority(),runtime_manifest_sha256=pin))

    def test_runtime_record_bound_to_actual_guest_versions(self):
        self.assertEqual(self.check_runtime(self.runtime()),self.runtime())

    def test_remeasured_wrong_runtime_claims_rejected(self):
        for changes in ({"boot_id":BOOT[:-1]+"2"},{"python_path":"/usr/bin/python3"},
                        {"python_version":"3.13.0"},{"python_sha256":DIGEST},{"zip_absent":False},{"zip_absent":1},
                        {"sys_path":["/tmp",*startup.GUEST_PYTHON_PATH]},
                        {"packages":dict(startup.GUEST_PACKAGES,systemd="256")},
                        {"dynamic_inventory_sha256":None}):
            with self.subTest(changes=changes),self.assertRaises(ValueError):
                self.check_runtime(dict(self.runtime(),**changes))


class StartupBindingTests(unittest.TestCase):
    def fixture(self):
        a = authority()
        source = {"schema":"ri.host0.preview-source.v1-draft", "source_commit":COMMIT,
                  "files":{name:DIGEST for name in startup.SOURCE_NAMES}}
        runtime = GuestReadbackTests().runtime()
        unit, _ = EvidenceTests().unit()
        external = {name:("inert " + name).encode("ascii")
                    for name in startup.EXTERNAL_EVIDENCE_NAMES}
        for name in ("stdlib_inventory","dynamic_inventory","package_authentication"):
            runtime[name+"_sha256"] = hashlib.sha256(external[name]).hexdigest()
        a["base_trust_record_sha256"] = hashlib.sha256(external["base_trust_record"]).hexdigest()
        source_raw,a["source_manifest_sha256"] = encoded(source)
        runtime_raw,a["runtime_manifest_sha256"] = encoded(runtime)
        unit_raw,a["unit_sha256"] = encoded(unit)
        authority_raw,pin = encoded(a)
        return dict(authority_raw=authority_raw,authority_digest=pin,task_id=TASK,
                    boot_id=BOOT,stage=a["stage"],now=150,source_raw=source_raw,
                    runtime_raw=runtime_raw,unit_raw=unit_raw,external=external)

    def test_record_binding_is_not_operational_authority(self):
        f = self.fixture()
        ctx = startup.bind_startup_records(**f)
        self.assertEqual(ctx["record_binding"],"PASS")
        self.assertEqual(ctx["python_sha256"],startup.GUEST_PYTHON_SHA256)
        self.assertEqual(ctx["authorization_sha256"],f["authority_digest"])
        self.assertEqual(ctx["task_id"],TASK)
        self.assertEqual(ctx["boot_id"],BOOT)
        self.assertEqual(ctx["external_authentication"],"REQUIRED")
        self.assertFalse(ctx["launch_authorized_by_this_check"])
        self.assertEqual(ctx["t2_state"],"NOT_EVALUATED")

    def test_all_bound_record_bytes_and_context_required(self):
        for name in ("authority_raw","source_raw","runtime_raw","unit_raw"):
            f = self.fixture()
            f[name] += b" "
            with self.subTest(name=name),self.assertRaises(ValueError):
                startup.bind_startup_records(**f)
        for name in startup.EXTERNAL_EVIDENCE_NAMES:
            f = self.fixture()
            f["external"][name] += b" altered"
            with self.subTest(name=name),self.assertRaises(ValueError):
                startup.bind_startup_records(**f)
        f = self.fixture()
        f["now"] = 200
        with self.assertRaises(ValueError):
            startup.bind_startup_records(**f)

    def test_remeasured_inconsistent_source_and_unit_rejected(self):
        for field,change in (("source_raw",{"source_commit":"4"*40}),
                             ("unit_raw",{"task_id":TASK[:-1]+"2"})):
            f = self.fixture()
            a = json.loads(f["authority_raw"])
            record = dict(json.loads(f[field]),**change)
            f[field],digest = encoded(record)
            a["source_manifest_sha256" if field=="source_raw" else "unit_sha256"] = digest
            f["authority_raw"],f["authority_digest"] = encoded(a)
            with self.subTest(field=field),self.assertRaises(ValueError):
                startup.bind_startup_records(**f)

    def test_missing_external_record_not_equivalent_to_empty(self):
        for name in startup.EXTERNAL_EVIDENCE_NAMES:
            f = self.fixture()
            del f["external"][name]
            with self.subTest(name=name),self.assertRaises(ValueError):
                startup.bind_startup_records(**f)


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
