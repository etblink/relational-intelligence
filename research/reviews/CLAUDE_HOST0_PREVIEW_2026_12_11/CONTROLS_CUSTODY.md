# Claude HOST-0 preview review — original controls archive custody

2026-12-11 Pacific. Supplements [REPORT.md](REPORT.md) and [joint review disposition](../../freeze/host0/JOINT_PREVIEW_REVIEW.md). The owner supplied the previously missing original archive in a subsequent message. The historical joint disposition's archive-absent statement remains correct at its time of writing; this additive record supersedes that custody limitation only.

Original [ri-host0-review-controls.tar.gz](ri-host0-review-controls.tar.gz), preserved at 1dddba99d3b2ffb6bee35018832122dc9ec8b29a: 10,915 bytes, SHA-256 `ee7dce7ca166f4df5fa58e595821505b3d04491a2c1493afbb0cdf687f4681f3`, Git blob `aa1f1706bdfc2834ffc8b6ee400347999c5d2427`. Locally read uploaded bytes, computed both hashes, opened gzip/tar and read every regular file; 2 directories, 13 regular files, no link/special entries. No files executed. Original compressed bytes transferred as binary Git blob; returned object and remote path readback identities matched locally computed blob SHA. Compare confirmed only the archive was added in that commit.

## Per-member checksums (uncompressed bytes)

| Member | Bytes | SHA-256 |
|---|---:|---|
| controls/controls_misc.py | 2481 | 1c0d95cd9bb6986b9b5f0cc4af4de3c5d5cf964fb44eae028957d2f92c256136 |
| controls/controls_launch.py | 4749 | 7492bea05838ff8b12a944192b4e4b91518cb16d0c4acf7ab3970b9dd1d44f9a |
| controls/controls_provenance.py | 4635 | 18a440483491152f9543a7f7b42d93ee2f7806f8c0be84b50cd1a1dd4e5fe9fd |
| controls/fixture.py | 4606 | ed755ac41aa803ad5182674d83f74c5de8891a799ce79f090a1980aedadff275 |
| controls/fake_runc.sh | 1177 | 9edbb0914a6dc8ee9a8106e1ccb7c7dea77dfef527bf5d868663eec20622ad09 |
| controls/layer_reference.py | 3248 | 5db1c60c86599bc0d158e44833025b62e593b94b3e29cf2fd54ec6d730fd9dad |
| controls/controls_apt.py | 3059 | bc626f409ec0d9075e44bbbbf7f2301b020b76194624e9a0578599d3cc910abc |
| logs/controls_launch.txt | 5701 | 3ceb3f4db4f8a3d91db2982113a7bafc1d3a88f04cf774e8366c98975328f02b |
| logs/controls_apt.txt | 1254 | 5c78ffd3169714fe5fc1330cc327f388caabcb4ebc351d742d7c1b97f6a1cf9a |
| logs/tests_existing.txt | 261 | a93548155dc51e3af8893735cc48408a5db050df95e7c79a499ec8d4f1e9839d |
| logs/ENVIRONMENT.txt | 686 | dd9a9fafeeee1220b4df2fdbd37bed0155da494614186f117985942952fa044c |
| logs/controls_misc.txt | 549 | 2292e829cb06a47684118263c7e59c0c1581754e8117d04b22f68b4884870d41 |
| logs/controls_provenance.txt | 1173 | 2abdff89811f3171ee4559b6c70d5444e14a05086808208a9387122273298a34 |

## What the archive corroborates

- C2/C2b: substituted fixture filesystem accepted with new measured digest; C3 rejects stale digest; C4 shows reproducibility limitations; C5 reference detects fixture differences. Prototype is not a production layer validator.
- H7: log reports launch True, preview-passed, post digest unequal. H1 positive; H2–H6 and H8–H10 do not pass. Harness patches lock and runtime hashes, mocks cgroup/systemd observations and uses a fake executable; not actual runc behavior or real guest evidence.
- Existing-suite log contains two 57-test summaries with one error each; not full traceback or raw unit test output. Report identifies observer environment limitation. APT log supports four-row parser replay and malformed controls; also records acceptance of a synthetic two-origin Inst line (one row). Do not infer that exact transaction comparison was bypassed; record grammar permissiveness as a targeted parser control. C7b's read-only mount trial has no dedicated log or replay script in this archive. Report-only claim remains report-only. Package bodies, registry layer, historical signature verification and full raw per-attempt receipts are not included.
- Environment log names source revisions and reviewer sandbox, not target guest.

## Replay safety and next boundary

Historical scripts are preserved as evidence, not executable operational instructions. They hardcode reviewer-specific paths (including /root/ri_ctl/work, /run/<task-id>), delete fixture trees, manipulate modes/owners and invoke a stub executable and host APT simulation. Do not run verbatim on RI-HOST0 or a shared host. Adapt into independently reviewed, temporary-directory-only inert fixtures and mock all real host/runtime side effects; preserve original archive unchanged. Source-only checks may be prepared under existing L1, never actual preview or LAB-0. No new replay performed during this custody step. P0-R1 consolidated repair plan unchanged; no qualification or operational authorization.
