# HOST-0 P0-R1 — startup and evidence source checkpoint

2026-12-11 Pacific. **TARGETED_CI_GREEN / P0-R1_INCOMPLETE / PREVIEW_DISABLED / FZ-PRECHECK_BLOCKED.** Owner authorized resume from [previous checkpoint](P0_R1_SOURCE_CHECKPOINT.md), controlling [joint repair plan](JOINT_PREVIEW_REVIEW.md). Exact tested [ff50cf808aa309344f4840394538daa5236b7229](https://github.com/etblink/relational-intelligence/commit/ff50cf808aa309344f4840394538daa5236b7229); [run 48949267356](https://github.com/etblink/relational-intelligence/actions/runs/48949267356), job 150552330210, success. Python 3.12.3, Ubuntu 24.04, Linux 7.0.0-1020-azure. 23 new tests plus 32 prior targeted tests = 55/55. Not full historical 57-test suite, not target guest test, no live OCI task, LAB-0 or new authority.

| Exact source | Git blob |
|---|---|
| preview_startup.py | 581f17199a80c8e49b6a66ff753c165f7b74234d |
| preview_evidence.py | a3b2be578d749e19344d34e647c4592b6d0d536b |
| test_preview_evidence.py | dd2ad0dcaa64bf479b6cbb70a232aaeb39d2cd3d |
| launch_worker_preview.py | 87b59af7d95d2d6cf87344e80a6a2d32d2ed52fe |
| layer_correspondence.py | fb6fbbecae859c513fd2c77bc19d340ab2b6ff3e |
| test_layer_correspondence.py | f0470fc97cbb796e7e5bf83ba6e88059c370ef55 |
| .github/workflows/ri-host0-source-tests.yml | 8bcdfba2d51df94b82a5093fa0da0c93ae610315 |

## New source predicates and explicit ceilings

- [preview_startup.py](preview_startup.py): strict bounded JSON records (duplicate field rejection, exact keys and externally supplied digest); scoped authorization record validates phase preview, exact task/boot/stage, validity interval, commit, input and external-evidence pins. No owner authorization is created; the independently authenticated digest and authority are prerequisites. Exact flat seven-file staged source set (not repository checkout), protected metadata, regular files with single link, no symlink or extra file/cache/bytecode, read-before/after identity and SHA-256. Startup checks isolated/no-site/no-user-site/ignore-environment/no-bytecode flags, canonical root-owned interpreter identity and manifest/entrypoint binding. Tested actual Python -I -S -B via inert runpy definition load and flag check, NOT a production launcher/bootstrap or pre-start interpreter/stdlib authentication. No local imports or task execution in startup verifier. Installed runtime/stdlib, bootstrap and ancestor integrity need independent pre-start evidence. Quiescent trusted-root assumption; not hostile-root defense.
- [preview_evidence.py](preview_evidence.py): exact normalized unit contract and observation match (controller set, subgroup, watchdog limits, identity, UID/core, bounding-set readback, absolute isolated argv, read-only paths, PID and observer cgroup, raw evidence digest). No claim of parsing or enforcing actual systemd output; actual version/property names, capability policy, exact unit and executable argv must be independently reviewed, not inferred. Internal receipt assessment distinguishes observed nonzero exit and forced cleanup/mutation (FAIL) from missing command/stopped-task/post evidence (INDETERMINATE); clean self-report may be internal PASS only, external state always INDETERMINATE, T2 NOT_EVALUATED. Launcher integrates this internal assessment but remains stopped before any side effects by PREVIEW_SOURCE_READY=False. Startup/unit/authorization/custody checks not yet wired into operational launch or external adjudication. No executable unit supplied.
- Independent bounded transaction check compares exact 32 unique planned package/arch tuples to strict local-deb Inst rows; rejects changed/missing/duplicate rows, foreign architecture/origin, removals/purges. Ignores other output lines, including Conf; grammar checked on synthetic fixtures, not actual Ubuntu base APT. Independent custody check validates a separately authenticated seal against exact 25 required evidence files, each digest, task/boot/authority/unit and claimed terminal/absence fields. This checks bytes and record coherence only: does not verify the issuer, raw terminal evidence content, receipt's substantive correctness or independently recompute authority from the files. Actual independent capture and off-guest seal remain prerequisites.
- Negative controls include mutation/extra module/bytecode/cache/missing source, symlink/hardlink/writable source, missing flags (actual inert subprocess), remeasured wrong authority, invalid boot/time/task/phase/path, duplicate JSON/digest, wrong unit/extra controller/invalid PID/type, H2/H4 distinction, unknown signal/cleanup/command limitations, missing/extra/modified evidence, wrong context and absent terminal evidence, parser failures and launch refusal. Existing 32 tests preserved. No verbatim Claude harness execution. No real extraction or actual guest observations.
- Six automatic intermediate CI runs also succeeded on the earlier 32-test workflow (metadata checked, not replayed): 48948926845, 48949028313, 48949059540, 48949170697, 48949227810, 48949255184. Only the combined 55-test run establishes the new controls.

## Next justified boundary, not a new gate

Do not flip launch stop. Remaining source integration: exact staged bootstrap/external pre-start verification and one-attempt authorization, explicit bound receipt context and timestamps, independently captured and parsed actual guest unit properties, runtime and dependency pins, external adjudication incl raw terminal observation and raw APT output. Actual production layer-to-tree replay and J06 owner base-trust decision remain open. The current source checks are reusable building blocks, not completion of J03/J04/J05. Avoid drafting imaginary guest property values; obtain a minimal read-only guest inventory before finalizing unit representation. No creation/start of a guest service, package installation, elevation, or guest task authorization implied. Review this exact checkpoint with Claude/Grok if useful, but final consolidated re-review only after integration and guest-specific evidence. Maintain historic source baseline, original reviews and custody records. Main unchanged (f2345cab9bf73d3da8bc57a0e703161693b917a3); no qualification promotion.

## Actual CI evidence

Artifact 16606166489, provider SHA256 a83f73bdaf47910686121eca43882971836cd3cd194fafe9835eadfb4e5b83e9, 2700 bytes, expiry 2027-03-12T07:52:40Z. Not independently downloaded/rehashed. Selected decoded log excerpt:
```text
2026-12-12T07:52:46.0794960Z ff50cf808aa309344f4840394538daa5236b7229
2026-12-12T07:52:46.1651286Z ff50cf808aa309344f4840394538daa5236b7229
2026-12-12T07:52:46.1660612Z Python 3.12.3
2026-12-12T07:52:46.1668701Z Linux 7.0.0-1020-azure
2026-12-12T07:52:46.1686606Z 8dbe56ba6607d8e5f7d1e1873b82deb5d0820646867183dcfa752c688fb2ef2d  host_plan.py
2026-12-12T07:52:46.1689815Z c32e0c1e5d96489cfc9a3ffc6a2887564a90bd65c635fc503a57eb0243c2e48f  host_process_observer.py
2026-12-12T07:52:46.1692775Z fe83acbca21559be3cb1322152fba69617f131b94df0bbceaa2bede4f46e803b  launch_worker_preview.py
2026-12-12T07:52:46.1695733Z 3b31e10715f62d2eb368177a631cda653ab1c390f74a5444d64a95af6ced971c  layer_correspondence.py
2026-12-12T07:52:46.1699002Z 97c2c4ccafd26259f506908c941fa0b148f2d963f5364a5a84f820bf88c5e79b  oci_preflight.py
2026-12-12T07:52:46.1702194Z 4fc2c01abfa65e59412c938e61151684a57b33f8a1b11bc7387c46329a487ef0  prepare_worker_bundle.py
2026-12-12T07:52:46.1704691Z e660ed3b51105a604cdc97923741349c02a2584c6b3d583f25d2f3fdd0ae3211  preview_evidence.py
2026-12-12T07:52:46.1707318Z 5221984265f30c2b4e638087d178f4cb4f6378692acbbdf71190ca92269cc5d0  preview_startup.py
2026-12-12T07:52:46.1709759Z 516c71d2797ee918117fb2f89c736098994bb983ca646f96d09aacf58cf310f2  registry_metadata.py
2026-12-12T07:52:46.1712029Z 99714a0a65c8a28cc84f5982fb077b1dcc2e024a4e44700b1f92ff2a60936e00  rootfs_inventory.py
2026-12-12T07:52:46.1714372Z d6b091572a7d278b2d4154f6ff4bdfa48c13f8ceb9e90cbd3b0d8f13d58ea4db  supervisor_preflight.py
2026-12-12T07:52:46.1716914Z b6f7b61fb30cea3b52c959d5087a498ae9b58d212fa8c0d93a1978b736258a3b  test_host_process_observer.py
2026-12-12T07:52:46.1719698Z a424f08e3cbb8dfb0294d1b9d6511f7373e141b700d8cd3591f80b230e262814  test_launch_worker_preview.py
2026-12-12T07:52:46.1722240Z e59ffe309dc65982c26d93fe85d6045e30918d354821c999decdc225d90bcd10  test_layer_correspondence.py
2026-12-12T07:52:46.1724643Z 919e4cd63b770cbf235f4147886e9362c2dfa622ee91f36b249d82e4ed9505fb  test_oci_preflight.py
2026-12-12T07:52:46.1727309Z ebd08587d74fb7b32404e8eb4e3dca9b7bc16f38b2d67af395d0b8fb2b3cd191  test_prepare_worker_bundle.py
2026-12-12T07:52:46.1729795Z 712bb33f7c992dbfef7b61e5200c7adf82b3cc1a0963c489562b60053cc3f661  test_preview_evidence.py
2026-12-12T07:52:46.1732185Z 6edcd15c5148278dd6c5c196306f0fdb035e7b23abd383c02ec8834a0808c519  test_rootfs_inventory.py
2026-12-12T07:52:46.1734605Z 173aa2f2a8960ee1fbd742517d577f4b0b2dbe1c9c9ed508067a6f41106685a2  test_supervisor_preflight.py
2026-12-12T07:52:46.1736888Z 01b04b3a2e9d5d6323815287c9b32722ad11499078991ac2a00a771ba4148e82  test_worker_binding.py
2026-12-12T07:52:46.1739152Z 01615400a6e37b8bda3d933300920ff41bf2f9f511de8b85c6f1c75171fe7693  worker_binding.py
2026-12-12T07:52:46.1741464Z 5151d781a9250d8c371d94cdab2c38f4fd8045b8462509d77cd1e831f1a2f58a  worker_probe.py
2026-12-12T07:52:46.2646354Z test_exact_custody_file_set (test_preview_evidence.CustodyTests.test_exact_custody_file_set) ... ok
2026-12-12T07:52:46.2658140Z test_missing_and_extra_files_rejected (test_preview_evidence.CustodyTests.test_missing_and_extra_files_rejected) ... ok
2026-12-12T07:52:46.2675438Z test_modified_receipt_rejected (test_preview_evidence.CustodyTests.test_modified_receipt_rejected) ... ok
2026-12-12T07:52:46.2687088Z test_wrong_context_or_unknown_terminal_rejected (test_preview_evidence.CustodyTests.test_wrong_context_or_unknown_terminal_rejected) ... ok
2026-12-12T07:52:46.2691722Z test_clean_self_report_never_external_acceptance (test_preview_evidence.EvidenceTests.test_clean_self_report_never_external_acceptance) ... ok
2026-12-12T07:52:46.2696090Z test_exact_transaction_and_reordering (test_preview_evidence.EvidenceTests.test_exact_transaction_and_reordering) ... ok
2026-12-12T07:52:46.2700432Z test_known_mutation_and_forced_cleanup_fail (test_preview_evidence.EvidenceTests.test_known_mutation_and_forced_cleanup_fail) ... ok
2026-12-12T07:52:46.2703973Z test_launcher_remains_disabled (test_preview_evidence.EvidenceTests.test_launcher_remains_disabled) ... ok
2026-12-12T07:52:46.2707756Z test_misconfigured_unit_rejected_even_when_observation_agrees (test_preview_evidence.EvidenceTests.test_misconfigured_unit_rejected_even_when_observation_agrees) ... ok
2026-12-12T07:52:46.2712404Z test_missing_and_malformed_command_never_pass (test_preview_evidence.EvidenceTests.test_missing_and_malformed_command_never_pass) ... ok
2026-12-12T07:52:46.2715561Z test_nonzero_vs_missing_stopped_task (test_preview_evidence.EvidenceTests.test_nonzero_vs_missing_stopped_task) ... ok
2026-12-12T07:52:46.2719292Z test_transaction_omission_duplicate_foreign_origin_removal (test_preview_evidence.EvidenceTests.test_transaction_omission_duplicate_foreign_origin_removal) ... ok
2026-12-12T07:52:46.2723136Z test_unit_extra_controller_missing_field_and_wrong_pid (test_preview_evidence.EvidenceTests.test_unit_extra_controller_missing_field_and_wrong_pid) ... ok
2026-12-12T07:52:46.2726129Z test_unit_normalized_exact (test_preview_evidence.EvidenceTests.test_unit_normalized_exact) ... ok
2026-12-12T07:52:46.4899405Z test_actual_isolated_interpreter_flags (test_preview_evidence.StartupTests.test_actual_isolated_interpreter_flags) ... ok
2026-12-12T07:52:46.4904639Z test_duplicate_and_wrong_digest_rejected (test_preview_evidence.StartupTests.test_duplicate_and_wrong_digest_rejected) ... ok
2026-12-12T07:52:46.4911164Z test_exact_authority_binding (test_preview_evidence.StartupTests.test_exact_authority_binding) ... ok
2026-12-12T07:52:46.4918869Z test_exact_source_subset (test_preview_evidence.StartupTests.test_exact_source_subset) ... ok
2026-12-12T07:52:46.4922806Z test_isolation_flags_exact (test_preview_evidence.StartupTests.test_isolation_flags_exact) ... ok
2026-12-12T07:52:46.4929526Z test_missing_source_rejected (test_preview_evidence.StartupTests.test_missing_source_rejected) ... ok
2026-12-12T07:52:46.4944173Z test_mutation_and_extra_bytecode_rejected (test_preview_evidence.StartupTests.test_mutation_and_extra_bytecode_rejected) ... ok
2026-12-12T07:52:46.4952277Z test_recomputed_wrong_scope_record_rejected (test_preview_evidence.StartupTests.test_recomputed_wrong_scope_record_rejected) ... ok
2026-12-12T07:52:46.4965093Z test_symlink_hardlink_and_writable_mode_rejected (test_preview_evidence.StartupTests.test_symlink_hardlink_and_writable_mode_rejected) ... ok
2026-12-12T07:52:46.4975591Z test_bad_archive_identity (test_layer_correspondence.LayerTests.test_bad_archive_identity) ... ok
2026-12-12T07:52:46.4995817Z test_duplicate_observation_rejected (test_layer_correspondence.LayerTests.test_duplicate_observation_rejected) ... ok
2026-12-12T07:52:46.5014116Z test_independent_expected_rows_match (test_layer_correspondence.LayerTests.test_independent_expected_rows_match) ... ok
2026-12-12T07:52:46.5080824Z test_missing_extra_metadata_and_link_controls (test_layer_correspondence.LayerTests.test_missing_extra_metadata_and_link_controls) ... ok
2026-12-12T07:52:46.5104503Z test_only_root_mtime_normalized (test_layer_correspondence.LayerTests.test_only_root_mtime_normalized) ... ok
2026-12-12T07:52:46.5121664Z test_remeasured_substitution_rejected_and_retained (test_layer_correspondence.LayerTests.test_remeasured_substitution_rejected_and_retained) ... ok
2026-12-12T07:52:46.5127305Z test_equal_snapshots_satisfy_internal_predicate_only (test_layer_correspondence.PreservationTests.test_equal_snapshots_satisfy_internal_predicate_only) ... ok
2026-12-12T07:52:46.5132277Z test_layer_mismatch_fails (test_layer_correspondence.PreservationTests.test_layer_mismatch_fails) ... ok
2026-12-12T07:52:46.5136390Z test_missing_post_evidence_is_indeterminate (test_layer_correspondence.PreservationTests.test_missing_post_evidence_is_indeterminate) ... ok
2026-12-12T07:52:46.5141435Z test_missing_preservation_never_passes (test_layer_correspondence.PreservationTests.test_missing_preservation_never_passes) ... ok
2026-12-12T07:52:46.5145626Z test_post_mutation_fails (test_layer_correspondence.PreservationTests.test_post_mutation_fails) ... ok
2026-12-12T07:52:46.5149469Z test_real_launch_is_disabled (test_layer_correspondence.PreservationTests.test_real_launch_is_disabled) ... ok
2026-12-12T07:52:46.5154358Z test_records_bytes_metadata_and_symlinks_without_following (test_rootfs_inventory.RootfsInventoryTests.test_records_bytes_metadata_and_symlinks_without_following) ... ok
2026-12-12T07:52:46.5161596Z test_records_only_closed_hardlink_groups (test_rootfs_inventory.RootfsInventoryTests.test_records_only_closed_hardlink_groups) ... ok
2026-12-12T07:52:46.5169982Z test_rejects_nested_mounts_including_escaped_paths (test_rootfs_inventory.RootfsInventoryTests.test_rejects_nested_mounts_including_escaped_paths) ... ok
2026-12-12T07:52:46.5174540Z test_rejects_special_files (test_rootfs_inventory.RootfsInventoryTests.test_rejects_special_files) ... ok
2026-12-12T07:52:46.5186137Z test_resolves_usrmerge_and_absolute_links_within_guest (test_rootfs_inventory.RootfsInventoryTests.test_resolves_usrmerge_and_absolute_links_within_guest) ... ok
2026-12-12T07:52:46.5201195Z test_base_accepts_regular_paths_symlinks_and_owned_hardlinks (test_prepare_worker_bundle.PreparationTests.test_base_accepts_regular_paths_symlinks_and_owned_hardlinks) ... ok
2026-12-12T07:52:46.5229160Z test_base_rejects_escapes_special_files_and_unsafe_ancestors (test_prepare_worker_bundle.PreparationTests.test_base_rejects_escapes_special_files_and_unsafe_ancestors) ... ok
2026-12-12T07:52:46.5233670Z test_entrypoint_redirections_preserve_package_arguments (test_prepare_worker_bundle.PreparationTests.test_entrypoint_redirections_preserve_package_arguments) ... ok
2026-12-12T07:52:46.5238971Z test_entrypoint_shell_syntax (test_prepare_worker_bundle.PreparationTests.test_entrypoint_shell_syntax) ... ok
2026-12-12T07:52:46.5243164Z test_preview_and_configure_are_separate_policy_inputs (test_prepare_worker_bundle.PreparationTests.test_preview_and_configure_are_separate_policy_inputs) ... ok
2026-12-12T07:52:46.5552495Z test_bounds_output_and_reaps_child (test_launch_worker_preview.CaptureTests.test_bounds_output_and_reaps_child) ... ok
2026-12-12T07:52:46.7574669Z test_bounds_wait_after_both_streams_close (test_launch_worker_preview.CaptureTests.test_bounds_wait_after_both_streams_close) ... ok
2026-12-12T07:52:46.7739350Z test_captures_streams_and_exit_status (test_launch_worker_preview.CaptureTests.test_captures_streams_and_exit_status) ... ok
2026-12-12T07:52:46.7760240Z test_interruption_reaps_direct_child (test_launch_worker_preview.CaptureTests.test_interruption_reaps_direct_child) ... ok
2026-12-12T07:52:46.7764881Z test_malformed_population_is_indeterminate (test_launch_worker_preview.ReconciliationTests.test_malformed_population_is_indeterminate) ... ok
2026-12-12T07:52:46.7794867Z test_preserves_unreadable_or_unexpected_state (test_launch_worker_preview.ReconciliationTests.test_preserves_unreadable_or_unexpected_state) ... ok
2026-12-12T07:52:46.8309219Z test_quiesce_records_forced_kill (test_launch_worker_preview.ReconciliationTests.test_quiesce_records_forced_kill) ... ok
2026-12-12T07:52:46.8319253Z test_reconciles_one_known_stopped_task (test_launch_worker_preview.ReconciliationTests.test_reconciles_one_known_stopped_task) ... ok
2026-12-12T07:52:46.8324516Z test_requires_readonly_controller_switches_outside_unit (test_launch_worker_preview.ReconciliationTests.test_requires_readonly_controller_switches_outside_unit) ... ok
2026-12-12T07:52:46.8337125Z test_watchdog_requires_exact_limits_and_main_pid (test_launch_worker_preview.ReconciliationTests.test_watchdog_requires_exact_limits_and_main_pid) ... ok
2026-12-12T07:52:46.8348268Z Ran 55 tests in 0.571s
2026-12-12T07:52:46.8349243Z OK
2026-12-12T07:52:47.5027181Z SHA256 digest of uploaded artifact zip is a83f73bdaf47910686121eca43882971836cd3cd194fafe9835eadfb4e5b83e9
2026-12-12T07:52:47.8559723Z Artifact host0-inert-source-tests.zip successfully finalized. Artifact ID 16606166489
```
