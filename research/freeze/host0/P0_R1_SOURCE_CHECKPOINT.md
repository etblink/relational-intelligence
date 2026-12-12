# HOST-0 P0-R1 — layer and preservation source checkpoint

2026-12-11 Pacific. **TARGETED_CI_GREEN / P0-R1_INCOMPLETE / PREVIEW_DISABLED / FZ-PRECHECK_BLOCKED.**

Owner authorized continuation after original independent controls archive intake. Controlling [joint repair plan](JOINT_PREVIEW_REVIEW.md); [original Claude controls custody](../../reviews/CLAUDE_HOST0_PREVIEW_2026_12_11/CONTROLS_CUSTODY.md). Exact tested commit [aaea7c2817dd10c98b2cbf0b611834dbd2eac6b1](https://github.com/etblink/relational-intelligence/commit/aaea7c2817dd10c98b2cbf0b611834dbd2eac6b1); [run 48948562681](https://github.com/etblink/relational-intelligence/actions/runs/48948562681), job 150550102174, success. Python 3.12.3, ubuntu-24.04 hosted runner, Linux 7.0.0-1020-azure. Branch-only inert source test workflow; not the hosted execution route, not a HOST preview/screening, no runc workload or LAB-0.

## Source changes and scope

- [layer_correspondence.py](layer_correspondence.py), blob fb6fbbecae859c513fd2c77bc19d340ab2b6ff3e: strict subset of a verified tar layer, exact paths/types/content/mode/UID/GID/xattrs/symlink target/hardlink equivalence. Reject unsupported metadata. Synthetic root policy root:root 0755, no xattrs; only its mtime omitted from correspondence reference. Preserve full measured inventory unchanged. Hardlink metadata policy uses original regular target timestamp and requires mode/owner agreement. Two identities (reference and full observed digest); does not authenticate publisher.
- [launch_worker_preview.py](launch_worker_preview.py), blob a2e5ba07f4c0e509cc05669da95d8037cb228126: independently derives reference and compares measured rootfs rather than trusting supplied inventory hash alone. Persists reference and measured raw inventories on completed comparison, including mismatches. Preserves full before/after input and plan inventories and config/entrypoint content and metadata snapshots. Rechecks after reconciliation; internal preview predicate requires preservation PASS, rejects missing/changed evidence. Incomplete reads or earlier validation failures can still leave partial evidence; full failure/custody semantics not yet implemented. Endpoint snapshot equality is not continuous immutability.
- [test_layer_correspondence.py](test_layer_correspondence.py), blob f0470fc97cbb796e7e5bf83ba6e88059c370ef55: 12 independently reconstructed tests (synthetic tar + independently written observed rows, and mocked post-check and pass predicates); not verbatim replay of Claude scripts, not an end-to-end H7 runtime harness. C2 substitution, root mtime normalization, path/content/metadata/link mismatches, invalid archive and duplicate rows, absent/changed/unreadable post measurements, launch refusal. 20 existing targeted regression tests (inventory, planner, capture, reconciliation), total 32/32. No claim full 57-test historical suite repeated. Real production layer correspondence, reproducible extraction and actual guest metadata remain unverified. Source launcher intentionally disabled at first entry by PREVIEW_SOURCE_READY=False; keep until the remaining required repairs and authorization checks are in place.
- Remaining J03/J04/J05: independently verified interpreter/source startup and exact unit/delegation properties, authorization/task/time binding, precise receipt predicate taxonomy and independent terminal/custody evidence. J06 owner decision on base trust anchor also open. Preserve approved T2 criteria unchanged. Next complete bounded source checks and obtain actual read-only guest systemd/host evidence under separate authorization, then independent targeted re-review. No preview/configuration/worker launch. No change to main, lab0 or lock.

## Evidence

Artifact 16605259380, provider-reported SHA256 f14f368cf7a1ac374863db692f596bfe985d4c4b33d2e8932857b190b82568f1, 2116 bytes, expires 2027-03-12T07:44:46Z. Artifact bytes not independently downloaded/rehashed in this pass. Selected actual decoded CI log lines:

```text
2026-12-12T07:44:53.3665336Z aaea7c2817dd10c98b2cbf0b611834dbd2eac6b1
2026-12-12T07:44:53.4771647Z aaea7c2817dd10c98b2cbf0b611834dbd2eac6b1
2026-12-12T07:44:53.4784640Z Python 3.12.3
2026-12-12T07:44:53.4795863Z Linux 7.0.0-1020-azure
2026-12-12T07:44:53.4819668Z 8dbe56ba6607d8e5f7d1e1873b82deb5d0820646867183dcfa752c688fb2ef2d  host_plan.py
2026-12-12T07:44:53.4823893Z c32e0c1e5d96489cfc9a3ffc6a2887564a90bd65c635fc503a57eb0243c2e48f  host_process_observer.py
2026-12-12T07:44:53.4827705Z 707036a2876b8a5d31b5b53983a1bcf2f09eb8140f3a4aea14e056e01f929000  launch_worker_preview.py
2026-12-12T07:44:53.4831210Z 3b31e10715f62d2eb368177a631cda653ab1c390f74a5444d64a95af6ced971c  layer_correspondence.py
2026-12-12T07:44:53.4835279Z 97c2c4ccafd26259f506908c941fa0b148f2d963f5364a5a84f820bf88c5e79b  oci_preflight.py
2026-12-12T07:44:53.4839654Z 4fc2c01abfa65e59412c938e61151684a57b33f8a1b11bc7387c46329a487ef0  prepare_worker_bundle.py
2026-12-12T07:44:53.4843700Z 516c71d2797ee918117fb2f89c736098994bb983ca646f96d09aacf58cf310f2  registry_metadata.py
2026-12-12T07:44:53.4846216Z 99714a0a65c8a28cc84f5982fb077b1dcc2e024a4e44700b1f92ff2a60936e00  rootfs_inventory.py
2026-12-12T07:44:53.4849130Z d6b091572a7d278b2d4154f6ff4bdfa48c13f8ceb9e90cbd3b0d8f13d58ea4db  supervisor_preflight.py
2026-12-12T07:44:53.4851793Z b6f7b61fb30cea3b52c959d5087a498ae9b58d212fa8c0d93a1978b736258a3b  test_host_process_observer.py
2026-12-12T07:44:53.4854476Z a424f08e3cbb8dfb0294d1b9d6511f7373e141b700d8cd3591f80b230e262814  test_launch_worker_preview.py
2026-12-12T07:44:53.4857149Z e59ffe309dc65982c26d93fe85d6045e30918d354821c999decdc225d90bcd10  test_layer_correspondence.py
2026-12-12T07:44:53.4860000Z 919e4cd63b770cbf235f4147886e9362c2dfa622ee91f36b249d82e4ed9505fb  test_oci_preflight.py
2026-12-12T07:44:53.4862615Z ebd08587d74fb7b32404e8eb4e3dca9b7bc16f38b2d67af395d0b8fb2b3cd191  test_prepare_worker_bundle.py
2026-12-12T07:44:53.4865303Z 6edcd15c5148278dd6c5c196306f0fdb035e7b23abd383c02ec8834a0808c519  test_rootfs_inventory.py
2026-12-12T07:44:53.4867861Z 173aa2f2a8960ee1fbd742517d577f4b0b2dbe1c9c9ed508067a6f41106685a2  test_supervisor_preflight.py
2026-12-12T07:44:53.4870691Z 01b04b3a2e9d5d6323815287c9b32722ad11499078991ac2a00a771ba4148e82  test_worker_binding.py
2026-12-12T07:44:53.4873056Z 01615400a6e37b8bda3d933300920ff41bf2f9f511de8b85c6f1c75171fe7693  worker_binding.py
2026-12-12T07:44:53.4875309Z 5151d781a9250d8c371d94cdab2c38f4fd8045b8462509d77cd1e831f1a2f58a  worker_probe.py
2026-12-12T07:44:53.5958146Z test_bad_archive_identity (test_layer_correspondence.LayerTests.test_bad_archive_identity) ... ok
2026-12-12T07:44:53.5981828Z test_duplicate_observation_rejected (test_layer_correspondence.LayerTests.test_duplicate_observation_rejected) ... ok
2026-12-12T07:44:53.6002551Z test_independent_expected_rows_match (test_layer_correspondence.LayerTests.test_independent_expected_rows_match) ... ok
2026-12-12T07:44:53.6099809Z test_missing_extra_metadata_and_link_controls (test_layer_correspondence.LayerTests.test_missing_extra_metadata_and_link_controls) ... ok
2026-12-12T07:44:53.6131265Z test_only_root_mtime_normalized (test_layer_correspondence.LayerTests.test_only_root_mtime_normalized) ... ok
2026-12-12T07:44:53.6153224Z test_remeasured_substitution_rejected_and_retained (test_layer_correspondence.LayerTests.test_remeasured_substitution_rejected_and_retained) ... ok
2026-12-12T07:44:53.6160182Z test_equal_snapshots_satisfy_internal_predicate_only (test_layer_correspondence.PreservationTests.test_equal_snapshots_satisfy_internal_predicate_only) ... ok
2026-12-12T07:44:53.6165309Z test_layer_mismatch_fails (test_layer_correspondence.PreservationTests.test_layer_mismatch_fails) ... ok
2026-12-12T07:44:53.6168941Z test_missing_post_evidence_is_indeterminate (test_layer_correspondence.PreservationTests.test_missing_post_evidence_is_indeterminate) ... ok
2026-12-12T07:44:53.6172646Z test_missing_preservation_never_passes (test_layer_correspondence.PreservationTests.test_missing_preservation_never_passes) ... ok
2026-12-12T07:44:53.6175797Z test_post_mutation_fails (test_layer_correspondence.PreservationTests.test_post_mutation_fails) ... ok
2026-12-12T07:44:53.6178887Z test_real_launch_is_disabled (test_layer_correspondence.PreservationTests.test_real_launch_is_disabled) ... ok
2026-12-12T07:44:53.6183514Z test_records_bytes_metadata_and_symlinks_without_following (test_rootfs_inventory.RootfsInventoryTests.test_records_bytes_metadata_and_symlinks_without_following) ... ok
2026-12-12T07:44:53.6197046Z test_records_only_closed_hardlink_groups (test_rootfs_inventory.RootfsInventoryTests.test_records_only_closed_hardlink_groups) ... ok
2026-12-12T07:44:53.6207004Z test_rejects_nested_mounts_including_escaped_paths (test_rootfs_inventory.RootfsInventoryTests.test_rejects_nested_mounts_including_escaped_paths) ... ok
2026-12-12T07:44:53.6213088Z test_rejects_special_files (test_rootfs_inventory.RootfsInventoryTests.test_rejects_special_files) ... ok
2026-12-12T07:44:53.6230428Z test_resolves_usrmerge_and_absolute_links_within_guest (test_rootfs_inventory.RootfsInventoryTests.test_resolves_usrmerge_and_absolute_links_within_guest) ... ok
2026-12-12T07:44:53.6246308Z test_base_accepts_regular_paths_symlinks_and_owned_hardlinks (test_prepare_worker_bundle.PreparationTests.test_base_accepts_regular_paths_symlinks_and_owned_hardlinks) ... ok
2026-12-12T07:44:53.6289211Z test_base_rejects_escapes_special_files_and_unsafe_ancestors (test_prepare_worker_bundle.PreparationTests.test_base_rejects_escapes_special_files_and_unsafe_ancestors) ... ok
2026-12-12T07:44:53.6295309Z test_entrypoint_redirections_preserve_package_arguments (test_prepare_worker_bundle.PreparationTests.test_entrypoint_redirections_preserve_package_arguments) ... ok
2026-12-12T07:44:53.6301942Z test_entrypoint_shell_syntax (test_prepare_worker_bundle.PreparationTests.test_entrypoint_shell_syntax) ... ok
2026-12-12T07:44:53.6305794Z test_preview_and_configure_are_separate_policy_inputs (test_prepare_worker_bundle.PreparationTests.test_preview_and_configure_are_separate_policy_inputs) ... ok
2026-12-12T07:44:53.6477776Z test_bounds_output_and_reaps_child (test_launch_worker_preview.CaptureTests.test_bounds_output_and_reaps_child) ... ok
2026-12-12T07:44:53.8498734Z test_bounds_wait_after_both_streams_close (test_launch_worker_preview.CaptureTests.test_bounds_wait_after_both_streams_close) ... ok
2026-12-12T07:44:53.8692351Z test_captures_streams_and_exit_status (test_launch_worker_preview.CaptureTests.test_captures_streams_and_exit_status) ... ok
2026-12-12T07:44:53.8714710Z test_interruption_reaps_direct_child (test_launch_worker_preview.CaptureTests.test_interruption_reaps_direct_child) ... ok
2026-12-12T07:44:53.8723069Z test_malformed_population_is_indeterminate (test_launch_worker_preview.ReconciliationTests.test_malformed_population_is_indeterminate) ... ok
2026-12-12T07:44:53.8747189Z test_preserves_unreadable_or_unexpected_state (test_launch_worker_preview.ReconciliationTests.test_preserves_unreadable_or_unexpected_state) ... ok
2026-12-12T07:44:53.9263432Z test_quiesce_records_forced_kill (test_launch_worker_preview.ReconciliationTests.test_quiesce_records_forced_kill) ... ok
2026-12-12T07:44:53.9277551Z test_reconciles_one_known_stopped_task (test_launch_worker_preview.ReconciliationTests.test_reconciles_one_known_stopped_task) ... ok
2026-12-12T07:44:53.9287767Z test_requires_readonly_controller_switches_outside_unit (test_launch_worker_preview.ReconciliationTests.test_requires_readonly_controller_switches_outside_unit) ... ok
2026-12-12T07:44:53.9301681Z test_watchdog_requires_exact_limits_and_main_pid (test_launch_worker_preview.ReconciliationTests.test_watchdog_requires_exact_limits_and_main_pid) ... ok
2026-12-12T07:44:53.9303101Z Ran 32 tests in 0.336s
2026-12-12T07:44:53.9303393Z OK
2026-12-12T07:44:54.9462020Z SHA256 digest of uploaded artifact zip is f14f368cf7a1ac374863db692f596bfe985d4c4b33d2e8932857b190b82568f1
2026-12-12T07:44:55.3165787Z Artifact host0-inert-source-tests.zip successfully finalized. Artifact ID 16605259380
```

No scientific qualification. The current source checkpoint is an incomplete repair, not source readiness to request preview authorization.
