# External referee calculation — evidence supplement

2026-12-08. Source: owner-supplied follow-up to [Grok's L0 review](../GROK_L0_2026_12_08.md), reviewed baseline `a6407f758532fcb8944598356a39225e66c8aed0`. The reviewer reports that the inline review-turn calculation was not saved as a file, that the supplied script wraps that calculation as a module, and that the receipt is from a fresh execution. We cannot establish byte identity with the original inline code or attest that the recorded run occurred solely from these files. Preserved as supplied, without modifying the script or receipt.

| Artifact | SHA-256 locally computed on uploaded bytes | Git blob SHA-1 locally computed |
|---|---|---|
| [checker.py](checker.py) | `f36702562825bf6003af437f5519e5af34be23548314f4853c52792f5fe765d3` | `1c003ba64af2308c38089e0c1fb85b63ec1eecfe` |
| [run_record.txt](run_record.txt) | `a5b9060b2ab61cb556cb3331133ce786b33443a648cabce666e17757bb59261e` | `d786899376b55065d7caa186727e991a36ed9679` |

The script hash matches the receipt. It reports UTC 2026-12-08T22:41:03Z, Python 3.10.22, Linux x86_64, exit 0. Artifact integrity and Python syntax checked locally; code inspected statically, not imported or executed. No LAB-0 run, repository candidate execution, or scientific qualification.

## Scope reconciliation

- The receipt reports 3,441 base graph/seed cases and 16,192 additional cases at n=3 with exactly three distinct rule shapes, totaling 19,633. Zero membership and earliest-rank mismatches reported. The 66,020 crossed schedule is counted analytically, not executed. Neither all vertex permutations nor separate edge-label and presentation variants are traversed by this script. The phrase "every LAB-0 schedule row (3,441)" in the owner's relayed explanation means the base domain, not the full crossed schedule.
- The checker computes set-based synchronous iteration, intersection of closed supersets, and direct floating-point evaluation of binary AND/OR folds. It records layer values and extracts first-active ranks from them, comparing against a repeated set-iteration calculation. This is not proof that a final membership vector encodes ranks. The folds are left-associated binary reductions, not a balanced-depth network. No compiled fixed graph is emitted or structurally audited; no worklist baseline, public input validation or independently implemented oracle is exercised.
- Truth-table outputs, a tight empty-premise chain, flattened n-ary intermediate counterexamples, earliest-rank witness exclusions, 200 seeded sample monotonicity comparisons, withdrawal, baseline nonidentification and domain saturation examples are printed. There are no parallel duplicate rule shapes in exhaustive enumeration; the printed witness examples do not qualify C1.
- The mismatch paths append failures and return early; the entry point does not raise or set a nonzero status based on those lists. The printed "ok" is unconditional at that location. Thus exit 0 or "ok" alone is not a correctness criterion. Reported counts and mismatch totals must be checked explicitly; L1's actual harness needs fail-closed acceptance for mismatches, missing cases and malformed output. This is a limitation of an exploratory referee script, not a new refutation of F1/F3.
- All three calculations share a module, generator and authorship context. Agreement supports the finite design under those assumptions but is not independent F4 qualification. No code imported into implementation, oracle, CI, or package. A future independent replay may be proposed within authorized scope, using the preserved unmodified artifact, exact environment and receipt comparison; source and receipt are now available to make that possible.

## Disposition

Preserve this follow-up under the original external review evidence chain. It supplements the earlier missing-source disclosure; it does not retroactively change the initial review, XR-01–08 adjudication, or L0 exit decision. L1 independent checks, exact implementation and manifest freeze remain required; L2 remains unauthorized. See [canonical disposition](../../L0_EXTERNAL_REVIEW_DISPOSITION.md).
