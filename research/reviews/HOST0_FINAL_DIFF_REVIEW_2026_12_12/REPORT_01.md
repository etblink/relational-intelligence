**ACCEPT_SCOPED. Source development can stop.** No defect in this diff blocks separately authorized guest staging. The preview remains disabled.

Reviewed `8e1b8286e100e709360e172f9b0cbe4e784b0eb7` against `5543637850c58d45d1ff796588f7c5a1066f3a10`. The seven checkpoint blobs match. This environment reran `python3 -B -m unittest discover`: **109/109 OK**. `PREVIEW_SOURCE_READY` is false, and `launch()` still raises `guest preview unauthorized` before any context or cgroup work. Direct execution of the launcher now refuses and points at `preview_startup.py`.

## Diff

| Claim | Result |
|---|---|
| Isolated `-I -S -B` | Holds. The unit template starts `/usr/bin/python3.12 -I -S -B` on `preview_startup.py`. Flags are checked before the staged directory is appended to `sys.path`. A copied-tree subprocess imports the real siblings and then hits the stop. An extra `json.py` is rejected before import. |
| Reference pin and preservation | Holds. Authorization v2 pins `layer_reference_sha256`, not the extraction-time rootfs digest. Two honest root mtimes keep the same reference and different raw digests. Same-attempt pre/post equality still includes the raw root mtime. |
| Definite mutations | Holds. Snapshots are taken before plan and lock validation. A post-snapshot hash difference is `FAIL` even if a later check raises. Unreadable measurement with no differing snapshot stays `INDETERMINATE`. Neither can pass. Lock, runc, and entrypoint mismatches raise `LayerMismatch` and fail. |
| Controllers | Holds. Available controllers may be a superset. Controllers already enabled may not include anything outside `cpu`, `memory`, and `pids`. After the write, the enabled set must equal those three. An already-enabled `io` fails with no write. |
| Authority and unit binding | Holds. The unit names the digest-file path. The authorization names the unit hash. The digest file is 64 lowercase hex digits plus one LF. The process does not hash its own unit, and it does not invent the authorization. |
| External procedure | Sufficient for T2. One observer, the existing comparators, no resolver and no new receipt schema. `preview-passed` is still not external acceptance. |

## Not defects

Nothing here requires another code change before staging. These already-agreed gates stay outside this revision: the owner’s explicit base-trust record, one real extraction compared with `compare_layer` to `dca88efab951b5c66305c96089826465fc03758872411a55ef2131e1dd5dd64f`, the guest runtime inventory, and a separate authorization to materialize the unit. Unknown apt grammar still blocks acceptance of a transcript. It does not block staging.

## Preserved limits

Run `48957345776` and this local 109 do not extract the image, start a unit, or adjudicate a receipt. Red run `48957299784` remains a real failure. The fix checks a 65-byte digest file. It does not weaken the check. A mutation undone before the post snapshot can still match. That is the trusted quiescent operator, not continuous immutability. The historical seven-package audit is not a full closure, and `dpkg -V` is not independent authentication. No Canonical signature is claimed. The supervisor is still trusted root. The latent runc device policy is unchanged.

**Source: ACCEPT_SCOPED.** **Guest: NOT_READY.** **Execution: BLOCKED.**