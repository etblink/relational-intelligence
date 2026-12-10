"""Source-only HOST-0 preflight predicates for trusted inputs.

Preflight findings only. No Docker calls, worker execution, or T2 verdict.
"""

import hashlib
import json
import math
import re

from host_plan import (
    CPU_COUNT,
    ENTRYPOINT,
    HEX64,
    LOADER_ENV,
    MEMORY_MIB,
    PID_LIMIT,
    PROBE_TARGET,
    RUNTIME,
    WORKER_ARGS,
    WORKER_USER,
    launch_argv,
)

BASE_INDEX = "sha256:168a88cc61bdd95c8f871e3903d4e0a525e340c2b28a70dadd6d1503ecc7c391"
BASE_MANIFEST = "sha256:b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486"
BASE_CONFIG = "sha256:c847a562cd51fccc7a4a756c7afe6fba01e5249a7c8d611e7501137f4bcbb7bd"
INDEX_TYPE = "application/vnd.oci.image.index.v1+json"
MANIFEST_TYPES = (
    "application/vnd.docker.distribution.manifest.v2+json",
    "application/vnd.oci.image.manifest.v1+json",
)
CONFIG_TYPES = (
    "application/vnd.docker.container.image.v1+json",
    "application/vnd.oci.image.config.v1+json",
)
MAX_DOCUMENT_BYTES = 2 * 1024 * 1024
# Docker Engine 28.0.4's OCI defaults. Thermal paths vary by host CPU.
MASKED_PATHS = {
    "/proc/asound", "/proc/acpi", "/proc/interrupts", "/proc/kcore", "/proc/keys",
    "/proc/latency_stats", "/proc/timer_list", "/proc/timer_stats",
    "/proc/sched_debug", "/proc/scsi", "/sys/firmware", "/sys/devices/virtual/powercap",
}
READONLY_PATHS = {
    "/proc/bus", "/proc/fs", "/proc/irq", "/proc/sys", "/proc/sysrq-trigger",
}
THERMAL_PATH = re.compile(r"/sys/devices/system/cpu/cpu[0-9]+/thermal_throttle")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON member")
        result[key] = value
    return result


def _finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("non-finite JSON number")
    return number


def _document(raw, expected_digest=None):
    if type(raw) is not bytes or not 0 < len(raw) <= MAX_DOCUMENT_BYTES:
        raise ValueError("document size or type")
    if expected_digest is not None:
        if "sha256:" + hashlib.sha256(raw).hexdigest() != expected_digest:
            raise ValueError("document digest mismatch")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object,
                          parse_constant=_finite_float, parse_float=_finite_float)
    except (ValueError, RecursionError):
        # Caller can seal a reason without echoing potentially sensitive input.
        raise ValueError("invalid JSON document") from None


def _expect_fields(obj, expected, section):
    if type(obj) is not dict:
        raise ValueError("missing object: " + section)
    for key, value in expected.items():
        actual = obj.get(key)
        if type(actual) is not type(value) or actual != value:
            raise ValueError("unexpected field: " + section + "." + key)


def _expect_empty_fields(obj, fields, section, *, may_omit=()):
    for key in fields:
        if key not in obj and key in may_omit:
            continue
        if key not in obj or obj[key] not in (None, [], {}):
            raise ValueError("expected empty field: " + section + "." + key)


def _restricted_system_paths(host):
    for field, defaults in (("MaskedPaths", MASKED_PATHS), ("ReadonlyPaths", READONLY_PATHS)):
        paths = host.get(field)
        if type(paths) is not list or any(type(path) is not str for path in paths):
            raise ValueError("invalid system paths: " + field)
        actual = set(paths)
        if len(paths) != len(actual) or not defaults <= actual:
            raise ValueError("missing or duplicate system paths: " + field)
        if field == "MaskedPaths" and all(THERMAL_PATH.fullmatch(p)
                                          for p in actual - defaults):
            continue
        if actual != defaults:
            raise ValueError("unexpected system paths: " + field)


def verify_base_documents(index_raw, manifest_raw, config_raw):
    """Verify the published base chain from exact registry response bodies."""
    index = _document(index_raw, BASE_INDEX)
    manifest = _document(manifest_raw, BASE_MANIFEST)
    config = _document(config_raw, BASE_CONFIG)
    _expect_fields(index, {"schemaVersion": 2, "mediaType": INDEX_TYPE}, "index")
    descriptors = index.get("manifests")
    if type(descriptors) is not list or any(type(row) is not dict for row in descriptors):
        raise ValueError("invalid index descriptors")

    platform = {"os": "linux", "architecture": "amd64"}
    matches = [
        row for row in descriptors
        if type(row.get("platform")) is dict
        and all(row["platform"].get(key) == value for key, value in platform.items())
    ]
    if len(matches) != 1:
        raise ValueError("expected one exact linux/amd64 platform descriptor")
    if matches[0]["platform"] != platform:
        raise ValueError("unexpected linux/amd64 platform qualifiers")
    manifest_type = matches[0].get("mediaType")
    if manifest_type not in MANIFEST_TYPES:
        raise ValueError("unsupported platform manifest type")
    _expect_fields(matches[0], {
        "digest": BASE_MANIFEST, "size": len(manifest_raw), "mediaType": manifest_type,
    }, "index.manifests[linux/amd64]")
    _expect_fields(manifest, {"schemaVersion": 2, "mediaType": manifest_type},
                   "manifest")
    _expect_fields(manifest.get("config"), {
        "digest": BASE_CONFIG, "size": len(config_raw),
    }, "manifest.config")
    if manifest["config"].get("mediaType") not in CONFIG_TYPES:
        raise ValueError("unsupported base config type")
    _expect_fields(config, platform, "base_config")


