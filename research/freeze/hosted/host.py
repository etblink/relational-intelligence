"""Trusted host control plane for one disposable non-inference screen."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

BASE = "ubuntu@sha256:b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486"
M = 536870912
HERE = Path(__file__).resolve().parent
NAMESPACES = ("net", "pid", "ipc", "mnt", "user")
SEPARATE = ("net", "pid", "ipc", "mnt")
WORKER_KEYS = frozenset(("nonroot_ids", "no_supplementary_groups", "zero_capability_sets",
    "no_new_privs", "seccomp_filter", "genuine_lo_only", "loopback_addresses_only",
    "loopback_routes_only", "simple_policy_rules_observed", "exact_rlimits",
    "isolated_python", "pid_one", "descriptor_screen", "known_channel_screen",
    "root_read_only", "initial_rlimits"))
ULIMITS = {"cpu":1800, "fsize":M, "core":0, "nofile":128, "nproc":32}
PROC_LIMITS = {"as":("Max address space",M), "cpu":("Max cpu time",1800),
    "fsize":("Max file size",M), "core":("Max core file size",0),
    "nofile":("Max open files",128), "nproc":("Max processes",32)}
ENTRY_ARGS = ["-i","PATH=/usr/bin:/bin","LC_ALL=C","TZ=UTC","/usr/bin/python3","-I","-S","-B","/probe.py"]
CONFIG_KEYS = frozenset(("exact_image","network_none","restricted_namespaces","restricted_authority",
    "user_and_io","no_host_mounts_devices_ports","bounds","no_extra_configuration",
    "entrypoint_and_env","ulimits"))
HOST_KEYS = CONFIG_KEYS | {"worker_receipt","container_removed","screen_deadline","live_namespace_binding",
    "config_recheck","host_status_binding","host_limits_binding","host_cgroup_binding","image_probe_binding",
    "stable_process_binding"}
INTERRUPTED = None
DEADLINE = None
COMMAND_LOGS = []

def complete(checks, keys):
    return type(checks) is dict and set(checks) == keys and all(v is True for v in checks.values())

def signal_notice(number, frame):
    global INTERRUPTED
    INTERRUPTED = number

def remaining(timeout, cleanup):
    if cleanup:
        return timeout
    if INTERRUPTED is not None:
        raise InterruptedError("host received signal " + str(INTERRUPTED))
    if DEADLINE is not None:
        timeout = min(timeout, DEADLINE-time.monotonic())
    if timeout <= 0:
        raise TimeoutError("screen deadline expired")
    return timeout


def cmd(*args, timeout=20, cleanup=False, provision=False):
    # Use files rather than unbounded pipes; poll output sizes and deadlines.
    end = time.monotonic() + remaining(timeout, cleanup)
    cap = 4*1024*1024 if provision else 1024*1024
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        p = subprocess.Popen(args, stdout=out, stderr=err, stdin=subprocess.DEVNULL,
                             start_new_session=True, close_fds=True)
        try:
            while True:
                if os.fstat(out.fileno()).st_size + os.fstat(err.fileno()).st_size > cap:
                    raise RuntimeError("command output cap exceeded")
                left = min(end-time.monotonic(), remaining(timeout, cleanup))
                if left <= 0:
                    raise TimeoutError("command deadline expired")
                try:
                    p.wait(timeout=min(0.1,left))
                    break
                except subprocess.TimeoutExpired:
                    pass
        except BaseException:
            try:
                os.killpg(p.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            p.wait()
            raise
        finally:
            if provision:
                entries = {}
                for name, stream in (("stdout",out),("stderr",err)):
                    size = os.fstat(stream.fileno()).st_size
                    stream.seek(0)
                    raw = stream.read(cap+1)
                    entries[name] = {"bytes":size,"sha256":hashlib.sha256(raw).hexdigest() if len(raw)==size else None,
                                     "tail":raw[-4096:].decode("utf-8","replace")}
                COMMAND_LOGS.append({"command":list(args[:3]),"exit":p.returncode,**entries})
        out.seek(0); err.seek(0)
        a,b=out.read(cap+1),err.read(cap+1)
        if len(a)+len(b)>cap:
            raise RuntimeError("command output cap exceeded")
        stdout,stderr=a.decode("utf-8","replace"),b.decode("utf-8","replace")
        if p.returncode:
            raise RuntimeError(f"{args[0:3]!r}: exit {p.returncode}: {stderr[-2000:]}")
        return stdout.strip() + ("\nSTDERR: " + stderr.strip() if args[:2] == ("docker","logs") and stderr.strip() else "")


def config_checks(i, image, image_env):
    h, c = i["HostConfig"], i["Config"]
    return {"exact_image": i["Image"] == image,
            "network_none": h["NetworkMode"] == "none" and set(i["NetworkSettings"]["Networks"]) <= {"none"},
            "restricted_namespaces": h["PidMode"] == "" and h["IpcMode"] == "none" and h.get("UTSMode", "") == "" and h.get("UsernsMode", "") == "" and h.get("CgroupnsMode") == "private",
            "restricted_authority": not h["Privileged"] and h["CapDrop"] == ["ALL"] and not h["CapAdd"] and h["SecurityOpt"] in (["no-new-privileges"], ["no-new-privileges:true"], ["no-new-privileges=true"]) and not h.get("GroupAdd"),
            "user_and_io": c["User"] == "65534:65534" and not c["OpenStdin"] and not c["Tty"] and not c.get("Volumes"),
            "no_host_mounts_devices_ports": not i["Mounts"] and not h["Binds"] and not h.get("Devices") and not h.get("DeviceRequests") and not h.get("PortBindings") and not h.get("ExtraHosts"),
            "bounds": h["ReadonlyRootfs"] and h["Memory"] == M and h["MemorySwap"] == M and h["NanoCpus"] == 1000000000 and h["PidsLimit"] == 16 and h["RestartPolicy"]["Name"] == "no" and not h.get("OomKillDisable"),
            "no_extra_configuration": not any(h.get(k) for k in ("Tmpfs","Sysctls","VolumesFrom","Links","DeviceCgroupRules","Mounts")) and h.get("Runtime") == "runc" and c.get("Healthcheck") == {"Test":["NONE"]},
            "entrypoint_and_env": c.get("Entrypoint") == ["/usr/bin/env"] and c.get("Cmd") == ENTRY_ARGS and c.get("Env") == image_env,
            "ulimits": {r["Name"]:(r["Soft"],r["Hard"]) for r in h.get("Ulimits",[])} == {k:(v,v) for k,v in ULIMITS.items()}}


def inspect(cid):
    return json.loads(cmd("docker", "inspect", cid))[0]


def ns(pid):
    return {k: os.readlink(f"/proc/{pid}/ns/{k}") for k in NAMESPACES}


def process_start(pid):
    # comm may contain spaces and parentheses; fields after last ')' start at 3.
    raw = Path(f"/proc/{pid}/stat").read_text()
    return raw[raw.rfind(")")+2:].split()[19]

def host_status(pid):
    return dict(line.split(":",1) for line in Path(f"/proc/{pid}/status").read_text().splitlines() if ":" in line)

def status_matches(actual, reported):
    keys = {"Uid","Gid","Groups","CapInh","CapPrm","CapEff","CapBnd","CapAmb","NoNewPrivs","Seccomp"}
    return keys <= set(actual) and keys <= set(reported) and all(actual[k].split()==reported[k].split() for k in keys)

def proc_limits(pid):
    lines = Path(f"/proc/{pid}/limits").read_text().splitlines()
    out = {}
    for key,(label,n) in PROC_LIMITS.items():
        hits=[line[len(label):].split() for line in lines if line.startswith(label+" ")]
        if len(hits)!=1:
            raise ValueError("missing/duplicate proc limit "+key)
        out[key] = [int(v) for v in hits[0][:2]]
    return out

def cgroup_readback(pid):
    raw = Path(f"/proc/{pid}/cgroup").read_text()
    entries=[line[3:] for line in raw.splitlines() if line.startswith("0::")]
    if len(entries)!=1 or not entries[0].startswith("/"):
        raise ValueError("unverified cgroup v2 membership")
    root=Path("/sys/fs/cgroup").resolve()
    path=(root/entries[0].lstrip("/")).resolve()
    if root not in path.parents:
        raise ValueError("invalid worker cgroup path")
    fields={name:(path/name).read_text().strip() for name in ("memory.max","memory.swap.max","pids.max","cpu.max")}
    quota,period=fields["cpu.max"].split()
    ok=(fields["memory.max"]==str(M) and fields["memory.swap.max"]=="0"
        and fields["pids.max"]=="16" and int(quota)==int(period)>0)
    return {"membership":raw,"fields":fields,"matches":ok}

def receipt_ok(before, result, exit_code, source_hash):
    return (exit_code=="0" and result["stable_observation"] is True
        and complete(before["checks"],WORKER_KEYS)
        and complete(result["checks"],WORKER_KEYS)
        and result["checks"] == result["after"]["checks"]
        and before["source_sha256"]==result["after"]["source_sha256"]==source_hash)

def main():
    global DEADLINE
    for signum in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(signum,signal_notice)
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
        report["workflow"] = {k:os.environ[k] for k in ("GITHUB_WORKFLOW_SHA","GITHUB_WORKFLOW_REF","GITHUB_ACTOR","GITHUB_RUN_ATTEMPT","RUNNER_OS","RUNNER_ARCH","RUNNER_ENVIRONMENT")}
        if report["workflow"]["GITHUB_WORKFLOW_SHA"] != revision or report["workflow"]["RUNNER_ENVIRONMENT"] != "github-hosted":
            raise RuntimeError("workflow revision or runner binding failed")
        report["host"] = {"kernel": os.uname().release, "machine": os.uname().machine, "image_os": os.environ.get("ImageOS"), "image_version": os.environ.get("ImageVersion"), "docker": cmd("docker", "version", "--format", "{{json .Server}}"), "namespaces": ns("self")}
        report["base"] = BASE
        report["source_sha256"] = {n: hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in ("Dockerfile", "probe.py", "host.py")}
        with tempfile.TemporaryDirectory(prefix="ri-host-screen-") as temp:
            for name in ("Dockerfile", "probe.py"):
                shutil.copyfile(HERE/name, Path(temp)/name)
            iid = str(Path(temp)/"image-id")
            cmd("docker", "pull", "--platform", "linux/amd64", BASE, timeout=180, provision=True)
            cmd("docker", "build", "--platform", "linux/amd64", "--no-cache", "--iidfile", iid, temp, timeout=300, provision=True)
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
            image_env = image_meta["Config"]["Env"]
            if not isinstance(image_env,list) or len(image_env)!=1 or not image_env[0].startswith("PATH="):
                raise RuntimeError("unexpected base image environment")
            cid = cmd("docker", "create", "--cgroupns=private", "--runtime=runc", *[x for k,v in ULIMITS.items() for x in ("--ulimit",f"{k}={v}:{v}")], "--network=none", "--ipc=none", "--user=65534:65534", "--cap-drop=ALL", "--security-opt=no-new-privileges=true", "--read-only", "--memory=512m", "--memory-swap=512m", "--cpus=1", "--pids-limit=16", "--restart=no", "--no-healthcheck", "--log-driver=local", "--log-opt=max-size=1m", "--log-opt=max-file=1", "--entrypoint=/usr/bin/env", image, "-i", "PATH=/usr/bin:/bin", "LC_ALL=C", "TZ=UTC", "/usr/bin/python3", "-I", "-S", "-B", "/probe.py")
            if not re.fullmatch(r"[0-9a-f]{64}", cid):
                raise RuntimeError("invalid container ID")
            report["container_id"] = cid
            conf = inspect(cid)
            report["checks"].update(config_checks(conf, image, image_env))
            report["config"] = {k: conf["HostConfig"].get(k) for k in ("NetworkMode", "PidMode", "IpcMode", "CapDrop", "SecurityOpt", "ReadonlyRootfs", "Memory", "MemorySwap", "NanoCpus", "PidsLimit", "RestartPolicy")}
            if not all(report["checks"].values()):
                raise RuntimeError("configuration screen rejected before start")
            # Independently read the probe from the created image-backed container.
            copied=Path(temp)/"image-probe.py"
            cmd("docker","cp",cid+":/probe.py",str(copied))
            report["checks"]["image_probe_binding"] = hashlib.sha256(copied.read_bytes()).hexdigest()==report["source_sha256"]["probe.py"]
            if not report["checks"]["image_probe_binding"]:
                raise RuntimeError("image probe bytes mismatch")
            start = time.monotonic()
            DEADLINE = start+45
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
                report["checks"]["config_recheck"] = complete(config_checks(running_config, image, image_env),CONFIG_KEYS)
                state = running_config["State"]
                report["live_pid"] = state["Pid"]
                pid = state["Pid"]
                started=process_start(pid)
                actual=host_status(pid)
                report["host_observed_status"]={k:actual.get(k) for k in before["status_fields"]}
                report["checks"]["host_status_binding"]=status_matches(actual,before["status_fields"])
                actual_limits=proc_limits(pid)
                report["host_observed_limits"]=actual_limits
                report["checks"]["host_limits_binding"]=actual_limits==before["limits"]=={k:[n,n] for k,(label,n) in PROC_LIMITS.items()}
                cgroup=cgroup_readback(pid)
                report["host_observed_cgroup"]=cgroup
                report["checks"]["host_cgroup_binding"]=cgroup["matches"]
                try:
                    live = ns(pid)
                    report["host_observed_worker_namespaces"] = live
                    report["checks"]["live_namespace_binding"] = state["Running"] and all(live[k] == before["namespaces"][k] for k in NAMESPACES) and all(live[k]!=report["host"]["namespaces"][k] for k in SEPARATE)
                except OSError as exc:
                    report["live_namespace_binding_error"] = str(exc)
                    report["checks"]["live_namespace_binding"] = None
                fresh=inspect(cid)["State"]
                report["checks"]["stable_process_binding"]=fresh["Running"] and fresh["Pid"]==pid and process_start(pid)==started
                report["host_process_starttime"]=started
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
                report["checks"]["worker_receipt"] = receipt_ok(before,result,exit_code,report["source_sha256"]["probe.py"])
            report["elapsed_worker_seconds"] = time.monotonic()-start
            report["checks"]["screen_deadline"] = report["elapsed_worker_seconds"] <= 45
    except Exception as exc:
        report["error"] = type(exc).__name__ + ": " + str(exc)[:4000]
    finally:
        if cid and re.fullmatch(r"[0-9a-f]{64}", cid):
            try:
                if "worker_log" not in report:
                    report["worker_log"] = cmd("docker", "logs", cid, cleanup=True)
            except Exception as exc:
                report["log_error"] = str(exc)[:1000]
            try:
                cmd("docker", "rm", "-f", cid, cleanup=True)
                # List must succeed; absence of the exact ID establishes cleanup.
                report["checks"]["container_removed"] = cid not in cmd("docker", "ps", "-aq", "--no-trunc", cleanup=True).splitlines()
            except Exception as exc:
                report["cleanup_error"] = str(exc)[:1000]
        report["provisioning_logs"]=COMMAND_LOGS
        report["interruption"]=INTERRUPTED
        if "error" not in report and INTERRUPTED is None and complete(report["checks"],HOST_KEYS):
            report["status"] = "LIMITED_SCREENING_PASS"
        raw=json.dumps(report,sort_keys=True,separators=(",",":"),ensure_ascii=True)
        digest=hashlib.sha256(raw.encode("ascii")).hexdigest()
        print("RI_HOST_SCREEN_RECEIPT " + raw,flush=True)
        print("RI_HOST_SCREEN_SHA256 "+digest,flush=True)
        summary=os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary,"a",encoding="utf-8") as stream:
                stream.write("## HOST-1 limited screen\n\nStatus: "+report["status"]+"\n\nReceipt SHA-256: `"+digest+"`\n\nFull canonical JSON in RI_HOST_SCREEN_RECEIPT log line. Not T2 qualification.\n")
    return 0 if report["status"] == "LIMITED_SCREENING_PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
