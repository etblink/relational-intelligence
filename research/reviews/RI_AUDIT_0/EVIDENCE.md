# Sources and evidence

## E01 | GitHub, retrieved 2026-12-11 Pacific

All local paths in the investigation are relative to etblink/relational-intelligence at **M**, unless qualified by a source key. Prefixes in file names such as RSR-17 identify the unique numbered document under research/forward. Use [trees.tsv](trees.tsv) for exact paths, Git blob IDs and byte counts and [refs.tsv](refs.tsv) for the observed branch heads. Inventory is discovery evidence. Inclusion alone does not mean content review.

| Key | Revision | Role |
|---|---|---|
| M | f2345cab9bf73d3da8bc57a0e703161693b917a3 | main, 149 blobs |
| A | d32347f56764033ecfe6086395a479777ba1808e | assignment, parent M |
| H | d292a62837f776028a165aececfe165c5a1dbd64 | open PR #51, HOST-0 |
| Q | 137ae27c6dfa5d677ba670de0833be666338cd83 | open PR #53, QSD/native |
| L | a4b356b975fd9b3498fafc6ea4a2b6c69143a063 | specified combined executable revision |

Method: GitHub GET git/commits/A, recursive git/trees by SHA, branches, open pulls and open issues. Tree inventory records M in full and added/replaced blobs H vs M, Q vs M and L vs Q. H is a separate earlier line without knowledge_network/RSR_FORWARD.md or research/forward/. Q omits no M path. L lacks Q's native_scc README and QSD_BOUNDARY M1D_R1_RECEIPT and NATIVE_REVIEW_REQUEST. No inference of deletion intent. Compare Git identities across snapshots before reusing run evidence.

At inventory, issues #28 (updated 2026-12-09T23:00:44Z), #32 (2026-12-10T07:24:58Z) and #12 (2026-12-08T18:33:29Z) open, alongside those two PRs. #28 makes freeze the remaining active obligation. Dynamic coordination records are time-qualified. M/AGENTS.md, CONTRIBUTING.md, charter/{FOUNDATIONS,GOVERNANCE}.md, research/{ROADMAP,OPEN_QUESTIONS,L1_ACTIVATION}.md and knowledge_network/INDEX.md govern this reading. See A/ASSIGNMENT under this directory.

## E02 | Primary source pass

Inspected those entry records, F1/2/3/5 definitions under specifications, L1_PROOF_DOSSIER, LAB_0_PROTOCOL §§1–2, L1_SCHEMA §1, RSR-17 §§2–3, H HOST_0 identity block and Q Lean declaration inventory. Selected text blobs were staged by explicit revision with Git object hash checks. Referee files and dispositions deferred. This is a scoped orientation before deeper source testing. No candidate, Docker, CI, model, Lean or laboratory execution.

## E03 | Native execution evidence, 2026-12-11

