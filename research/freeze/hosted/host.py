"""Trusted host control plane for one disposable non-inference screen."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

BASE = "ubuntu@sha256:b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486"
M = 536870912
HERE = Path(__file__).resolve().parent
NAMESPACES = ("net", "pid", "ipc", "mnt")


def cmd(*args, timeout=20):
    p = subprocess.run(args, capture_output=True, text=True, timeout=timeout, check=False)
    if p.returncode:
        raise RuntimeError(f"{args[0:3]!r}: exit {p.returncode}: {p.stderr[-2000:]}")
    if len(p.stdout) + len(p.stderr) > 1048576:
        raise RuntimeError("command output cap exceeded")
    return p.stdout.strip() + ("\nSTDERR: " + p.stderr.strip() if args[:2] == ("docker", "logs") and p.stderr.strip() else "")


def config_checks(i, image):
    h, c = i["HostConfig"], i["Config"]
    return {"exact_image": i["Image"] == image,
            "network_none": h["NetworkMode"] == "none" and set(i["NetworkSettings"]["Networks"]) <= {"none"},
            "restricted_namespaces": h["PidMode"] == "" and h["IpcMode"] == "none" and h.get("UTSMode", "") == "",
            "restricted_authority": not h["Privileged"] and h["CapDrop"] == ["ALL"] and not h["CapAdd"] and h["SecurityOpt"] in (["no-new-privileges"], ["no-new-privileges:true"], ["no-new-privileges=true"]) and not h.get("GroupAdd"),
            "user_and_io": c["User"] == "65534:65534" and not c["OpenStdin"] and not c["Tty"] and not c.get("Volumes"),
            "no_host_mounts_devices_ports": not i["Mounts"] and not h["Binds"] and not h.get("Devices") and not h.get("DeviceRequests") and not h.get("PortBindings") and not h.get("ExtraHosts"),
            "bounds": h["ReadonlyRootfs"] and h["Memory"] == M and h["MemorySwap"] == M and h["NanoCpus"] == 1000000000 and h["PidsLimit"] == 16 and h["RestartPolicy"]["Name"] == "no"}


def inspect(cid):
    return json.loads(cmd("docker", "inspect", cid))[0]


def ns(pid):
    return {k: os.readlink(f"/proc/{pid}/ns/{k}") for k in NAMESPACES}


def main():
    report = {"schema": "ri-host-screen-v1", "scope": "NON_INFERENCE_ONLY", "status": "BLOCKED", "checks": {}, "not_qualified": ["T2", "persistent attempt registry", "continuous drift monitoring", "full deadline/custody", "manifest preparation", "LAB-0"]}
    cid = None
    try:
        revision = os.environ["GITHUB_SHA"]
        if not (os.environ["GITHUB_EVENT_NAME"] == "workflow_dispatch" and os.environ["GITHUB_REF"] == "refs/heads/main" and os.environ["GITHUB_REPOSITORY"] == "etblink/relational-intelligence" and os.environ["GITHUB_RUN_ATTEMPT"] == "1" and re.fullmatch(r"[0-9a-f]{40}", revision) and os.environ["EXPECTED_SHA"] == revision == cmd("git", "rev-parse", "HEAD")):
            raise RuntimeError("manual main revision binding failed")
        if cmd("git", "status", "--porcelain", "--untracked-files=all"):
            raise RuntimeError("checkout not clean")
        report["revision"] = revision
        report["run_id"] = os.environ["GITHUB_RUN_ID"]
        report["host"] = {"kernel": os.uname().release, "machine": os.uname().machine, "image_os": os.environ.get("ImageOS"), "image_version": os.environ.get("ImageVersion"), "docker": cmd("docker", "version", "--format", "{{json .Server}}"), "namespaces": ns("self")}
        report["base"] = BASE
        report["source_sha256"] = {n: hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in ("Dockerfile", "probe.py", "host.py")}
        with tempfile.TemporaryDirectory(prefix="ri-host-screen-") as temp:
            for name in ("Dockerfile", "probe.py"):
                shutil.copyfile(HERE/name, Path(temp)/name)
            iid = str(Path(temp)/"image-id")
            cmd("docker", "pull", "--platform", "linux/amd64", BASE, timeout=180)
            cmd("docker", "build", "--platform", "linux/amd64", "--no-cache", "--iidfile", iid, temp, timeout=300)
            image = Path(iid).read_text().strip()
            if not re.fullmatch(r"sha256:[0-9a-f]{64}", image):
                raise RuntimeError("invalid build image ID")
            report["built_image_id"] = image
            image_meta = json.loads(cmd("docker", "image", "inspect", "--format", "{{json .}}", image))
            report["image_metadata"] = {k: image_meta.get(k) for k in ("Id", "RepoDigests", "Architecture", "Os", "RootFS")}
            if image_meta.get("Id") != image or image_meta.get("Architecture") != "amd64" or image_meta.get("Os") != "linux":
                raise RuntimeError("image identity/platform mismatch")
            # Package inventory is produced in the restricted probe itself, not a second container.
            # No mounts, inputs, secrets, credentials, TTY or stdin. No lab files.
            cid = cmd("docker", "create", "--network=none", "--ipc=none", "--user=65534:65534", "--cap-drop=ALL", "--security-opt=no-new-privileges=true", "--read-only", "--memory=512m", "--memory-swap=512m", "--cpus=1", "--pids-limit=16", "--restart=no", "--no-healthcheck", "--log-driver=local", "--log-opt=max-size=1m", "--log-opt=max-file=1", "--entrypoint=/usr/bin/env", image, "-i", "PATH=/usr/bin:/bin", "LC_ALL=C", "TZ=UTC", "/usr/bin/python3", "-I", "-S", "-B", "/probe.py")
            if not re.fullmatch(r"[0-9a-f]{64}", cid):
                raise RuntimeError("invalid container ID")
            report["container_id"] = cid
            conf = inspect(cid)
            report["checks"].update(config_checks(conf, image))
            report["config"] = {k: conf["HostConfig"].get(k) for k in ("NetworkMode", "PidMode", "IpcMode", "CapDrop", "SecurityOpt", "ReadonlyRootfs", "Memory", "MemorySwap", "NanoCpus", "PidsLimit", "RestartPolicy")}
            if not all(report["checks"].values()):
                raise RuntimeError("configuration screen rejected before start")
            start = time.monotonic()
            cmd("docker", "start", cid)
            ready = []
            while time.monotonic()-start < 25:
                log = cmd("docker", "logs", cid)
                ready = [x[6:] for x in log.splitlines() if x.startswith("READY ")]
                if ready or not inspect(cid)["State"]["Running"]:
                    break
                time.sleep(0.25)
            if len(ready) == 1:
                before = json.loads(ready[0]); report["before"] = before
                running_config = inspect(cid)
                report["checks"]["live_config"] = all(config_checks(running_config, image).values())
                state = running_config["State"]
                report["live_pid"] = state["Pid"]
                try:
                    live = ns(state["Pid"])
                    report["host_observed_worker_namespaces"] = live
                    report["checks"]["live_namespace_binding"] = state["Running"] and all(live[k] == before["namespaces"][k] != report["host"]["namespaces"][k] for k in NAMESPACES)
                except OSError as exc:
                    report["live_namespace_binding_error"] = str(exc)
                    report["checks"]["live_namespace_binding"] = None
            else:
                report["checks"]["live_namespace_binding"] = None
            exit_code = cmd("docker", "wait", cid, timeout=max(1, 45-(time.monotonic()-start)))
            report["exit_code"] = exit_code
            log = cmd("docker", "logs", cid)
            report["worker_log"] = log
            results = [x[7:] for x in log.splitlines() if x.startswith("RESULT ")]
            report["checks"]["worker_receipt"] = False
            if len(ready) == 1 and len(results) == 1:
                result = json.loads(results[0]); report["result"] = result
                report["checks"]["worker_receipt"] = (exit_code == "0" and result["stable_observation"] is True and all(v is True for v in before["checks"].values()) and all(v is True for v in result["checks"].values()) and before["source_sha256"] == result["after"]["source_sha256"] == report["source_sha256"]["probe.py"])
            report["elapsed_worker_seconds"] = time.monotonic()-start
            report["checks"]["screen_deadline"] = report["elapsed_worker_seconds"] <= 45
    except Exception as exc:
        report["error"] = type(exc).__name__ + ": " + str(exc)[:4000]
    finally:
        if cid and re.fullmatch(r"[0-9a-f]{64}", cid):
            try:
                if "worker_log" not in report:
                    report["worker_log"] = cmd("docker", "logs", cid)
            except Exception as exc:
                report["log_error"] = str(exc)[:1000]
            try:
                cmd("docker", "rm", "-f", cid)
                # List must succeed; absence of the exact ID establishes cleanup.
                report["checks"]["container_removed"] = cid not in cmd("docker", "ps", "-aq", "--no-trunc").splitlines()
            except Exception as exc:
                report["cleanup_error"] = str(exc)[:1000]
        if "error" not in report and all(report["checks"].get(k) is True for k in ("worker_receipt", "container_removed", "screen_deadline", "live_namespace_binding", "live_config")) and all(v is True for v in report["checks"].values()):
            report["status"] = "LIMITED_SCREENING_PASS"
        print("RI_HOST_SCREEN_RECEIPT " + json.dumps(report, sort_keys=True), flush=True)
    return 0 if report["status"] == "LIMITED_SCREENING_PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
