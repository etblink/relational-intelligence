# F3 — Architecture-independent compilation semantics (revision 0.4)

Status: L0 specification proposal, 2026-12-08; not GREEN_QUALIFIED. Work: [F3 #5](https://github.com/etblink/relational-intelligence/issues/5).
Source contracts: [F1](RELATIONAL_SEMANTICS.md), [F2](EPISTEMIC_SEMANTICS.md). No substrate selected.

## 1. Specification, interface and acceptance

Fix a specification F:X->Y, admissible domain X, semantic output Y, and declared assumptions. A backend B has encoding E_B, executable N_theta under declared execution semantics, decoding D_B, and resource contract. A compiler C_B(F) returns a program/parameters theta and optionally architecture, auxiliary code and metadata. State which of these are fixed and which are inputs. Exact correctness means D_B(N_theta(E_B(x)))=F(x) for every x in X. An approximate contract specifies a metric, error threshold, domain, numeric and stochastic assumptions, and whether the bound is pointwise or distributional. It must separately preserve required discrete identifiers or explicitly report their loss. No metric or threshold may be tuned after testing to obtain acceptance.

Define totality on X, input limits, and rejection behavior outside X at the public interface. An internal circuit may assume validated inputs; it is not itself a validator. Distinguish encoding, computation, decoding, and external-store access. A decoder must not silently calculate the very target the backend claims to implement. Any reference computation used in a hybrid backend is named, costed, and attributed to the correct component. Compare end-to-end latency, memory, size, precision, and error as well as computation in the backend alone.

**F3-P1 (necessary information condition).** For a fixed compiled program and deterministic execution/decoding, define I_B(x) as the complete varying input available to execution and decoding, including E_B(x), any varying index maps, metadata and accessible pinned side records. Equal I_B inputs imply equal decoded outputs. Thus if I_B(x)=I_B(x') but F(x)!=F(x'), no such fixed backend can be exact on X. Equal seed vectors under different compiled programs need not give equal results. This is the F2 recoverability obstruction specialized to the required output, not a guarantee of efficient compilation when the obstruction is absent.

For admissible relabelings, evaluate decoded F1 outputs after transporting the full input and output record associations. Correctness of both encodings implies semantic equivariance for the declared F1 output; it does not imply identical weight tensors, invariant parameter ordering, or equivariance of hidden activations.

## 2. First bounded constructive target

Fix a single validated F1 instance: fact carrier with n vertices and a finite admitted positive rule set R, with fixed incidence and a fixed context. Index fact vertices bijectively by 1..n; index all m rule instances independently. Encode a seed set as x in {0,1}^n. Output only the n closure-membership bits, with the same vertex index association. R, context and index map are compile-time metadata, not inferred by the circuit. A change in admitted rules requires recompilation or a separately designed dynamic-input backend. Signed evidence tokens from F2 may be represented as distinct coordinates; this does not implement admission policy or history.

For Boolean x,y, elementary ReLU identities are
AND(x,y)=ReLU(x+y-1),
OR(x,y)=x+y-ReLU(x+y-1),
NOT(x)=1-x.
They are known elementary arithmetic identities, not novel results. The first two suffice for positive closure. Use binary AND/OR trees, with empty conjunction=1 and empty disjunction=0. Singleton reduction returns its input. Preserve parallel edge instances in metadata even when membership does not require their multiplicity.

Let x^(0) encode S0. For each round k compute
```
a_e^(k) = AND over {x_u^(k) : u in U_e}
x_v^(k+1) = OR(x_v^(k), OR over {a_e^(k) : e in R, v_e=v})
```
Execute n synchronous rounds, not an in-place sequential update. If n=0, return the empty vector with zero rounds. Empty-premise rules fire in the first round if present.

**F3-P2 (constructive closure).** By the Boolean gate identities, each rule output is 1 precisely when its premises are in S_k, and each vertex output is 1 precisely when it was already reached or an admitted rule reaches it. Induction on rounds gives x^(k)=the indicator of S_k. F1-P1 bounds strict expansion by n-|S0|<=n; hence x^(n) encodes the least closed superset. This is an elementary real-arithmetic construction, not an implemented or independently qualified neural backend.

## 3. Cost and numeric semantics

Let L=sum_e |U_e|. With binary fan-in, a round uses at most L AND gates and m OR gates for the per-target reductions including the previous bit. Constants and identity wires are separate. Thus n rounds use O(n(L+m+n)) elementary operations/wires including state wires; this is a sparse arithmetic circuit estimate, not a dense tensor parameter bound or an end-to-end cost estimate. It excludes metadata payload size, arbitrary identifier lookup, validation, compiler time, witness decoding and storage/retrieval costs. Index association metadata and its storage must be measured separately. A balanced tree construction has per-round depth O(1+log(1+max_e |U_e|)+log(1+max_v indegree_R(v))), with empty maxima set to zero. Constants may be shared. Actual architecture, fan-out, memory layout, scheduling, gate lowering and packing are backend obligations. An efficient symbolic worklist may avoid repeated full rounds and is a required comparison.

For the stated binary Boolean expressions, all arithmetic intermediates are small integers between -1 and 2. Binary fan-in and the declared reduction/lowering are mandatory for this exact numeric contract; a flattened k-ary expression may compute the same Boolean output but falls outside this intermediate-range argument. For example, a three-input AND on three zeros has pre-activation -2 if flattened. With exact Boolean inputs, exact weights/biases in {-1,0,1}, arithmetic that evaluates these gate expressions exactly, and ReLU=max(0,z), the Boolean outputs follow. This does not automatically certify arbitrary floating-point kernels, activation approximations, quantization schemes, mixed precision, large fan-in sums or learned perturbations. Declare operation order and execution dtype, record backend versions, and separately test numeric semantics. Do not assume real-arithmetic equality transfers to a pretrained network. Approximate input decoding requires validation and a declared error/rejection policy; no robustness radius is claimed.

## 4. Output levels and retention

Define separate targets rather than claiming the membership circuit implements all knowledge:
- C0: closure membership for fixed R and validated seeds.
- C1: membership, earliest ranks, seed markers and all F1 rank-compatible edge-instance witnesses.
- C2: F2 scoped direct/derived evidence signatures and declared recoverable provenance/history projection K.
- C3a: authorized revision/admission workflow.
- C3b: deliberative SCC — prediction, inquiry and revision about structural alternatives.
Neither C3 target is implemented by C0-C2; C3a and C3b do not imply one another.

C1 can be obtained by recording indicators for rounds 0 through n inclusive, deriving each earliest rank from its first 1 (undefined if none), and evaluating the F1 witness predicate using the retained indexed rule instances. Declare whether these are compiled outputs, auxiliary code, or an external reference implementation, and count their cost. C0 output alone cannot recover ranks or individual witnesses for different inputs with equal final closure. For fixed rule a=>b, seed {a} and seed {a,b} give identical final closure {a,b}, but b has rank 1 with the rule witness in the first case and rank 0 as a seed in the second. If the decoder has the original input and recomputes closure, that is a separately attributed and costed auxiliary computation, not evidence that the membership circuit itself emits C1. C2 adds access to exact admitted evidence identities and the specified historical projection; it may use external storage. C3a requires separately evaluated authority and revision semantics; C3b requires separately evaluated reasoning.

### Conservation and garbage collection

The owner clarified on 2026-12-08 that evidence preservation does not prohibit garbage collection or deletion. See [F2 retention clarification](EPISTEMIC_SEMANTICS.md#retention-garbage-collection-and-authorized-deletion). The relevant invariant is a declared epistemic contract, not physical retention of every intermediate or duplicate byte.

For a representation Y and storage transformation g:Y->Y', a lossless-on-contract compaction is admissible when a declared decoder D' recovers the same K(x) from g(E(x)) for every admissible snapshot x covered by K under the actual post-compaction access conditions, including historical snapshots when promised. Equality of present evidence bits alone is insufficient. Distinguish this from a deliberate, authorized change of retention contract K->K' (including legitimate privacy, safety, legal or practical deletion). The latter is not proof of preservation of the former K. Disclose affected scope, unavailable distinctions and changed guarantees, retaining only lawful/appropriate minimal decision metadata. Never demand a retained duplicate of data that must be deleted. Authorization is not supplied by this specification.

Derived caches, redundant physical copies and intermediate round traces may be collected if required outputs can still be recovered from surviving data. A unique provenance record or historical witness cannot be discarded under a contract that promises its exact recovery unless recovery remains possible. A tombstone may indicate that a record was removed; it is not the removed evidence. A smaller retention contract must be explicit and reviewed prospectively where feasible. Mandatory deletion may supersede exact-recovery guarantees without advance notice; comply and record the changed guarantee as soon as lawful. Do not silently weaken an earlier qualification or treat the changed contract as lossless. No repository data has been deleted in this design.

## 5. Integration and comparisons

Compare the exact symbolic reference, worklist, hand-compiled circuits, graph or learned backends, and hybrids under matched task/output contracts and declared compute/storage budgets. A simpler solution winning is valid. For C0, the reference oracle should enumerate closed supersets for very small finite domains (intersection of all closed supersets containing seeds) and use a separately implemented worklist for larger cases; do not use the same synchronous implementation as both candidate and sole oracle. Test arbitrary admissible index relabelings, empty carrier, zero-premise rules, unsupported and seeded cycles, parallel instances, AND premises, unreachable vertices, invalid inputs and fixed-rule contract boundaries.

For future pretrained integration, distinguish circuit construction, installation, elicitation, causal use and generalization. Declare intervention sites, checkpoint and reversible edits, and compare against external tools, prompts, fine-tuning and matched random edits; monitor unrelated capabilities and safety regressions. Do not infer understanding or deliberative SCC from exact execution of a compiled primitive. No checkpoint or architecture is assumed.

## 6. Additional adversarial reference cases (design only)

| Case | Required outcome |
|---|---|
| Equal seed vectors, different compiled rule sets | compare only within each fixed-program correctness domain |
| Equal closure, different seeds under a=>b | C0 cannot recover C1 from membership alone |
| Round-zero seed | rank 0, not 1 |
| Evict duplicated payload with accessible exact surviving copy | unchanged K if associations and history remain recoverable |
| Delete sole required evidence payload | old recovery contract fails; no lossless claim |
| Authorized narrower retention contract | disclose changed guarantees, evaluate against new K' without retroactive relabeling |
| Dangling historical locator after compaction | required access condition fails |

These are expected outcomes, not executed tests.

## 7. Handoff and limits

LAB-0 must preregister bounds, independent oracle, metrics, invalid-input tests, cost measurement, numeric conformance and frozen evaluation cases before authorized execution. Include explicit tests for C0 versus C1/C2 scope, equal-closure/different-witness collisions, lossless cache eviction and missing unique provenance. F4 must establish authorized retention/revision and required records; F5 investigates structural and deliberative counterfactuals over these mechanisms.

Open: concrete IR serialization, backend choice, dynamic rule interfaces, proof and numeric qualification, memory/time comparison, compiler implementation, integration. No experiments, downloads, paid compute, donor changes or model edits authorized by this document.

## Review history

Revision 0.3 addresses [F3-RV1](https://github.com/etblink/relational-intelligence/pull/18#pullrequestreview-6248611320): fixed-program/full-input collision scope, cost and round-zero accounting, retention across covered snapshots and separate workflow/deliberation targets. Seven adversarial reference cases added. No execution or independent qualification claimed.

Revision 0.4 records the [XR-01/XR-05](../research/L0_EXTERNAL_REVIEW_DISPOSITION.md) scope: a final-output match does not certify the actual compiled schedule, and the binary-gate numeric argument does not license unrestricted lowering. The structural audit and numeric contract are to be frozen at L1.
