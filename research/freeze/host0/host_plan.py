"""HOST-0 source-only launch-plan validation. No subprocess or host changes.

A valid plan is not dispatch authorization, an attested image, or a T2 PASS.
The trusted supervisor must independently check actual image/source/runtime
identities, inspect configuration, bind the live worker, and collect evidence.
"""
import hashlib
import re
from pathlib import PurePosixPath

DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
HEX64 = re.compile(r"[0-9a-f]{64}")
NAME = re.compile(r"ri-host0-[0-9a-f]{32}")
WORKER_USER = "65532:65532"
MEMORY_MIB = 768
PID_LIMIT = 32
CPU_COUNT = 1
RUNTIME = "runc"
LOADER_ENV = "PATH=/usr/sbin:/usr/bin:/sbin:/bin"
ENTRYPOINT = "/usr/bin/env"
PROBE_TARGET = "/ri_probe.py"
WORKER_ARGS = ("-i", LOADER_ENV, "LC_ALL=C",
               "/usr/bin/python3", "-I", "-S", "-B", PROBE_TARGET)
REQUIRED = {"base_manifest", "image_config", "probe_sha256",
            "python_sha256", "ip_sha256", "package_inventory_sha256"}


def validate_pins(pins):
    if not isinstance(pins, dict) or set(pins) != REQUIRED:
        raise ValueError("exact pin fields required")
    for key in ("base_manifest", "image_config"):
        if not isinstance(pins[key], str) or not DIGEST.fullmatch(pins[key]):
            raise ValueError("unresolved digest: " + key)
    for key in REQUIRED - {"base_manifest", "image_config"}:
        if not isinstance(pins[key], str) or not HEX64.fullmatch(pins[key]):
            raise ValueError("unresolved hash: " + key)
    return dict(pins)


def verify_probe_bytes(pins, raw):
    p = validate_pins(pins)
    if not isinstance(raw, bytes) or hashlib.sha256(raw).hexdigest() != p["probe_sha256"]:
        raise ValueError("probe byte identity mismatch")


def launch_argv(pins, probe_path, name):
    """Return a candidate argv, not an executed command.

    Source path must be a trusted supervisor-owned immutable staging file.
    The classic Docker image store must independently verify that the local
    image config ID resolves to the authorized prepared image.
    """
    p = validate_pins(pins)
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError("invalid supervisor-generated container name")
    if (not isinstance(probe_path, str) or
            not PurePosixPath(probe_path).is_absolute() or
            not re.fullmatch(r"/[A-Za-z0-9_./-]+", probe_path) or
            ".." in PurePosixPath(probe_path).parts):
        raise ValueError("invalid source path")
    return [
        "docker", "create", "--name", name, "--platform", "linux/amd64",
        "--pull=never", "--runtime=" + RUNTIME, "--network=none", "--ipc=private",
        "--cgroupns=private", "--read-only", "--user=" + WORKER_USER,
        "--cap-drop=ALL", "--security-opt=no-new-privileges=true",
        "--restart=no", f"--pids-limit={PID_LIMIT}", f"--memory={MEMORY_MIB}m",
        f"--memory-swap={MEMORY_MIB}m", f"--cpus={CPU_COUNT}", "--log-driver=none",
        "--init=false", "--no-healthcheck", "--env=" + LOADER_ENV,
        "--workdir=/", "--mount",
        "type=bind,src=" + probe_path + ",dst=" + PROBE_TARGET + ",readonly",
        "--entrypoint=" + ENTRYPOINT, p["image_config"], *WORKER_ARGS,
    ]
