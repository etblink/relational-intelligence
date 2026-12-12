# Native M1D R1 — execution receipt

2026-12-11 Pacific. **CI_GREEN / REVIEW_PENDING / NOT_GREEN_QUALIFIED.** Owner authorized continuation after M1C. Existing bounded L1 mathematics only; no new gate or L1-FREEZE changes.

Exact execution head [a4b356b975fd9b3498fafc6ea4a2b6c69143a063](https://github.com/etblink/relational-intelligence/commit/a4b356b975fd9b3498fafc6ea4a2b6c69143a063); [run #48939579258](https://github.com/etblink/relational-intelligence/actions/runs/48939579258), job [150521000359](https://github.com/etblink/relational-intelligence/actions/runs/48939579258/job/150521000359), successful on first dispatched candidate. All ten recorded steps succeeded. [M1D scope](../../native_scc/README.md).

| Source | Git blob |
|---|---|
| .github/workflows/ri-native-m1a.yml | ff673b19b8996cbd7fb9a2faee201e5c191cfe8d |
| research/native_closure/M1A.lean | 93f7a83cec6609a43760a669b5a883b2034411ec |
| research/native_closure/M1AContract.lean | 1079817ecbf8212edf6864ad9250196f9a9b6a3c |
| research/native_closure/check.sh | 0863f316246b17ea4823e1b8512d2082f8782d00 |
| research/native_depth/M1B.lean | 39a8eb4480d451775105f361b3f69ccf8e1024ea |
| research/native_depth/M1BContract.lean | fa37d994477338854715a8f0d48c397f0a89add1 |
| research/native_depth/check.sh | 3692daa36dedddab47ea02b449b5e92123a91d62 |
| research/native_witness/M1C.lean | 5da9ae4c7747468f49ab7fc2502b4d02d5d04b20 |
| research/native_witness/M1CContract.lean | 11d158c7d7720a3bff5ad1e8b3daf714cc4dd04d |
| research/native_witness/check.sh | b797cc28f0d1497f5547c520a496c7cffc021560 |
| research/native_scc/M1D.lean | acf6a3ae2e8a1cf8e33a5393837e8cd1342573a4 |
| research/native_scc/M1DContract.lean | b226b9079613cef13e533b57f4320dca7dbd6750 |
| research/native_scc/check.sh | 60b66c2436600a94484f3e1bba957c80f4ff4e44 |

All 43 prior regression contracts and 18 new M1D typed contracts passed; zero forbidden axioms among the 61 audited roots. Four build, contract and check sentinels confirmed. M1D imports Std only; no QSD or Mathlib. Lean 4.32.2 archive digest asserted before extraction. Artifact [16601034592](https://github.com/etblink/relational-intelligence/actions/runs/48939579258/artifacts/16601034592), 7208 bytes, provider-reported SHA256 36009f3c986352454b4aac149bbd829bf0f0bee09f241cff2d17e8b39cdfb661, expires 2027-03-12T06:04:19Z. Bytes not independently downloaded/rehashed. Exact selected log excerpt:

```text
2026-12-12T06:04:27.4602977Z /home/runner/work/_temp/lean-4.32.2-linux.tar.zst: OK
2026-12-12T06:04:36.3701061Z RI_HEAD=a4b356b975fd9b3498fafc6ea4a2b6c69143a063
2026-12-12T06:04:36.3993290Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T06:04:36.8359026Z M1A_BUILD_OK
2026-12-12T06:04:37.0881624Z "M1A_CONTRACT_COMPLETE"
2026-12-12T06:04:37.1345582Z AXIOMS_OK RI.M1AContract.reflection: ['Quot.sound', 'propext']
2026-12-12T06:04:37.1347423Z AXIOMS_OK RI.M1AContract.inflationary: ['Quot.sound', 'propext']
2026-12-12T06:04:37.1347829Z AXIOMS_OK RI.M1AContract.monotone: ['Quot.sound', 'propext']
2026-12-12T06:04:37.1348280Z AXIOMS_OK RI.M1AContract.finite_bound: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:37.1348811Z AXIOMS_OK RI.M1AContract.seed_count: ['Quot.sound', 'propext']
2026-12-12T06:04:37.1349078Z AXIOMS_OK RI.M1AContract.least_closed: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:37.1349417Z AXIOMS_OK RI.M1AContract.intersection: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:37.1349738Z AXIOMS_OK RI.M1AContract.idempotent: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:37.1350027Z AXIOMS_OK RI.M1AContract.fixed_round_control: ['propext']
2026-12-12T06:04:37.1350242Z AXIOMS_OK RI.M1AContract.empty_control: ['Quot.sound']
2026-12-12T06:04:37.1350429Z M1A_CHECKS_PASSED
2026-12-12T06:04:37.2248147Z RI_HEAD=a4b356b975fd9b3498fafc6ea4a2b6c69143a063
2026-12-12T06:04:37.2582102Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T06:04:38.0576688Z M1B_BUILD_OK
2026-12-12T06:04:38.3179834Z "M1B_CONTRACT_COMPLETE"
2026-12-12T06:04:38.3647183Z AXIOMS_OK RI.M1BContract.depth_iff: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3647616Z AXIOMS_OK RI.M1BContract.layer_inclusion: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3648016Z AXIOMS_OK RI.M1BContract.first_rank_exists: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3648410Z AXIOMS_OK RI.M1BContract.first_rank_unique: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3648801Z AXIOMS_OK RI.M1BContract.seed_iff_rank_zero: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3649468Z AXIOMS_OK RI.M1BContract.minimum_depth: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3649876Z AXIOMS_OK RI.M1BContract.closed_iff_derivable: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:38.3650221Z AXIOMS_OK RI.M1BContract.closed_iff_bounded_rank: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:38.3650524Z AXIOMS_OK RI.M1BContract.earliest_edge: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3650776Z AXIOMS_OK RI.M1BContract.unfounded_all_rounds: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3651037Z AXIOMS_OK RI.M1BContract.unfounded_closed: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3651303Z AXIOMS_OK RI.M1BContract.cycle_no_entry: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3651516Z AXIOMS_OK RI.M1BContract.cycle_seed_entry: []
2026-12-12T06:04:38.3651736Z AXIOMS_OK RI.M1BContract.empty_premise_entry: ['Quot.sound', 'propext']
2026-12-12T06:04:38.3651950Z AXIOMS_OK RI.M1BContract.empty_type: []
2026-12-12T06:04:38.3652101Z M1B_CHECKS_PASSED
2026-12-12T06:04:38.4682855Z RI_HEAD=a4b356b975fd9b3498fafc6ea4a2b6c69143a063
2026-12-12T06:04:38.5006837Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T06:04:39.7342563Z M1C_BUILD_OK
2026-12-12T06:04:39.9932869Z "M1C_CONTRACT_COMPLETE"
2026-12-12T06:04:40.0364576Z AXIOMS_OK RI.M1CContract.exact_previous_layer: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0365044Z AXIOMS_OK RI.M1CContract.exact_enumeration: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0365310Z AXIOMS_OK RI.M1CContract.existence: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.0365565Z AXIOMS_OK RI.M1CContract.excludes_seeds: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0366001Z AXIOMS_OK RI.M1CContract.excludes_unreached: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.0366503Z AXIOMS_OK RI.M1CContract.retains_parallel: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0366714Z AXIOMS_OK RI.M1CContract.strict_dependency: []
2026-12-12T06:04:40.0366914Z AXIOMS_OK RI.M1CContract.acyclic: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0367137Z AXIOMS_OK RI.M1CContract.layer_equivariance: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0367374Z AXIOMS_OK RI.M1CContract.rank_equivariance: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0367645Z AXIOMS_OK RI.M1CContract.closure_equivariance: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.0367922Z AXIOMS_OK RI.M1CContract.witness_equivariance: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0368168Z AXIOMS_OK RI.M1CContract.complete_family_image: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0368406Z AXIOMS_OK RI.M1CContract.both_parallel: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0368624Z AXIOMS_OK RI.M1CContract.swap_symmetry: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0369003Z AXIOMS_OK RI.M1CContract.impossible_singleton: ['propext']
2026-12-12T06:04:40.0369243Z AXIOMS_OK RI.M1CContract.later_edge_retained_in_input: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0369525Z AXIOMS_OK RI.M1CContract.membership_does_not_recover_witnesses: ['Quot.sound', 'propext']
2026-12-12T06:04:40.0369748Z M1C_CHECKS_PASSED
2026-12-12T06:04:40.1308460Z RI_HEAD=a4b356b975fd9b3498fafc6ea4a2b6c69143a063
2026-12-12T06:04:40.1566881Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T06:04:40.5081225Z M1D_BUILD_OK
2026-12-12T06:04:40.7718678Z "M1D_CONTRACT_COMPLETE"
2026-12-12T06:04:40.8169795Z AXIOMS_OK RI.M1DContract.observation_equivalence: []
2026-12-12T06:04:40.8170177Z AXIOMS_OK RI.M1DContract.exact_residue: ['Quot.sound', 'propext']
2026-12-12T06:04:40.8170473Z AXIOMS_OK RI.M1DContract.empty_residue: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.8170931Z AXIOMS_OK RI.M1DContract.unordered_coverage: []
2026-12-12T06:04:40.8171160Z AXIOMS_OK RI.M1DContract.private_pair: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.8171450Z AXIOMS_OK RI.M1DContract.deletion_minimal: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.8171763Z AXIOMS_OK RI.M1DContract.direct_identification: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.8172093Z AXIOMS_OK RI.M1DContract.unordered_identification: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T06:04:40.8172378Z AXIOMS_OK RI.M1DContract.realized_factorization: ['Classical.choice']
2026-12-12T06:04:40.8172593Z AXIOMS_OK RI.M1DContract.impossible_prediction: []
2026-12-12T06:04:40.8172775Z AXIOMS_OK RI.M1DContract.query_cannot_expand: []
2026-12-12T06:04:40.8172953Z AXIOMS_OK RI.M1DContract.empty_not_identified: []
2026-12-12T06:04:40.8173125Z AXIOMS_OK RI.M1DContract.missing_pair: []
2026-12-12T06:04:40.8173281Z AXIOMS_OK RI.M1DContract.empty_diagonal: []
2026-12-12T06:04:40.8173444Z AXIOMS_OK RI.M1DContract.duplicate_ids: []
2026-12-12T06:04:40.8173617Z AXIOMS_OK RI.M1DContract.heterogeneous: ['propext']
2026-12-12T06:04:40.8173798Z AXIOMS_OK RI.M1DContract.nonminimum: ['propext']
2026-12-12T06:04:40.8174121Z AXIOMS_OK RI.M1DContract.baseline_obstruction: []
2026-12-12T06:04:40.8174278Z M1D_CHECKS_PASSED
```

## Controlling scope

Native typed observation equivalence; exact membership in unresolved-pair residue; coverage iff empty residue; pair reorientation invariance; deletion-minimality by ID iff private pair; direct identification iff separation of every target-disagreeing pair; finite-list identification with soundness and completeness up to orientation. Factorization on realized transcript image, deterministic predictor obstruction, query-conditioned target inclusion, and no identification from an empty compatible fiber. Six controls retained: omitted disagreement, empty/diagonal, duplicate IDs, heterogeneous observations, deletion-minimal versus minimum-cardinality, baseline-indistinguishable mechanisms with differing counterfactual outputs. Direct identification requires no finite branch enumeration; decidable equality is needed for executable residue filter, not arbitrary observation equivalence.

Not full F5, not F5-P1 partial quotient transport or guaranteed strict query narrowing, not causal/empirical/deliberative SCC. No claims about actual schema validation, execution semantics of candidate models, intervention authority, or qualification of L1-FREEZE. Same-author typed contract and selected-root axiom audit are not independent acceptance or environment census. Both T1/T2 remain frozen external comparison only; M1E optional/deferred. Independent review of native M1A–D at exact combined head is next.
