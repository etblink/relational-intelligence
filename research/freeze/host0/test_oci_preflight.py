"""Inert fixtures for the OCI bundle pre-start checks."""

import copy
import hashlib
import json
import unittest

from oci_preflight import verify_oci_bundle


class OciPreflightTests(unittest.TestCase):
    def setUp(self):
        self.source = "/var/lib/ri-host0/staging/worker_probe.py"
        self.cgroup = "/ri-host0-0123456789abcdef0123456789abcdef"
        self.spec = {
            "ociVersion": "1.2.1",
            "root": {"path": "rootfs", "readonly": True},
            "process": {
                "terminal": False,
                "noNewPrivileges": True,
                "cwd": "/",
                "args": ["/usr/bin/python3", "-I", "-S", "-B", "/ri_probe.py"],
                "env": ["PATH=/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL=C", "HOME=/"],
                "user": {"uid": 65532, "gid": 65532, "additionalGids": []},
                "capabilities": {"bounding": [], "effective": [], "inheritable": [],
                                 "permitted": [], "ambient": []},
            },
            "linux": {
                "cgroupsPath": self.cgroup,
                "namespaces": [{"type": kind} for kind in
                               ("pid", "network", "ipc", "uts", "mount", "cgroup")],
                "resources": {"memory": {"limit": 805306368, "swap": 805306368},
                              "pids": {"limit": 32}, "cpu": {"period": 100000, "quota": 100000}},
                "seccomp": {"defaultAction": "SCMP_ACT_ERRNO"},
            },
            "mounts": [{"destination": "/ri_probe.py", "type": "bind", "source": self.source,
                        "options": ["bind", "ro", "rprivate", "nosuid", "nodev", "noexec"]}],
        }

    def check(self, spec):
        raw = json.dumps(spec).encode()
        verify_oci_bundle(raw, hashlib.sha256(raw).hexdigest(),
                          probe_source=self.source, cgroups_path=self.cgroup)

    def test_reviewed_fixture(self):
        self.check(self.spec)

    def test_oci_serializer_can_omit_empty_groups_and_capabilities(self):
        del self.spec["process"]["user"]["additionalGids"]
        self.spec["process"]["capabilities"] = {}
        del self.spec["process"]["terminal"]
        self.check(self.spec)

    def test_digest_mismatch(self):
        raw = json.dumps(self.spec).encode()
        with self.assertRaisesRegex(ValueError, "document digest mismatch"):
            verify_oci_bundle(raw + b" ", hashlib.sha256(raw).hexdigest(),
                              probe_source=self.source, cgroups_path=self.cgroup)

    def test_duplicate_json_members(self):
        raw = b'{"root":{},"root":{}}'
        with self.assertRaisesRegex(ValueError, "invalid JSON"):
            verify_oci_bundle(raw, hashlib.sha256(raw).hexdigest(),
                              probe_source=self.source, cgroups_path=self.cgroup)

    def test_disallowed_spec_changes_even_with_matching_digest(self):
        changes = (
            (("process", "user"), "additionalGids", [65532]),
            (("process", "user"), "uid", 0),
            (("process",), "capabilities", None),
            (("process", "capabilities"), "ambient", ["CAP_NET_ADMIN"]),
            (("process",), "noNewPrivileges", False),
            (("process",), "terminal", True),
            (("process",), "args", ["/usr/bin/python3", "/ri_probe.py"]),
            (("process",), "env", ["LD_PRELOAD=/tmp/foreign.so"]),
            (("root",), "readonly", 1),
            (("linux",), "cgroupsPath", "/other"),
            (("linux", "namespaces", 1), "path", "/proc/1/ns/net"),
            (("linux", "namespaces", 1), "type", "pid"),
            (("linux",), "netDevices", {"eth0": {"name": "eth0"}}),
            (("linux", "resources", "pids"), "limit", 0),
            (("linux", "resources", "memory"), "swap", -1),
            (("linux", "resources"), "unified", {"pids.max": "max"}),
            (("linux", "seccomp"), "defaultAction", "SCMP_ACT_ALLOW"),
            (("mounts", 0), "source", "/tmp/other.py"),
            (("mounts", 0), "options", ["bind", "rw"]),
            ((), "hooks", {"prestart": [{"path": "/tmp/foreign"}]}),
        )
        for path, key, value in changes:
            with self.subTest(path=path, key=key), self.assertRaises(ValueError):
                modified = copy.deepcopy(self.spec)
                section = modified
                for part in path:
                    section = section[part]
                section[key] = value
                self.check(modified)

    def test_duplicate_probe_mount(self):
        self.spec["mounts"].append(copy.deepcopy(self.spec["mounts"][0]))
        with self.assertRaisesRegex(ValueError, "exactly one probe mount"):
            self.check(self.spec)

    def test_invalid_paths(self):
        raw = json.dumps(self.spec).encode()
        for source, cgroup in (("/", self.cgroup), (self.source, "/"),
                               ("/tmp/../foreign", self.cgroup), (self.source, "/ri/..")):
            with self.subTest(source=source, cgroup=cgroup), self.assertRaises(ValueError):
                verify_oci_bundle(raw, hashlib.sha256(raw).hexdigest(),
                                  probe_source=source, cgroups_path=cgroup)
