I'll start by fetching the checkpoint tree.

Web fetch is blocked for GitHub, but the sandbox allows read-only access to github.com. I'll try fetching the checkpoint source that way, for reading only and without executing anything.

The download worked. I'll extract it for read-only inspection and list the files.

The source is local and read-only. As instructed, I'll begin with the two named documents.

Now the implementations. I'll start with `runner.py`, with line numbers so I can cite them.

Next is `ledger.py`, then the harness.

Now `harness.py`, the largest and most important file.

Now `manifest.py`, `wire.py`, `circuit.py`, `audit.py`, `controls.py`, `transport.py`, `worklist.py` and `reference.py`.

Now the external modules. I'll diff the repaired versions against the preserved originals to see exactly what changed.

The reference diff is small. I'll check for any remaining unhashable-value crash sites (set/dict membership on untrusted values) that the two-line guard might not cover.

I'll check the fixture's static structure with my own throwaway script, which reads only the JSON and imports no LAB-0 code. Then I'll derive the schedule independently.

The fixture hash and counts match. Now I'll check the claims the controls depend on: C03a's edge distinctness and the preconditions for the C07a/C07b mutants.

The schedule derivation matches the runner's constants exactly. To judge whether B1/B2 are resolved, I need the exact original findings from the preserved Claude review.

Syntax and static lint are clean. Now I'll look at the invalid-row definitions that drive the resource-sensitive paths (the repeat-bytes row and the vector rows).

Now I'll check the B1/B2 entry-path reachability statically. I'll build a cross-module reference map of every use of the external module's public surface (grep/AST only).

The documents pin exact Git blob IDs for the sources. I'll compute the actual blob IDs at this commit and compare them with those claims.

The leftover count of 2 may just be `pgrep` matching my own shell wrapper's command line. I'll verify that rather than assume.

The orphan is confirmed: the original structure leaves a worker with parent PID 1 in its own session. I'll print the finalized patches so I can include them verbatim.

# L1-BUILD final checkpoint `96f10cf5`: independent adversarial review

## Verdict

- **B1 is resolved** on the production path.
- **B2 is resolved** on the production path, with one hardening caveat.
- **The scheduled counts are exact.** I derived them independently and they match the runner's constants.
- **L1-FREEZE: not yet.** I found four blocking defects. All are small, and none touches the schedule or the scientific logic. Patches are inline below.
- After patching, re-pinning and re-reviewing the patch diff, the checkpoint is suitable to enter FREEZE's non-inference checks.
- This is not a scientific qualification claim, and nothing was executed.

## What I did, kept separate

GitHub blocked my page fetch. I read the exact SHA through a read-only tarball instead and never modified the repository.

**Syntax-only and static**
- I ran `ast.parse` on all 14 `lab0/` files at both 3.10 and 3.12 grammar levels. All parse.
- pyflakes reports 0 findings.
- For the patches, I ran `patch --dry-run` against pristine copies of the three blobs. The patched copies parse under 3.10 and 3.12 and pass pyflakes. The patches were never executed.

**Non-inference** (my own code; no `lab0` module imported or run)
- I recomputed the Git blob IDs. All six documented blobs match the files at this commit.
- I recomputed the fixture SHA-256. It matches the gate constant `81ae7c0e…`.
- I recomputed the 67-row subset digest `63d6fec9…` and it matches. This corroborates row shape only, because my serializer is also `json.dumps`.
- I built a static call graph of the external entry points.
- I ran toy-process tests of signal, session, `sys.orig_argv` and `-S` behaviour.

**Not done**
- I did not import or execute any LAB-0 module. That means I did not compare generator bytes, test serializer equivalence, run `validate_case` on mutants, or probe `unshare` or rlimits. I also ran nothing on Python 3.10.
- Where I cite dynamic results, they come from the prior reviewer's report.
- I'm the same model family as that reviewer, so correlated blind spots are possible. A human second reviewer is still warranted.

## B1 and B2

