# HOST-0 P0-R1: targeted independent reassessment

Dec 12, 2026 · @Evan Kotler

## Verdicts

The two repairs that mattered most, filesystem correspondence (J01) and post-run preservation (J02), hold in source: every substitution and mutation counterexample I reran is now rejected. The preview is still not ready to be authorized, for one executable defect and four small repairs; none needs a new verification subsystem, and most of the remaining verification can be done with coreutils and `systemctl` by someone other than the supervisor.

| Question | Verdict | Basis |
| --- | --- | --- |
| Source readiness to request preview authorization | REVISE\_REQUIRED | Layer correspondence and preservation code: ACCEPT\_SCOPED\_SOURCE. Blocking: the unit contract's `python -I -S -B` cannot import the launcher's sibling modules (reproduced). Four further small repairs in section 5 |
| Guest-side prerequisites | NOT\_EVALUATED | Only owner-relayed screenshots exist. No extracted tree, unit definition, runtime inventory or live property sample has been observed by an independent party |
| Execution readiness (one preview attempt) | BLOCKED | `PREVIEW_SOURCE_READY=False` stays in force; source repairs, guest prerequisites and the owner's base-image decision are open. I did not bypass the stop |
| Readiness for worker configuration | BLOCKED | Needs an accepted, adjudicated preview, plus review of the configure phase and 27 packages' maintainer scripts, which is not in scope here |
| Readiness for HOST-1 screening | BLOCKED | Later stages are not evidenced by earlier green runs |

The base-image decision is the owner's. My assessment, in section 8, is that the exact digest chain is an adequate initial-data anchor under T2 if the owner accepts it in writing, and that a publisher signature is not scientifically necessary at this stage.

The verification architecture is mostly proportionate to T2, but about half of the new startup and evidence code validates six draft JSON record types that nothing produces. Section 6 says which of it to keep, which to replace with a short external procedure, and which to stop extending.

## Reviewer, revisions and evidence inspected

Reviewer: Claude (Sonnet 5.5, `claude-sonnet-5-5`), the same model family and conversation lineage as the earlier review of `72e651e`; this is a targeted regression review, not a blind one. Review date 2026-12-12. Everything was read-only; the repository, guest and launcher were not touched.

| Item | Pin |
| --- | --- |
| Canonical baseline | `f2345cab9bf73d3da8bc57a0e703161693b917a3` |
| Original executable revision | `72e651e9662bb674289e31a359c042ad1842f079` |
| Current source | `5543637850c58d45d1ff796588f7c5a1066f3a10`, `research/freeze/host0` (50 commits after the original, which is an ancestor; 17 files, 2,270 insertions, 25 deletions) |
| Consolidation record | `71e0881320a6ea6b1cfac476218164d334e43dd5`, `P0_R1_CONSOLIDATION.md` (Git tree extracted and read) |
| Unchanged since the first review | `prepare_worker_bundle.py` `72968751`, `rootfs_inventory.py` `00084c14`, `prepare_worker_inside.sh` `e7f6de51`, `worker-packages.lock.json` `faed5e2f`, `host_process_observer.py` `10747fac`, `worker_binding.py` `bc1da155` |
| Changed or new, re-hashed with `git hash-object` after copying | `launch_worker_preview.py` `5cb01baf`, `layer_correspondence.py` `fb6fbbec`, `preview_evidence.py` `2d21f291`, `preview_startup.py` `9c4a16b3` |

**Read:** `JOINT_PREVIEW_REVIEW.md`, `P0_R1_CONSOLIDATION.md`, `RUNTIME_ARCHIVE_AUTHENTICATION.md`, `P0_R1_RUNTIME_BINDING_CHECKPOINT.md`, `LOCAL_GUEST_READONLY_CONTINUATION.md`, the T2 disposition at the baseline, `L1_BUILD_BOUNDARY.md`, and the source of the seven files that make up the preview path. `P0_R1_SOURCE_CHECKPOINT.md`, `P0_R1_STARTUP_EVIDENCE_CHECKPOINT.md`, `P0_R1_GUEST_READBACK_CHECKPOINT.md` and issue #32 were not read in full; I relied on the consolidation record's summary of them.

