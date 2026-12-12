# P0-R1 — actual pinned layer reference and consolidation boundary

2026-12-12 Pacific. **REFERENCE_REPLAY_GREEN / P0-R1_SOURCE_REVIEW_BOUNDARY / PREVIEW_DISABLED / FZ-PRECHECK_BLOCKED.** Owner emphasized scientific purpose and authorized continuation. Existing L1 only; no gate expansion, no guest operation, no LAB-0. Main remains the approved baseline f2345cab9bf73d3da8bc57a0e703161693b917a3. Exact combined source head [5543637850c58d45d1ff796588f7c5a1066f3a10](https://github.com/etblink/relational-intelligence/commit/5543637850c58d45d1ff796588f7c5a1066f3a10). All existing source predicates retained unchanged from prior checkpoint 045d05567a6bc27ca9a8c71a60680e3fc3fefda0; only documentation and the bounded reference workflow were added. See [65-test checkpoint](P0_R1_RUNTIME_BINDING_CHECKPOINT.md), [joint review](JOINT_PREVIEW_REVIEW.md), [guest observations](LOCAL_GUEST_READONLY_CONTINUATION.md).

## Actual layer replay

[Run 48953473566](https://github.com/etblink/relational-intelligence/actions/runs/48953473566), job 150565919413, succeeded first execution. Fetched exact manifest/config/layer from Docker Hub library/ubuntu using read-only pull access and existing lock. Checked lock hash, manifest/config digest chain, platform, exact compressed layer size/digest, uncompressed diff ID and accepted tar structure using existing audit and comparator. Two independent calls to reference_rows on the same downloaded bytes yielded byte-identical reference serialization. 3,443 entries (660 directories including synthetic root, 195 symlinks, 2,588 files including hardlink aliases). Reference SHA256 dca88efab951b5c66305c96089826465fc03758872411a55ef2131e1dd5dd64f. **This is a reference replay, not two filesystem extractions, not a tree measurement or a guest attestation.** No extraction or payload execution; no container task. Registry digest coherence does not prove a separately authenticated publisher signature. Trust decision remains open. Reference retained in artifact 16608480164, sha256:0ef909b50c7761298337dfe0715bffd87901116b7844ee899f7213f2a5fdff47, 150483 bytes, expires 2027-03-12T08:40:10Z (provider metadata; not locally downloaded/rehashed). Reproducible workflow uses exact pinned source and lock; artifact retention finite. No new dependency or general image-processing framework.

Selected decoded CI lines:
```text
2026-12-12T08:40:14.6746367Z 5543637850c58d45d1ff796588f7c5a1066f3a10
2026-12-12T08:40:14.8312841Z 5543637850c58d45d1ff796588f7c5a1066f3a10
2026-12-12T08:40:14.8323595Z Python 3.12.3
2026-12-12T08:40:14.8339368Z 3b31e10715f62d2eb368177a631cda653ab1c390f74a5444d64a95af6ced971c  layer_correspondence.py
2026-12-12T08:40:14.8341348Z 4fc2c01abfa65e59412c938e61151684a57b33f8a1b11bc7387c46329a487ef0  prepare_worker_bundle.py
2026-12-12T08:40:14.8342941Z 99714a0a65c8a28cc84f5982fb077b1dcc2e024a4e44700b1f92ff2a60936e00  rootfs_inventory.py
2026-12-12T08:40:14.8344868Z d6208f824a6a31decdf34b10b994ed4f3816bb3993ad06da00a36af551214c11  worker-packages.lock.json
2026-12-12T08:40:15.0597947Z MANIFEST_OK b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486 CONFIG_OK c847a562cd51fccc7a4a756c7afe6fba01e5249a7c8d611e7501137f4bcbb7bd
2026-12-12T08:40:15.1750082Z LAYER_OK 29793821 245c91b0e5fdf53496508e0512203aedfb2d8e88a84e17c78745832cfec9fa71
2026-12-12T08:40:17.1728185Z REFERENCE_ENTRIES 3443 TYPES {'directory': 660, 'symlink': 195, 'file': 2588}
2026-12-12T08:40:17.1730996Z REFERENCE_SHA256 dca88efab951b5c66305c96089826465fc03758872411a55ef2131e1dd5dd64f
2026-12-12T08:40:17.1744174Z PINNED_LAYER_REFERENCE_OK
2026-12-12T08:40:17.1744597Z NO_EXTRACTION_OR_IMAGE_EXECUTION
2026-12-12T08:40:17.6176239Z SHA256 digest of uploaded artifact zip is 0ef909b50c7761298337dfe0715bffd87901116b7844ee899f7213f2a5fdff47
2026-12-12T08:40:17.9487825Z Artifact host0-layer-reference.zip successfully finalized. Artifact ID 16608480164
```

## Why stop expanding source infrastructure now

Canonical [T2 disposition](https://github.com/etblink/relational-intelligence/blob/f2345cab9bf73d3da8bc57a0e703161693b917a3/research/freeze/network-isolation-review-disposition.md) §Scope explicitly places trusted operator, supervisor, host/kernel, initial data and runtime inside the trust boundary. T2 is bounded trusted-code isolation, not hostile-code containment. [BUILD boundary](https://github.com/etblink/relational-intelligence/blob/f2345cab9bf73d3da8bc57a0e703161693b917a3/research/L1_BUILD_BOUNDARY.md) still requires exact actual runtime/source inventory, independent checks, one-attempt custody and all operative predicates. We should neither build an indefinitely recursive software supply-chain proof nor waive those obligations. Separate scientific aim (acquisition, transfer and selective revision of the same relational knowledge) from the finite experimental readiness requirements. Preserve all prior adverse evidence. Review proposed scope clarification rather than self-approve it.

| Joint finding | Evidence at this boundary | Remaining decisive check |
|---|---|---|
| J01 layer correspondence | Synthetic controls and actual pinned reference replay green | Actual extracted-tree equality, reproducible extraction policy; independent review |
| J02 preservation | Synthetic pre/post predicate controls green | Actual measured pre/post raw snapshots and end-to-end H7-style inert regression; no continuous immutability claim |
| J03 startup | Exact source set, isolated flags, authenticated archive member and composed record predicates | Independent pre-start verification and exact isolated invocation, actual used dependency inventory; no self-certification |
| J04 unit | Sixteen property names from guest; exact raw/normalized predicates tested | Exact prospective service identity/argv/caps, actual observer membership, mount and controller readback |
| J05 custody | Three-state predicates and exact file-set binding tested | Bind startup context to one attempt and raw terminal/custody semantics; external adjudicator, not supervisor |
| J06 trust | Historical 7-package archive authentication and base digest chain replay | Explicit owner base trust-anchor decision, preserve publisher-signature limitation |
| J07 runtime boundary | Existing pinned runtime/capability policy and reviewer evidence | Scoped independent source reassessment of implicit defaults; no broadening |
| J08 APT preview | Exact raw transaction comparator tested on fixtures | Actual independently authorized preview, external recomputation; no configuration |
| J09 lifecycle | Existing targeted capture/cleanup tests | Independent observation of actual terminal unit and cleanup; preserve adverse cases |

## Smallest proposed next decision, not authorization

Return current exact revision and this map to Claude/Grok for bounded reassessment before adding another verification subsystem. Request concrete smallest repairs and verdicts for source readiness, external pre-start checks, and actual one-attempt preview prerequisites. Distinguish review from actual owner authorization. Do not require model agreement as a substitute for evidence.

Proposed finite dependency procedure for reviewer assessment: stage the exact seven source files and use independent verification of their bytes, paths, metadata and absence of extra/cache objects; compare actual interpreter and imported Python/native module inventory to authenticated package references, account for the invoked shell/runtime/systemctl and dependencies under the trusted OS boundary. Record static imports, startup paths (including absent ZIP), extension dependencies, actual executed binaries and their identities; dynamic paths require explicit provenance/coverage, not only ldd of interpreter. Use existing local package database and authenticated archive hashes as distinct evidence. Prefer a one-time bounded inventory and independent review over implementing a general-purpose dependency resolver. Any proposed trust-boundary simplification must be explicitly reviewed and accepted; no missing mandatory check waived. Actual guest commands and any preview remain separate.

No new operational launcher, no change to PREVIEW_SOURCE_READY=False, no actual guest operation, no qualification. Next owner-facing decision after scoped review: adopt a sufficient bounded trusted-host verification procedure and resolve J06, or remain blocked if reviewers identify an indispensable unmet predicate. Avoid additional abstract controls unless they resolve a specific finding.
