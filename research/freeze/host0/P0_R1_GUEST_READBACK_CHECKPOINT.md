# HOST-0 P0-R1 — guest-specific raw readback checkpoint

2026-12-12 UTC / 2026-12-12 Pacific. **TARGETED_CI_GREEN / P0-R1_INCOMPLETE / PREVIEW_DISABLED / FZ-PRECHECK_BLOCKED.** Owner authorized continuation after [initial read-only guest inventory](LOCAL_GUEST_READONLY_CONTINUATION.md), exact observation record ed5c12a27c9cd3a098b98f79c73b8545e3912c46. Controlling [joint review](JOINT_PREVIEW_REVIEW.md) and [prior 55-test checkpoint](P0_R1_STARTUP_EVIDENCE_CHECKPOINT.md). No further routine owner commands requested. No guest changes or task launch.

Exact tested [25fc495d474231cbc094fab5a4943d4d689112eb](https://github.com/etblink/relational-intelligence/commit/25fc495d474231cbc094fab5a4943d4d689112eb), [run 48952111144](https://github.com/etblink/relational-intelligence/actions/runs/48952111144), job 150561540606, success; 55 prior targeted tests (one strengthened for new signature) and six added guest-specific methods = 61/61. Not full historical 57-test suite, not guest execution or independent attestation.

| Changed source | Git blob |
|---|---|
| preview_startup.py | 98b02498c9ef558bda4574b8c8d6fdf25416a910 |
| preview_evidence.py | 2d21f2910309546f4534afdc774b1f94b37e54fa |
| launch_worker_preview.py | 5cb01baff9f61deb0a1ef959f9a3a27fc75eac01 |
| test_launch_worker_preview.py | a09a0b889d47a700b18ba902eb65e54f4858da55 |
| test_preview_evidence.py | 3d644286c177ae6000f4ba7265d7acf8b0d82847 |

## Advances and limits

1. Configured-unit raw readback: sixteen property names directly observed on systemd 255.4-1ubuntu8.18 reference containerd service. Strict bounded ASCII exact property set, no duplicate/missing/extra fields. Exact expected prospective task ID, Slice, unit-root ControlGroup (distinct from observer process subgroup), MainPID, explicit User=root, LimitCORE=0, Type, Restart, KillMode, SendSIGKILL, Delegate and DelegateSubgroup; exact unordered controller and readonly path sets, finite whole-minute/second duration normalization for 120 s and 15 s. Unknown forms fail closed. Reference service observed values deliberately fail prospective checks. Nonempty readonly path formatting, explicit User=root and all actual prospective unit values remain unobserved. Raw configured readback checks wired into disabled launcher; no claim kernel enforcement, capabilities or ExecStart verified. validate_unit_with_raw binds normalized observer record to digest of actual raw bytes; other normalized values still require independent measurement and authenticated evidence. No modification of containerd.
2. Guest-specific runtime manifest: exact reported Python path/version/sys.path, absent ZIP, seven package versions; boot binding and three independent inventory/authentication digests plus interpreter hash required. verify_runtime_startup additionally checks running flags, version/search path, actual absent ZIP, protected canonical search directories, prior source/interpreter identity and authority binding. The full live function has not run on the guest. Tests exercise record predicates, not authentication of package bytes or complete dependency closure. Package version matching is not authenticity; separately authenticated runtime manifest and independently measured complete dependency inventory still required. No launch-path import or source path mutation from this module.
3. New controls reject broader controllers, duplicate/missing fields, malformed times, wrong PID/cgroup, empty User and wrong path/limit; actual reference containerd values rejected; normalized raw identity mismatch; remeasured wrong runtime record, wrong boot/version/path/ZIP/package inventory/invalid dependency digest. Exact fixture expectations pass. This is source-only work; no new unit installed, created or started.
4. Intermediate red [48951997435](https://github.com/etblink/relational-intelligence/actions/runs/48951997435), head 291eeec28e9aa8f6edd75d99959c6c5fc4fdd520, job 150561177033: old test invoked changed _check_watchdog signature without task_id, 55 tests one error. Updated test supplies exact raw fields and task identity, strengthened negative controller control; subsequent [48952025376](https://github.com/etblink/relational-intelligence/actions/runs/48952025376) green. No acceptance predicate relaxation. Additional intermediate green runs 48951898846, 48951945440, 48952053747 (metadata corroborated, not independently rerun). Final combined run is the controlling source evidence.

## Remaining boundary

Keep PREVIEW_SOURCE_READY=False. External pre-start package authentication and full interpreter/stdlib/dynamic inventory, trusted bootstrap and one-attempt authority, actual prospective unit configured and kernel observations, production layer-to-tree attestation, owner base-image trust decision, external seal/terminal evidence semantics and independent consolidated review remain open. Do not treat the self-report or fixture result as external acceptance. No additional hypothetical launcher or operational authority. Recommend next bounded work on independent provenance and end-to-end receipt/authority composition before asking owner for execution. Main unchanged (f2345cab9bf73d3da8bc57a0e703161693b917a3); no LAB-0 or qualification.

## CI evidence

Green artifact 16607242599, SHA256 5c4ac188bb8e4c33357df782d1bb35cf8d34c57b26860399d5cba9a7443a7c29, 2842 bytes, expires 2027-03-12T08:25:06Z. Red artifact 16607655592, SHA256 a9ec2cdf0c4da84e14803e9c90b7987fcabc8a1bdb55b8d185a916a4b635addf, 2910 bytes, expires 2027-03-12T08:23:49Z. Provider digests only; bytes not downloaded/rehashed. Selected decoded logs:

```text
2026-12-12T08:23:57.0241761Z ERROR: test_watchdog_requires_exact_limits_and_main_pid (test_launch_worker_preview.ReconciliationTests.test_watchdog_requires_exact_limits_and_main_pid)
2026-12-12T08:23:57.0246028Z TypeError: _check_watchdog() missing 1 required positional argument: 'task_id'
2026-12-12T08:23:57.0247007Z Ran 55 tests in 0.597s
2026-12-12T08:23:57.0249558Z FAILED (errors=1)
2026-12-12T08:23:57.9526536Z SHA256 digest of uploaded artifact zip is a9ec2cdf0c4da84e14803e9c90b7987fcabc8a1bdb55b8d185a916a4b635addf
2026-12-12T08:23:58.3088497Z Artifact host0-inert-source-tests.zip successfully finalized. Artifact ID 16607655592
```

```text
2026-12-12T08:25:16.5607543Z 25fc495d474231cbc094fab5a4943d4d689112eb
2026-12-12T08:25:17.3989984Z 25fc495d474231cbc094fab5a4943d4d689112eb
2026-12-12T08:25:17.3999094Z Python 3.12.3
2026-12-12T08:25:17.4006003Z Linux 7.0.0-1018-aws
2026-12-12T08:25:17.4410661Z 8dbe56ba6607d8e5f7d1e1873b82deb5d0820646867183dcfa752c688fb2ef2d  host_plan.py
2026-12-12T08:25:17.4411900Z c32e0c1e5d96489cfc9a3ffc6a2887564a90bd65c635fc503a57eb0243c2e48f  host_process_observer.py
2026-12-12T08:25:17.4412810Z 9f40400940e2f1a4f5dbaa97d7c142f9e1dff37438aad379e0c96805cd990040  launch_worker_preview.py
2026-12-12T08:25:17.4413432Z 3b31e10715f62d2eb368177a631cda653ab1c390f74a5444d64a95af6ced971c  layer_correspondence.py
2026-12-12T08:25:17.4414025Z 97c2c4ccafd26259f506908c941fa0b148f2d963f5364a5a84f820bf88c5e79b  oci_preflight.py
2026-12-12T08:25:17.4414554Z 4fc2c01abfa65e59412c938e61151684a57b33f8a1b11bc7387c46329a487ef0  prepare_worker_bundle.py
2026-12-12T08:25:17.4415261Z 0a95c4cc007d267a6c81b8826b449b5744d77bb0ca3ea2a60e2d762bc16b8076  preview_evidence.py
2026-12-12T08:25:17.4415940Z 4709047b8aa418c041a185b97529c164b781d2d3f0c2b977c69eaada64a099fc  preview_startup.py
2026-12-12T08:25:17.4416619Z 516c71d2797ee918117fb2f89c736098994bb983ca646f96d09aacf58cf310f2  registry_metadata.py
2026-12-12T08:25:17.4417939Z 99714a0a65c8a28cc84f5982fb077b1dcc2e024a4e44700b1f92ff2a60936e00  rootfs_inventory.py
2026-12-12T08:25:17.4418842Z d6b091572a7d278b2d4154f6ff4bdfa48c13f8ceb9e90cbd3b0d8f13d58ea4db  supervisor_preflight.py
2026-12-12T08:25:17.4419552Z b6f7b61fb30cea3b52c959d5087a498ae9b58d212fa8c0d93a1978b736258a3b  test_host_process_observer.py
2026-12-12T08:25:17.4420249Z 11a74718e221ec5f8e4fd86647b49f88a06e7f38ddcf2fb1b53d62819b139d08  test_launch_worker_preview.py
2026-12-12T08:25:17.4421003Z e59ffe309dc65982c26d93fe85d6045e30918d354821c999decdc225d90bcd10  test_layer_correspondence.py
2026-12-12T08:25:17.4421574Z 919e4cd63b770cbf235f4147886e9362c2dfa622ee91f36b249d82e4ed9505fb  test_oci_preflight.py
2026-12-12T08:25:17.4422131Z ebd08587d74fb7b32404e8eb4e3dca9b7bc16f38b2d67af395d0b8fb2b3cd191  test_prepare_worker_bundle.py
2026-12-12T08:25:17.4422635Z 71d8b90bee4b832399f69fba0f6206e3b906a341f6555fcabc7f810cbd34669a  test_preview_evidence.py
2026-12-12T08:25:17.4423234Z 6edcd15c5148278dd6c5c196306f0fdb035e7b23abd383c02ec8834a0808c519  test_rootfs_inventory.py
2026-12-12T08:25:17.4423775Z 173aa2f2a8960ee1fbd742517d577f4b0b2dbe1c9c9ed508067a6f41106685a2  test_supervisor_preflight.py
2026-12-12T08:25:17.4424256Z 01b04b3a2e9d5d6323815287c9b32722ad11499078991ac2a00a771ba4148e82  test_worker_binding.py
2026-12-12T08:25:17.4424713Z 01615400a6e37b8bda3d933300920ff41bf2f9f511de8b85c6f1c75171fe7693  worker_binding.py
2026-12-12T08:25:17.4425408Z 5151d781a9250d8c371d94cdab2c38f4fd8045b8462509d77cd1e831f1a2f58a  worker_probe.py
2026-12-12T08:25:17.7486017Z test_exact_custody_file_set (test_preview_evidence.CustodyTests.test_exact_custody_file_set) ... ok
2026-12-12T08:25:17.7494011Z test_missing_and_extra_files_rejected (test_preview_evidence.CustodyTests.test_missing_and_extra_files_rejected) ... ok
2026-12-12T08:25:17.7508007Z test_modified_receipt_rejected (test_preview_evidence.CustodyTests.test_modified_receipt_rejected) ... ok
2026-12-12T08:25:17.7517152Z test_wrong_context_or_unknown_terminal_rejected (test_preview_evidence.CustodyTests.test_wrong_context_or_unknown_terminal_rejected) ... ok
2026-12-12T08:25:17.7518920Z test_clean_self_report_never_external_acceptance (test_preview_evidence.EvidenceTests.test_clean_self_report_never_external_acceptance) ... ok
2026-12-12T08:25:17.7520041Z test_exact_transaction_and_reordering (test_preview_evidence.EvidenceTests.test_exact_transaction_and_reordering) ... ok
2026-12-12T08:25:17.7521121Z test_known_mutation_and_forced_cleanup_fail (test_preview_evidence.EvidenceTests.test_known_mutation_and_forced_cleanup_fail) ... ok
2026-12-12T08:25:17.7522220Z test_launcher_remains_disabled (test_preview_evidence.EvidenceTests.test_launcher_remains_disabled) ... ok
2026-12-12T08:25:17.7523723Z test_misconfigured_unit_rejected_even_when_observation_agrees (test_preview_evidence.EvidenceTests.test_misconfigured_unit_rejected_even_when_observation_agrees) ... ok
2026-12-12T08:25:17.7524651Z test_missing_and_malformed_command_never_pass (test_preview_evidence.EvidenceTests.test_missing_and_malformed_command_never_pass) ... ok
2026-12-12T08:25:17.7525359Z test_nonzero_vs_missing_stopped_task (test_preview_evidence.EvidenceTests.test_nonzero_vs_missing_stopped_task) ... ok
2026-12-12T08:25:17.7531924Z test_transaction_omission_duplicate_foreign_origin_removal (test_preview_evidence.EvidenceTests.test_transaction_omission_duplicate_foreign_origin_removal) ... ok
2026-12-12T08:25:17.7548804Z test_unit_extra_controller_missing_field_and_wrong_pid (test_preview_evidence.EvidenceTests.test_unit_extra_controller_missing_field_and_wrong_pid) ... ok
2026-12-12T08:25:17.7550264Z test_unit_normalized_exact (test_preview_evidence.EvidenceTests.test_unit_normalized_exact) ... ok
2026-12-12T08:25:17.7551465Z test_exact_readback_and_time_normalization (test_preview_evidence.GuestReadbackTests.test_exact_readback_and_time_normalization) ... ok
2026-12-12T08:25:17.7552699Z test_normalized_observation_binds_actual_bytes (test_preview_evidence.GuestReadbackTests.test_normalized_observation_binds_actual_bytes) ... ok
2026-12-12T08:25:17.7553845Z test_raw_adverse_and_missing_fields (test_preview_evidence.GuestReadbackTests.test_raw_adverse_and_missing_fields) ... ok
2026-12-12T08:25:17.7555103Z test_reference_containerd_values_do_not_satisfy_preview (test_preview_evidence.GuestReadbackTests.test_reference_containerd_values_do_not_satisfy_preview) ... ok
2026-12-12T08:25:17.7556615Z test_remeasured_wrong_runtime_claims_rejected (test_preview_evidence.GuestReadbackTests.test_remeasured_wrong_runtime_claims_rejected) ... ok
2026-12-12T08:25:17.7557946Z test_runtime_record_bound_to_actual_guest_versions (test_preview_evidence.GuestReadbackTests.test_runtime_record_bound_to_actual_guest_versions) ... ok
2026-12-12T08:25:18.0371085Z test_actual_isolated_interpreter_flags (test_preview_evidence.StartupTests.test_actual_isolated_interpreter_flags) ... ok
2026-12-12T08:25:18.0375329Z test_duplicate_and_wrong_digest_rejected (test_preview_evidence.StartupTests.test_duplicate_and_wrong_digest_rejected) ... ok
2026-12-12T08:25:18.0381258Z test_exact_authority_binding (test_preview_evidence.StartupTests.test_exact_authority_binding) ... ok
2026-12-12T08:25:18.0386357Z test_exact_source_subset (test_preview_evidence.StartupTests.test_exact_source_subset) ... ok
2026-12-12T08:25:18.0389878Z test_isolation_flags_exact (test_preview_evidence.StartupTests.test_isolation_flags_exact) ... ok
2026-12-12T08:25:18.0393939Z test_missing_source_rejected (test_preview_evidence.StartupTests.test_missing_source_rejected) ... ok
2026-12-12T08:25:18.0403612Z test_mutation_and_extra_bytecode_rejected (test_preview_evidence.StartupTests.test_mutation_and_extra_bytecode_rejected) ... ok
2026-12-12T08:25:18.0409014Z test_recomputed_wrong_scope_record_rejected (test_preview_evidence.StartupTests.test_recomputed_wrong_scope_record_rejected) ... ok
2026-12-12T08:25:18.0418083Z test_symlink_hardlink_and_writable_mode_rejected (test_preview_evidence.StartupTests.test_symlink_hardlink_and_writable_mode_rejected) ... ok
2026-12-12T08:25:18.0428124Z test_bad_archive_identity (test_layer_correspondence.LayerTests.test_bad_archive_identity) ... ok
2026-12-12T08:25:18.0445231Z test_duplicate_observation_rejected (test_layer_correspondence.LayerTests.test_duplicate_observation_rejected) ... ok
2026-12-12T08:25:18.0460146Z test_independent_expected_rows_match (test_layer_correspondence.LayerTests.test_independent_expected_rows_match) ... ok
2026-12-12T08:25:18.0522157Z test_missing_extra_metadata_and_link_controls (test_layer_correspondence.LayerTests.test_missing_extra_metadata_and_link_controls) ... ok
2026-12-12T08:25:18.0538889Z test_only_root_mtime_normalized (test_layer_correspondence.LayerTests.test_only_root_mtime_normalized) ... ok
2026-12-12T08:25:18.0552522Z test_remeasured_substitution_rejected_and_retained (test_layer_correspondence.LayerTests.test_remeasured_substitution_rejected_and_retained) ... ok
2026-12-12T08:25:18.0558453Z test_equal_snapshots_satisfy_internal_predicate_only (test_layer_correspondence.PreservationTests.test_equal_snapshots_satisfy_internal_predicate_only) ... ok
2026-12-12T08:25:18.0559460Z test_layer_mismatch_fails (test_layer_correspondence.PreservationTests.test_layer_mismatch_fails) ... ok
2026-12-12T08:25:18.0560371Z test_missing_post_evidence_is_indeterminate (test_layer_correspondence.PreservationTests.test_missing_post_evidence_is_indeterminate) ... ok
2026-12-12T08:25:18.0561290Z test_missing_preservation_never_passes (test_layer_correspondence.PreservationTests.test_missing_preservation_never_passes) ... ok
2026-12-12T08:25:18.0562105Z test_post_mutation_fails (test_layer_correspondence.PreservationTests.test_post_mutation_fails) ... ok
2026-12-12T08:25:18.0562702Z test_real_launch_is_disabled (test_layer_correspondence.PreservationTests.test_real_launch_is_disabled) ... ok
2026-12-12T08:25:18.0572723Z test_records_bytes_metadata_and_symlinks_without_following (test_rootfs_inventory.RootfsInventoryTests.test_records_bytes_metadata_and_symlinks_without_following) ... ok
2026-12-12T08:25:18.0579483Z test_records_only_closed_hardlink_groups (test_rootfs_inventory.RootfsInventoryTests.test_records_only_closed_hardlink_groups) ... ok
2026-12-12T08:25:18.0584839Z test_rejects_nested_mounts_including_escaped_paths (test_rootfs_inventory.RootfsInventoryTests.test_rejects_nested_mounts_including_escaped_paths) ... ok
2026-12-12T08:25:18.0588309Z test_rejects_special_files (test_rootfs_inventory.RootfsInventoryTests.test_rejects_special_files) ... ok
2026-12-12T08:25:18.0595927Z test_resolves_usrmerge_and_absolute_links_within_guest (test_rootfs_inventory.RootfsInventoryTests.test_resolves_usrmerge_and_absolute_links_within_guest) ... ok
2026-12-12T08:25:18.0605848Z test_base_accepts_regular_paths_symlinks_and_owned_hardlinks (test_prepare_worker_bundle.PreparationTests.test_base_accepts_regular_paths_symlinks_and_owned_hardlinks) ... ok
2026-12-12T08:25:18.0629963Z test_base_rejects_escapes_special_files_and_unsafe_ancestors (test_prepare_worker_bundle.PreparationTests.test_base_rejects_escapes_special_files_and_unsafe_ancestors) ... ok
2026-12-12T08:25:18.0631137Z test_entrypoint_redirections_preserve_package_arguments (test_prepare_worker_bundle.PreparationTests.test_entrypoint_redirections_preserve_package_arguments) ... ok
2026-12-12T08:25:18.0637972Z test_entrypoint_shell_syntax (test_prepare_worker_bundle.PreparationTests.test_entrypoint_shell_syntax) ... ok
2026-12-12T08:25:18.0639798Z test_preview_and_configure_are_separate_policy_inputs (test_prepare_worker_bundle.PreparationTests.test_preview_and_configure_are_separate_policy_inputs) ... ok
2026-12-12T08:25:18.0787259Z test_bounds_output_and_reaps_child (test_launch_worker_preview.CaptureTests.test_bounds_output_and_reaps_child) ... ok
2026-12-12T08:25:18.2808583Z test_bounds_wait_after_both_streams_close (test_launch_worker_preview.CaptureTests.test_bounds_wait_after_both_streams_close) ... ok
2026-12-12T08:25:18.2949594Z test_captures_streams_and_exit_status (test_launch_worker_preview.CaptureTests.test_captures_streams_and_exit_status) ... ok
2026-12-12T08:25:18.2968011Z test_interruption_reaps_direct_child (test_launch_worker_preview.CaptureTests.test_interruption_reaps_direct_child) ... ok
2026-12-12T08:25:18.2972378Z test_malformed_population_is_indeterminate (test_launch_worker_preview.ReconciliationTests.test_malformed_population_is_indeterminate) ... ok
2026-12-12T08:25:18.2984397Z test_preserves_unreadable_or_unexpected_state (test_launch_worker_preview.ReconciliationTests.test_preserves_unreadable_or_unexpected_state) ... ok
2026-12-12T08:25:18.3498930Z test_quiesce_records_forced_kill (test_launch_worker_preview.ReconciliationTests.test_quiesce_records_forced_kill) ... ok
2026-12-12T08:25:18.3503445Z test_reconciles_one_known_stopped_task (test_launch_worker_preview.ReconciliationTests.test_reconciles_one_known_stopped_task) ... ok
2026-12-12T08:25:18.3509497Z test_requires_readonly_controller_switches_outside_unit (test_launch_worker_preview.ReconciliationTests.test_requires_readonly_controller_switches_outside_unit) ... ok
2026-12-12T08:25:18.3518932Z test_watchdog_requires_exact_limits_and_main_pid (test_launch_worker_preview.ReconciliationTests.test_watchdog_requires_exact_limits_and_main_pid) ... ok
2026-12-12T08:25:18.3528526Z Ran 61 tests in 0.605s
2026-12-12T08:25:18.3528873Z OK
2026-12-12T08:25:18.9484878Z SHA256 digest of uploaded artifact zip is 5c4ac188bb8e4c33357df782d1bb35cf8d34c57b26860399d5cba9a7443a7c29
2026-12-12T08:25:19.2796631Z Artifact host0-inert-source-tests.zip successfully finalized. Artifact ID 16607242599
```
