# Native M1B R1 — execution receipt

2026-12-11 Pacific. **CI_GREEN / REVIEW_PENDING / NOT_GREEN_QUALIFIED.** Owner authorized continued bounded native work. Existing L1 mathematical subtask, no new gate or changes to L1-FREEZE.

Exact execution head [1d480012bf76f000e6113ab12481f0a1e6b0f0e6](https://github.com/etblink/relational-intelligence/commit/1d480012bf76f000e6113ab12481f0a1e6b0f0e6); [run #48934050520](https://github.com/etblink/relational-intelligence/actions/runs/48934050520), job [150502962305](https://github.com/etblink/relational-intelligence/actions/runs/48934050520/job/150502962305), successful on first dispatched candidate. All seven recorded job steps completed successfully. No RED execution for M1B R1. [Scope and contract](../../native_depth/README.md).

| Source | Git blob |
|---|---|
| M1A.lean | 93f7a83cec6609a43760a669b5a883b2034411ec |
| M1AContract.lean | 1079817ecbf8212edf6864ad9250196f9a9b6a3c |
| native_closure/check.sh | 0863f316246b17ea4823e1b8512d2082f8782d00 |
| M1B.lean | 39a8eb4480d451775105f361b3f69ccf8e1024ea |
| M1BContract.lean | fa37d994477338854715a8f0d48c397f0a89add1 |
| native_depth/check.sh | 3692daa36dedddab47ea02b449b5e92123a91d62 |
| workflow | 67a1d4dcff514f055b5dfbc505e4bfde0d915a5b |

All three M1A files match the prior green candidate exactly. Workflow extended rather than creating another CI dependency. Lean 4.32.2 archive digest asserted before extraction; no QSD checkout or Mathlib import. 10/10 M1A regression and 15/15 M1B contract reports accepted, zero forbidden axioms among audited roots; strict exits and both sentinels confirmed. Only standard axioms occur. M1B cycle_seed_entry and empty_type are axiom-free. Selected job log lines preserved below. Artifact [16598899957](https://github.com/etblink/relational-intelligence/actions/runs/48934050520/artifacts/16598899957), 3552 bytes, provider-reported SHA256 1d2d017ae93a3ed6beaffb4a6b57ce704b1a34922e23094caad18c07e5c68e4e, expires 2027-03-12T05:02:49Z. Artifact bytes not independently downloaded/rehashed in this intake.

```text
2026-12-12T05:03:04.9759094Z /home/runner/work/_temp/lean-4.32.2-linux.tar.zst: OK
2026-12-12T05:03:10.6902023Z RI_HEAD=1d480012bf76f000e6113ab12481f0a1e6b0f0e6
2026-12-12T05:03:10.7219089Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T05:03:11.2141212Z M1A_BUILD_OK
2026-12-12T05:03:11.4774861Z "M1A_CONTRACT_COMPLETE"
2026-12-12T05:03:11.5111567Z AXIOMS_OK RI.M1AContract.reflection: ['Quot.sound', 'propext']
2026-12-12T05:03:11.5112302Z AXIOMS_OK RI.M1AContract.inflationary: ['Quot.sound', 'propext']
2026-12-12T05:03:11.5113084Z AXIOMS_OK RI.M1AContract.monotone: ['Quot.sound', 'propext']
2026-12-12T05:03:11.5113809Z AXIOMS_OK RI.M1AContract.finite_bound: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:03:11.5114510Z AXIOMS_OK RI.M1AContract.seed_count: ['Quot.sound', 'propext']
2026-12-12T05:03:11.5115109Z AXIOMS_OK RI.M1AContract.least_closed: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:03:11.5116114Z AXIOMS_OK RI.M1AContract.intersection: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:03:11.5117018Z AXIOMS_OK RI.M1AContract.idempotent: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:03:11.5117785Z AXIOMS_OK RI.M1AContract.fixed_round_control: ['propext']
2026-12-12T05:03:11.5118340Z AXIOMS_OK RI.M1AContract.empty_control: ['Quot.sound']
2026-12-12T05:03:11.5118816Z M1A_CHECKS_PASSED
2026-12-12T05:03:11.5362848Z RI_HEAD=1d480012bf76f000e6113ab12481f0a1e6b0f0e6
2026-12-12T05:03:11.5750060Z Lean (version 4.32.2, x86_64-unknown-linux-gnu, commit f3b06c705e6c85f5314019d5d3baab0fec5b580c, Release)
2026-12-12T05:03:12.4509580Z M1B_BUILD_OK
2026-12-12T05:03:12.7222452Z "M1B_CONTRACT_COMPLETE"
2026-12-12T05:03:12.7575106Z AXIOMS_OK RI.M1BContract.depth_iff: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7576067Z AXIOMS_OK RI.M1BContract.layer_inclusion: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7577053Z AXIOMS_OK RI.M1BContract.first_rank_exists: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7577659Z AXIOMS_OK RI.M1BContract.first_rank_unique: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7578627Z AXIOMS_OK RI.M1BContract.seed_iff_rank_zero: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7579310Z AXIOMS_OK RI.M1BContract.minimum_depth: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7580107Z AXIOMS_OK RI.M1BContract.closed_iff_derivable: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:03:12.7581118Z AXIOMS_OK RI.M1BContract.closed_iff_bounded_rank: ['Classical.choice', 'Quot.sound', 'propext']
2026-12-12T05:03:12.7581928Z AXIOMS_OK RI.M1BContract.earliest_edge: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7582723Z AXIOMS_OK RI.M1BContract.unfounded_all_rounds: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7583383Z AXIOMS_OK RI.M1BContract.unfounded_closed: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7583935Z AXIOMS_OK RI.M1BContract.cycle_no_entry: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7584500Z AXIOMS_OK RI.M1BContract.cycle_seed_entry: []
2026-12-12T05:03:12.7585089Z AXIOMS_OK RI.M1BContract.empty_premise_entry: ['Quot.sound', 'propext']
2026-12-12T05:03:12.7585639Z AXIOMS_OK RI.M1BContract.empty_type: []
2026-12-12T05:03:12.7586312Z M1B_CHECKS_PASSED
```

## Controlling mathematical conclusion

For every finite round k, fact a, already validated type A, admitted edge list R and typed premise/target maps, the native synchronous membership predicate is equivalent to inductively bounded derivability. FirstRank is exactly the first reached round; equivalent to minimum bounded derivation depth. Reached facts have a unique such rank; seeds are rank zero; unreached facts have no rank. For exhaustive finite carrier list V the closure is reached iff derivable, iff there exists a first rank bounded by V.length - reached V S (n-s for duplicate-free enumeration). Every reached fact of positive first rank has at least one admitted edge targeting it with all premise ranks strictly smaller. An unfounded set X disjoint from seeds, with every admitted rule targeting X having at least one premise in X, is unreached at every round and in closure. This is not a blanket exclusion of cyclic graphs: two-node unsupported cycle, seeded cycle and empty-premise entry at ranks one/two are distinct controls; empty carrier handled. No explicit proof-tree data extractor, all-witness family reconstruction, transport, actual schema validation or provenance authentication is claimed. Typed contract same-author, not independent referee acceptance. M1C should construct the complete edge-indexed earliest-rank witness predicate, prove nonempty for reached nonseeds, preserve parallel IDs and prove equivariance under stipulated incidence/seed/edge transport, with negative choose-one symmetry control. Independent review pending. No LAB-0, model access, main merge, T3 reopening or other repo edits.