**B1 (strict reader not on the gate's path): resolved.**
- The only production routes are `runner.py:277`, `236` and `237`.
- All three reach `load_checked_fixture_rows`. That function caps the raw bytes, checks the internal SHA-256, applies the strict duplicate-key reader, and checks the closed vocabulary. The parsed-dict gate is private.
- The runner also cross-checks with its own strict reader at `runner.py:279`.
- Caveat: `named_row`, `invalid_row`, `exhaustive_row` and `interpret_fixture_document` remain in `__all__`. Nothing in production calls them directly.

**B2 (named-case validation omitted): resolved.**
- `validate_case` calls `_load_case`, the same parse, graph, admission and seed path as `infer`, and never `_least_closed`.
- The gate requires exactly `{"status":"ok"}` for all 25 named cases.
- By static reading, `_check_vertex` and `_validate_seeds` reject the prior review's C03a counterexamples. I did not execute them.
- Caveat: the gate only checks `callable()`. The runner passes the right function, but see M-8.

## Independently derived schedule

- **Exhaustive rows by n:** n=0 gives 4, n=1 gives 32, n=2 gives 8,192 (256 masks × 2 perms × 4 × 4 seeds), and n=3 gives 57,792 (301 masks × 6 × 4 × 8). The total is **66,020**.
- **Exhaustive compile groups:** 4 + 16 + 2,048 + 7,224 = **9,292**.
- **Named rows:** 25 rows in 22 groups. C04, C05 and C08 each pair two rows. The one named transport is C14 from C07a.
- **Valid totals:** **66,045 rows**, **9,314 compile labels**, and **66,021 transport observations**.
- **Invalid rows:** 42 original plus 6 supplemental. Ten originals plus R05 are `vector_raw`, so there are **11 auxiliary compiles**.
- **Compiler calls:** 9,314 + 11 + 3 + 9 + 3 = **9,340**. The runner's own sum by result key also gives 9,340.
- **Events:** 330,225 (valid rows) + 66,021 (transport) + 27,942 (compile) + 192 (invalid) + 11 (auxiliary compile) + 24 (numeric) + 6 (control compile) + 8 (structural) + 3 (wrong transport) + 27 (timing) + 9 (memory) + 2 (boundary) = **424,470**.
- **Event order:** I re-derived the event grammar from `harness.py`'s control flow. It matches `ledger.planned_events` event by event.
- **Control soundness:** C03a's edges are a→b, b→c and c→d, so swapping e0 and e1 is not an automorphism. The wrong-map control is sound. The C07a, C07b and C03a mutant preconditions hold in the fixture.
- **Ledger size:** my rough, unmeasured static estimate is about 0.2 GB against the 512 MiB cap, with a margin of roughly 2×.

## Assessment by requested dimension

- **Manifest binding: sound.**
  - Evaluation re-copies the manifests exclusively.
  - It re-verifies them against separately generated rows.
  - It hashes the actual consumed stream.
  - It feeds the same bytes to the schedule derivation.
- **Independence: adequate, with disclosed limits.**
  - External A has its own parser, and the 66k exhaustive rows get a four-way comparison.
  - B, local A and C share `wire.py`, as disclosed.
  - The supplemental encoder check is a tautology, as disclosed.
  - Invalid-input expansion is single-sourced (M-3).
- **Program identity: good per row, incomplete at interpreter level.**
  - Every row ties program, audit and receipt together through `check_trace`.
  - Measurement and memory recompiles must match the audited group digest.
  - The interpreter environment is not fully pinned (BL-3).
- **Receipt completeness: structural, not semantic.** The kind/key order is exact, but payloads aren't bound to the manifest (M-1).
- **Resource enforcement: caps are set and verified, but the wall-clock claim is contradicted (BL-1, BL-2).**
- **Authorization boundaries: pin and authority checks hold.** Two gaps remain: a supervisor bypass (BL-1) and no single-use semantics (M-2).
- **Failure accounting: sink and ordering are good.** Two observations are dropped on failure paths (BL-4).

## Blocking defects

### BL-1. The private worker is reachable from the public CLI

The documentation says the private worker is never launched directly. But `--worker-parent-net` is a plain argparse flag, hidden only from help.

- The namespace check passes for any junk string. In a no-network container, the `/proc/net/dev` interface check passes too.
- A direct run loses the wall deadline, the process-group kill, the outside-tree output check, `unshare` and the supervisor terminal receipt.
- Pin and authority checks still apply.

**Patch:** the worker must match the supervisor's recorded launch. It also requires being a session leader (see the `check_launch` hunk below).

### BL-2. SIGTERM and SIGHUP orphan the worker

The documentation says the supervisor "kills worker process group on timeout/interruption". Only `BaseException` is handled, which covers SIGINT.

- I reproduced the defect with a toy that mirrors the supervisor structure: a SIGTERM killed the supervisor with status 143 and left an orphan with PPID 1.
- With handlers in the patched pattern, the same toy left no orphan.
- `RLIMIT_CPU` equals the wall budget, so it never fires first.

**Patch:** add signal-to-exception handlers in the supervisor, plus a worker-side `ITIMER_REAL` backstop. I tested the toy only.

### BL-3. `-I -B` does not isolate the interpreter, and the pin doesn't cover what runs

On this Ubuntu 24.04 / CPython 3.12.3 box (the version the prior reviewer used), `python3 -I -B` still:
- imports `/etc/python3.12/sitecustomize.py`, and
- keeps `/usr/local/lib/python3.12/dist-packages` and `/usr/lib/python3/dist-packages` on `sys.path`.

On top of that:
- The environment pin covers only the executable digest, the version, the kernel, `unshare` and float descriptors.
- Stdlib `.py` files, stdlib `.pyc` files and shared libraries are unpinned.
- Debian and Ubuntu package the stdlib separately from the binary.
- `sys.path.insert(0, ROOT)` lets a stray repo-root file shadow a stdlib module.

**Patch:**
- Launch with `-I -S -B`, which I verified removes the system site directories and `sitecustomize` while stdlib imports still work.
- Assert both in `check_environment`.
- Record a `loaded_files()` hash inventory in the `begin` event and in the prepare result.
- Pin that inventory in the evaluate pin at FREEZE. I left enforcement there because the pin schema is a FREEZE artifact.

### BL-4. Failure evidence drops returned rejection observations

The runner document says observations are retained before acceptance comparisons. Several paths violate that:
- A compile rejection of a valid graph raises only "compile rejected valid graph".
- `_ok` discards the rejection response from `check_trace`, transport and vector validation.
- The measurement, memory and control encode rejections do the same.

The protocol requires preserving the original trace on failure.

**Patch:** keep a bounded rendering of the rejected object in the failure text.

### Runner patch (BL-1, BL-2, BL-3)

```diff
--- a/lab0/runner.py
+++ b/lab0/runner.py
@@ -1,6 +1,6 @@
-Launch this trusted file with the pinned CPython executable and -I -B.
+Launch this trusted file with the pinned CPython executable and -I -S -B.
@@ -116,8 +116,11 @@
 def check_environment(expected):
     require(sys.platform == "linux" and platform.python_implementation() == "CPython",
             "runner requires frozen Linux CPython environment")
-    require(sys.flags.isolated and sys.flags.dont_write_bytecode,
-            "launch using -I -B")
+    require(sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site,
+            "launch using -I -S -B")
+    require(not any("-packages" in entry for entry in sys.path)
+            and "sitecustomize" not in sys.modules and "usercustomize" not in sys.modules,
+            "site code or site-package directory is active")
     actual = environment()
@@ -127,6 +130,42 @@
     return actual
 
+def loaded_files():
+    """SHA-256 of every file-backed mapping and loaded module file (record only)."""
+    paths = set()
+    for line in Path("/proc/self/maps").read_text().splitlines():
+        fields = line.split(None, 5)
+        if len(fields) == 6 and fields[5].startswith("/"):
+            require(not fields[5].endswith(" (deleted)"), "deleted mapped file")
+            paths.add(fields[5])
+    for module in list(sys.modules.values()):
+        spec = getattr(module, "__spec__", None)
+        if spec is not None and spec.origin == "frozen":
+            continue
+        for attr in ("__file__", "__cached__"):
+            value = getattr(module, attr, None)
+            if value and Path(value).is_file():
+                paths.add(str(Path(value).resolve()))
+    return {p: file_digest(Path(p))["sha256"] for p in sorted(paths)}
+
+def check_launch(args):
+    """The private worker runs only under the supervisor's recorded launch."""
+    launch = strict_json(bounded_file(args.out / "launch.json"))
+    argv = launch.get("argv") if type(launch) is dict else None
+    require(type(argv) is list and argv[:3] == ["/usr/bin/unshare", "--net", "--"],
+            "worker not launched by supervisor")
+    require(list(sys.orig_argv) == argv[3:], "worker command differs from launch record")
+    require(launch.get("phase") == args.phase and launch.get("pin_sha256") == args.pin_sha256,
+            "launch record identity")
+    require(os.getsid(0) == os.getpid() and os.getpgrp() == os.getpid(),
+            "worker is not a supervisor-created session leader")
+
+def _interrupted(signum, frame):
+    raise KeyboardInterrupt("supervisor received signal " + str(signum))
+
+def _deadline(signum, frame):
+    raise TimeoutError("worker wall-clock backstop")
+
 def check_sources(pins):
@@ -272,6 +311,7 @@
     out = args.out
+    inventory = loaded_files()
     raw_fixture = bounded_file(ROOT / FIXTURE)
@@ -284,7 +324,7 @@
-            "subset_sha256": subset["sha256"],
+            "subset_sha256": subset["sha256"], "loaded_files": inventory,
@@ -301,6 +341,7 @@
                     "caps": caps, "environment": pin["environment"],
+                    "loaded_files": inventory,
                     "protocol_sha256": pin["protocol_sha256"]})
@@ -341,6 +382,8 @@
 def supervisor(args):
     start = time.monotonic()
+    for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT):
+        signal.signal(number, _interrupted)
@@ -365,7 +408,7 @@
-                "-I", "-B", str(Path(__file__).resolve()), args.phase,
+                "-I", "-S", "-B", str(Path(__file__).resolve()), args.phase,
@@ -457,7 +500,10 @@
     if args.worker_parent_net is None:
         return supervisor(args)
+    check_launch(args)
     caps = cap_worker(args.worker_parent_net)
+    signal.signal(signal.SIGALRM, _deadline)
+    signal.setitimer(signal.ITIMER_REAL, WALL_SECONDS)
     pin = check_pin(args.pin, args.pin_sha256, args.phase, args.protocol)
```

The hunks above are condensed from the dry-run-verified diff.

The patch cannot stop an operator who deliberately forges `launch.json`. Custody here is not adversarial.

The worker backstop fires after the supervisor's own deadline. It matters only if the supervisor is SIGKILLed.

### Harness patch (BL-4)

Add this before `_ok` and replace the existing `_ok`:

```diff
+def _detail(value):
+    """Bounded JSON-safe rendering of a rejected observation for failure text."""
+    try:
+        text = json.dumps(value, ensure_ascii=True, sort_keys=True, default=repr)
+    except Exception:
+        text = repr(value)
+    return text[:2048]
+
+def _bytes(value, message):
+    if type(value) is not bytes:
+        raise EvaluationFailure(message + ": " + _detail(value))
+
 def _ok(response):
-    require(type(response) is dict and response == {"status": "ok"},
-            "invalid success response")
+    if not (type(response) is dict and response == {"status": "ok"}):
+        raise EvaluationFailure("invalid success response: " + _detail(response))
```

Then replace `require(type(X) is bytes, "msg")` with `_bytes(X, "msg")` at these original lines:
- 94, 133, 321, 412, 417, 471 and 475.

The check stays lazy, so the success path pays nothing.

## Required before FREEZE, or explicitly accepted in the record

**M-1. Ledger payloads aren't bound to manifest rows.**

`reconcile` checks only kind and key. The patch below binds the case hash, the compile input hash and the compile key from manifest rows. It also requires `circuit_observed.program_sha256` and `valid.program_sha256` to equal the group's compiled program digest. It adds no events, so the counts are unchanged.

```diff
--- a/lab0/ledger.py
+++ b/lab0/ledger.py
@@ -122,16 +122,18 @@
         key = row["key"]
-        yield "start_valid", key
+        case_sha = digest(canonical(row["case"]))
+        yield "start_valid", key, {"case_sha256": case_sha}
         if row["compile_key"] != group:
             group = row["compile_key"]
+            compile_sha = digest(canonical({k: row["case"][k] for k in ("graph", "admission")}))
             for kind in ("start_compile", "compile_artifact", "compile"):
-                yield kind, group
+                yield kind, group, {"input_sha256": compile_sha}
@@
-        yield "valid", key
+        yield "valid", key, {"case_sha256": case_sha, "compile_key": row["compile_key"]}
@@ -173,10 +175,18 @@
     final = ZERO
+    program = None
     for item, expected in zip_longest(events(path), schedule, fillvalue=absent):
         require(item is not absent and expected is not absent, "ledger incomplete or extra events")
         event = item["event"]
-        require((event["kind"], event["key"]) == expected, "ledger event schedule mismatch")
+        require((event["kind"], event["key"]) == tuple(expected[:2]), "ledger event schedule mismatch")
+        for field, value in (expected[2] if len(expected) == 3 else {}).items():
+            require(event.get(field) == value, "ledger payload not bound to manifest: " + field)
+        if event["kind"] == "compile":
+            program = digest(event["program"].encode("ascii"))
+            require(event["audit"]["program_sha256"] == program, "audit program identity drift")
+        elif event["kind"] in ("circuit_observed", "valid"):
+            require(event.get("program_sha256") == program, "program identity drift")
```

**M-2. Authorization and failure policy.**

- The authorization record has no single-use semantics, and nothing counts attempts. A failing run could be discarded and rerun.
- The protocol says to record "all failures", but the harness stops at the first one.
- The supervisor reports `BLOCKED_OR_INCOMPLETE` for both a candidate disagreement and an infrastructure fault.
- One option is an exclusive-create `<authority>.consumed` marker before launch. FREEZE needs an explicit retry rule either way.

**M-3. Invalid-input expansion is single-sourced.**

`manifest.expand_invalid` is the only expander, and the external module ships definitions unexpanded. The prior independent expansion was non-blind. At FREEZE, run an independent re-expansion and compare it to the `invalid_inputs.input_sha256` maps.

**M-4. The supervisor trusts the worker's own reconcile.**

Add a supervisor-side or separate verifier. It is cheap.

**M-5. Feasibility is unproven.**

Unproven: `unshare --net` privilege (it needs CAP_SYS_ADMIN or a permitted user namespace), the 1,800 s budget, and whether `RLIMIT_AS` at 512 MiB is workable. `RLIMIT_FSIZE` is per file only, so aggregate disk is uncapped. These are non-inference probes for FREEZE.

**M-6. Protocol-conformance choices to freeze explicitly.**

- Memory is measured with `tracemalloc`, not per-process RSS.
- A, B and C run in one worker process.
- Fail-fast replaces "all failures".

**M-7. Pin tooling and versions.**

- There is no pin builder.
- The pin must choose between 3.10.22 and 3.12.3, and the prior reviewer's regressions must be rerun on that version.
- Hash randomization isn't pinned under `-I`. I found no order dependence by inspection.

**M-8. Gate hygiene.**

- Assert `reference.validate_case.__module__ == "lab0.external.reference_a"` in the runner.
- Remove the builder helpers from `__all__`.

## Residual limits

- Every patch was applied to scratch copies only, checked for syntax, and never executed. Changing three blobs means re-pinning and an exact-diff re-review before FREEZE.
- I did not verify serializer equivalence, generator byte equality, or external-reference behaviour on mutants. I relied on the prior reviewer's reports for those.
- No LAB-0 run, no inference, and no scientific GREEN are implied.