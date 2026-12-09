# Independent adversarial review: L1-BUILD external recovery derivatives

## Verdict

I found no blocking defect in `reference_a.py`. IA-01 is resolved correctly and without regression. The least-closure algorithm and parser are unchanged.

The IA-03 repair (`manifest_interpretation.py`) has two blocking defects against its own stated disposition. The fixture gate is not fail-closed on its normal entry path, and it does not detect schema-invalid named cases. Both have small patches, tested below.

The independence claim holds for the reference algorithm and parser. It does not hold for serialization.

I did not execute LAB-0, modify the repository, or claim scientific qualification.

## 1. What was reviewed, and how

**Revision:** `72015b308f65033444ced4ae1879e911f19de3c9`, checked out from a read-only clone. `git status` was clean at the end. The only artifact I created in the clone was a `__pycache__` from one `py_compile` call, which I deleted.

**Files read:**

| File | Git blob |
|---|---|
| `research/L1_BUILD_EXTERNAL_RECOVERY.md` | not recorded |
| `research/L1_SCHEMA.md` (rev 0.3) | not recorded |
| `research/L1_SCHEMA_MANIFEST.md` (rev 0.2) | not recorded |
| `research/L1_SCHEMA_FIXTURES.json` | not recorded |
| `research/L1_BUILD_INDEPENDENT_INTAKE.md` | not recorded |
| `research/reviews/L1_BUILD_GROK_ORIGINAL/{reference_a.py, manifest_interpretation.py, PROVENANCE.md, LICENSE_AND_FOLLOWUP.md}` | `57f3cbb9…`, `98827de7…`, `287f0c66…`; the license record's blob is not recorded |
| `lab0/external/reference_a.py` | `97e92132…` |
| `lab0/external/manifest_interpretation.py` | `9e9c9b9d…` |
| `lab0/external/NOTICE.md` | not recorded |
| `lab0/harness.py`, `lab0/controls.py`, `lab0/wire.py`, `lab0/manifest.py` | not recorded |

**Not read:** the B and C implementations (`worklist.py`, `circuit.py`, `audit.py`), `lab0/transport.py`, and `lab0/reference.py`.

**Verified:**
- Both derivative blobs and SHA-256 values match the recovery record. The three originals have identical blobs at `d4a0a2d` and at HEAD.
- The fixture file and `L1_SCHEMA_MANIFEST.md` are byte-identical to the versions the external author read (pin `f2d9788`).

**Methods:**
- Line-level `diff -u` of originals against derivatives.
- Dynamic probes of the two external modules, copied to a scratch directory outside the repo, so no `lab0/` code was imported.
- Differential testing against code I wrote from the spec text.
- Fuzzing and mutation sweeps.

## 2. Findings by question

### Q1. IA-01 and IA-03 repairs

**IA-01 is resolved, with no regressions.**
- The `reference_a.py` diff is exactly 4 header lines plus 2 guard lines, `type(kind) is not str or …`, at `_check_vertex` and `_check_edge_shape`.
- The intake's counterexamples reproduce on the original and are fixed. Setting `graph.vertices[0].kind = []`, `graph.edges[0].kind = {}`, or `admission.rules[0].kind = []` raises `TypeError` in the original. The repair returns `graph`, `graph` and `admission` respectively.
- I replaced every leaf and container of all 25 named cases with 28 type-confusing values (45,836 probes). The original had 882 distinct crash sites, all `TypeError`. Every one is a `kind` field: 413 vertex, 245 edge, 224 admission rule. The repair had 0 crashes.
- On the 44,954 probes where the original did not crash, repair output was identical in every case.
- All 25 named valid rows give identical output in both versions.

**IA-03 is only partly resolved.**
- Duplicate-ID detection works. The original reported 0 findings for a duplicate invalid ID and for an invalid ID that collides with a named ID. The repair reports 1 finding in each case.
- The serializer replacement is byte-compatible with the original encoder (details under Q4).
- The fail-closed and strict-reader parts have defects B1 and B2 below.

### Q2. Are the algorithm and parser substantively unchanged?

