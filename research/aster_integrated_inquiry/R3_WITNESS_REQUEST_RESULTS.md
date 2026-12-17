# Aster R3 — from an indistinguishable pair to a calibration request

2026-12-17 UTC. **L1_SYNTHETIC / PROVISIONAL / NOT_QUALIFIED.** Baseline 34e9f236d312b471b07eee03c7b8e33667d018ea. [Plan](R3_WITNESS_REQUEST_PLAN.md) frozen 8e7739d58db8eaa52db18d24e16ca2e0886610a5; [source](witness_request.py) frozen 337a4c76bf79d6ad95cd7759e43180718056a05d, blob 95d6c662837fbb460d6658c55398cc79a089919c. R1/R2 unchanged. Responds to [independent review](INDEPENDENT_REVIEW_CLAUDE_R1.md) and [R2 disposition](R2_REVIEW_DISPOSITION.md). No actual specimen test, real archive, model, LAB-0/L5, new architecture, donor modification, independent R3 review or gate change.

## 1. Reuse, not invention

[Aster context evidence](../aster_context/EVIDENCE.md) blob e89656ae5f40c2b1615c6650026c6a3aeb9f7a18 already identifies Q as pleat on even alone, X as selvedge on even alone, Y as selvedge on mirror alone and Z as pleat on mirror alone. Both terms fail on neither property and pass on both. [Aster meaning](../aster_meaning/EVIDENCE.md) blob 1f8668f150c0b872caec1ee7828c8aea5f881483 already explores mixed specimen questions and the two-input assumption. We do not claim discovery of a new calibration operation. The R3 addition generates the missing observation request from a concrete present target ambiguity using these known semantics. [Finite witness sufficiency](../quantum_information/RI_WITNESS_SUFFICIENCY.md) ecacfaabd047ed003508c3bdcfcdf0577908b647 and F5-P3 supply the relevant general criterion. [RI-LEAN-06](../formal/RI_LEAN_06_RECEIPT.md) 00263f55acb5f48f5d201823497e4841455eba50 proves its linear-map specialization, not this software or finite non-linear application.

## 2. Exact target-relative result

Start with reviewer F1/F2: reports 11000, XYZ=000, full verified origin partition (0,1,2,2,2). With k=2 there are three compatible worlds, (L,Q)=(1,0),(0,0),(0,1). Count present, first two support Fold and the last leaves a gap. Thus two opposing-target pairs remain. Origin queries are all constant on this fiber. The one-fault model retains only (1,0); that is conditional, not globally justified.

Generate eight questions as the Cartesian product of terms {pleat,selvedge} and specimen properties (even,mirror) in {0,1}². For each question w, count opposing-target pairs (a,b) satisfying w(a) != w(b). A full separator makes the target constant on each nonempty reply cell (finite factorization). Exactly one candidate separates both pairs: pleat on even=1, mirror=0. The other seven separate zero. Hence zero new observations are insufficient, one exact same-context response is sufficient; only within this supplied grammar and access contract. No general optimality, physical cost or open-ended question formulation claim.

| Conditional observation | Broad Fold | Broad L | One-fault model |
|---|---|---|---|
| pleat fails (0) | Support | 0 or 1 | compatible |
| pleat passes (1) | Gap | 0 | incompatible |
| no accessible test | Support or gap | 0 or 1 | no new information |
| test in unrelated unconstrained context, either response | Support or gap | 0 or 1 | no target constraint |

A gap is a status of evidence, not a rejection of the physical property. Response 0 resolves Fold without determining shared version identity or verifying the fault bound. Response 1 refutes the joint narrow model plus same-context response law; it does not diagnose the faulty premise uniquely. Both are hypothetical responses; no actual measurement. If count is withdrawn, Fold gap is already determined and no calibration question is needed. This is a measurement of the missing Q cell, not prediction of Q from other evidence.

## 3. The actual acquisition boundary

A useful request must state: run the pleat test on an independently verified even-only specimen using the *target record's governing convention*, with exact response and stable two-input semantics. A measurement in a new unlinked context cannot be used as if it were the target context. With independent unrestricted calibration profile, every target world is compatible with either reply, as checked. Therefore the witness request is conditional on justified context binding; a mathematically sufficient observation is not a granted channel. Do not fabricate a measurement or infer its availability from the contract. Existing context observations remain useful, and the question is irrelevant when the target is already resolved. No cost ranking beyond the one-unit primitive reply model and the zero-versus-one lower bound.

## 4. Executed checks

Actual local R1 demo.py 189fe147cacb69e0b864be405ab891cd80305599, inquiry_r2.py 480f219691b87329bb0c85f36512ed0c0a9efd7d, prototype.py 7635ea92ae4882e992f0e0426b1d6d7d5fab66af, archive.json 01914b9b39a9a6dd4de9c0ebc9910cac25cf20e2, and R3 script all matched the pinned Git blobs. From research/aster_integrated_inquiry, with original sibling archive_revision:

```sh
timeout 10 python3 -I -B -c 'import sys;sys.path.insert(0,".");import witness_request,json;print(json.dumps(witness_request.run(),sort_keys=True,indent=2))'
```

Two local executions completed and stdout was byte-identical. [Replay](R3_WITNESS_REPLAY.json) ece3af84cb94be2b7cab715f4d84b7ae516f717a, exact local and repository blob match. All 128 table comparisons (16 supplied profiles x 8 questions), pair-coverage checks and conditional result assertions passed. Same-author direct table reference; no independent audit of R3. Both hypothetical reply outcomes, absent bridge/access, and withdrawn count preserved. No new large census.

## 5. Decision

The missing observation is expressible in our existing research language. We have a concrete end-to-end bridge from a target collision to a conditional experimental request, but the candidate did not invent the vocabulary, semantics, or access channel. It directly measures a withheld quantity and does not solve general autonomous scientific question generation. This result is useful as a narrow capability and negative boundary. Do not expand another sequence of variants of Aster to inflate evidence. Next consider a genuinely different bounded task with a supplied observation grammar and a held-out distinction, asking whether the same target-pair request method transfers without hard-coding the useful observation. Require explicit access/transport and cost contract; compare against simple direct enumeration and preserve no-advantage or infeasibility. No new gate or independent qualification. Existing L1 obligations unchanged.
