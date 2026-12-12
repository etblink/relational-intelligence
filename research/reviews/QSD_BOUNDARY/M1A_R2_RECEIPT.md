# RI native finite closure — M1A R2 verification receipt

2026-12-11 Pacific. **CI_GREEN / REVIEW_PENDING / NOT_GREEN_QUALIFIED.** Owner authorized continued bounded native mathematical work after joint QSD referee review. Existing L1-PROOF subtask only; no new gate or L1-FREEZE requirement.

## Exact candidate and provenance
- Candidate [fee372a8d6c7ad0a6fa94fceebf13014d98cd0e1](https://github.com/etblink/relational-intelligence/commit/fee372a8d6c7ad0a6fa94fceebf13014d98cd0e1).
- M1A.lean blob 93f7a83cec6609a43760a669b5a883b2034411ec; M1AContract.lean 1079817ecbf8212edf6864ad9250196f9a9b6a3c; check.sh 0863f316246b17ea4823e1b8512d2082f8782d00; workflow c7ac15d620caaeff9175b8336afe28a87a41958b.
- [Reuse audit and preregistered scope](../../native_closure/README.md). Analytical source P-CL of existing L1 proof dossier rev 0.3; no donor code imported. Lean 4.32.2, compiler commit f3b06c705e6c85f5314019d5d3baab0fec5b580c. Archive SHA256 5f2069e6f5db73780f374ccb49ce8ea649aa20a0cebf0116816744c999ce72aa checked before unpacking.

## Run history
| Run | Head | Job | Result | Artifact / recorded digest |
|---|---|---|---|---|
| [48933256996](https://github.com/etblink/relational-intelligence/actions/runs/48933256996) | 94edcfc48f2e7c28f04254f4f17bd9c880cce2f9 | 150500407933 | RED: elaboration | 16599675602 / 8aeff9c49a97da216ab465d0d88fb7c4a29381ca764e603bc9a37ea91b7307c4 |
| [48933329837](https://github.com/etblink/relational-intelligence/actions/runs/48933329837) | 483d6592825b02862cfbd143bd4d475d489887a0 | 150500642290 | RED: same source, documentation-triggered repeat | 16598532584 / 877254801d991f96414c7aadb2c96c47f7e3738dabb672adeb30260196483365 |
| [48933376823](https://github.com/etblink/relational-intelligence/actions/runs/48933376823) | fee372a8d6c7ad0a6fa94fceebf13014d98cd0e1 | 150500790086 | SUCCESS | 16599306595 / 56cb5b2d9ed5e32e4df922f5ea8f2c42c24eb86cd20f4314b9cfe7a19a4113be |

R1 failed because simp at * rewrote the branch hypotheses hs/ht and hbS/hbT to True before their use in missing-count arguments. Diagnostics at M1A.lean:126,127,147,148. Exit code 1. R2 restricts both simplifications to the goal. No statement, contract, root list or acceptance criterion changed. No mathematical counterexample found. Both red runs retained.

## R2 observed results
All job steps successful. Direct job-log inspection:
```text
/home/runner/work/_temp/lean-4.32.2-linux.tar.zst: OK
RI_HEAD=fee372a8d6c7ad0a6fa94fceebf13014d98cd0e1
Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
M1A_BUILD_OK
"M1A_CONTRACT_COMPLETE"
AXIOMS_OK RI.M1AContract.reflection: ['Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.inflationary: ['Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.monotone: ['Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.finite_bound: ['Classical.choice', 'Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.seed_count: ['Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.least_closed: ['Classical.choice', 'Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.intersection: ['Classical.choice', 'Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.idempotent: ['Classical.choice', 'Quot.sound', 'propext']
AXIOMS_OK RI.M1AContract.fixed_round_control: ['propext']
AXIOMS_OK RI.M1AContract.empty_control: ['Quot.sound']
M1A_CHECKS_PASSED
```

10/10 named transitive axiom reports accepted, zero forbidden axioms among those audited roots. Artifact provider metadata: 1860 bytes, expires 2027-03-12T04:55:22Z; digest listed above is provider-recorded, not independently recomputed in this receipt. Logs inspected, selected lines preserved here; no independent build/review yet. No whole-environment axiom census.

## Controlling scope
For the already validated fact type A with exhaustive finite list xs, the count of unreached list occurrences strictly decreases when an inflationary step is not fixed. For duplicate-free enumeration this gives n-s. At that bound the native closure is closed, contains seeds, and is contained in every Boolean-valued closed superset containing seeds; equivalently it equals the intersection of those supersets. Closing it again leaves it unchanged. One-step monotonicity verified; closure monotonicity follows analytically from leastness but is not a separate contract root. Fixed-round non-idempotence and empty-carrier cases checked. Actual wire-to-native admission/schema mapping and authenticity not proved; M1B derivation depth, M1C witnesses/transport, M1D native coverage still open. Same-author explicit contract is a typed consumer, not independent referee acceptance. No claim of GREEN_QUALIFIED.

Recommend next bounded M1B: reuse native rounds/step and earlier independently reviewed depth/unfounded-set arguments; no QSD dependency. Preserve L1-FREEZE priority; no LAB-0, model access, architecture selection, main merge, T3 reopening or other repo changes.