- **`reference_a.py`:** yes. The diff above is the complete change. The parser, closure enumeration, transport checker and vector checker are untouched.
- **`manifest_interpretation.py`:** the enumeration, transport and key code are unchanged. The original hand-written `_canon_string` / `canonical_json` was deleted and replaced by `json.dumps`. About 100 lines of local code were added: dedup and type checks, the strict reader, the gate, the writer and the `independently_read_*` adapters. This is disclosed under IA-03, but a reader of the "Local recovery derivatives" paragraph alone could miss it.
- **Semantics:** I did not re-derive them from the code alone. I ran an independent check from the spec, with these results:
  - Closure agrees with a naive forward-chaining fixpoint on 44,710 random cases, with 0 mismatches. The cases include signed pairs, resources, citations, non-admitted rules, duplicate shapes, self-loops and empty premises.
  - **Worst-case parse time:** at most 31 ms at the 131,072-byte cap.

### Q3. Do malformed inputs yield the specified stages?

For the reference, yes, on everything I could construct.

- **Wire level:** 45 raw-byte cases built from the schema text all match: BOM, overlong and encoded-surrogate UTF-8, the 131072/131073 boundary, depth 16/17 including empty containers, duplicate keys (including via escapes), NaN/Infinity, lone, reversed and doubled surrogate escapes in values and in keys, control characters, number grammar, trailing data, and non-JSON whitespace.
- **Vector boundary:** 23 of 23 cases match, covering `0.0`, `-0`, `1e0`, `00`, booleans, null, width mismatch and BOM.
- **Structured stages:** a spec-driven stage oracle that I wrote after reading the reference agrees on all 45,836 mutation probes, with 0 disagreements. This is not a blind-written oracle; see limitations.
- **Declared invalid rows:** all 42 invalid fixture definitions produce their declared stage at the reference boundary. I expanded them with my own code, not `lab0.manifest.expand_invalid`. This was a reference-only check with no candidates, no receipts and no harness.

### Q4. Manifest generation, serialization, duplicates, transport, integrity

**Generation: satisfies the spec.**
- I wrote an independent exhaustive generator from the manifest prose and compared all 66,020 rows against the external `exhaustive_row`.
  - Byte-level row differences: 0.
  - Key-order differences: 0.
  - Distinct keys: 66,020.
  - Distinct compile keys: 9,292.
  - First and last keys: `E/0/0/x/0/0/0` and `E/3/12582912/210/1/1/7`.
- The analytical counts re-derive: 562 / 3,441 / 9,292 / 66,020 / 16,505, and 66,045 / 9,314 combined.
- I checked this in memory only. I wrote no manifest file and recorded no manifest digest.

**Serialization: byte-compatible, but fail-open outside the original domain.**
- The original hand-written encoder and `json.dumps` produce identical bytes on 200,000 random values and on every single code point in the BMP, plus a sample of astral code points.
- Original and repaired modules give byte-identical rows across the whole schedule and on all 25 named and 42 invalid rows.
- The original raised on values outside its small vocabulary. The replacement silently coerces them:

```
canonical_json({1: 2})   -> b'{"1":2}'      (original: TypeError)
canonical_json((1, 2))   -> b'[1,2]'        (original: TypeError)
canonical_json(1.5)      -> b'1.5'          (original: TypeError)
```

- The sorting rule for non-ASCII keys is not specified. Code-point order, which both versions use, differs from UTF-16 order. No fixture key is non-ASCII, so this is moot today.

**Duplicate detection.**
- Label-level duplicates are fixed (see Q1).
- Key-level duplicates are the B1 defect below.

**Transport.** The external transport checker has no false acceptance on the near-misses I tried.
- Rejected correctly: extra key, missing key, non-injective map, non-token image, int/list/None/str map types, a semantic change, and `source` relabeled to ID text. In every case the reference returns stage `transport`.
- Both-invalid input returns the origin's error, as documented.
- **Weakness in C14:** swapping two edge images on C07a is correctly accepted, because C07a's two edges are byte-identical parallel records and the swap is a real automorphism. The same swap on non-parallel C03a is correctly rejected. So the declared positive control C14 cannot detect an edge map that is wrong in this way. Discriminating power comes from the exhaustive `a=1` rows with distinct shapes. The two invalid transport controls, I41 (non-bijective vertex map) and I42 (semantic changed), do not test this either.

**Integrity: the 67-row digest.**
- The recovery record says the author's reported 67-row digest "is not an expected digest."
- The local derivative reproduces it exactly, as `63d6fec965611cdfac29bb0aeff34269af5801f1053f02eee36dc0cdde3f1c2b`, with named rows first and then invalid rows. I only report this equality.
- This corroborates that the local row construction and serialization match the author's revision on those 67 rows. It does not authenticate the unavailable bytes. It also says nothing about the 66,020 exhaustive rows, and both sides use the same `json.dumps`.
- That combined digest is neither digest the manifest specifies. The manifest calls for a valid-manifest hash (exhaustive then named) and a separate invalid-manifest hash.

