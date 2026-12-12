"""Test bounded capture and reconciliation with inert children and state fixtures."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import launch_worker_preview as preview

SUCCESS = {"returncode": 0, "interrupted": False, "timed_out": False, "overflow": False}
TASK_ID = "ri-host0-prep-" + "1" * 32


class CaptureTests(unittest.TestCase):
    def capture(self, script, timeout=3, interrupted=lambda: False):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            result = preview.capture([sys.executable, "-c", script], root, "capture", timeout, interrupted)
            return result, (root / "capture.stdout").read_bytes(), (root / "capture.stderr").read_bytes()

    def test_captures_streams_and_exit_status(self):
        result, stdout, stderr = self.capture("import os; os.write(1, b'out'); os.write(2, b'err')")
        self.assertTrue(preview._successful(result))
        self.assertEqual((stdout, stderr), (b"out", b"err"))

    def test_bounds_output_and_reaps_child(self):
        script = "import os, time; os.write(1, b'x' * 524288); time.sleep(30)"
        result, stdout, _ = self.capture(script)
        self.assertTrue(result["overflow"])
        self.assertEqual(result["returncode"], -9)
        self.assertEqual(len(stdout), preview.OUTPUT_LIMIT)

    def test_bounds_wait_after_both_streams_close(self):
        result, _, _ = self.capture("import os, time; os.close(1); os.close(2); time.sleep(30)", timeout=0.2)
        self.assertTrue(result["timed_out"])
        self.assertEqual(result["returncode"], -9)

    def test_interruption_reaps_direct_child(self):
        result, _, _ = self.capture("import time; time.sleep(30)", interrupted=lambda: True)
        self.assertTrue(result["interrupted"])
        self.assertEqual(result["returncode"], -9)


class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.runtime = self.root / "runtime"
        self.runtime.mkdir()
        self.bundle = self.root / "bundle"
        self.group = self.root / "task"
        self.group.mkdir()
        self.launcher = self.group / "launcher"
        self.launcher.mkdir()
        self.state = self.runtime / TASK_ID
        self.state.mkdir()
        self.stopped = {"id": TASK_ID, "bundle": str(self.bundle), "status": "stopped", "pid": 0}

    def write_list(self, label, rows, stderr=b""):
        (self.root / f"{label}.stdout").write_text(json.dumps(rows))
        (self.root / f"{label}.stderr").write_bytes(stderr)

    def test_reconciles_one_known_stopped_task(self):
        calls = []

        def invoke(label, arguments, timeout):
            calls.append(arguments)
            if label == "list-before-delete":
                self.write_list(label, [self.stopped])
            elif label == "delete":
                self.state.rmdir()
            else:
                self.write_list(label, None)
            return dict(SUCCESS)

        record = {}
        with patch.object(preview, "_quiesce", return_value=False), patch.object(preview, "_populated", return_value=False):
            preview.reconcile(invoke, self.group, self.launcher, self.root, self.runtime, TASK_ID, self.bundle, record)
        self.assertEqual(calls, [["list", "--format", "json"], ["delete", TASK_ID], ["list", "--format", "json"]])
        self.assertEqual(record, {"forced_kill": False, "stopped_task_seen": True, "complete": True})
        self.assertFalse(self.runtime.exists())
        self.assertFalse(self.group.exists())

    def test_preserves_unreadable_or_unexpected_state(self):
        for rows, stderr in (([], b""), ([self.stopped], b"load failed"),
                             ([dict(self.stopped, id="other")], b""),
                             ([dict(self.stopped, pid=False)], b""),
                             ([dict(self.stopped, status="running")], b"")):
            with self.subTest(rows=rows, stderr=stderr):
                self.write_list("state", rows, stderr)
                with self.assertRaises(ValueError):
                    preview._stopped_state(self.root, SUCCESS, "state", self.runtime, TASK_ID, self.bundle)
                self.assertTrue(self.state.is_dir())

    def test_quiesce_records_forced_kill(self):
        kill = self.group / "cgroup.kill"
        kill.touch()
        with patch.object(preview, "_populated", side_effect=[True, True, False]):
            self.assertTrue(preview._quiesce(self.group))
        self.assertEqual(kill.read_text(), "1")

    def test_malformed_population_is_indeterminate(self):
        events = self.group / "cgroup.events"
        events.write_text("populated 0\npopulated 1\n")
        with self.assertRaises(ValueError):
            preview._populated(self.group)

    def test_requires_readonly_controller_switches_outside_unit(self):
        readonly, writable = (SimpleNamespace(f_flag=os.ST_RDONLY), SimpleNamespace(f_flag=0))
        with patch.object(preview.os, "statvfs", side_effect=[readonly, writable]):
            with self.assertRaisesRegex(ValueError, "read-only"):
                preview._protected_ancestors()
        with patch.object(preview.os, "statvfs", side_effect=[readonly, readonly]):
            self.assertEqual(len(preview._protected_ancestors()), 2)

    def test_enable_rejects_extra_enabled_controllers_without_write(self):
        (self.group / "cgroup.controllers").write_text("cpu memory pids io")
        (self.group / "cgroup.procs").write_text("")
        (self.group / "cgroup.subtree_control").write_text("io")
        with self.assertRaises(ValueError):
            preview._enable(self.group)
        self.assertEqual((self.group/"cgroup.subtree_control").read_text(),"io")

    def test_enable_checks_exact_kernel_readback(self):
        # Simulated kernel controller files, not a cgroup operation.
        available = self.group / "cgroup.controllers"
        procs = self.group / "cgroup.procs"
        control = self.group / "cgroup.subtree_control"
        original = Path.read_text
        for observed, success in (("cpu memory pids", True), ("cpu memory pids io", False)):
            samples = iter(("", observed))
            def read(path, *args, **kwargs):
                if path == available:
                    return "cpu memory pids io"
                if path == procs:
                    return ""
                if path == control:
                    return next(samples)
                return original(path,*args,**kwargs)
            with patch.object(Path,"read_text",read), patch.object(Path,"write_text") as write:
                if success:
                    preview._enable(self.group)
                else:
                    with self.assertRaisesRegex(ValueError,"readback mismatch"):
                        preview._enable(self.group)
                write.assert_called_once_with("+cpu +memory +pids")

    def test_watchdog_requires_exact_limits_and_main_pid(self):
        stdout = self.root / "systemd.stdout"
        (self.root / "systemd.stderr").touch()
        props = {"Id": TASK_ID + ".service", "Slice": "system.slice", "User": "root",
                 "MainPID": str(os.getpid()), "ControlGroup": "/system.slice/" + TASK_ID + ".service",
                 "LimitCORE": "0",
                 "ReadOnlyPaths": "/sys/fs/cgroup/cgroup.subtree_control /sys/fs/cgroup/system.slice/cgroup.subtree_control",
                 **preview.WATCHDOG, "DelegateControllers": "cpu memory pids",
                 "DelegateSubgroup": "observer"}
        reported = "\n".join(f"{key}={value}" for key, value in props.items()) + "\n"
        stdout.write_text(reported)
        self.assertEqual(preview._check_watchdog(self.root, SUCCESS, TASK_ID)["state"], "PASS")
        for changed in (reported.replace("2min", "infinity"),
                        reported.replace(f"MainPID={os.getpid()}", "MainPID=0"),
                        reported.replace("DelegateControllers=cpu memory pids", "DelegateControllers=cpu io memory pids")):
            stdout.write_text(changed)
            with self.assertRaises(ValueError):
                preview._check_watchdog(self.root, SUCCESS, TASK_ID)
