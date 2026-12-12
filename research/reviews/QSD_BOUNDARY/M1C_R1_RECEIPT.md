# Native M1C R1 — execution receipt

2026-12-11 Pacific. **CI_GREEN / REVIEW_PENDING / NOT_GREEN_QUALIFIED.** Owner authorized continued bounded native mathematical work. Existing L1 mathematical subtask; no new gate, no changes to L1-FREEZE.

Exact execution head [c9725690d6527c1134e050c1195cca71eae678ee](https://github.com/etblink/relational-intelligence/commit/c9725690d6527c1134e050c1195cca71eae678ee); [run #48938920159](https://github.com/etblink/relational-intelligence/actions/runs/48938920159), job [150518886259](https://github.com/etblink/relational-intelligence/actions/runs/48938920159/job/150518886259), success on first dispatched candidate. All nine recorded job steps succeeded. No RED execution for M1C R1. [Scope and contract](../../native_witness/README.md).

| Source | Git blob |
|---|---|
| research/native_witness/M1C.lean | 5da9ae4c7747468f49ab7fc2502b4d02d5d04b20 |
| research/native_witness/M1CContract.lean | 11d158c7d7720a3bff5ad1e8b3daf714cc4dd04d |
| research/native_witness/check.sh | b797cc28f0d1497f5547c520a496c7cffc021560 |
| .github/workflows/ri-native-m1a.yml | 0c8d5164be1ff23fd62414dd8f7a4c91433247a6 |
| research/native_closure/M1A.lean | 93f7a83cec6609a43760a669b5a883b2034411ec |
| research/native_closure/M1AContract.lean | 1079817ecbf8212edf6864ad9250196f9a9b6a3c |
| research/native_closure/check.sh | 0863f316246b17ea4823e1b8512d2082f8782d00 |
| research/native_depth/M1B.lean | 39a8eb4480d451775105f361b3f69ccf8e1024ea |
| research/native_depth/M1BContract.lean | fa37d994477338854715a8f0d48c397f0a89add1 |
| research/native_depth/check.sh | 3692daa36dedddab47ea02b449b5e92123a91d62 |

M1A/M1B proof and contract blobs unchanged; checkers unchanged. All 25 M1A/M1B regression reports and 18 M1C typed contract reports passed, zero forbidden axioms among audited roots. All three build and completion/check sentinels confirmed. Native dependency chain only, Lean 4.32.2 archive digest asserted before extraction. No QSD or Mathlib. M1C strict_dependency is axiom-free; remaining roots use subsets of the three standard axioms. Artifact [16601209774](https://github.com/etblink/relational-intelligence/actions/runs/48938920159/artifacts/16601209774), 5431 bytes, provider-reported SHA256 c922d63317e7b5241f2cbac9fc497e9b48b0eda27f2837f5bb3a13812c1a21e5, expires 2027-03-12T05:57:02Z. Bytes not independently downloaded/rehashed. Exact selected log excerpt:

```text
2026-12-12T05:57:18.4467343Z /home/runner/work/_temp/lean-4.32.2-linux.tar.zst: OK
2026-12-12T05:57:24.4643798Z RI_HEAD=c9725690d6527c1134e050c1195cca71eae678ee
2026-12-12T05:57:24.4993970Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T05:57:24.9703815Z M1A_BUILD_OK
2026-12-12T05:57:25.2174366Z "M1A_CONTRACT_COMPLETE"
2026-12-12T05:57:25.2509465Z AXIOMS_OK RI.M1AContract.reflection: ['Quot.sound', 'propext']
2026-12-12T05:57:25.2510161Z AXIOMS_OK RI.M1AContract.inflationary: ['Quot.sound', 'propext']
2026-12-12T05:57:25.2510641Z AXIOMS_OK RI.M1AContract.monotone: ['Quot.sound', 'propext']
2026-12-12T05:57:25.2511211Z AXIOMS_OK RI.M1AContract.finite_bound: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:25.2511805Z AXIOMS_OK RI.M1AContract.seed_count: ['Quot.sound', 'propext']
2026-12-12T05:57:25.2512417Z AXIOMS_OK RI.M1AContract.least_closed: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:25.2513107Z AXIOMS_OK RI.M1AContract.intersection: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:25.2513667Z AXIOMS_OK RI.M1AContract.idempotent: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:25.2514233Z AXIOMS_OK RI.M1AContract.fixed_round_control: ['propext']
2026-12-12T05:57:25.2514803Z AXIOMS_OK RI.M1AContract.empty_control: ['Quot.sound']
2026-12-12T05:57:25.2515220Z M1A_CHECKS_PASSED
2026-12-12T05:57:25.2742051Z RI_HEAD=c9725690d6527c1134e050c1195cca71eae678ee
2026-12-12T05:57:25.3020402Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T05:57:26.1391811Z M1B_BUILD_OK
2026-12-12T05:57:26.4051903Z "M1B_CONTRACT_COMPLETE"
2026-12-12T05:57:26.4405830Z AXIOMS_OK RI.M1BContract.depth_iff: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4406343Z AXIOMS_OK RI.M1BContract.layer_inclusion: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4406725Z AXIOMS_OK RI.M1BContract.first_rank_exists: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4407137Z AXIOMS_OK RI.M1BContract.first_rank_unique: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4407518Z AXIOMS_OK RI.M1BContract.seed_iff_rank_zero: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4407912Z AXIOMS_OK RI.M1BContract.minimum_depth: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4408346Z AXIOMS_OK RI.M1BContract.closed_iff_derivable: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:26.4409058Z AXIOMS_OK RI.M1BContract.closed_iff_bounded_rank: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:26.4409484Z AXIOMS_OK RI.M1BContract.earliest_edge: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4409899Z AXIOMS_OK RI.M1BContract.unfounded_all_rounds: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4410284Z AXIOMS_OK RI.M1BContract.unfounded_closed: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4410745Z AXIOMS_OK RI.M1BContract.cycle_no_entry: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4411073Z AXIOMS_OK RI.M1BContract.cycle_seed_entry: []
2026-12-12T05:57:26.4411404Z AXIOMS_OK RI.M1BContract.empty_premise_entry: ['Quot.sound', 'propext']
2026-12-12T05:57:26.4411775Z AXIOMS_OK RI.M1BContract.empty_type: []
2026-12-12T05:57:26.4412029Z M1B_CHECKS_PASSED
2026-12-12T05:57:26.4677975Z RI_HEAD=c9725690d6527c1134e050c1195cca71eae678ee
2026-12-12T05:57:26.4976950Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T05:57:27.8071078Z M1C_BUILD_OK
2026-12-12T05:57:28.0714557Z "M1C_CONTRACT_COMPLETE"
2026-12-12T05:57:28.1026620Z AXIOMS_OK RI.M1CContract.exact_previous_layer: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1027406Z AXIOMS_OK RI.M1CContract.exact_enumeration: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1028026Z AXIOMS_OK RI.M1CContract.existence: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:28.1028644Z AXIOMS_OK RI.M1CContract.excludes_seeds: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1029440Z AXIOMS_OK RI.M1CContract.excludes_unreached: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:28.1030121Z AXIOMS_OK RI.M1CContract.retains_parallel: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1030888Z AXIOMS_OK RI.M1CContract.strict_dependency: []
2026-12-12T05:57:28.1031443Z AXIOMS_OK RI.M1CContract.acyclic: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1032013Z AXIOMS_OK RI.M1CContract.layer_equivariance: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1032630Z AXIOMS_OK RI.M1CContract.rank_equivariance: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1033321Z AXIOMS_OK RI.M1CContract.closure_equivariance: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:57:28.1034007Z AXIOMS_OK RI.M1CContract.witness_equivariance: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1034651Z AXIOMS_OK RI.M1CContract.complete_family_image: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1035239Z AXIOMS_OK RI.M1CContract.both_parallel: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1036065Z AXIOMS_OK RI.M1CContract.swap_symmetry: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1036819Z AXIOMS_OK RI.M1CContract.impossible_singleton: ['propext']
2026-12-12T05:57:28.1037386Z AXIOMS_OK RI.M1CContract.later_edge_retained_in_input: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1038107Z AXIOMS_OK RI.M1CContract.membership_does_not_recover_witnesses: ['Quot.sound', 'propext']
2026-12-12T05:57:28.1038655Z M1C_CHECKS_PASSED
```

## Controlling claim

For every reached nonseed, complete earliest-rank witness family consists of all admitted original edge IDs with matching target and every premise having defined strictly earlier rank. It is nonempty and excludes seeds and unreached facts. Given target's positive first rank k+1, filtering admitted IDs by target and layer-k enablement gives exact membership, preserving distinct parallel IDs; list order is not claimed invariant. Each witness dependency strictly increases rank in premise-to-target direction; no nonempty cycle in this projected dependency relation. Under stipulated bijective fact and edge maps with admission, premise-set, target and seed preservation, every layer, earliest rank and closure membership transport, and target witness family is exactly the image of source witness family. Semantic metadata and provenance transport/authenticity remain external; no proof of actual schema-to-native map, no general rank extraction implementation or full proof-tree reconstruction.

Five controls: both parallel IDs retained; both transport under swap; no invariant singleton selector on that fixed input; later-enabled edge remains in admitted input but not earliest witness family; equal closure with distinct witness membership. The latter gives a formal information-loss obstruction for any closure-only decoder required to recover all witnesses across those inputs. No claim of all graph recovery from witnesses, or universal ontological result. Same-author typed contracts are not independent referee acceptance. M1D native pair-coverage/target-factorization proposed next, then independent review of full bounded native fragment. No T3 reopening, no LAB-0, no model access, no operational change or main merge.