### Q5. Methodological independence

I assess this per claim.

| Claim | Verdict |
|---|---|
| Reference algorithm (intersection of closed supersets) is distinct from B (worklist) and C (circuit) | Holds. |
| Hand-written parser is distinct from the local stdlib `json` wrapper | Holds, and the parser is unchanged. |
| The 2-line repair is independently reviewable | Holds. It is small enough to audit completely, and I did. |
| Independent serialization cross-check | **Does not hold.** |
| Schema and reference are independent on lone surrogates and escape choice | **Does not hold.** |
| Manifest interpreter is an independent second author | Never held. PROVENANCE already says it shares an author with reference A. |

**Why serialization independence is gone.**
1. Spec rev 0.2 to 0.3 added exactly two things, both adopting behavior of the external reference. These are the unpaired-surrogate rejection, and the escape-choice sentence, which matches the original encoder's docstring.
2. The original encoder was then deleted from the derivative.
3. `lab0/wire.canonical` is the same `json.dumps` expression.
4. So the harness's `check_materialized` check `raw == other_canonical_row(other) == canonical(other)` cross-checks row content but is vacuous for serialization.

**Other coupling points:**
- The harness feeds the external reference only bytes the local `canonical` produced.
- `validate_vector`'s width comes from the local parser, `read_compile`, in the invalid-vector path. In the valid path the evaluator separately derives the facts from the case records, which is better.
- The `independently_read_*` function names overstate independence. They wrap original code with local gates.

## 3. Blocking defects

**B1. The strict duplicate-key reader is not on the gate's entry path.**
- `checked_fixture_rows` takes a parsed dict, and nothing in the repo calls `read_fixture_document`. IA-03's disposition lists the strict reader as part of the repair.
- Counterexample: inject a second `"expected_membership"` key into the first row of the shipped fixture file. `json.loads` silently keeps the last one, and `checked_fixture_rows(json.loads(text))` returns `ACCEPTED`. `read_fixture_document` correctly raises `duplicate object key: expected_membership`.
- Patch: `load_checked_fixture_rows(raw, expected_sha256)`, which pins the bytes, uses the strict reader, then gates. Verified below.

**B2. The gate is not fail-closed for schema-invalid named cases, and the documentation overstates it.**
- The gate never validates cases, because the module deliberately does not import the reference.
- Counterexamples on named row C03a, each accepted by the gate while the reference rejects the case:

| Mutation | Gate result |
|---|---|
| `semantic` → `"bad token"` | accepted |
| unresolved `vrefs` entry | accepted |
| vertex `id` → `"1bad"` | accepted |
| `seed_ids` → a non-existent ID | accepted |
| duplicate vertex record | accepted |
| `kind` → `signed` with no claim | accepted |
| both `schema` fields → `ri-c0-v2` | rejected, so only some checks bite |

- In a systematic sweep of single-leaf mutations of the named cases, 4,590 were accepted while the reference rejects the case. A further 4,395 raised raw `TypeError` or `KeyError` from the gate, which blocks the document but is not diagnostic.
- This is not a hazard to scientific results today. A pinned digest and the harness's `read_case` call would catch it later. The problem is the claim: "Any uncaught malformed-document fault blocks preflight, never a pass" is true only in the narrow sense of uncaught faults.
- Patch: an optional injected `validate_case` hook, plus a validation-only `validate_case` in `reference_a.py`. The reference patch is additive, changes the blob, and needs a new pin.

## 4. Non-blocking observations

- **N1. Serializer coercion** (shown above). Patch below restores the original closed vocabulary.
- **N2. No `fsync`** in `write_checked_fixture_subset`, although IA-03 asks for "durable" close/reopen digests. The reopen proves bytes, not persistence. Patch below.
- **N3. The 67-row digest** is neither of the two specified digests. Label it a subset digest.
- **N4. Local edits are not marked** inside original functions (`interpret_fixture_document`, `_edit_shape_ok`, `canonical_json`). A cleaner structure is to keep `lab0/external/` pristine and ship an applied patch, so the diff itself is the reviewed artifact.
- **N5. New public functions are not in `__all__`**, and `read_fixture_document` accepts lone-surrogate escapes. This conflicts with the scalar-only principle, though no shipped fixture contains one.
- **N6. C14 is a weak positive transport control** (see Q4).
- **N7. R01–R03 are adequate for IA-01.** The crash class is exactly three code sites (vertex kind, edge kind, admission kind), and each has one control.

