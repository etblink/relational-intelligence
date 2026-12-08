# LAB-0 — bounded relational closure laboratory (protocol design 0.3)

Date: 2026-12-08. Status: PROPOSED DESIGN; L0 OPEN; NOT RUN. [LAB-0 #9](https://github.com/etblink/relational-intelligence/issues/9).
Contracts: [F1](../specifications/RELATIONAL_SEMANTICS.md), [F2](../specifications/EPISTEMIC_SEMANTICS.md), [F3](../specifications/COMPILATION_SEMANTICS.md), [F5](../specifications/STRUCTURAL_COUNTERFACTUALS.md), [F4](../charter/GOVERNANCE.md), [LIT-0](../literature/AUDIT_2026_12_08.md). Initial proposal based on main at `a033890f42b4bac0ed9d113a900404986269907e`.

## 1. Purpose and bounded claim

The first L2 candidate tests C0: for a fixed finite admitted positive-rule graph, compile its incidence into an explicit sparse arithmetic/ReLU network whose decoded output equals the F1 least closure for each admitted seed set. Compare with an efficient symbolic algorithm, not a trained model. A neural computation can be exact yet less efficient; a conventional baseline winning is informative. No claim of learning, general reasoning, causal understanding, F2 adjudication, quantum computation or SCC capacity follows from a C0 pass.

L0 authorizes design only. L1 must independently check the mathematical construction, settle serialization and numeric contract, then freeze an executable protocol and acceptance manifest. L2 execution requires explicit owner authorization; L3 SCC remains separate. No dependencies, executables, checkpoints, datasets or CI introduced here.

## 2. Finite exhaustive suite

Use synthetic single-context graphs with n fact vertices V={0,...,n-1}. Each distinct rule shape is (U,v), U subset V, v in V, including empty premises, self-loops and conjunctive premises. For this suite there is exactly one edge instance per included shape; use a stable edge identity distinct from the vertex IDs. Each seed set S subset V is enumerated. Include n=0. For n<=2 enumerate every subset of the n*2^n possible rule shapes; for n=3 enumerate subsets of size 0,1,2 only.

| n | Rule shapes | Rule sets | Seed sets per rule set | Graph/seed cases |
|---|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 | 1 |
| 1 | 2 | 4 | 2 | 8 |
| 2 | 8 | 256 | 4 | 1024 |
| 3 | 24 | 301 | 8 | 2408 |
| Total | | 562 | | 3441 |

The count for n=3 is 1+24+binom(24,2). These counts are analytically derived, not measured. The suite does not exhaust arbitrary n=3 graphs or arbitrary multigraphs; explicitly label this domain. Enumerate by integer bit masks in fixed vertex-index order, rule shapes ordered by (premise mask,target), and seed masks ascending. The canonical graph generator belongs to the evaluator; it is not a candidate-specific source of answer labels.

For each base graph/seed case enumerate every permutation of its n vertex IDs (including identity, with n=0 having one permutation). Independently cross two binary factors: edge-label map identity versus reversal e_j -> e_(m-1-j) for the m canonically ordered rule instances, and presented record-list order original versus reversed. Transport incidence and provenance consistently; storage order acts on the original list positions independently of the label bijection. Include degenerate identical variants when m<=1. Compile once per graph/variant and evaluate all seed masks; transport decoded membership back. Compute A and B on transported inputs as well, and require agreement with transported original A. There are 16,505 scheduled vertex-permutation cases before crossing edge-label and order factors, 66,020 after crossing both factors, counting repeats; these include the original case and are not additional unique graph counts. Record actual manifest and per-class counts separately. Test arbitrary alternate string IDs and isolated non-fact resource records in the named fixtures below rather than implying this integer domain exhausts every schema.

## 3. Three computational paths

Reference A: for each admissible (V,R,S), enumerate all subsets Q of V containing S. Keep exactly those such that for every (U,v) in R, U subset Q implies v in Q. Return intersection of these Q (V always qualifies). This computes the least closed set by intersection, without iterative forward chaining or candidate gates. Use a separately derived and implemented reference, distinct candidate and oracle computation, no shared inference helper or generated output labels. Separate algorithms are not by themselves independent review; L1 must establish and record the actual independent evaluation path and residual common authorship. Sharing a frozen input schema is appropriate; disclose any common parser or assumptions, and independently validate fixture interpretation.

Baseline B: symbolic worklist with pending premise counts, reverse incidence and each admitted rule instance handled once when enabled. Initialize pending counts to the full number of premises and membership to empty. Admit each seed once, enqueue it once, and admit targets of zero-premise rules once (deduplicate membership/queue insertion). Process every queued vertex, including initial seeds and zero-premise targets, exactly once; decrement counts for each rule containing that vertex in its premises. Fire each rule once when its count reaches zero, admitting its target only if not already reached. A zero-premise rule fires at initialization and is not fired again. Freeze traversal and count conventions at L1. Return membership set. Define iteration order and cost; compare against A, including empty carrier and no-rule cases. Do not use B as the sole oracle for A or the candidate.

Candidate C: an explicit fixed program of scalar affine/ReLU and linear nodes, with constants, identity wires, and Boolean AND/OR reductions as F3. Compile the graph and n-round schedule without accessing seed-dependent closure or expected outputs. Evaluate the same compiled program for all seed masks in that graph. At each round retain previous layer outputs while computing the next; no in-place updates. Inputs/weights/biases are exact Boolean/small integer values. AND(x,y)=ReLU(x+y-1); OR(x,y)=x+y-ReLU(x+y-1); empty AND=1, empty OR=0. Use deterministic binary reductions and declare gate/wire counting and sharing. Output is the n final membership coordinates only. Decoder validates exact 0/1 values and restores IDs; no closure recomputation or answer-correcting threshold. For n=0 return empty. Record compile-time metadata, explicit gates, parameter/wire counts and execution operations. This is a sparse arithmetic network, not a dense transformer, and any auxiliary non-neural code is named and costed.

Use a standard-library Python scalar binary64 reference execution as the provisional minimum candidate backend; freeze Python version, platform and float semantics at L1 before execution. Require exact Boolean gate outputs under that execution contract. Test both truth tables independently, plus exact intermediate range [-1,2]; reject non-finite or non-Boolean inputs at the public interface (do not silently round or coerce). No claim of automatic transfer to a tensor backend. A later tensor realization is a separate qualified scope. Do not use the oracle to repair circuit outputs.

## 4. Named adversarial fixtures (design)

For all fixtures, specify exact carrier, admitted rule instances, seeds, expected membership and output contract. The following named cases form the minimum required fixture inventory in addition to the exhaustive suite; the L1 manifest must instantiate exact IDs and metadata before any run. Explicitly record fixture overlap with exhaustive cases. Here a,b,c,d denote distinct fact vertices unless stated.

| ID | Input/control | Expected C0 |
|---|---|---|
| C01 | V empty, R empty, S empty | empty |
| C02 | V={a}, R={empty=>a}, S empty | {a} |
| C03 | V={a,b,c,d}, S={a}, R={a=>b,b=>c,c=>d}; also S empty and R adds empty=>a | all four (3 strict rounds for seeded chain; 4 for empty-premise tight chain) |
| C04 | V={a,b,c}, R={{a,b}=>c}, S={a} then {a,b} | {a}; all three |
| C05 | V={a,b}, R={a=>b,b=>a}, S empty then {a} | empty; both |
| C06 | V={a}, R={a=>a}, S empty | empty |
| C07 | V={a,b}, S={a}, two distinct admitted edge IDs for a=>b | both; remove either alone still both; remove both yields {a} |
| C08 | V={a,b}, R={a=>b}, S={a} then {a,b} | both for both cases; distinct rank/witness outcomes (not C0 output) |
| C09 | V={a,b,c,d}, S={a}, R={a=>b,b=>c} then replace b=>c by b=>d | {a,b,c}; {a,b,d}; recompile |
| C10 | V={a,b}, S={a}, non-rule citation a->b | {a} |
| C11 | V={a,b,c}, S={a}, R={a=>b,c=>b} | {a,b}; unreachable alternative witness omitted if C1 later |
| C12 | V={a,b,c}, S={a}, R={a=>b,a=>c,c=>b} | all three; later-enabled witness not in earliest-rank projection |
| C13 | full record graph includes resource r outside fact carrier V={a}; S={a}, R empty | {a}; resource not admitted |
| C14 | C07 transported to alternate vertex and edge string IDs and shuffled input list | transported membership; preserve metadata association |
| C15 | V contains both signed tokens for each of two distinct claims q and z; S contains both q signs, R empty | both q signs only; no explosion |

Invalid fixtures must reject before execution: non-fact seed, non-fact premise/target, unknown vertex reference, duplicate vertex or edge IDs, mismatched context, rule claimed admitted but absent from the externally supplied admitted-rule manifest, malformed encoding length, non-Boolean/NaN/infinite numeric input, and unsupported schema or size. These checks validate consistency with the externally supplied context and admission manifest; they do not authenticate authority, verify evidence or solve F2 adjudication. Freeze valid carrier metadata and a strict typing policy (including whether Boolean and integer 0/1 are accepted, not language-specific implicit truthiness). Do not reject valid repeated rule shapes with distinct IDs. For invalid records log scoped failure, not an empty inferred closure. The validation interface is a separately evaluated requirement.

C08 demonstrates C0 cannot imply C1; C07 demonstrates the membership effect of joint removal only. Include distinct single removals as separate fixed-graph recompilations. An implementation merging duplicate rule shapes could pass every C0 membership cell. C1, separately specified and qualified, must test the actual witness family containing both edge IDs, then the surviving ID after each single removal. At C0, inspect the supplied metadata and compiled incidence contract separately; membership cannot certify edge identity. C09 is a cue-preserving behavior-changing control distinct from C14's symmetry. These controls are direct compilation checks, not a learned counterfactual experiment. C15 does not test the full F2 evidence admission policy.

## 5. Candidate acceptance, failures and resource measurements

Required for scoped C0 qualification after authorization:
- Every scheduled valid base, relabeling and named fixture case matches A exactly in C, and B also agrees with A. Independently evaluate the transported graph using A, B and C and require all three agree with the transported original A result. A non-Boolean output, missing case, misassociated ID, hidden oracle use or unexplained mismatch blocks GREEN. Preserve minimized counterexample and original trace.
- All declared invalid fixtures reject at public boundary; all four truth-table entries for each binary gate exact; no unauthorized output or use of candidate-inaccessible reference values. Identity/order changes do not affect decoded semantics. Expected manifest count must match enumerated schedule; do not substitute random tests for exhaustive ones.
- Freeze a structural audit of the actual executed artifact, independent of final membership comparison: check fixed incidence mapping, each round's inputs from the preceding layer, binary AND/OR lowering, exact constants/weights/biases and n-round unrolling; no seed-dependent compilation, closure lookup table, or A/B inference call in candidate execution/decoding. Validate program identity at execution and gate trace/graph correspondence under a preregistered check. An in-place a=>b=>c sweep seeded at a matches final C0 but fails this audit. A structural pass alone is also not a membership pass. The exact audit mechanism and checker independence are L1 freeze requirements. Record code versions, environment, oracle independence limits, parameter/gate counts, execution status, all failures and actual resource use. F4 adjudicator must be outside candidate control; no automatic self-qualification.
- Record deterministic correctness separately from efficiency. Measure compile time, per-input evaluation latency, peak memory, parameter/wire count, metadata and storage size, and end-to-end validation/encoding/decoding costs for C; analogous input preparation and inference for B and oracle cost for A. Freeze measurement repetitions, process isolation and hardware details at L1. Report repeated timings/median and variation, not an efficiency threshold invented after observing results. Oracle A is a correctness reference, not a competitive performance requirement.

Proposed execution budget: CPU-only, standard library, no network or model downloads, no paid compute, maximum aggregate 30 wall-clock minutes for the entire declared run (including compilation, validation, evaluation and measurement), serial execution of workers with a 512 MiB cap per isolated process; L1 must determine how to enforce the caps and freeze exact commands. If resource caps or required checks cannot be met, mark incomplete/BLOCKED rather than claim a pass; any new budget is a separately versioned protocol. No execution authorized here.

## 6. Scope boundaries and later tests

C1 is a separate later qualification: earliest rank 0 for seeds, min proof-tree height with empty-premise derivations at rank 1, and all rank-compatible edge-instance witnesses. C0 cannot earn C1 through a decoder rerunning the oracle. F2 C2 provenance/revision and retention tests will require independent fixtures: duplicated payload with surviving exact referent, unique required payload missing, authorized narrowed K, and history replay. These remain design leads, not C0 acceptance. F5 deliberative SCC needs hidden counterfactual outcomes, a fixed observation protocol, uncertainty, matched baselines and separate L3 authorization. No model selection.

The owner-ratified F4 retention contract applies to future run records. Keep exact protocol, manifest, revisions, failure witnesses and enough evidence to reproduce required checks; routine lossless compaction and cache removal permitted under that contract. Do not preserve all transient values by default or delete required unique evidence silently. Document any changed guarantees.

L0 disposition proposed: review this finite protocol design and explicitly defer executable implementation, exact fixture manifest, environment/independence checks and formal or independent verification to L1, execution to L2. No GREEN or RED run has occurred.

## Review history

Revision 0.2 addresses [LAB-0-RV1](https://github.com/etblink/relational-intelligence/pull/22#pullrequestreview-6249466401): independent edge-label/order factors and transported reference checks, paired signed carrier and admission boundary, aggregate budget and explicit independence burden. Counts are derived from the proposed domain, not measured. No executable tests or independent qualification claimed.

## External review handoff

Revision 0.3 incorporates the design-level clarifications in [XR-01–XR-04 and additional controls](L0_EXTERNAL_REVIEW_DISPOSITION.md). The original 15 named groups remain; C03 and C07 include additional variants. All exact manifests and structural/numeric audit procedures must be frozen in L1. Counts for the exhaustive slice are unchanged. No tests run.