**CI runs.** I could not open the six GitHub Actions pages: the fetch tool refused the URLs and `gh` returned HTTP 403 for this repository. The decoded log excerpts committed in the repository records (runs 48952556727, 48952921324 and 48953473566) were read as the authors' own statements. Runs 48948562681, 48949267356 and 48952111144 were not seen at all; I know them only from your request. The intermediate red runs 48952485844 and 48952872632 are known only from the records that describe them. Nothing here independently confirms that those jobs ran or what they printed.

**My earlier archive.** The joint record says it never received `ri-host0-review-controls.tar.gz`. It was delivered to the user in the earlier session (SHA-256 `ee7dce7ca166f4df5fa58e595821505b3d04491a2c1493afbb0cdf687f4681f3`). This reassessment's controls are new scripts built against the new source; the attached archive replaces nothing.

## Disposition of the original joint findings

Two findings are resolved at source level (J01, J02, with the live observations they still owe), four are partly resolved, one stays an owner decision, and two need no code under T2. "Resolved at source level" means the repository's own predicates reject my counterexamples on synthetic fixtures; it does not mean the guest enforces anything.

| ID | Disposition | What I observed | What is left |
| --- | --- | --- | --- |
| J01 Layer correspondence | **Resolved at source level**, plus an outstanding live observation | `compare_layer` rebuilds the expected inventory from the tarball and compares it with the measured tree. My original substitution (replaced `cmp`, added setuid file, changed owner) is rejected even when the operator re-measures the digest. Eight further single-change variants (content, mode, file mtime, extra directory, missing file, symlink target, broken hardlink pair, added xattr) are rejected, and so is a Python tarfile extraction of the same layer. Two honest GNU tar extractions give the same reference digest | Real-layer equality: the 3,443-entry reference is claimed by CI but I could not reproduce it, and no real tree has been measured against it. The extraction command appears nowhere in the source or records. The pinned value is the extraction-dependent observed digest, not the reference digest (section 5, R2) |
| J02 Pre/post preservation | **Resolved at source level** for the rootfs; partly for the rest | `record_post_measurement` re-measures rootfs, inputs, plan, config and entrypoint after cleanup. Written file or changed content in the rootfs gives FAIL and `preview-passed` is false. Evidence files are retained under `before-*` and `after-*` names | A definite change to dpkg status, plan, config or a package is labelled INDETERMINATE rather than FAIL (still blocks a pass). The end-to-end H7 replay with a fake runc was **not rerun**: it would need `PREVIEW_SOURCE_READY` changed, which I will not do |
| J03 Startup and invocation | **Partly resolved; one executable defect; external requirement** | The exact seven-file source set, a planted `__pycache__` and a shadowing `json.py` are all rejected by `verify_source_subset`. The interpreter hash `6aadb2fd…` is recorded as matching an authenticated package member (the repository's CI claim; not rerun by me) | The unit contract requires `python -I -S -B`, under which the launcher cannot import its own modules (reproduced). The launcher never calls the startup checks and its receipt carries no authorization, boot or source identity. Pre-start verification has to be done by someone other than the supervisor |
| J04 Unit definition and readback | **Partly resolved; outstanding live observation** | The 16 property names are confirmed on the guest against `containerd.service`. `verify_systemd_readback` is exact and fail-closed, and the launcher calls it before any input is read | No unit text or `systemd-run` command is committed. The value format for the actual unit (non-empty `ReadOnlyPaths`, `DelegateControllers`, `RuntimeMaxUSec` of 2 minutes) has not been observed. `validate_unit_observation` is not called by the launcher and duplicates the raw readback |
| J05 Custody and states | **Partly resolved at source; external requirement** | `assess_internal` reports PASS, FAIL or INDETERMINATE for execution, cleanup, preservation and signal; a runc exit of 3 is FAIL, missing status is INDETERMINATE (my H4 and H2) | Binding a receipt to an authorization, boot and source set, and sealing the evidence directory, belongs to the external observer. No producer exists for the custody record |
| J06 Base trust | **External authorization requirement** | Chain re-verified offline (section 8). The receipt records `publisher_authentication: NOT_ESTABLISHED_BY_THIS_PROCESS` | The owner's decision |
| J07 Runtime defaults | **Unnecessary to change within T2**; documentation owed | `prepare_worker_bundle.py` is byte-identical to the first review, so the unstated runc defaults, eight capabilities and rootful no-userns design are as I described them | One written paragraph that these are accepted assumptions. Adding seccomp, masked paths or a capability reduction would be T3 work |
| J08 APT preview | **Partly resolved; outstanding live observation; external requirement** | `verify_transaction` accepts real APT 2.8.4 output for a 32-row plan and rejects a missing row, an extra row, a changed version, a removal line, empty output and a foreign origin marker. It is not wired into the launcher | The guest base image's APT version is unobserved; the `Inst` grammar was tested on 2.8.4 only. The adjudicator runs the recomputation from the raw `preview.stdout` |
| J09 Lifecycle | **Resolved at source as reviewed**; live observation owed | Nothing changed; the fail-closed cases from my first review still stand. `KillMode=control-group` remains | A mount exactly at the staging root is still not rejected (`rootfs_inventory.py` unchanged). Under T2 recording the staging mount line in the external capture is enough; no code change needed |

## Independent verification results and limitations

I ran the repository's tests and 54 inert expectations of my own against the exact `5543637` source; 53 matched and one is a finding. Everything ran in a Linux sandbox (Ubuntu 24.04.5, Python 3.12.3 and 3.13.18, APT 2.8.4, cgroup v1/hybrid), not on the RI-HOST0 guest. These results show how the source behaves, not what the guest enforces. `launch()` was called once, only to confirm that it still refuses; no runc, container or service was started.

| Check | Result |
| --- | --- |
| Full host0 suite, `python3 -B -m unittest discover` | 102 run, 101 pass, 1 error under both 3.12.3 and 3.13.18. The error is the same `test_host_process_observer` cgroup-v2 case as before (this sandbox has a multi-row `/proc/self/cgroup`); it is an environment limit and stays unperformed here |
| The eight test modules other than the observer test | 99 run, 99 pass |
| Test-method counts in the files | 32 in the layer, launcher, bundle and inventory tests and 65 with the evidence tests, matching the 32/32 and 65/65 claims in your request. Whether those CI jobs ran is not confirmed (section 2) |
| Source blobs copied for the controls | All four changed files match the pinned Git blob IDs |
| `launch()` stop | Raises `P0-R1 source preparation incomplete: guest preview unauthorized` |
| J01 substitution and variants (original C2 and eight others) | All rejected as `layer-to-tree mismatch`; the honest tree is accepted; root mtime alone is accepted by design |
| J01 reproducibility (original C4) | Two GNU tar extractions 1.2 s apart: identical `layer_reference_sha256`, different observed digests. The second honest tree is rejected under the first tree's pin. A Python `tarfile` extraction mismatches at the `bin` symlink |
| J02 post-run mutation, calling `record_post_measurement` on real fixture trees (no runc) | Unmutated: PASS and `preview-passed` true. Rootfs file added or changed: FAIL, not passed. dpkg status, plan, config, a package, a missing base layer, or a root-mtime touch: INDETERMINATE, not passed. The one mismatch with my own expectation is that a definite dpkg-status change is INDETERMINATE rather than FAIL |
| J08 comparator on real APT 2.8.4 output, 32 synthetic packages | Exact plan passes; missing row, extra row, changed version, `Remv`, empty output, duplicated-and-dropped row and a foreign origin marker are each rejected |
| J03 source-set predicate | Exact seven files pass; a planted `__pycache__` and a shadowing `json.py` are rejected. The launcher does not call it (checked in source) |
| Invocation under the unit contract's flags | `python3.12 -I -S -B launch_worker_preview.py` fails with `ModuleNotFoundError: prepare_worker_bundle`. With `-E -s -S -B` it starts, `sys.path[0]` is the script directory, and no `.pyc` is written |
| Runtime closure actually loaded (Python 3.12.3 here, imports of the launcher, startup and layer modules) | 67 stdlib modules; extension modules `_bz2`, `_hashlib`, `_json`, `_lzma`; shared libraries libc, libm, libexpat, libz, plus **libcrypto.so.3 (libssl3t64), libbz2 and liblzma**, none of which appear in `GUEST_PACKAGES` |
| Other executables the supervisor runs | `runc` (hash pinned) needs libseccomp.so.2 and libc; `systemctl` links 11 libraries; `/bin/sh` is dash. None of these package sets are in the recorded runtime list |

**Limits of these results.** The real Ubuntu layer was unreachable, so the 3,443-entry reference, the real-layer extraction and the 12 replacement rows against the real dpkg status are not reproduced. The package list and library names above were measured on the sandbox's Python and binaries; the guest's must be measured on the guest. My fixture's gzip header carries a timestamp, which at first made two honest stages look different; I fixed the harness and the result above is from the corrected run. The sandbox's APT is 2.8.4; the base image's own APT (the one that will actually run) is unobserved. `shellcheck` was not available. The seven-package archive audit and the CI replays were not re-run.

## Remaining indispensable repairs

Five repairs remain. One is an executable defect, one is a one-line change, and three are short written procedures or files rather than code. None changes an acceptance predicate; two make an existing one more checkable.

| ID | Repair | Failure mode it addresses | Smallest adequate means |
| --- | --- | --- | --- |
| R1 | Make the invocation contract start the launcher. The unit contract and `verify_flags` require `-I`, which removes the script directory from `sys.path`, so the first import fails | The authorized unit cannot start. The likely fix under time pressure is an ambient `PYTHONPATH` or a late `sys.path` edit, which reopens J03 | Use `-E -s -S -B` (ignore environment, no user site, no site, no bytecode writes) and run the script from the externally verified seven-file directory. Change `FIXED`/`verify_flags`/the unit text to match. No code is added. `-I` adds only safe-path, which here is the directory the verified files live in |
| R2 | Pin the layer reference digest, not the observed one. In `verify_inputs` compare `correspondence["reference_sha256"]` with the approved pin and record the observed digest without pinning it | An independent party cannot recompute today's pin: it includes the extraction-time root mtime. A second honest extraction is falsely rejected (reproduced). A pin nobody else can derive is the original J01 weakness in a smaller form | One comparison and its tests. Anyone can recompute the reference from the pinned layer, so the pin is checkable by the adjudicator. Also write the extraction command and options (GNU tar, numeric owner, preserve permissions, as root) into the procedure; a Python `tarfile` extraction mismatches |
| R3 | Replace the pinned package list with a measured runtime inventory. `GUEST_PACKAGES` names seven packages and omits `libssl3t64`, `libbz2-1.0`, `liblzma5`, `libseccomp2`, `dash` and `systemctl`'s libraries | The list gives an appearance of closure it does not have. A changed library the launcher really loads would go unnoticed, which is the case BUILD H-1 exists to catch | On the guest, once: run the interpreter with the unit's flags and list loaded modules and mapped files (my probe is in the archive), and run `dpkg -V` on the whole system. Keep both outputs hashed in the external record. Compare mapped files with the sandbox set. No resolver, no archive audit beyond what exists |
| R4 | Commit the exact unit text or `systemd-run` command and hash it | The adjudicator cannot say what `ExecStart`, `User`, capability bounding and `ReadOnlyPaths` were meant to be, and the 16-property readback only checks a subset | One file in the repository plus its SHA-256 in the authorization. The readback format of the real unit is unobserved; the launcher fails closed before any runc call if it differs, so the authorization should state that a refusal before `before-launch.json` is not a consumed attempt |
| R5 | Write the external acceptance procedure and seal (section 7, stage 4) | A self-reported receipt cannot show which authorization, boot, source set or unit it belongs to, or that the unit ended cleanly. It could be replayed or misattributed | A one-page checklist of coreutils and `systemctl` commands run by someone other than the supervisor, written into a sealed file. The launcher needs no change |

**Optional improvements.** Classify a definite post-run change to dpkg status, plan, config or a package as FAIL rather than INDETERMINATE (H7d to H7g). Record the staging mount line in the external capture rather than adding a root-mount rejection. State the unstated runc defaults as accepted assumptions in one paragraph.

**Not required.** Authenticating every runtime library against archive signatures; a normalized observer JSON for the unit; a signed or JSON-schema authorization; 64 MiB external evidence records; hardening the supervisor's capability bounding set; seccomp or masked paths for the preview container. Section 6 gives the reasons.

Flipping `PREVIEW_SOURCE_READY` is a separate, later commit that I have not assessed and that should be re-reviewed by diff only.

## Simplification and proportionality to T2

The design is proportionate where it checks things the trusted parties could get wrong by accident (wrong tree, mutated tree, wrong source, wrong exit state) and disproportionate where it builds validators for records that nobody produces. The T2 disposition places the operator, supervisor, host, kernel, initial data and runtime inside the trust boundary and says to prefer fewer custom mechanisms. The BUILD boundary's own runtime requirement (H-1) is an allowlist of files measured on the exact host, not a package-by-package archive proof.

Size of the question: `preview_startup.py` (354 lines) and `preview_evidence.py` (294 lines) define six `ri.host0.preview-*` JSON record types: authorization, source manifest, runtime, unit contract, custody and startup context. I searched the repository: no code outside those two files and their tests produces any of them, and the launcher calls none of the startup functions.

| Question | Answer | Why it holds under T2 | Smallest adequate means |
| --- | --- | --- | --- |
| Can runtime dependency verification be a bounded inventory rather than a resolver? | **Yes; stop extending the archive audit.** | The host and runtime are trusted; the risk is accidental drift or the wrong build. A measured file list plus the package database's own checks detect that. The seven-package archive audit is real provenance for the interpreter but cannot close the dependency set (R3) | One guest run of the unit's interpreter flags listing loaded modules and mapped files; `dpkg -V` over the whole system; `sha256sum` of the interpreter (already corroborated); record `dpkg-query -W` and hash it. Anything the launcher executes that is not a package file (for example under `/usr/local`) must be absent or listed |
| Can startup and authorization binding be a minimal trusted bootstrap? | **Yes, and the bootstrap can be empty.** | The only thing that must happen before Python starts is that someone other than Python checks the files. A systemd `ExecStart` with fixed flags against a verified directory is that bootstrap | `sha256sum -c` of the seven files against the reviewed list, `find` showing no other entries, root ownership and mode, the unit text hash, and a one-paragraph owner authorization naming task, boot, stage, source commit and pins, whose digest the observer records. Keep `verify_source_subset` only as an optional helper; drop `bind_startup_records`, `verify_startup_context` and `verify_runtime_startup` |
| Can existing systemd and runtime observations supply the lifecycle evidence? | **Yes.** | The launcher already records raw `systemctl show`, runc state, cleanup and cgroup facts. What it cannot supply is its own terminal status and the absence checks | Observer captures `systemctl show -p Result,ExecMainStatus,ActiveState,ExecMainStartTimestamp,ExecMainExitTimestamp <unit>`, `test ! -e /run/<id>` and absence of the unit cgroup. Drop `validate_unit_observation` and `validate_unit_with_raw`: they re-state the raw readback plus an ExecStart and capability list the unit text hash already pins |
| Can receipt adjudication stay a simple external procedure? | **Yes, at about a dozen commands.** | Six predicates are mandatory for a preview and each is a hash, a file comparison or an exit state | See stage 4 in section 7. Keep `verify_transaction` and `assess_internal`; replace the custody JSON with `sha256sum` output sealed outside the guest |
| Which obligations are duplicative? | Four pairs | Each pair checks one fact twice | Observed rootfs pin and reference digest (keep the reference, R2). Runtime JSON record and `dpkg -V` plus inventory (keep the latter). Normalized unit record and raw readback plus unit hash (keep the latter). Custody JSON and a hashed file listing (keep the latter) |
| Which requirements came from stretching T2 toward T3? | Five | They defend against a hostile trusted component, which T2 excludes | Authenticating every runtime library against signed archives; defending against a modified stdlib or `sitecustomize` beyond the exact-source and flags check; a supervisor capability bounding-set policy; 64 MiB external evidence slots; JSON-schema validation of the operator's own authorization |

**What is not simplifiable.** Layer-to-tree correspondence, post-run re-measurement, the three-state result, exact-source verification before Python starts, the interpreter pin, and an external seal are the T2 provenance, lifecycle and custody families in their smallest form, and they are already built or are procedures. Removing any of them would be weakening a predicate.

**The preview itself.** It exercises the supervisor, unit, cgroup and cleanup machinery once, and it runs the real base image's APT against the locked packages without installing. The configure phase repeats the same simulate-and-compare gate, so the preview's unique value is the shakedown. That is worth one bounded attempt; it is not worth further verification layers around it.

## Finite path to HOST-1 screening

Six stages remain after one source revision. Each needs only the items in its row; nothing from a later row is a precondition of an earlier one, and passing a row says nothing about the next.

| Stage | Must be true first | What it produces | May wait until later |
| --- | --- | --- | --- |
| 0. Source revision | R1 to R5 (section 5) | One reviewed commit; repository tests and the archive's controls rerun on its blobs | Worker adapter, LAB-0 reconciliation, configure-phase review |
| 1. Independent pre-start authentication | Stage 0; owner's base-image decision (section 8) | An observer's read-only record of source, interpreter, runtime inventory, runc, unit text and authorization digests | Any further archive authentication; configuration |
| 2. Actual extracted-filesystem correspondence | Stage 1 | A real tree extracted with the pinned command, measured against the layer reference with zero differences, and a reference digest anyone can recompute | Everything about the worker |
| 3. One authorized preview | Stages 1 and 2; owner authorization; a separately reviewed commit that sets the ready flag | The evidence directory and receipt for one run | Whether the result is trusted: that is stage 4 |
| 4. Independent receipt adjudication | The run | A PASS, FAIL or INDETERMINATE verdict per predicate, kept even when negative | Configuration |
| 5. Worker configuration | Stage 4 accepted; a review of the configure phase, including 27 packages' maintainer scripts and the writable-root capability set; its own authorization | Installed package set (`installed.tsv`, `dpkg --audit`) | LAB-0 and the worker adapter |
| 6. HOST-1 screening | Stage 5; a reviewed OCI worker adapter that preserves or explicitly reconciles each LAB-0 predicate; all five T2 evidence families | Screening evidence, not qualification | None of this is implied by stages 0 to 5 |

**Stage 4 predicates (the external procedure).** Someone other than the supervisor, with the receipt open, checks six facts:

1. The observer's start-of-run sha256sum output for the seven source files, lock, packages and runc matches the reviewed pins; the receipt's own entrypoint, lock and runc hashes agree with it; and the receipt's task id, the observer's boot id and the authorization digest sit in one sealed file. (The receipt does not carry the other six source hashes, so the observer's record is the only source identity.)
2. The unit ended with `Result=success`, `ExecMainStatus=0`, within the 120 s limit, and the unit cgroup and `/run/<id>` are gone.
3. The before and after snapshots in the evidence directory match for rootfs, inputs, plan, config and entrypoint, and the after-run rootfs again equals the layer reference.
4. `verify_transaction` run on the raw `preview.stdout` against `changes.tsv` returns 32 exact rows and no `Remv` or `Purg`.
5. The receipt's `assessment` has PASS for execution, cleanup, preservation and signal, and no recorded errors; if any state is FAIL or INDETERMINATE, the verdict carries it unchanged.
6. `sha256sum` of every evidence file is recorded outside the guest and the set equals the files present.

**Ordered checklist for the next preparation attempt.**

1. Land R1 to R5 as one revision, keep `PREVIEW_SOURCE_READY=False`, rerun the repository tests and `controls_p0r1.py` on the new blobs, and send only the diff for review.
2. Owner records the base-image trust decision and accepts, in one paragraph, the unstated runc defaults and rootful, no-userns design as T2 assumptions.
3. Off the guest, recompute the layer reference from the pinned layer and confirm 3,443 entries and the digest the CI run reports.
4. On the guest, read-only and by the observer: kernel, systemd and controller facts (already relayed), `dpkg -V` over the system, the runtime inventory, runc's hash, the unit text hash. Hash every output.
5. Operator stages the seven-file directory (root-owned, nothing else in it) and the inputs, and extracts the layer with the pinned command. Nothing from the tree is run.
6. Observer runs `sha256sum -c` on source, lock, packages and runc, and captures the staging mount line.
7. Run the layer comparison read-only on the extracted tree; any difference stops the attempt and is preserved as a negative result.
8. Owner writes one authorization paragraph: task id, boot id, stage path, source commit, config, entrypoint and reference pins, validity window, and that a refusal before `before-launch.json` is not a consumed attempt. Observer records its digest.
9. A separately reviewed commit sets the ready flag; the staged source is re-verified against it.
10. Operator starts the unit once; observer captures its terminal state.
11. Stage 4 adjudication; publish the verdict with every negative item.
12. Stop. Nothing in the verdict authorizes configuration.

## Base-image trust anchor

In my assessment the exact pinned registry digest chain is an adequate initial-data trust anchor under T2, provided the owner accepts it explicitly and in writing. Whether to accept it is the owner's decision, not mine.

**What the chain establishes.** I re-hashed the committed registry documents at `5543637`: the index is `168a88cc…`, the manifest `b7521181…`, the config `c847a562…`; the manifest names one layer of 29,793,821 bytes, digest `245c91b0…`; the config's diff ID is `2dbe8c98…`, which the lock also pins together with the base's dpkg status hash. `compare_layer` then ties the extracted tree to that tarball. A layer that matches a SHA-256 digest cannot differ from the bytes the registry served for that digest, so wrong, truncated, foreign or altered base data is detected.

**What it does not establish.** That Canonical produced those bytes, or that the digest the project chose is the one the publisher intended. The records show the pin began as an abbreviated digest prefix, `b7521181b30c`, surfaced by a web search, and was completed from registry metadata later. That is trust on first use of one registry response. The launcher honestly records `publisher_authentication: NOT_ESTABLISHED_BY_THIS_PROCESS`.

**Why that is proportionate.** T2 puts initial data inside the trust boundary; its threat is accidental error, not a malicious publisher or a compromised registry at pin time. The base layer also becomes the worker's filesystem after configuration, so it matters beyond this preview. What the science depends on there is an exact, reproducible record of what is on that filesystem and what the worker loads, which the digests, the inventory and the runtime-file allowlist provide; a publisher signature would not add to that record. The 32 locked packages are tied to signed archive indexes, a stronger anchor than the base has.

**Residual limits to state in the acceptance.**

- The digest was learned from a single channel at one moment.
- A registry or account compromise before the pin was taken would not be detected.
- Nothing here shows the image is the current or a supported Canonical build.
- Layer correspondence has been shown on synthetic fixtures and by the authors' CI claim, not on the real tree.

**Is separate publisher authentication scientifically necessary?** No for T2. It would matter if the project claimed hostile-code containment (T3) or wanted to say the image is Canonical's official build. If the owner wants a cheap extra check anyway, the smallest one is a second, independent record of the same digest (the docker-library official-images entry for the tag, or a repeat fetch from a different network and time), noted once. Authenticating every base package against signed archive files is possible and bounded, but it is the kind of added subsystem that this reassessment advises against. I have not performed either check.

## Assumptions, unperformed checks and sources

**Assumptions.** T2 as written: the operator, supervisor, host, kernel, initial data and runtime are trusted, and hostile-code containment is out of scope. The sandbox's Python 3.12.3 imports the same set of modules and libraries as the guest's 3.12.3-1ubuntu0.18 (sonames and module names, not versions); the guest must confirm it. The runc behavior I verified in the first review (v1.3.4 source) is unchanged and was not rechecked. The repository's CI excerpts are accurate as quoted.

**Unperformed, and why.**

| Check | Reason |
| --- | --- |
| Real base layer download, reference reproduction (3,443 entries), extraction and measurement against it | Docker Hub is not reachable from this sandbox |
| Any guest observation: boot id, unit text, live property format, base-image APT version, `dpkg -V`, runtime inventory | Out of authorization; none performed |
| End-to-end replay of the original H7 with a fake runc through `launch()` | It requires changing `PREVIEW_SOURCE_READY`, which I was told not to bypass. Only isolated predicates were tested, and the report labels them so |
| The six CI runs, artifact digests, rerun of the historical snapshot audit | GitHub Actions pages and the API were not reachable from here |
| `test_host_process_observer` live-child case | Needs a cgroup v2 environment |
| `shellcheck`, APT 2.7.x output | Not available here |
| Review of the configure phase, the worker adapter, `worker_probe.py`, `worker_binding.py`, `host_process_observer.py`, and LAB-0 reconciliation against the new source | Outside this reassessment; the mapping from my first review is unchanged and still a proposal |
| Issue #32, and full reading of the three P0-R1 checkpoint records | Not read; I relied on the consolidation record's summary |

**Open obligations that are not mine to settle.** The owner's base-image decision, the one-paragraph authorization, the pinned extraction command, the unit text, and who acts as observer and adjudicator.

This reassessment grants no scientific qualification and no operational authorization, and it does not authorize configuration or HOST-1.

**Sources.** [P0-R1 consolidation record](https://github.com/etblink/relational-intelligence/blob/71e0881320a6ea6b1cfac476218164d334e43dd5/research/freeze/host0/P0_R1_CONSOLIDATION.md) and [T2 isolation disposition](https://github.com/etblink/relational-intelligence/blob/f2345cab9bf73d3da8bc57a0e703161693b917a3/research/freeze/network-isolation-review-disposition.md), both at the commits you gave. I read the source and these records from a local checkout at `5543637` and `71e0881`: `JOINT_PREVIEW_REVIEW.md`, `RUNTIME_ARCHIVE_AUTHENTICATION.md`, `P0_R1_RUNTIME_BINDING_CHECKPOINT.md`, `LOCAL_GUEST_READONLY_CONTINUATION.md`, `README.md` and `L1_BUILD_BOUNDARY.md` (baseline `f2345ca`). Controls and logs are in the attached archive.