## 5. Later experimental obligations (not defects)

These apply once L2 is authorized.

- Execute R01–R06 against pinned bytes and record the results.
- Independently materialize and reconcile the full valid manifest and the invalid manifest. Pin the specified digests.
- Reconcile the 25 named design labels against A. I did not do this. I ran only validity checks on the named cases.
- Pin the interpreter version. I ran Python 3.12.3. The author reported 3.10.22, and I did not test on 3.10.
- Cross-implementation differential between reference A and local A, B and C at L2.
- Binary64 environment, structural and DAG audits, durable receipts and resource caps.
- Consider a human second reviewer. I cannot rule out correlated blind spots with AI-authored local code.

## 6. Patches

Both patches were generated with `diff -u` against the pinned blobs, and both pass `git apply --check` against HEAD.

I then tested the patched copies in scratch (the clone was untouched):
- The patched gate yields the same 67-row digest.
- Whole-schedule bytes are identical, 66,020 rows.
- `infer` is unchanged on all 25 named rows.
- B1 and B2 are closed. A wrong pin, duplicate-key bytes and a `str` input are each rejected, and the three C03a mutations are rejected only when the validator is supplied.
- Int keys, tuples, floats, negative ints and NaN are rejected.
- The writer fsyncs and refuses to overwrite an existing file.

### Patch A: `lab0/external/manifest_interpretation.py`

Fixes B1, B2, N1 and N2.

```diff
--- a/lab0/external/manifest_interpretation.py
+++ b/lab0/external/manifest_interpretation.py
@@ -19,6 +19,7 @@
 
 import hashlib
 import json
+import os
 from typing import Iterator
 
 SCHEDULE_NS = (0, 1, 2, 3)
@@ -429,8 +430,31 @@
     return {"key": "I/" + fixture_row["id"], "definition": fixture_row}
 
 
+def _manifest_vocabulary(value: object) -> None:
+    """Restore the original encoder's closed vocabulary; json.dumps alone coerces."""
+    kind = type(value)
+    if value is None or kind is bool or kind is str:
+        return
+    if kind is int:
+        if value < 0:
+            raise ValueError("this encoder does not freeze a negative-number form")
+        return
+    if kind is list:
+        for item in value:
+            _manifest_vocabulary(item)
+        return
+    if kind is dict:
+        for key, item in value.items():
+            if type(key) is not str:
+                raise TypeError("canonical object keys must be strings")
+            _manifest_vocabulary(item)
+        return
+    raise TypeError("value is outside the canonical manifest vocabulary")
+
+
 def canonical_json(value: object) -> bytes:
     """Exact schema 0.3 serialization, without the row's final LF."""
+    _manifest_vocabulary(value)
     return json.dumps(value, ensure_ascii=True, sort_keys=True,
                       separators=(",", ":"), allow_nan=False).encode("ascii")
 
@@ -846,11 +870,15 @@
     return result
 
 
-def checked_fixture_rows(document: dict):
+def checked_fixture_rows(document: dict, validate_case=None):
     """Fail closed before returning the original 25 named + 42 invalid rows.
 
     This checks the frozen fixture subset, not all exhaustive rows or any
     closure. Does not accept duplicate labels even if their contents agree.
+    Without ``validate_case`` the gate is structural only: it does NOT prove
+    that each named case satisfies the schema. ``validate_case`` is an injected
+    callable taking case bytes and returning ``{"status": "ok"}`` or an error
+    object, and must not compute membership. Use it before freeze.
     """
     report = interpret_fixture_document(document)
     for field in ("findings", "projection_disagreements", "association_failures",
@@ -859,6 +887,11 @@
             raise ValueError("fixture interpretation failed: " + field)
     if any(not item["preserves_declared_map"] for item in report["transport"]):
         raise ValueError("transport declaration failed")
+    if validate_case is not None:
+        for row in document["valid"]:
+            answer = validate_case(canonical_json(row["case"]))
+            if type(answer) is not dict or answer.get("status") != "ok":
+                raise ValueError("named case failed injected validation: " + row["id"])
     rows = [named_row(row) for row in document["valid"]]
     rows.extend(invalid_row(row) for row in document["invalid"])
     ids = [row["id"] for row in document["valid"] + document["invalid"]]
@@ -880,6 +913,19 @@
             "row_sha256": tuple(hashlib.sha256(row).hexdigest() for row in encoded)}
 
 
+def load_checked_fixture_rows(raw: bytes, expected_sha256: str, validate_case=None):
+    """Supported entry point: pin the fixture bytes, reject duplicate keys, then gate.
+
+    ``checked_fixture_rows`` cannot know how its dict was parsed; a plain
+    ``json.load`` silently keeps the last of two equal keys.
+    """
+    if type(raw) is not bytes:
+        raise TypeError("fixture bytes required")
+    if type(expected_sha256) is not str or hashlib.sha256(raw).hexdigest() != expected_sha256:
+        raise ValueError("fixture file digest mismatch")
+    return checked_fixture_rows(read_fixture_document(raw), validate_case)
+
+
 def write_checked_fixture_subset(document: dict, destination):
     """Create new subset artifact, close and reopen to verify exact bytes.
 
@@ -891,6 +937,8 @@
         for raw in checked["rows"]:
             if stream.write(raw) != len(raw):
                 raise OSError("short fixture write")
+        stream.flush()
+        os.fsync(stream.fileno())
     with open(destination, "rb") as stream:
         reopened = stream.read()
     if reopened != b"".join(checked["rows"]) or hashlib.sha256(reopened).hexdigest() != checked["sha256"]:
```

