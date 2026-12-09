The orphan count of 2 appears even in the `alarm` case, where the child exits by itself, so it's almost certainly a measurement artifact. I'll identify what is matching rather than assume.

One more exactness check on the two derived hashes. The ledger recomputes `case_sha256` and `input_sha256` itself, so the harness must compute them from identical byte constructions.

The hash constructions are byte-identical. For completeness, I'll look at the two remaining changed documents I haven't read so I don't overstate coverage.

# PR #42 reassessment: exact-diff review of the BL-1 to BL-4 repairs

## Verdict

- **BL-1 through BL-4 are adequately resolved** at the BUILD level. In several places the repairs are stronger than the patches I proposed.
- **M-1, M-2, M-4 and M-8 introduce no functional regression** that I could find by exact-diff reading and isolated checks. M-8 is cosmetic.
- **I found no remaining BUILD blocker.** I found four design hazards, none blocking, listed below. All four hand off to FREEZE.
- **I confirm the deferred items M-3, M-5, M-6 and M-7 as FREEZE-level.** I suggest adding four more FREEZE obligations.
- Nothing here is a scientific qualification claim, and I did not execute LAB-0 or any `lab0` module.

## What I checked, kept separate

I read the exact merged tree at `c73f1d2a` via a read-only tarball. The GitHub API was rate-limited, so I diffed the tarball against the `96f10cf5` tree I reviewed earlier. The disposition claims "exact repair commit `a575bd36…`" but I did not inspect that commit separately. I verified the content hashes it names, which matched, and the merged tree.

**Syntax-only and static**
- Parse under both 3.10 and 3.12 grammars is clean, and pyflakes reports 0 findings.
- Blob IDs for `runner.py`, `harness.py`, `ledger.py`, the external interpreter and the archived review all match the disposition.
- Only four source files changed. `reference_a`, `circuit`, `audit`, `transport`, `wire`, `worklist`, `controls`, `manifest` and the fixtures are byte-identical to before. The event schedule, counts and scientific logic are untouched.
- An AST cross-check shows that every field the new ledger bindings read is emitted by the harness.
- The ledger-recomputed `case_sha256` and `input_sha256` use byte-identical constructions to the harness.
- `receipt.vector_sha256` is the SHA of the raw vector bytes, as the ledger assumes.

**Isolated non-inference** (my own toy processes; no LAB-0 code)
- Launch premises under a real `unshare --net` exec: the recorded parent PID matches `os.getppid()`, `/proc/<ppid>/ns/net` is readable from the new namespace, the worker is a session leader, `sys.orig_argv` equals the recorded argv, and the working directory matches.
- The new supervisor structure (signal flag, 0.25 s polling wait, absolute deadline, process-group kill) cleans up under SIGTERM, SIGINT and deadline expiry. The first run showed 2 apparent orphans, but those were my own shell wrapper and `awk`. A clean re-run found no worker process.
- The worker's default-SIGALRM backstop exits with -14.
- A loaded-file inventory is stable across representative stdlib operations, including `tracemalloc`, surrogate JSON, hashing and `deepcopy`.

**Not done**
- I executed no `lab0` module, including patched ones. That means no generator comparison, no `validate_case` on mutants and no ledger replay.
- I ran nothing on Python 3.10.
- My toy tests ran as root in this sandbox, so they validate the premises and not the target host.
- I'm the same model family as the earlier reviewer, so I may share blind spots.

## BL-1 through BL-4

**BL-1, direct worker entry: resolved.**
- `check_launch` now requires `launch.json` to match `sys.orig_argv`, phase, pin and authorization hashes, and `os.getppid()`.
- It compares the parent's live `/proc/<pid>/ns/net` link with the passed argument, which also closes the vacuous namespace-string check I flagged.
- It requires session/group leadership, `cwd == out` outside the source tree, and an unexpired absolute deadline.
- This is stronger than my proposal, which had no live-parent or namespace binding.
- Residual: an operator can forge the record. The disposition discloses that.

**BL-2, orphaned worker and deadline: resolved.**
- The supervisor sets a flag on INT, TERM, HUP and QUIT, polls the child, and kills and reaps the process group on interruption or deadline.
- It checks the flag before the attempt, before launch, after the wait and at terminal write.
- The worker's `ITIMER_REAL` fires at the remaining absolute deadline, not an extra 1,800 s.
- Residual: SIGKILL of the supervisor still relies on the backstop, which is as stated.

