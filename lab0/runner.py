"""LAB-0 bounded runner. L1 source preparation, not authorization.

Launch this trusted file with the pinned CPython executable and -I -B.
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
              "protocol_sha256"}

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
    require(sys.flags.isolated and sys.flags.dont_write_bytecode,
            "launch using -I -B")
    actual = environment()
    require(actual == expected, "environment identity mismatch")
    f = actual["float"]
    require((f["radix"], f["mant_dig"], f["max_exp"], f["min_exp"], f["rounds"]) ==
            (2, 53, 1024, -1021, 1) and f["double_format"] in
            ("IEEE, little-endian", "IEEE, big-endian") and f["one_be_hex"] == "3ff0000000000000",
            "binary64 environment mismatch")
    return actual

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
        require(pin["manifest_sha256"] is None, "prepare must not assert manifest hashes")
    else:
        m = pin["manifest_sha256"]
        require(type(m) is dict and set(m) == set(NAMES) and
                all(digest_token(v) for v in m.values()), "missing frozen manifest hashes")
    return pin

def check_authority(args):
    require(args.authority is not None and args.authority_sha256 is not None,
            "missing separate L2 authorization record")
    record = pinned_record(args.authority, args.authority_sha256)
    require(type(record) is dict and set(record) == {
        "schema", "gate", "scope", "pin_sha256", "owner_statement", "adjudicator"},
        "authorization fields")
    require(record["schema"] == "ri-lab0-authorization-v1" and record["gate"] == "L2"
            and record["scope"] == "LAB-0 C0 execution" and record["pin_sha256"] == args.pin_sha256
            and type(record["owner_statement"]) is str and bool(record["owner_statement"].strip())
            and type(record["adjudicator"]) is str and bool(record["adjudicator"].strip()),
            "authorization does not bind frozen scope")
    # This is a custody check, not cryptographic authentication of the owner.
    # The authorized operator must verify the canonical decision before launch.
    return record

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
    sys.path.insert(0, str(ROOT))
    from lab0 import harness, ledger, manifest
    from lab0.external import manifest_interpretation as external, reference_a as reference
    out = args.out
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
            "subset_sha256": subset["sha256"],
            "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
        return
    authority = check_authority(args)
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
                    "authorization_sha256": args.authority_sha256, "manifests": verified,
                    "caps": caps, "environment": pin["environment"],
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
            log.record({"kind": "complete", "key": "run", "results": results})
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
        "caps": caps, "adjudicator": authority["adjudicator"], "results": results,
        "manifests": verified, "ledger": reconciliation,
        "ledger_file": file_digest(out / "events.jsonl"),
        "evaluation_wall_seconds": time.monotonic()-started,
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})

def supervisor(args):
    start = time.monotonic()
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
            check_authority(args)
        else:
            require(args.manifests is None and args.authority is None
                    and args.authority_sha256 is None, "prepare takes no L2 authority or manifests")
        # Archive the actual externally pinned records before launch; worker
        # consumes these copies rather than caller-mutable original paths.
        copy_frozen(args.pin, out / "pin.json", args.pin_sha256)
        copy_frozen(args.protocol, out / "protocol.md", pin["protocol_sha256"])
        if args.phase == "evaluate":
            copy_frozen(args.authority, out / "authorization.json", args.authority_sha256)
        namespace = os.readlink("/proc/self/ns/net")
        argv = ["/usr/bin/unshare", "--net", "--", str(Path(sys.executable).resolve()),
                "-I", "-B", str(Path(__file__).resolve()), args.phase,
                "--pin", str(out / "pin.json"), "--pin-sha256", args.pin_sha256,
                "--protocol", str(out / "protocol.md"), "--out", str(out),
                "--worker-parent-net", namespace]
        if args.phase == "evaluate":
            argv += ["--manifests", str(args.manifests.resolve()),
                     "--authority", str(out / "authorization.json"),
                     "--authority-sha256", args.authority_sha256]
        write_new(out / "launch.json", {"argv": argv, "pin_sha256": args.pin_sha256,
                  "phase": args.phase, "wall_seconds": WALL_SECONDS,
                  "protocol_sha256": pin["protocol_sha256"],
                  "authorization_sha256": args.authority_sha256})
        with open(out / "stdout.log", "xb") as stdout, open(out / "stderr.log", "xb") as stderr:
            try:
                remaining = WALL_SECONDS - (time.monotonic()-start)
                require(remaining > 0, "wall budget exhausted before launch")
                process = subprocess.Popen(argv, stdout=stdout, stderr=stderr, stdin=subprocess.DEVNULL,
                           cwd=out, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C", "TZ": "UTC"},
                           start_new_session=True, close_fds=True)
                try:
                    exit_code = process.wait(timeout=remaining)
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
        require(exit_code == 0, "worker nonzero exit")
        result = strict_json(bounded_file(out / "worker-result.json"))
        expected_status = ("MANIFEST_PREPARATION_COMPLETE" if args.phase == "prepare"
                           else "EXECUTION_COMPLETE_NOT_ADJUDICATED")
        require(result["status"] == expected_status and result["phase"] == args.phase
                and result["pin_sha256"] == args.pin_sha256, "worker receipt identity")
        if args.phase == "evaluate":
            require(result["authorization_sha256"] == args.authority_sha256
                    and result["ledger_file"] == file_digest(out / "events.jsonl"),
                    "worker receipt/ledger binding")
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
        require(time.monotonic()-start <= WALL_SECONDS, "wall budget exceeded")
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
    if elapsed > WALL_SECONDS:
        status = "BLOCKED_OR_INCOMPLETE"
        reason = (reason or "") + "; wall budget exceeded before terminal receipt"
    write_new(out / "supervisor-result.json", {
        "status": status, "phase": args.phase, "reason": reason, "exit_code": exit_code,
        "timed_out": timed_out, "elapsed_seconds_before_terminal_sync": elapsed,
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
    caps = cap_worker(args.worker_parent_net)
    pin = check_pin(args.pin, args.pin_sha256, args.phase, args.protocol)
    worker(args, pin, caps)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