### Patch B: `lab0/external/reference_a.py`

This is optional and additive. It supplies the validation-only entry the hook above needs, without computing a closure. Applying it changes the blob and requires re-pinning, so the "2 guard lines only" property no longer holds. The alternative is to leave the reference frozen and have the runner supply its own validator.

```diff
--- a/lab0/external/reference_a.py
+++ b/lab0/external/reference_a.py
@@ -55,7 +55,7 @@
 VERTEX_KINDS = frozenset(("fact", "signed", "resource"))
 EDGE_KINDS = frozenset(("rule", "citation"))
 
-__all__ = ["infer", "validate_vector", "validate_transport"]
+__all__ = ["infer", "validate_case", "validate_vector", "validate_transport"]
 
 
 class Reject(Exception):
@@ -653,6 +653,19 @@
     return {"status": "ok", "membership": membership}
 
 
+def validate_case(raw_case: bytes) -> dict:
+    """Validate one case through every public stage without computing a closure.
+
+    Returns ``{"status": "ok"}`` or the same stage error as ``infer``. It never
+    returns membership, so a fixture preflight can call it before any L2 run.
+    """
+    try:
+        _load_case(raw_case)
+    except Reject as rejection:
+        return _error(rejection.stage, rejection.reason)
+    return {"status": "ok"}
+
+
 def validate_vector(raw: bytes, width: int) -> dict:
     """Accept or reject a public vector payload. This does not run closure.
```

### Patch C: `research/L1_BUILD_EXTERNAL_RECOVERY.md`

This is a one-line wording change in the IA-03 bullet, which applies cleanly. It replaces `Any uncaught malformed-document fault blocks preflight, never a pass.` with:

> Any uncaught malformed-document fault blocks preflight. The gate is structural: without an injected case validator it does not prove that each named case satisfies the schema, and it accepts documents only as already-parsed objects unless the pinned-bytes entry point is used. The original hand-written canonical serializer in manifest_interpretation.py was replaced, so serializer agreement with the local `canonical` is no longer an independent check.

## 7. Limitations

- **Reviewer context.**
  - My stage oracle and generator were written after I read the reference and interpreter code. They are not blind, and shared misreadings of the spec are possible.
  - I read `lab0/wire.py`, the harness and local `manifest.py`, but not B, C or the local transport code. Local-code observations are static only.
  - I cannot rule out correlated blind spots with AI-authored code.
- **Reference-only runs.** I ran the external reference on my own probes and on the 42 invalid definitions, with my own expansion. Those runs did not use the harness, the candidates or `lab0` code.
- **In-memory manifest work.** I regenerated and compared manifest rows only in memory, and recorded no manifest digest. My independent generator agreed with the external one, but this is a reconciliation of two readings, not a frozen identity.
- **Environment.** I ran Python 3.12.3 only. I did not test 3.10 or other interpreter versions.
- **Unavailable revision.** The author's revised bytes are not available. I can say nothing about them beyond the digest equality noted above.
- **Rendering.** The GitHub web rendering of the code lost indentation. I used the clone for all semantic work.
- **Not done.** I did not reconcile the named design labels against membership results. I did not verify the licensing grant's legal authority, and I did not review the candidates.