**BL-3, interpreter pin: resolved.**
- `-I -S -B` is required, and `sitecustomize` and package paths are rejected.
- The checkout is appended after the stdlib, which fixes the shadowing risk I had left in place.
- Import origins and the validator module are checked, and `tracemalloc` is preloaded.
- The evaluate pin carries a nonempty absolute-path SHA-256 allowlist, and observed files at start and end must be a subset. It is validated twice, in the supervisor before launch and again in the worker.
- Residual: the inventory shows files that were loaded. It does not prove transient loads. The disposition says so.

**BL-4, dropped returned objects: resolved.**
- `_bytes`, `_ok`, `_members` and `_reject` now keep up to 2,048 characters of the returned object.
- I found no remaining `require(type(...) is bytes)` sites.

## M-1, M-2, M-4 and M-8: regression review

**M-1, ledger payload binding: no regression found.**
- Event order and count are unchanged.
- The binding covers case, compile input, seed vector and group hashes, compile-to-audit program identity, and answer and trace payload agreement.
- Field names and hash constructions match the harness (checks above).
- It is custody of valid-case payloads, not a second scientific checker, and the disposition says so.

**M-2, single attempt per authority: no functional regression.**
- The supervisor consumes an exclusive-create marker, synced with its directory, before `Popen`.
- The worker re-checks `attempt.json` against the registry marker, and the terminal receipt binds it through the file digest.
- Pure preflight failures such as pin, sources, authority or an unwritable registry occur before consumption and don't burn the attempt.
- Design hazard H-2: see below.

**M-4, supervisor reconciliation: no regression, with a cost caveat.**
- The supervisor re-runs `ledger.reconcile` after `check_sources` and requires the result to equal the worker's and the event count to equal 424,470.
- It is the same reviewed code in a separate process, which the disposition states.
- Its running time counts against the same wall budget (M-5, already deferred).

**M-8, export restriction: no regression, but cosmetic.**
- Only `__all__` changed. The helpers are still ordinary attributes.
- The `validate_case.__module__` assertion is the real addition and is adequate for a trusted operator.

## Remaining BUILD blockers

None. These are four non-blocking hazards.

- **H-1: a fatal end-of-run inventory check can discard a finished run.**
  - `check_runtime_inventory` runs before the `complete` event. An unapproved late-loaded file produces a `failure` event, and the run is BLOCKED after all 424k events exist.
  - My AST scan of function-level imports found only `tracemalloc` (preloaded), `wire.decode` and `hashlib`, which are already loaded, so I expect the allowlist to hold. I can't prove that without an evaluate-path run.
  - The evidence survives, but the attempt is burned.
- **H-2: attempt consumption comes before worker custody.** Any failure after consumption (`unshare` EPERM, cap setup, inventory mismatch, environment drift) burns the single authorization with no candidate code run. An optional alternative is to move consumption into the worker after the begin-inventory check, so it marks "evaluation began".
- **H-3: timeout classification.** A SIGALRM-killed worker records `exit_code=-14` with `timed_out=false`. It is interpretable but inconsistent. A one-line optional fix is `"timed_out": timed_out or exit_code == -int(signal.SIGALRM)` in the terminal write.
- **H-4: stale record body.** `L1_BUILD_RUNNER.md` still describes the old `-I -B` launch, pin fields and receipt in its body. The supersession pointer covers it, but FREEZE should regenerate one current record.

## FREEZE obligations

**Deferred by the disposition, correctly placed in FREEZE:** M-3 (independent invalid expansion), M-5 (unshare capability, hard host watchdog, disk, feasibility), M-6 (single-process scope, tracemalloc memory) and M-7 (pin builder, Python version, hash randomization).

**Four I would add:**
1. Build the evaluate allowlist from a prepare run on the exact host, user and limits. Review the evaluate-only import delta against H-1.
2. Probe `unshare --net`, rlimits and inventory with non-consuming runs before any authorization can be burned (H-2).
3. Add non-inference regression tests for the custody logic: launch binding, signals and deadline, attempt registry, inventory, and a fake-ledger reconcile. The repository has no tests today. My toy probes above are a starting list.
4. Fix and record the Python version, and rerun the earlier reviewer's dynamic regressions on it.

## Limits

This is an exact-diff static review plus isolated toy probes. No patched `lab0` code was executed, and no LAB-0 results or qualification are implied. A human second reviewer remains advisable.