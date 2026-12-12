# HOST-0 P0-R1 — historical provenance and startup binding checkpoint

2026-12-12 Pacific. **ARCHIVE_AUDIT_GREEN / TARGETED_CI_GREEN / P0-R1_INCOMPLETE / PREVIEW_DISABLED / FZ-PRECHECK_BLOCKED.** Owner authorized continuation. Controlling [joint review](JOINT_PREVIEW_REVIEW.md), [prior guest readback checkpoint](P0_R1_GUEST_READBACK_CHECKPOINT.md), and [historical package verification](RUNTIME_ARCHIVE_AUTHENTICATION.md), preserved at 2e7937b02068f16c66911830bcd8df0c710343ce. No guest commands, guest modification, privilege grant, workload, LAB-0 or qualification.

Exact tested head [045d05567a6bc27ca9a8c71a60680e3fc3fefda0](https://github.com/etblink/relational-intelligence/commit/045d05567a6bc27ca9a8c71a60680e3fc3fefda0); [run 48952921324](https://github.com/etblink/relational-intelligence/actions/runs/48952921324), job 150564138911, success. 61 prior targeted tests and four new record-composition methods, 65/65. Not full historical 57-test suite plus all new tests, no guest execution. Source blob preview_startup.py 9c4a16b30a47e2815eccded0b5896a3fcc309754; test_preview_evidence.py aefe32e7b6a7e392c6c621ef3e12f352c5ea5ea8. Prior archive CI [48952556727](https://github.com/etblink/relational-intelligence/actions/runs/48952556727) 3/3 signed indexes, 7/7 payload hashes and exact guest-relayed interpreter match. The historical seven-package audit does not establish full runtime dependencies, installed stdlib byte equality, current security update state, or the identity of a future running process.

## Source scope

- Pin GUEST_PYTHON_SHA256 to the independently obtained historical package member matching the owner-relayed digest. Require that exact value in the runtime record. Prospective guest update requires review, not accepting a newly measured value by default.
- bind_startup_records binds external authority digest, boot/task/stage/validity, source manifest and entrypoint identity, runtime record and exact interpreter pin, unit record task identity, raw stdlib/dynamic/package-authentication/base-trust record bytes to their stated digests. All external evidence names required, bounded 64 MiB each. A PASS here denotes byte/record coherence only; no evaluation of opaque evidence semantics or independent issuer authentication; full unit semantics checked separately. Returned context always external authentication REQUIRED, base trust external adjudication REQUIRED, launch_authorized_by_this_check False, T2 NOT_EVALUATED. Does not create authority or bind a future receipt automatically. No actual owner base-trust record created.
- verify_startup_context is a read-only composition candidate using boot identity and time, calling the existing live startup corroboration; actual guest use not exercised, no import-path edits, execution or writes. Requires independent verification before startup. It is not an executable approved bootstrap; one-attempt authority/replay prevention, exact reviewed invocation, actual unit and external seal binding still needed. No change to disabled launcher.
- Four new tests: exact context and nonauthority, substitutions of each raw record and opaque evidence plus expiry, remeasured inconsistent source/unit identity, missing external evidence. Positive runtime fixture updated to verified interpreter hash; negative control rejects arbitrary old fixture hash. Intermediate red [48952872632](https://github.com/etblink/relational-intelligence/actions/runs/48952872632), head 02f18ac533b31db062a0604308e58e99b9d7b545, job 150563975249: one prior fixture used arbitrary DIGEST rather than newly required authenticated interpreter pin; 61 tests, one error, ValueError runtime record differs from reviewed guest environment. Corrected positive test data, added wrong-hash negative control, no predicate relaxation. Red artifact 16606734803, provider digest 0c46f97887bfee219ecdda43165e92047418495a9bc2d0a21eed2b2ce60da7c4, 3211 bytes, expiry 2027-03-12T08:33:28Z. Green artifact 16607677496, sha256:0682fb963f67a1ddbb974ab39c4b7b8c5ba309bddff1fa3f2ac23886c5151585, 2993 bytes, expires 2027-03-12T08:34:00Z. No independent artifact rehash.

## Next boundary

No further hypothetical unit property or generic wrapper expansion. Independent archive provenance of initial seven packages and interpreter hash now established at recorded scope. Need complete dependency inventory plan based on actual imported modules and dynamic loading (not only ldd), reference package payloads and installed-file comparisons; determine whether trusted-host assumptions can simplify this without silently lowering approved criteria. Need production layer-to-tree replay/attestation, owner decision on exact registry digest trust vs separately authenticated publisher chain, actual startup/one-attempt authority and unit/terminal custody. Prefer a bounded desk-review of this combined repair and explicit remaining prerequisites before guest-side operations; no actual execution authorization or change in operative gate. Main unchanged (f2345cab9bf73d3da8bc57a0e703161693b917a3). Keep launch disabled.

Selected decoded CI log:
```text
2026-12-12T08:34:06.7246465Z 045d05567a6bc27ca9a8c71a60680e3fc3fefda0
2026-12-12T08:34:06.8205722Z 045d05567a6bc27ca9a8c71a60680e3fc3fefda0
2026-12-12T08:34:06.8216987Z Python 3.12.3
2026-12-12T08:34:06.8226615Z Linux 7.0.0-1020-azure
2026-12-12T08:34:06.8266570Z fffecb1d4562fead58cc4bb8483e75d5720a62d10cc315b7da64f3313b188892  preview_startup.py
2026-12-12T08:34:06.8288244Z b4e1301f579d3d1df6647d1ba0e365bd87e32b3636e596b15f15272326fa01b7  test_preview_evidence.py
2026-12-12T08:34:06.9379008Z test_exact_readback_and_time_normalization (test_preview_evidence.GuestReadbackTests.test_exact_readback_and_time_normalization) ... ok
2026-12-12T08:34:06.9382066Z test_normalized_observation_binds_actual_bytes (test_preview_evidence.GuestReadbackTests.test_normalized_observation_binds_actual_bytes) ... ok
2026-12-12T08:34:06.9385577Z test_raw_adverse_and_missing_fields (test_preview_evidence.GuestReadbackTests.test_raw_adverse_and_missing_fields) ... ok
2026-12-12T08:34:06.9388760Z test_reference_containerd_values_do_not_satisfy_preview (test_preview_evidence.GuestReadbackTests.test_reference_containerd_values_do_not_satisfy_preview) ... ok
2026-12-12T08:34:06.9392775Z test_remeasured_wrong_runtime_claims_rejected (test_preview_evidence.GuestReadbackTests.test_remeasured_wrong_runtime_claims_rejected) ... ok
2026-12-12T08:34:06.9396605Z test_runtime_record_bound_to_actual_guest_versions (test_preview_evidence.GuestReadbackTests.test_runtime_record_bound_to_actual_guest_versions) ... ok
2026-12-12T08:34:06.9399783Z test_all_bound_record_bytes_and_context_required (test_preview_evidence.StartupBindingTests.test_all_bound_record_bytes_and_context_required) ... ok
2026-12-12T08:34:06.9403008Z test_missing_external_record_not_equivalent_to_empty (test_preview_evidence.StartupBindingTests.test_missing_external_record_not_equivalent_to_empty) ... ok
2026-12-12T08:34:06.9406442Z test_record_binding_is_not_operational_authority (test_preview_evidence.StartupBindingTests.test_record_binding_is_not_operational_authority) ... ok
2026-12-12T08:34:06.9409743Z test_remeasured_inconsistent_source_and_unit_rejected (test_preview_evidence.StartupBindingTests.test_remeasured_inconsistent_source_and_unit_rejected) ... ok
2026-12-12T08:34:07.4421173Z Ran 65 tests in 0.517s
2026-12-12T08:34:07.4421608Z OK
2026-12-12T08:34:08.3131288Z SHA256 digest of uploaded artifact zip is 0682fb963f67a1ddbb974ab39c4b7b8c5ba309bddff1fa3f2ac23886c5151585
2026-12-12T08:34:08.6630931Z Artifact host0-inert-source-tests.zip successfully finalized. Artifact ID 16607677496
```
