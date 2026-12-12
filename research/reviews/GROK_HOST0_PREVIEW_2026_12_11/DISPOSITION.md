# HOST-0 — Grok preview review intake and preliminary disposition

2026-12-11 Pacific. **REVISE_REQUIRED / JOINT_REVIEW_PENDING / FZ-PRECHECK BLOCKED.** Original owner-supplied [report](REPORT.md) archived byte-identically at [925f8bbe5a923311a7b84147c82b2637209d8208](https://github.com/etblink/relational-intelligence/commit/925f8bbe5a923311a7b84147c82b2637209d8208). Original 18,515 bytes, 191 CRLF, no terminal newline; SHA256 b72c80b12b1f1b7ff951d125c4b7879027d23d458ee3130fe3dc2884c03281d0; Git blob 5495243114df94b570aef270dc7ba26549bf5812, remote readback matched. Reviewer reports xAI Grok Build April 2026; identity/build not independently authenticated. Reports 57/57 unittest methods passing under Python 3.10.22 on Linux 6.12.8; no guest/OCI launch or package configuration. These tests have not been repeated by Lead in this intake.

## Pin reconciliation

M f2345cab9bf73d3da8bc57a0e703161693b917a3; S 72e651e9662bb674289e31a359c042ad1842f079; route record 24fb0013c605d242efe3d731270b7828c88a7c26. GitHub compare directly returned merge_base=M, ahead=18, behind=0, status=ahead. Thus contrary to report line 13, M is an ancestor of S on repository history as returned by the provider. Shallow local history may explain reviewer result but this is not established. Preserve original wording; correction does not affect pinned launcher findings. Same runner blob as previously confirmed.

## Preliminary findings (not joint disposition)

| ID | Project Lead assessment |
|---|---|
| F-01 | Confirmed source omission: launch does not check Python flags; documentation requires isolated invocation. Reject nonisolated invocation before any side effects, and review a viable isolated import bootstrap (Python -I normally excludes script directory, so adding a flag alone can break sibling imports). Independently bind actual interpreter, source/import bytes and invocation before startup; a late flag check cannot undo startup code. No claim of hostile-root protection. |
| F-02 | Confirmed: WATCHDOG uses Delegate=yes and _enable only checks controller inclusion. Exact narrow delegation not established. Require actual guest systemd property evidence, distinguish configured delegation from available/enabled controllers; no guessed property spelling or assumption that an available controller is delegated. No guest command yet. |
| F-03 | Confirmed limitation, already explicitly open in route reconciliation: verify_inputs binds archive, dpkg status and a caller-supplied inventory hash but does not establish that the complete extracted tree is derived from the authenticated layer. Add explicit receipt scope and external extraction/inventory attestation; no self-hash substitute. |
| F-04 | Agree scope distinction. Source inspection supports intended fail-closed cleanup but no proof of every path; independent terminal service result, complete hashes and actual source/authority/task identity remain required. Quiescent-tree assumption and trusted-root boundary must remain explicit. Missing evidence is indeterminate, never pass. |
| F-05 | Retain reported pinned runc implicit device-policy observation for independent review. No live device exposure or external channel demonstrated; Lead did not independently reopen upstream runc source in this intake. Do not add capabilities or widen scope; separate preparation and worker policies. |
| F-06 | Confirmed actual guest read-only APT behavior unresolved. Source sets empty source/index and cache paths, preview exits before configuration. Reviewer local apt fixture is not guest reproduction. Any additional inert trial must be separately authorized and preserve read-only root; no automatic configuration after failure. |
| F-07 | Confirmed scope: verify_inputs regenerates preview spec, entrypoint returns before configuration. Configuration has separate authority and review, no silent phase promotion inferred. |
| F-08 | Retain checked non-defect: Python bitwise AND binds before not; no change needed on that basis. Actual mount identity remains a live obligation; no path escape claimed by reviewer. |

## Decision

Accept REVISE_REQUIRED as preliminary disposition. No executable edits before Claude's independent review of the same S pin; preserve both reports and reconcile repairs once. Proposed narrow change set: executable startup/identity, exact delegation evidence, explicit provenance ceiling and independent receipt acceptance, plus any additional justified Claude findings. Do not conflate preview authorization with final worker or L2 authorization. No new gate, no main changes, no guest operation, no CI dispatch, no LAB-0. Source ready-to-request-preview remains blocked pending repair and review; all five T2 families remain incomplete.
