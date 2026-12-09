"""LAB-0 bounded runner. L1 source preparation, not authorization.

Launch this trusted file with the pinned CPython executable and -I -S -B.
Only the prepare phase is manifest-only; evaluate requires an externally
reviewed freeze and separate owner L2 authorization record.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import resource
import signal
import struct
import subprocess
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
MEMORY = 512 * 1024 * 1024
FILE_CAP = 512 * 1024 * 1024
SMALL_CAP = 2 * 1024 * 1024
WALL_SECONDS = 1800
FIXTURE = "research/L1_SCHEMA_FIXTURES.json"
NAMES = {"valid": "valid.jsonl", "invalid": "invalid.jsonl",
         "supplement": "supplement.jsonl"}
COUNTS = {"valid": (66045, 9314), "invalid": (42, 0), "supplement": (6, 0)}
EXPECTED_EVENTS = 424470
EXPECTED_COMPILATIONS = 9340
PIN_FIELDS = {"schema", "phase", "scope", "sources", "environment", "manifest_sha256",
              "protocol_sha256", "runtime_files"}

def require(test, reason):
    if not test:
        raise RuntimeError(reason)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True,
                       separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")

def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result
    def invalid(value):
        raise ValueError("nonstandard JSON number: " + value)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_constant=invalid)

def digest_token(value):
    return type(value) is str and len(value) == 64 and all(c in "0123456789abcdef" for c in value)

def bounded_file(path, cap=SMALL_CAP):
    with open(path, "rb") as stream:
        data = stream.read(cap+1)
    require(len(data) <= cap, "file byte cap: " + str(path))
    return data

def file_digest(path, cap=FILE_CAP):
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as stream:
        while True:
            data = stream.read(1024*1024)
            if not data:
                break
            size += len(data)
            require(size <= cap, "file cap: " + str(path))
            digest.update(data)
    return {"bytes": size, "sha256": digest.hexdigest()}

def sync_directory(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

def write_new(path, value):
    raw = canonical(value)
    with open(path, "xb") as stream:
        require(stream.write(raw) == len(raw), "short write")
        stream.flush()
        os.fsync(stream.fileno())
    sync_directory(path.parent)

def pinned_record(path, expected):
    require(digest_token(expected), "missing expected record digest")
    raw = bounded_file(path)
    require(sha(raw) == expected, "record digest mismatch")
    return strict_json(raw)

def environment():
    executable = Path(sys.executable).resolve()
    utility = Path("/usr/bin/unshare")
    f = sys.float_info
    return {
        "python": platform.python_implementation() + " " + platform.python_version(),
        "python_executable_sha256": file_digest(executable)["sha256"],
        "machine": platform.machine(), "system": platform.system(),
        "release": platform.release(),
        "unshare_sha256": file_digest(utility)["sha256"],
        "float": {"radix": f.radix, "mant_dig": f.mant_dig,
                  "max_exp": f.max_exp, "min_exp": f.min_exp, "rounds": f.rounds,
                  "double_format": float.__getformat__("double"),
                  "one_be_hex": struct.pack(">d", 1.0).hex()}
    }

def check_environment(expected):
    require(sys.platform == "linux" and platform.python_implementation() == "CPython",
            "runner requires frozen Linux CPython environment")
    require(sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site,
            "launch using -I -S -B")
    require(not any("-packages" in entry for entry in sys.path)
            and "sitecustomize" not in sys.modules and "usercustomize" not in sys.modules,
            "site initialization or package directory active")
    actual = environment()
    require(actual == expected, "environment identity mismatch")
    f = actual["float"]
    require((f["radix"], f["mant_dig"], f["max_exp"], f["min_exp"], f["rounds"]) ==
            (2, 53, 1024, -1021, 1) and f["double_format"] in
            ("IEEE, little-endian", "IEEE, big-endian") and f["one_be_hex"] == "3ff0000000000000",
            "binary64 environment mismatch")
    return actual

def loaded_files():
    """Record observed file-backed mappings and module files, not all prior loads."""
    paths = set()
    for line in Path("/proc/self/maps").read_text().splitlines():
        fields = line.split(None, 5)
        if len(fields) == 6 and fields[5].startswith("/"):
            require(not fields[5].endswith(" (deleted)"), "deleted mapped file")
            paths.add(str(Path(fields[5]).resolve()))
    for module in list(sys.modules.values()):
        spec = getattr(module, "__spec__", None)
        if spec is not None and spec.origin == "frozen":
            continue
        for attr in ("__file__", "__cached__"):
            value = getattr(module, attr, None)
            if value and Path(value).is_file():
                paths.add(str(Path(value).resolve()))
    return {p: file_digest(Path(p))["sha256"] for p in sorted(paths)}

def check_runtime_inventory(pin):
    observed = loaded_files()
    if pin["phase"] == "evaluate":
        approved = pin["runtime_files"]
        require(all(approved.get(path) == value for path, value in observed.items()),
                "unapproved observed runtime file")
    return observed

def check_launch(args):
    """Trusted-operator launch custody; not authentication of a malicious host."""
    out = args.out.resolve()
    require(out != ROOT and ROOT not in out.parents and out.is_dir(),
            "worker output path")
    require(Path.cwd().resolve() == out, "worker working directory")
    launch = strict_json(bounded_file(out / "launch.json"))
    argv = launch.get("argv") if type(launch) is dict else None
    require(type(argv) is list and argv[:3] == ["/usr/bin/unshare", "--net", "--"],
            "worker not launched by recorded supervisor command")
    require(list(sys.orig_argv) == argv[3:], "worker command differs from launch record")
    require(launch.get("phase") == args.phase and launch.get("pin_sha256") == args.pin_sha256
            and launch.get("authorization_sha256") == args.authority_sha256,
            "launch record identity")
    parent = launch.get("supervisor_pid")
    require(type(parent) is int and parent > 1 and parent == os.getppid(),
            "recorded supervisor is not live parent")
    require(os.readlink(f"/proc/{parent}/ns/net") == args.worker_parent_net,
            "parent namespace identity")
    require(os.getsid(0) == os.getpid() and os.getpgrp() == os.getpid(),
            "worker is not session leader")
    deadline = launch.get("deadline_monotonic_ns")
    require(type(deadline) is int, "launch deadline type")
    remaining = (deadline - time.monotonic_ns()) / 1_000_000_000
    require(0 < remaining <= WALL_SECONDS, "worker deadline missing or expired")
    # A hard real-time backstop independent of the supervisor. Default SIGALRM
    # termination cannot be caught by the evaluation's exception handler.
    signal.signal(signal.SIGALRM, signal.SIG_DFL)
    signal.setitimer(signal.ITIMER_REAL, remaining)

def check_sources(pins):
    require(type(pins) is dict, "source pins object")
    actual = {}
    for p in (ROOT / "lab0").rglob("*"):
        require(not p.is_symlink(), "symlink in source tree")
        if p.is_dir():
            require(p.name != "__pycache__", "bytecode cache in source tree")
        else:
            require(p.is_file() and p.suffix != ".pyc", "non-source entry")
            actual[p.relative_to(ROOT).as_posix()] = sha(bounded_file(p))
    fixture = ROOT / FIXTURE
    require(not fixture.is_symlink() and fixture.is_file(), "fixture path")
    actual[FIXTURE] = sha(bounded_file(fixture))
    require(actual == pins, "source inventory or exact bytes mismatch")
    return actual

def check_pin(path, expected, phase, protocol):
    pin = pinned_record(path, expected)
    require(type(pin) is dict and set(pin) == PIN_FIELDS, "pin fields")
    require(pin["schema"] == "ri-lab0-runner-pin-v1" and pin["phase"] == phase
            and pin["scope"] == "C0", "pin phase/scope")
    require(digest_token(pin["protocol_sha256"]) and
            sha(bounded_file(protocol)) == pin["protocol_sha256"], "protocol identity mismatch")
    check_sources(pin["sources"])
    check_environment(pin["environment"])
    if phase == "prepare":
        require(pin["manifest_sha256"] is None and pin["runtime_files"] is None,
                "prepare must not assert frozen manifest/runtime hashes")
    else:
        m = pin["manifest_sha256"]
        require(type(m) is dict and set(m) == set(NAMES) and
                all(digest_token(v) for v in m.values()), "missing frozen manifest hashes")
        files = pin["runtime_files"]
        require(type(files) is dict and bool(files) and all(
            type(p) is str and Path(p).is_absolute() and digest_token(v) for p, v in files.items()),
            "missing frozen runtime inventory")
        for p, expected_file in files.items():
            require(file_digest(Path(p))["sha256"] == expected_file, "runtime file drift: " + p)
    return pin

def check_authority(args):
    require(args.authority is not None and args.authority_sha256 is not None,
            "missing separate L2 authorization record")
    record = pinned_record(args.authority, args.authority_sha256)
    require(type(record) is dict and set(record) == {
        "schema", "gate", "scope", "pin_sha256", "owner_statement", "adjudicator", "attempt_registry"},
        "authorization fields")
    require(record["schema"] == "ri-lab0-authorization-v1" and record["gate"] == "L2"
            and record["scope"] == "LAB-0 C0 execution" and record["pin_sha256"] == args.pin_sha256
            and type(record["owner_statement"]) is str and bool(record["owner_statement"].strip())
            and type(record["adjudicator"]) is str and bool(record["adjudicator"].strip())
            and type(record["attempt_registry"]) is str and Path(record["attempt_registry"]).is_absolute(),
            "authorization does not bind frozen scope")
    # This is a custody check, not cryptographic authentication of the owner.
    # The authorized operator must verify the canonical decision before launch.
    return record

def consume_attempt(authority, args, out):
    """One launch attempt per authority digest in an operator-owned registry.
    
    No automatic retry. A new owner decision must bind a new authorization.
    The trusted operator must retain registry and all receipts; this is not
    protection against an operator deleting or forging records.
    """
    registry = Path(authority["attempt_registry"]).resolve()
    require(registry.is_dir() and registry != ROOT and ROOT not in registry.parents
            and registry != out and out not in registry.parents,
            "attempt registry must be persistent and outside source/run tree")
    marker = registry / (args.authority_sha256 + ".consumed.json")
    write_new(marker, {"authorization_sha256": args.authority_sha256,
                      "pin_sha256": args.pin_sha256, "output": str(out),
                      "supervisor_pid": os.getpid()})
    copy_frozen(marker, out / "attempt.json", file_digest(marker)["sha256"])

def cap_worker(parent_namespace):
    require(parent_namespace and os.readlink("/proc/self/ns/net") != parent_namespace,
            "network namespace not isolated")
    interfaces = [line.split(":", 1)[0].strip()
                  for line in Path("/proc/net/dev").read_text().splitlines()[2:] if ":" in line]
    require(set(interfaces) == {"lo"}, "non-loopback network interface present")
    for kind, limit in ((resource.RLIMIT_AS, MEMORY),
                        (resource.RLIMIT_CPU, WALL_SECONDS),
                        (resource.RLIMIT_FSIZE, FILE_CAP),
                        (resource.RLIMIT_CORE, 0)):
        resource.setrlimit(kind, (limit, limit))
        require(resource.getrlimit(kind) == (limit, limit), "resource cap not enforced")
    return {"address_space_bytes": MEMORY, "cpu_seconds": WALL_SECONDS,
            "per_file_bytes": FILE_CAP, "core_bytes": 0,
            "network_namespace": os.readlink("/proc/self/ns/net"), "interfaces": interfaces}

def copy_frozen(source, target, expected):
    digest = hashlib.sha256()
    count = 0
    with open(source, "rb") as inp, open(target, "xb") as out:
        while True:
            block = inp.read(1024*1024)
            if not block:
                break
            count += len(block)
            require(count <= FILE_CAP and out.write(block) == len(block), "manifest copy cap/write")
            digest.update(block)
        out.flush()
        os.fsync(out.fileno())
    require(digest.hexdigest() == expected and file_digest(target)["sha256"] == expected,
            "frozen manifest copy digest")
    os.chmod(target, 0o400)
    sync_directory(target.parent)

def manifest_rows(path, expected):
    # Read actual consumed bytes and recheck the entire file at iterator exhaustion.
    # The exact pinned stream must be consumed; early termination never qualifies.
    digest = hashlib.sha256()
    total = 0
    with open(path, "rb") as stream:
        while True:
            raw = stream.readline(SMALL_CAP+1)
            if not raw:
                break
            total += len(raw)
            require(total <= FILE_CAP and len(raw) <= SMALL_CAP and raw.endswith(b"\n"),
                    "manifest size or line cap")
            digest.update(raw)
            row = strict_json(raw)
            require(type(row) is dict and canonical(row) == raw, "manifest canonical row")
            yield row
    require(digest.hexdigest() == expected, "consumed manifest digest mismatch")

def verify_manifests(out, digests, raw_fixture, fixtures, harness, external, reference):
    from lab0 import manifest
    results = {}
    for name, rows in (
        ("valid", external.independently_read_valid_rows(raw_fixture, reference.validate_case)),
        ("invalid", external.independently_read_invalid_rows(raw_fixture, reference.validate_case)),
        ("supplement", harness.supplemental_invalid_rows())):
        path = out / NAMES[name]
        require(file_digest(path)["sha256"] == digests[name], "manifest digest mismatch")
        with open(path, "rb") as stream:
            if name == "supplement":
                # R04 contains a deliberately malformed Unicode string as
                # evaluator data; canonical local escaping is the recipe here.
                # Not an independent serializer check. Separate source review.
                encoder = manifest.canonical
            else:
                encoder = external.canonical_row
            results[name] = harness.check_materialized(
                stream, rows, encoder, *COUNTS[name], digests[name])
    return results

def materialize(out, fixtures, harness, manifest):
    results = {}
    for name, rows in (("valid", manifest.valid_rows(fixtures)),
                       ("invalid", manifest.invalid_rows(fixtures)),
                       ("supplement", harness.supplemental_invalid_rows())):
        path = out / NAMES[name]
        with open(path, "xb") as stream:
            receipt = manifest.write_rows(rows, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(path, 0o400)
        require(file_digest(path)["sha256"] == receipt["sha256"], "reopened manifest digest")
        results[name] = receipt["sha256"]
    sync_directory(out)
    return results

def worker(args, pin, caps):
    # No project import before verifying source and resource limits.
    # Keep the isolated stdlib search path ahead of the checkout.
    require("lab0" not in sys.modules, "preloaded project package")
    sys.path.append(str(ROOT))
    from lab0 import harness, ledger, manifest
    from lab0.external import manifest_interpretation as external, reference_a as reference
    __import__("tracemalloc")  # preload the declared measurement dependency in both phases
    require(reference.validate_case.__module__ == "lab0.external.reference_a", "validator module")
    for name, module in list(sys.modules.items()):
        if name == "lab0" or name.startswith("lab0."):
            filename = getattr(module, "__file__", None)
            if filename is not None:
                require(ROOT / "lab0" in Path(filename).resolve().parents, "project import origin")
    out = args.out
    inventory = check_runtime_inventory(pin)
    raw_fixture = bounded_file(ROOT / FIXTURE)
    require(sha(raw_fixture) == pin["sources"][FIXTURE], "fixture source drift")
    fixtures, subset = external.load_checked_fixture_rows(raw_fixture, reference.validate_case)
    # Local and separate strict fixture readings must agree on exact records.
    require(strict_json(raw_fixture) == fixtures, "fixture parser disagreement")
    if args.phase == "prepare":
        digests = materialize(out, fixtures, harness, manifest)
        verified = verify_manifests(out, digests, raw_fixture, fixtures, harness, external, reference)
        check_sources(pin["sources"])
        write_new(out / "worker-result.json", {
            "status": "MANIFEST_PREPARATION_COMPLETE", "phase": "prepare",
            "pin_sha256": args.pin_sha256, "caps": caps, "manifests": verified,
            "subset_sha256": subset["sha256"], "loaded_files_begin": inventory,
            "loaded_files_end": check_runtime_inventory(pin),
            "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
        return
    authority = check_authority(args)
    attempt_raw = bounded_file(out / "attempt.json")
    attempt = strict_json(attempt_raw)
    require(attempt == {"authorization_sha256": args.authority_sha256,
                        "pin_sha256": args.pin_sha256, "output": str(out.resolve()),
                        "supervisor_pid": os.getppid()}, "worker attempt binding")
    marker = Path(authority["attempt_registry"]).resolve() / (args.authority_sha256 + ".consumed.json")
    require(bounded_file(marker) == attempt_raw, "attempt registry drift")
    digests = pin["manifest_sha256"]
    for name in NAMES:
        copy_frozen(args.manifests / NAMES[name], out / NAMES[name], digests[name])
    verified = verify_manifests(out, digests, raw_fixture, fixtures, harness, external, reference)
    independent = harness.Independent(reference.infer, reference.validate_vector,
                                      reference.validate_transport)
    def rows(name):
        return manifest_rows(out / NAMES[name], digests[name])
    started = time.monotonic()
    with ledger.Ledger(out / "events.jsonl") as log:
        log.record({"kind": "begin", "key": "run", "pin_sha256": args.pin_sha256,
                    "authorization_sha256": args.authority_sha256, "attempt_sha256": sha(attempt_raw),
                    "manifests": verified,
                    "caps": caps, "environment": pin["environment"], "loaded_files": inventory,
                    "protocol_sha256": pin["protocol_sha256"]})
        try:
            results = {
                "valid": harness.evaluate_valid(rows("valid"), independent, log.record),
                "invalid": harness.evaluate_invalid(rows("invalid"), fixtures, independent, log.record),
                "supplement": harness.evaluate_invalid(rows("supplement"), fixtures, independent,
                                                       log.record, expected=6),
                "numeric": harness.evaluate_numeric(log.record),
                "structural": harness.evaluate_structural_controls(fixtures, independent, log.record),
                "wrong_transport": harness.evaluate_wrong_transport(fixtures, independent, log.record)}
            results["measurement"] = harness.measure_named(fixtures, independent, log.record,
                                      results["valid"]["measurement_program_sha256"])
            results["memory"] = harness.measure_memory_named(fixtures, independent, log.record,
                                      results["valid"]["measurement_program_sha256"])
            total_compilations = results["valid"]["valid_compilations"] + sum(
                results[k]["auxiliary_compilations"] for k in
                ("invalid", "supplement", "structural", "measurement", "memory"))
            require(total_compilations == EXPECTED_COMPILATIONS, "compilation count mismatch")
            results["total_compilations"] = total_compilations
            check_sources(pin["sources"])
            final_inventory = check_runtime_inventory(pin)
            log.record({"kind": "complete", "key": "run", "results": results,
                        "loaded_files": final_inventory})
        except BaseException as exc:
            log.record({"kind": "failure", "key": "run", "last_event": log.last_event,
                        "exception": type(exc).__name__, "reason": str(exc)[:8192],
                        "traceback": traceback.format_exc()[-32768:]})
            raise
    reconciliation = ledger.reconcile(out / "events.jsonl",
                    ledger.planned_events(rows("valid"), rows("invalid"), rows("supplement")))
    require(reconciliation["event_count"] == EXPECTED_EVENTS, "receipt event count mismatch")
    write_new(out / "worker-result.json", {
        "status": "EXECUTION_COMPLETE_NOT_ADJUDICATED", "phase": "evaluate",
        "pin_sha256": args.pin_sha256, "authorization_sha256": args.authority_sha256,
        "attempt_sha256": sha(attempt_raw), "caps": caps, "adjudicator": authority["adjudicator"], "results": results,
        "manifests": verified, "ledger": reconciliation,
        "loaded_files_begin": inventory, "loaded_files_end": final_inventory,
        "ledger_file": file_digest(out / "events.jsonl"),
        "evaluation_wall_seconds": time.monotonic()-started,
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})

def supervisor(args):
    start = time.monotonic()
    deadline_ns = time.monotonic_ns() + WALL_SECONDS * 1_000_000_000
    interruption = []
    def note_signal(number, frame):
        interruption.append(number)
    for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT):
        signal.signal(number, note_signal)
    out = args.out.resolve()
    require(out != ROOT and ROOT not in out.parents, "output must be outside source tree")
    out.mkdir(mode=0o700, parents=False, exist_ok=False)
    sync_directory(out.parent)
    status = "BLOCKED_OR_INCOMPLETE"
    reason = None
    exit_code = None
    timed_out = False
    try:
        pin = check_pin(args.pin, args.pin_sha256, args.phase, args.protocol)
        if args.phase == "evaluate":
            require(args.manifests is not None, "frozen manifests directory required")
            authority = check_authority(args)
        else:
            require(args.manifests is None and args.authority is None
                    and args.authority_sha256 is None, "prepare takes no L2 authority or manifests")
        # Archive the actual externally pinned records before launch; worker
        # consumes these copies rather than caller-mutable original paths.
        copy_frozen(args.pin, out / "pin.json", args.pin_sha256)
        copy_frozen(args.protocol, out / "protocol.md", pin["protocol_sha256"])
        if args.phase == "evaluate":
            copy_frozen(args.authority, out / "authorization.json", args.authority_sha256)
            require(not interruption, "supervisor interrupted before attempt")
            consume_attempt(authority, args, out)
        namespace = os.readlink("/proc/self/ns/net")
        argv = ["/usr/bin/unshare", "--net", "--", str(Path(sys.executable).resolve()),
                "-I", "-S", "-B", str(Path(__file__).resolve()), args.phase,
                "--pin", str(out / "pin.json"), "--pin-sha256", args.pin_sha256,
                "--protocol", str(out / "protocol.md"), "--out", str(out),
                "--worker-parent-net", namespace]
        if args.phase == "evaluate":
            argv += ["--manifests", str(args.manifests.resolve()),
                     "--authority", str(out / "authorization.json"),
                     "--authority-sha256", args.authority_sha256]
        write_new(out / "launch.json", {"argv": argv, "pin_sha256": args.pin_sha256,
                  "phase": args.phase, "wall_seconds": WALL_SECONDS,
                  "supervisor_pid": os.getpid(), "deadline_monotonic_ns": deadline_ns,
                  "protocol_sha256": pin["protocol_sha256"],
                  "authorization_sha256": args.authority_sha256})
        with open(out / "stdout.log", "xb") as stdout, open(out / "stderr.log", "xb") as stderr:
            try:
                remaining = WALL_SECONDS - (time.monotonic()-start)
                require(remaining > 0 and not interruption, "wall budget exhausted or interrupted before launch")
                process = subprocess.Popen(argv, stdout=stdout, stderr=stderr, stdin=subprocess.DEVNULL,
                           cwd=out, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C", "TZ": "UTC"},
                           start_new_session=True, close_fds=True)
                try:
                    while True:
                        if interruption:
                            raise InterruptedError("supervisor received signal " + str(interruption[0]))
                        remaining = (deadline_ns - time.monotonic_ns()) / 1_000_000_000
                        if remaining <= 0:
                            raise subprocess.TimeoutExpired(argv, WALL_SECONDS)
                        try:
                            exit_code = process.wait(timeout=min(0.25, remaining))
                            break
                        except subprocess.TimeoutExpired:
                            continue
                except BaseException as exc:
                    timed_out = isinstance(exc, subprocess.TimeoutExpired)
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    exit_code = process.wait()
                    raise
            finally:
                for stream in (stdout, stderr):
                    stream.flush()
                    os.fsync(stream.fileno())
        require(exit_code == 0 and not interruption, "worker nonzero exit or supervisor interrupted")
        result = strict_json(bounded_file(out / "worker-result.json"))
        expected_status = ("MANIFEST_PREPARATION_COMPLETE" if args.phase == "prepare"
                           else "EXECUTION_COMPLETE_NOT_ADJUDICATED")
        require(result["status"] == expected_status and result["phase"] == args.phase
                and result["pin_sha256"] == args.pin_sha256, "worker receipt identity")
        if args.phase == "evaluate":
            require(result["authorization_sha256"] == args.authority_sha256
                    and result["ledger_file"] == file_digest(out / "events.jsonl")
                    and result["attempt_sha256"] == sha(bounded_file(out / "attempt.json")),
                    "worker receipt/ledger/attempt binding")
            # Independent process, same reviewed reconciliation source, no inference.
            check_sources(pin["sources"])
            require("lab0" not in sys.modules, "preloaded supervisor project package")
            sys.path.append(str(ROOT))
            from lab0 import ledger
            def rows(name):
                return manifest_rows(out / NAMES[name], pin["manifest_sha256"][name])
            reconciled = ledger.reconcile(out / "events.jsonl",
                ledger.planned_events(rows("valid"), rows("invalid"), rows("supplement")))
            require(reconciled == result["ledger"] and reconciled["event_count"] == EXPECTED_EVENTS,
                    "supervisor reconciliation mismatch")
        for name in NAMES:
            observed = file_digest(out / NAMES[name])["sha256"]
            require(result["manifests"][name]["sha256"] == observed, "manifest output binding")
            if args.phase == "evaluate":
                require(observed == pin["manifest_sha256"][name], "frozen manifest drift")
        require(sha(bounded_file(out / "pin.json")) == args.pin_sha256 and
                sha(bounded_file(out / "protocol.md")) == pin["protocol_sha256"],
                "archived pin or protocol drift")
        if args.phase == "evaluate":
            require(sha(bounded_file(out / "authorization.json")) == args.authority_sha256,
                    "archived authority drift")
        check_sources(pin["sources"])
        require(time.monotonic()-start <= WALL_SECONDS and not interruption, "wall budget exceeded or interrupted")
        status = expected_status
    except BaseException as exc:
        reason = type(exc).__name__ + ": " + str(exc)[:8192]
    files = {}
    try:
        for p in sorted(out.iterdir()):
            require(p.is_file() and not p.is_symlink(), "unexpected receipt directory entry")
            files[p.name] = file_digest(p)
    except BaseException as exc:
        status = "BLOCKED_OR_INCOMPLETE"
        reason = (reason or "") + "; custody verification: " + type(exc).__name__ + ": " + str(exc)[:8192]
    elapsed = time.monotonic()-start
    if elapsed > WALL_SECONDS or interruption:
        status = "BLOCKED_OR_INCOMPLETE"
        reason = (reason or "") + "; wall budget exceeded or interrupted before terminal receipt"
    write_new(out / "supervisor-result.json", {
        "status": status, "phase": args.phase, "reason": reason, "exit_code": exit_code,
        "timed_out": timed_out or exit_code == -int(signal.SIGALRM),
        "elapsed_seconds_before_terminal_sync": elapsed,
        "pin_sha256": args.pin_sha256, "authorization_sha256": args.authority_sha256,
        "files": files})
    return 0 if status != "BLOCKED_OR_INCOMPLETE" else 1

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "evaluate"))
    parser.add_argument("--pin", type=Path, required=True)
    parser.add_argument("--pin-sha256", required=True)
    parser.add_argument("--protocol", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--manifests", type=Path)
    parser.add_argument("--authority", type=Path)
    parser.add_argument("--authority-sha256")
    parser.add_argument("--worker-parent-net", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker_parent_net is None:
        return supervisor(args)
    check_launch(args)
    caps = cap_worker(args.worker_parent_net)
    pin = check_pin(args.pin, args.pin_sha256, args.phase, args.protocol)
    worker(args, pin, caps)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
