"""Synthetic HOST-0 controls. Uses fixture bytes and inert Python children."""

import copy
import hashlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, build_opener

import host_plan
import registry_metadata
import supervisor_preflight as preflight
import worker_probe


def encoded(value):
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


def digest(raw):
    return "sha256:" + hashlib.sha256(raw).hexdigest()


class BaseProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.config = {"os": "linux", "architecture": "amd64"}
        self.manifest = {
            "schemaVersion": 2,
            "mediaType": "application/vnd.oci.image.manifest.v1+json",
            "config": {"mediaType": "application/vnd.oci.image.config.v1+json"},
        }
        self.platform = {
            "os": "linux", "architecture": "amd64",
        }

    def verify(self, *, change=None, tamper=None):
        config = encoded(self.config)
        self.manifest["config"].update(digest=digest(config), size=len(config))
        if change == "config link":
            self.manifest["config"]["digest"] = "sha256:" + "d" * 64
        manifest = encoded(self.manifest)
        descriptor = {
            "digest": digest(manifest), "size": len(manifest),
            "mediaType": self.manifest["mediaType"], "platform": self.platform,
        }
        index = {
            "schemaVersion": 2,
            "mediaType": "application/vnd.oci.image.index.v1+json",
            "manifests": [descriptor, {"platform": {"os": "unknown", "architecture": "unknown"}}],
        }
        if change == "duplicate platform":
            overlap = copy.deepcopy(descriptor)
            overlap["platform"]["variant"] = "v1"
            index["manifests"].append(overlap)
        if change == "descriptor size":
            descriptor["size"] += 1
        index = encoded(index)
        with patch.multiple(preflight, BASE_INDEX=digest(index),
                            BASE_MANIFEST=digest(manifest), BASE_CONFIG=digest(config)):
            docs = [index, manifest, config]
            if tamper is not None:
                docs[tamper] += b" "
            preflight.verify_base_documents(*docs)

    def test_exact_chain(self):
        self.verify()

    def test_changed_bytes(self):
        for i in range(3):
            with self.subTest(document=i), self.assertRaisesRegex(ValueError, "digest mismatch"):
                self.verify(tamper=i)

    def test_platform_must_be_unique(self):
        with self.assertRaisesRegex(ValueError, "one exact linux/amd64"):
            self.verify(change="duplicate platform")

    def test_platform_qualifiers_require_review(self):
        self.platform["variant"] = "v1"
        with self.assertRaisesRegex(ValueError, "platform qualifiers"):
            self.verify()

    def test_platform_config_must_match(self):
        self.config["architecture"] = "arm64"
        with self.assertRaisesRegex(ValueError, "base_config.architecture"):
            self.verify()

    def test_index_descriptor_must_bind_manifest_size(self):
        with self.assertRaisesRegex(ValueError, "index.*size"):
            self.verify(change="descriptor size")

    def test_manifest_must_bind_base_config(self):
        with self.assertRaisesRegex(ValueError, "manifest.config.digest"):
            self.verify(change="config link")