def verify_created_container(raw, pins, probe_path, name, container_id):
    """Check a bounded container-inspect response before starting the worker.

    Return only the bound full ID. Live evidence and daemon/image provenance
    are separate prerequisites for the production supervisor.
    """
    launch_argv(pins, probe_path, name)
    if pins["base_manifest"] != BASE_MANIFEST:
        raise ValueError("unexpected base manifest pin")
    if type(container_id) is not str or not HEX64.fullmatch(container_id):
        raise ValueError("invalid full container ID")
    inspected = _document(raw)
    if type(inspected) is not list or len(inspected) != 1:
        raise ValueError("expected exactly one inspected container")
    container = inspected[0]
    _expect_fields(container, {
        "Id": container_id,
        "Name": "/" + name,
        "Image": pins["image_config"],
        "Path": ENTRYPOINT,
        "Args": list(WORKER_ARGS),
        "Platform": "linux",
    }, "container")
    _expect_fields(container.get("State"), {
        "Status": "created", "Pid": 0, "Running": False, "Paused": False,
        "Restarting": False, "Dead": False, "OOMKilled": False, "Error": "",
    }, "state")

    config = container.get("Config")
    _expect_fields(config, {
        "User": WORKER_USER,
        "Entrypoint": [ENTRYPOINT],
        "Cmd": list(WORKER_ARGS),
        "WorkingDir": "/",
        "Env": [LOADER_ENV],
        "Tty": False,
        "OpenStdin": False,
        "StdinOnce": False,
        "AttachStdin": False,
        "Healthcheck": {"Test": ["NONE"]},
    }, "config")
    _expect_empty_fields(config, ("Volumes", "ExposedPorts"), "config",
                         may_omit=("ExposedPorts",))
    if config.get("NetworkDisabled", False) is not False:
        raise ValueError("unexpected field: config.NetworkDisabled")

    host = container.get("HostConfig")
    memory_bytes = MEMORY_MIB * 1024 * 1024
    _expect_fields(host, {
        "NetworkMode": "none", "IpcMode": "private", "CgroupnsMode": "private",
        "PidMode": "", "UTSMode": "", "UsernsMode": "", "Runtime": RUNTIME,
        "CgroupParent": "", "ReadonlyRootfs": True,
        "Privileged": False, "CapDrop": ["ALL"],
        "SecurityOpt": ["no-new-privileges=true"], "AutoRemove": False, "Init": False,
        "LogConfig": {"Type": "none", "Config": {}}, "PublishAllPorts": False,
        "PidsLimit": PID_LIMIT, "Memory": memory_bytes, "MemorySwap": memory_bytes,
        "NanoCpus": CPU_COUNT * 1_000_000_000,
    }, "host")
    _expect_fields(host.get("RestartPolicy"), {"Name": "no", "MaximumRetryCount": 0},
                   "restart_policy")
    _expect_empty_fields(host, (
        "CapAdd", "Devices", "DeviceRequests", "DeviceCgroupRules", "GroupAdd",
        "Binds", "VolumesFrom", "Tmpfs", "PortBindings", "Links", "ExtraHosts",
        "Sysctls", "DNS", "DNSOptions", "DNSSearch", "Ulimits", "Annotations",
    ), "host", may_omit=("Tmpfs", "Sysctls", "Annotations"))
    if "OomKillDisable" not in host or (host["OomKillDisable"] is not None
                                        and host["OomKillDisable"] is not False):
        raise ValueError("unexpected field: host.OomKillDisable")
    _restricted_system_paths(host)

    mount_requests = host.get("Mounts")
    bind_request = {
        "Type": "bind", "Source": probe_path, "Target": PROBE_TARGET, "ReadOnly": True,
    }
    if type(mount_requests) is not list or len(mount_requests) != 1:
        raise ValueError("expected exactly one mount request")
    _expect_fields(mount_requests[0], bind_request, "mount_request")
    if mount_requests[0].keys() != bind_request.keys():
        raise ValueError("unexpected mount request options")

    mounts = container.get("Mounts")
    if type(mounts) is not list or len(mounts) != 1:
        raise ValueError("expected exactly one inspected bind mount")
    _expect_fields(mounts[0], {
        "Type": "bind", "Source": probe_path, "Destination": PROBE_TARGET,
        "RW": False, "Propagation": "rprivate",
    }, "mount")

    network = container.get("NetworkSettings")
    _expect_fields(network, {"SandboxID": "", "SandboxKey": ""}, "network")
    _expect_empty_fields(network, ("Ports",), "network")
    if "Networks" not in network:
        raise ValueError("missing network settings")
    networks = network["Networks"]
    # Before start the none network may not have an endpoint yet.
    if type(networks) is not dict or networks.keys() - {"none"}:
        raise ValueError("unexpected configured networks")
    if "none" in networks:
        endpoint = networks["none"]
        if type(endpoint) is not dict:
            raise ValueError("invalid none network endpoint")
        for key in ("IPAddress", "GlobalIPv6Address", "Gateway", "IPv6Gateway"):
            if endpoint.get(key, "") != "":
                raise ValueError("unexpected address or gateway on none network")
    return container_id