GitHub Actions [run 48939579258](https://github.com/etblink/relational-intelligence/actions/runs/48939579258), attempt 1, push at L, job [150521000359](https://github.com/etblink/relational-intelligence/actions/runs/48939579258/job/150521000359). GET run, jobs and artifacts, fetch decoded job log. Observed success, archive check OK, Lean 4.32.2 f3b06c705e6c85f5314019d5d3baab0fec5b580c, four RI_HEAD=L and four completion checks. Parsed quoted RI.M1[A-D]Contract roots and their explicit axiom lists or no-axiom messages into [axioms.tsv](axioms.tsv). Compared set with lines beginning #print axioms in Q research/native*/*Contract.lean. 61 distinct on each side, symmetric difference empty. Counts 10/15/18/18. Observed only propext, Classical.choice, Quot.sound or none. Git tree comparison Q/L confirms same native sources, contracts, scripts and .github/workflows/ri-native-m1a.yml. GitHub reports artifact 16601034592 digest sha256:36009f3c986352454b4aac149bbd829bf0f0bee09f241cff2d17e8b39cdfb661. No independent archive hash, reconstruction of toolchain or local proof replay. No Lean executable on review PATH. The combined run is native only.

## E04 | Donor source check, 2026-12-11

Sophontic Inc., Julian D. Michels, [QSD 0.13.0](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics/tree/97bbd423779f41859f4a05fd47658cad5cb86269), 97bbd423779f41859f4a05fd47658cad5cb86269. Inspected lean/QSD/EpochI.lean 44–82 and 523–558 (blob f443fae28e0163443d14304bce5edc1281c68c6f), ExtensionCalculus.lean 307–341 (6757e1f5e132bae1eaed3fafcd06c7be7fc487c8), EpochII.lean 1195–1218 (5325034b7366c4ab1ed020e44ab99101c7f83191). See Q knowledge_network/QSD_TRANSFER.md T1–4 for provenance. No donor code imported or reproduced. Q and donor read at pinned revisions. No independent QSD build.

## E05 | Independent finite calculations, 2026-12-11

From this directory run `python3 -I check_math.py`. [Raw stdout](math.txt). Standard library, no randomness or repository imports. Inputs in source. Require exact rank and edge-index set agreement with four synchronous steps on x,y,u,z, all 512 subsets of nine specified edge occurrences, both list directions and five ordered seed strings (including repeats as sets). Also require A02 collision and different withdrawal responses. Separate RSR-29 parity calculation uses all eight triples, all subsets of the seven nonzero binary linear probes and all eight target forms under known odd parity. Require span criterion agreement against direct pair comparisons, then find first menu size for distance three. These are audit illustrations, outside the planned experimental manifest. No harness or host run.

## E06 | RSR checks, 2026-12-11

`python3 -I check_rsr.py` in this directory, Python 3.12.16, [output](rsr.txt). RSR-17 §4 hypotheses and observations, RSR-22 §4 statistics, all size 3–6 subsets of Z/12 canonicalized over rotations and reflections. A signature collision is reported only across distinct canonical representatives. P7 check compares direct bounded policy recursion and forward rule closure for each of 256 total deterministic two-state two-query binary-response laws, all 15 nonempty beliefs over (origin,current) and horizons 0–3. No mismatches. Winning counts plateau at one step in this tiny family. It provides weak depth stress, so the four-location argument in C01 is separately important. No supplied experimental suite, implementation imports or empirical trials.

## E07 | Source and static accounting, 2026-12-11

Additional key S = research/l1-freeze-host0-screening at 72e651e9662bb674289e31a359c042ad1842f079. Its 31 new host0 entries are appended in trees.tsv. Inspected source and document sections named in D. GitHub compare against M reported all other 19 historical heads in refs.tsv behind with zero ahead (exclude M,A,H,Q,S). #32 comment 7578571366 refers to b8dca8dd6cb488aa3ce85b67df29f95b44fb6955, #51 comment 7571712979 to H. These and the earlier supplied context exposed some host review conclusions before D. The two lines are separately versioned.

Run `python3 -I check_inventory.py /path/to/M` with a checkout of M. Actual argument ../corpus/M was a local text mirror of the relevant pinned sources. [Output](inventory.txt). Parsed the static fixture JSON, counted records and schedule by formulas, read constants through Python AST and calculated SHA-256 over three archived receipt files. No candidate imports, generation of manifest rows, reference inference, sandbox probe, Docker/OCI operation, host provisioning or workflow dispatch. The Grok file is a relayed reconstruction. Its hash identifies the repository copy only.

## E08 | Expanded CI custody, 2026-12-11, supersedes archive-access limitation of E03

[runs.tsv](runs.tsv) records all nine listed runs, returned job and artifact IDs, heads, conclusions, provider digests and recomputed ZIP SHA-256. Retrieved run/jobs/artifacts for each, downloaded ZIPs from GitHub via returned artifact references, then hashlib.sha256 over each original archive and zipfile.ZipFile.testzip(). All nine matched, no bad entries. Read qualification.log or verification.log for success sentinels and earlier errors. Combined archive also checked with `sha256sum evidence.zip` and, from this directory, `python3 -I check_native.py ../evidence.zip ../corpus/Q`. [Raw check](native.txt). Q argument can be an exact Q checkout. Source checks cover 12 unique native paths, and the archive's reported Lean tarball digest matches the workflow literal. Did not download or hash that toolchain itself. Source inspection and verified job evidence are distinct from local Lean replay. Archive availability may expire. No binaries added.

## E09 | Reconciliation arithmetic, 2026-12-11

`python3 -I check_reconciliation.py` · [raw stdout](reconciliation.txt). Independent enumeration of all 4,094 nonempty proper subsets modulo the dihedral action and the two corrected request comparisons. Consult E13 for relationship to earlier reviewers. Source sections for E11–14 are in M/H/S/Q as named. Prior reports compared selectively via their dispositions and relevant findings. No repetition of historical referee code or full historical artifact audit asserted.

## E10 | Inheritance, missingness and navigation, 2026-12-11

[donors.tsv](donors.tsv) is a retrieval inventory. Repo, exact commit, file, GitHub-reported blob and requested range are recorded. All 20 register entries matched their listed Git blobs. Additional pinned FCP handoffs, CRYST excerpt, four math receipts and eight corresponding Lean sources/consumers, P9A0 and the WSP experiment README were fetched. Used selected definitions, theorem headers, receipts, scope statements and test names. File retrieval does not assert a line-by-line audit. No donor code, weights, prompts or models executed or copied into the review.

From the audit directory run `python3 -I check_missing.py` ([result](missing.txt)) and `python3 -I check_links.py ../corpus/M ../corpus/Q` ([result](links.txt)), substituting M and Q checkout roots. The Q input can be the changed files over M. Checked each Markdown byte sequence against Git blob ID before scanning. Count unique source-destination pairs for simple inline relative links. Ignore fragments, external, root-relative, directory and reference-style links. Regex is a bounded discovery method, not a Markdown parser. [Initial scan](links-initial.txt) misclassified two angle-bracketed DOI URLs as relative paths per snapshot. Inspection and stripping the opening angle for URL classification removed the false alarms. This is not a claim that every URL or anchor resolves.

## E15 | Targeted external checks, 2026-12-11

Research metadata, abstracts or named passages only as specified. Empirical findings here are external reports. No attempt to replicate a model result. Retrieval supports comparison choices, not a novelty claim or an exhaustive review.

| Primary source and scope | What changes for this investigation |
|---|---|
| Bourgaux et al., [Revisiting Semiring Provenance for Datalog](https://arxiv.org/abs/2202.10766), PDF §3.2 Prop. 10 and Prop. 11 | The hereditary distinction in E12 has direct precedent. Use a budget-indexed derivation when asking for all globally minimum trees. |
| Bertoli et al., [Strong planning under partial observability](https://doi.org/10.1016/j.artint.2006.01.004), abstract | Belief-space AND/OR planning is prior art. C01 supplies a local mapping to RI's existing theorem statements. |
| Golovin, Krause and Ray, [Near-Optimal Bayesian Active Learning with Noisy Observations](https://proceedings.neurips.cc/paper_files/paper/2010/hash/1e6e0a04d20f50967c64dac2d639a577-Abstract.html), abstract | Consider test-cost and probabilistic equivalence-class policies where a prior is justified. Do not borrow guarantees for destructive actions or minimax cost. |
| Gold and Scassellati, [Using Probabilistic Reasoning Over Time to Self-Recognize](https://www.cs.yale.edu/homes/scaz/papers/Gold-RAS-08.pdf), indexed abstract excerpt, direct full-text retrieval failed | Motor and motion history provide a conventional contingency-based comparator. Include correlated imitators and matched observation histories. No inference of machine experience. |
| Xu et al., [How Powerful are Graph Neural Networks?](https://arxiv.org/abs/1810.00826), abstract | Check aggregation expressivity. G04 gives a separate elementary counterexample under uniform features. |
| Takehi et al., [weight-space report](https://rikiyat.github.io/blog/weight-space-programming/), opening claims, and RWSP README pin in donors.tsv | Separate reading, writing and repair. The original experiment repository excludes early prompt trials. No unconditional success frequency inferred. |
| Goworek et al., [replication](https://arxiv.org/abs/2611.21449v1), abstract, and Srivastava and Nandwani, [challenge](https://arxiv.org/abs/2612.07194v1), abstract | Reported construction and matched decompilation are compatible with program compilation. Changed objectives with preserved recognizable layers undermine general inference from surface cues. Test both directions separately. |
| Python language reference [assert statement](https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement) | Portability of assertion-based output checks in E11. |