class CreatedContainerTests(unittest.TestCase):
    def setUp(self):
        self.pins = {key: ("sha256:" if key in ("base_manifest", "image_config") else "")
                     + "a" * 64 for key in host_plan.REQUIRED}
        self.pins["base_manifest"] = preflight.BASE_MANIFEST
        self.name = "ri-host0-" + "1" * 32
        self.cid = "2" * 64
        self.path = "/tmp/ri-host0/probe.py"
        # Fixture values are specified independently of the launch constants.
        loader_env = "PATH=/usr/sbin:/usr/bin:/sbin:/bin"
        args = ["-i", loader_env, "LC_ALL=C", "/usr/bin/python3", "-I", "-S", "-B",
                "/ri_probe.py"]
        self.container = {
            "Id": self.cid, "Name": "/" + self.name, "Image": "sha256:" + "a" * 64,
            "Path": "/usr/bin/env", "Args": args, "Platform": "linux",
            "State": {"Status": "created", "Pid": 0, "Running": False, "Paused": False,
                      "Restarting": False, "Dead": False, "OOMKilled": False, "Error": ""},
            "Config": {
                "User": "65532:65532", "Entrypoint": ["/usr/bin/env"], "Cmd": args,
                "WorkingDir": "/", "Env": [loader_env], "Tty": False, "OpenStdin": False,
                "StdinOnce": False, "AttachStdin": False, "Healthcheck": {"Test": ["NONE"]},
                "Volumes": None,
            },
            "HostConfig": {
                "NetworkMode": "none", "IpcMode": "private", "CgroupnsMode": "private",
                "PidMode": "", "UTSMode": "", "UsernsMode": "", "Runtime": "runc",
                "CgroupParent": "", "ReadonlyRootfs": True,
                "Privileged": False, "CapDrop": ["ALL"], "CapAdd": None,
                "SecurityOpt": ["no-new-privileges=true"], "AutoRemove": False, "Init": False,
                "RestartPolicy": {"Name": "no", "MaximumRetryCount": 0},
                "LogConfig": {"Type": "none", "Config": {}}, "PublishAllPorts": False,
                "PidsLimit": 32, "Memory": 805306368, "MemorySwap": 805306368,
                "NanoCpus": 1000000000, "Devices": [], "DeviceRequests": None,
                "DeviceCgroupRules": None, "GroupAdd": None, "Binds": None,
                "VolumesFrom": None, "PortBindings": {}, "Links": None, "ExtraHosts": None,
                "DNS": [], "DNSOptions": [], "DNSSearch": [], "Ulimits": None,
                "OomKillDisable": None,
                "MaskedPaths": [
                    "/proc/asound", "/proc/acpi", "/proc/interrupts", "/proc/kcore",
                    "/proc/keys", "/proc/latency_stats", "/proc/timer_list",
                    "/proc/timer_stats", "/proc/sched_debug", "/proc/scsi", "/sys/firmware",
                    "/sys/devices/virtual/powercap",
                ],
                "ReadonlyPaths": ["/proc/bus", "/proc/fs", "/proc/irq",
                                  "/proc/sys", "/proc/sysrq-trigger"],
                "Mounts": [{"Type": "bind", "Source": self.path,
                            "Target": "/ri_probe.py", "ReadOnly": True}],
            },
            "Mounts": [{"Type": "bind", "Source": self.path, "Destination": "/ri_probe.py",
                        "RW": False, "Propagation": "rprivate"}],
            "NetworkSettings": {"Networks": {}, "SandboxID": "", "SandboxKey": "", "Ports": {}},
        }

    def verify(self, raw):
        return preflight.verify_created_container(raw, self.pins, self.path, self.name, self.cid)

    def test_candidate_argv_accounts_for_prestart_state(self):
        argv = host_plan.launch_argv(self.pins, self.path, self.name)
        for option in ("--init=false", "--no-healthcheck", "--pull=never", "--runtime=runc",
                       "--env=PATH=/usr/sbin:/usr/bin:/sbin:/bin"):
            with self.subTest(option=option):
                self.assertIn(option, argv)
        image_index = argv.index(self.pins["image_config"])
        self.assertEqual(argv[image_index + 1:], self.container["Args"])

    def test_synthetic_created_container(self):
        self.assertEqual(self.verify(encoded([self.container])), self.cid)
        self.container["NetworkSettings"]["Networks"] = {"none": {"IPAddress": ""}}
        self.assertEqual(self.verify(encoded([self.container])), self.cid)

    def test_recognizes_host_dependent_thermal_mask(self):
        self.container["HostConfig"]["MaskedPaths"].append(
            "/sys/devices/system/cpu/cpu7/thermal_throttle")
        self.assertEqual(self.verify(encoded([self.container])), self.cid)

    def test_different_base_pin_is_rejected(self):
        self.pins["base_manifest"] = "sha256:" + "f" * 64
        with self.assertRaisesRegex(ValueError, "unexpected base manifest pin"):
            self.verify(encoded([self.container]))

    def test_probe_byte_identity(self):
        probe = b"# inert test probe\n"
        self.pins["probe_sha256"] = hashlib.sha256(probe).hexdigest()
        host_plan.verify_probe_bytes(self.pins, probe)
        with self.assertRaisesRegex(ValueError, "probe byte identity mismatch"):
            host_plan.verify_probe_bytes(self.pins, probe + b" ")

    def test_malformed_inspect(self):
        for raw in (b"[]", b"[{},{}]", b"{}", b'[{"Id":"x","Id":"y"}]',
                    b"\xff", b"[1e999]", b"[NaN]", b" " * (2 * 1024 * 1024 + 1)):
            with self.subTest(prefix=raw[:30]), self.assertRaises(ValueError):
                self.verify(raw)

    def test_rejected_configuration_drift(self):
        mutations = (
            ((), "Id", "3" * 64), ((), "Name", "/other"), ((), "Image", "sha256:" + "b" * 64),
            ((), "Args", ["other"]), (("State",), "Pid", False), (("State",), "Running", True),
            (("Config",), "Env", ["LD_PRELOAD=/tmp/foreign.so"]),
            (("Config",), "Tty", True), (("Config",), "OpenStdin", True),
            (("Config",), "Volumes", {"/foreign": {}}),
            (("Config",), "NetworkDisabled", True),
            (("Config",), "Healthcheck", {"Test": ["CMD", "foreign"]}),
            (("HostConfig",), "NetworkMode", "bridge"), (("HostConfig",), "PidMode", "host"),
            (("HostConfig",), "CgroupnsMode", "host"), (("HostConfig",), "IpcMode", "host"),
            (("HostConfig",), "Privileged", True), (("HostConfig",), "CapAdd", ["NET_ADMIN"]),
            (("HostConfig",), "SecurityOpt", ["seccomp=unconfined"]),
            (("HostConfig",), "MaskedPaths", []), (("HostConfig",), "ReadonlyPaths", []),
            (("HostConfig",), "MaskedPaths", ["/proc/kcore"]),
            (("HostConfig",), "ReadonlyPaths", ["/proc/sys", "/proc/sys"]),
            (("HostConfig",), "Runtime", "other"), (("HostConfig",), "UsernsMode", "host"),
            (("HostConfig",), "CgroupParent", "other.slice"),
            (("HostConfig",), "DNS", ["192.0.2.1"]),
            (("HostConfig",), "Ulimits", [{"Name": "nofile", "Soft": 2, "Hard": 2}]),
            (("HostConfig",), "OomKillDisable", True),
            (("HostConfig",), "Annotations", {"org.example.other": "value"}),
            (("HostConfig", "Mounts", 0), "BindOptions", {"NonRecursive": True}),
            (("HostConfig", "Mounts", 0), "ReadOnly", 1),
            (("HostConfig",), "Init", True), (("HostConfig",), "ReadonlyRootfs", False),
            (("HostConfig",), "PidsLimit", 0), (("HostConfig",), "MemorySwap", -1),
            (("HostConfig",), "NanoCpus", 0), (("HostConfig",), "Tmpfs", {"/foreign": ""}),
            (("HostConfig",), "Devices", [{"PathOnHost": "/dev/fake"}]),
            (("HostConfig", "RestartPolicy"), "MaximumRetryCount", False),
            (("Mounts", 0), "RW", True), (("Mounts", 0), "Source", "/tmp/foreign.py"),
            (("Mounts", 0), "Propagation", "rshared"), ((), "Mounts", []),
            (("NetworkSettings",), "Networks", {"bridge": {}}),
            (("NetworkSettings",), "Networks", {"none": {"IPAddress": "192.0.2.2"}}),
            (("NetworkSettings",), "SandboxKey", "/run/docker/netns/foreign"),
            (("NetworkSettings",), "Ports", {"80/tcp": [{"HostPort": "80"}]}),
        )
        for path, key, value in mutations:
            with self.subTest(path=path, key=key):
                inspected = copy.deepcopy(self.container)
                section = inspected
                for part in path:
                    section = section[part]
                section[key] = value
                with self.assertRaises(ValueError):
                    self.verify(encoded([inspected]))

    def test_required_empty_field_is_distinct_from_missing_field(self):
        del self.container["HostConfig"]["Devices"]
        with self.assertRaisesRegex(ValueError, "host.Devices"):
            self.verify(encoded([self.container]))


