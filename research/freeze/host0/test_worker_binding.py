"""Inert process and receipt fixtures for the host binding check."""

import copy
import unittest
from dataclasses import replace

from worker_binding import HostObservation, proc_start_ticks, verify_worker_binding


class WorkerBindingTests(unittest.TestCase):
    def setUp(self):
        self.pid = 421
        self.cgroup_path = "/ri-host0-example"
        status = {"Uid": "65532 65532 65532 65532", "Gid": "65532 65532 65532 65532",
                  "Groups": "", "CapInh": "0000000000000000", "CapPrm": "0000000000000000",
                  "CapEff": "0000000000000000", "CapBnd": "0000000000000000",
                  "CapAmb": "0000000000000000", "NoNewPrivs": "1", "Seccomp": "2",
                  "Seccomp_filters": "1", "NSpid": "421 1"}
        namespaces = {"user": "user:[1]", "net": "net:[2]", "pid": "pid:[3]",
                      "ipc": "ipc:[4]", "mnt": "mnt:[5]", "uts": "uts:[6]", "cgroup": "cgroup:[7]"}
        self.guest = {key: f"{key}:[7{index}]" for index, key in enumerate(namespaces)}
        self.guest["user"] = namespaces["user"]
        self.host = HostObservation(self.pid, 300, True, self.cgroup_path, status, namespaces)
        self.receipt = {
            "schema": "ri.host0.worker-observation.v0-draft", "qualification": "NOT_EVALUATED",
            "pid": 1, "namespaces": {"state": "OBSERVED", "value": dict(namespaces)},
            "status": {"state": "OBSERVED", "value": dict(status, NSpid="1")},
            "status_after_queries": {"state": "OBSERVED", "value": dict(status, NSpid="1")},
        }

    def check(self, *, receipt=None, before=None, after=None, guest=None):
        verify_worker_binding(
            self.receipt if receipt is None else receipt,
            self.host if before is None else before,
            self.host if after is None else after,
            self.guest if guest is None else guest,
            task_pid=self.pid, cgroup_path=self.cgroup_path,
        )

    def test_reconciles_matching_identity(self):
        self.check()

    def test_proc_stat_handles_parentheses_in_comm(self):
        raw = b"421 (worker ) notes) S" + b" 0" * 18 + b" 300 0\n"
        self.assertEqual(proc_start_ticks(raw, self.pid), 300)
        with self.assertRaisesRegex(ValueError, "PID"):
            proc_start_ticks(raw, self.pid + 1)
        with self.assertRaisesRegex(ValueError, "start time"):
            proc_start_ticks(b"421 (worker) S 0", self.pid)

    def test_rejects_pid_reuse_dead_pidfd_and_wrong_cgroup(self):
        for after in (replace(self.host, start_ticks=301), replace(self.host, pidfd_alive=False),
                      replace(self.host, pid=self.pid + 1), replace(self.host, cgroup_path="/elsewhere")):
            with self.subTest(after=after), self.assertRaises(ValueError):
                self.check(after=after)

    def test_rejects_host_status_drift(self):
        for key, value in (("Groups", "65532"), ("NSpid", "421 3"), ("CapBnd", "0000000000000400"),
                           ("Uid", "65532 65532 0 65532"), ("Seccomp", "0"), ("NoNewPrivs", "0")):
            after = replace(self.host, status=dict(self.host.status, **{key: value}))
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.check(after=after)

    def test_rejects_unexpected_namespace_sharing(self):
        with self.assertRaisesRegex(ValueError, "guest-relative namespace"):
            self.check(guest=dict(self.guest, net=self.host.namespaces["net"]))
        with self.assertRaisesRegex(ValueError, "guest-relative namespace"):
            self.check(guest=dict(self.guest, user="user:[90]"))

    def test_rejects_missing_or_conflicting_worker_receipt(self):
        for change in ("missing status", "different namespace", "different filter count"):
            receipt = copy.deepcopy(self.receipt)
            if change == "missing status":
                receipt["status"] = {"state": "INDETERMINATE"}
            elif change == "different namespace":
                receipt["namespaces"]["value"]["net"] = "net:[6]"
            else:
                receipt["status_after_queries"]["value"]["Seccomp_filters"] = "2"
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.check(receipt=receipt)