class WorkerHelperTests(unittest.TestCase):
    def test_worker_json(self):
        self.assertEqual(worker_probe.parse_observation(b'[{"ifname":"lo"}]'), [{"ifname": "lo"}])
        for raw in (b"{}", b"[null]", b'[{"a":1,"a":2}]', b'[{"a":NaN}]',
                    b'[{"a":1e999}]', b'[{"a":"\xff"}]'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                worker_probe.parse_observation(raw)

    def test_bounded_child_streams(self):
        python = [sys.executable, "-I", "-S", "-B", "-c"]
        result = worker_probe.bounded_capture(
            [*python, "import os; os.write(1, b'ok'); os.write(2, b'er'); raise SystemExit(7)"],
            cap=2,
        )
        self.assertEqual(result, (7, b"ok", b"er"))
        for fd in (1, 2):
            with self.subTest(fd=fd), self.assertRaisesRegex(ValueError, "stream exceeds bound"):
                worker_probe.bounded_capture(
                    [*python, f"import os; os.write({fd}, b'abc')"], cap=2)
        with self.assertRaises(subprocess.TimeoutExpired):
            worker_probe.bounded_capture([*python, "import time; time.sleep(5)"], timeout=0.1)

    def test_uncertain_cleanup_stops_worker_query(self):
        with patch.object(worker_probe, "bounded_capture",
                          side_effect=RuntimeError("child cleanup incomplete")):
            with self.assertRaisesRegex(RuntimeError, "child cleanup incomplete"):
                worker_probe.query([])


class RegistryTransportTests(unittest.TestCase):
    def test_preserved_base_registry_chain(self):
        bodies = Path(__file__).with_name("registry")
        preflight.verify_base_documents(*(bodies.joinpath(name).read_bytes()
                                          for name in ("index.json", "manifest.json", "config.json")))

    def test_fetches_only_pinned_public_documents(self):
        class Opener:
            def __init__(self):
                self.requests = []

            def open(self, request, *, timeout):
                self.requests.append((request, timeout))
                raw = b'{"token":"synthetic"}' if len(self.requests) == 1 else b"fixture"
                response = io.BytesIO(raw)
                response.status = 200
                response.headers = {}
                return response

        opener = Opener()
        with patch.object(registry_metadata, "verify_base_documents") as verify:
            self.assertEqual(registry_metadata.acquire_base_documents(opener), (b"fixture",) * 3)
            verify.assert_called_once_with(b"fixture", b"fixture", b"fixture")
        requests = [request for request, timeout in opener.requests]
        self.assertEqual([request.full_url for request in requests], [
            registry_metadata.AUTH_URL,
            registry_metadata.REGISTRY + "/manifests/" + preflight.BASE_INDEX,
            registry_metadata.REGISTRY + "/manifests/" + preflight.BASE_MANIFEST,
            registry_metadata.REGISTRY + "/blobs/" + preflight.BASE_CONFIG,
        ])
        self.assertIsNone(requests[0].get_header("Authorization"))
        self.assertEqual([r.get_header("Authorization") for r in requests[1:]],
                         ["Bearer synthetic"] * 3)

    def test_blob_redirect_closes_without_reading_or_forwarding_token(self):
        class RedirectBody(io.BytesIO):
            def read(self, size=-1):
                raise AssertionError("redirect body must stay unread")

        class Opener:
            def __init__(self, location):
                self.requests = []
                self.location = location
                self.redirect_body = RedirectBody(b"unused")

            def open(self, request, *, timeout):
                self.requests.append(request)
                if len(self.requests) == 1:
                    raise HTTPError(request.full_url, 307, "redirect",
                                    {"Location": self.location}, self.redirect_body)
                response = io.BytesIO(b"fixture")
                response.status = 200
                response.headers = {}
                return response

        handler = registry_metadata.NoRedirect()
        self.assertIn(handler, build_opener(handler).handlers)
        with RedirectBody(b"unused") as body:
            self.assertIsNone(handler.http_error_302(
                Request(registry_metadata.REGISTRY), body, 307, "redirect",
                {"location": "https://example.invalid/blob"}))
        opener = Opener("https://example.invalid/blob")
        self.assertEqual(registry_metadata._get(
            opener, registry_metadata.REGISTRY, "application/octet-stream",
            token="synthetic", redirects=2), b"fixture")
        self.assertTrue(opener.redirect_body.closed)
        self.assertIsNone(opener.requests[1].get_header("Authorization"))
        for location, redirects, expected in (
            ("http://example.invalid/blob", 2, ValueError),
            ("https://example.invalid/blob", 0, HTTPError),
        ):
            opener = Opener(location)
            with self.subTest(location=location, redirects=redirects), self.assertRaises(expected):
                registry_metadata._get(opener, registry_metadata.REGISTRY, "*/*", redirects=redirects)
            self.assertTrue(opener.redirect_body.closed)
            self.assertEqual(len(opener.requests), 1)


if __name__ == "__main__":
    unittest.main()
