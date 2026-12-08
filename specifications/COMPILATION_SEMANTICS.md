# F3 — Architecture-independent compilation semantics (revision 0.2)

Status: L0 specification proposal, 2026-12-08; not GREEN_QUALIFIED. Work: [F3 #5](https://github.com/etblink/relational-intelligence/issues/5).
Source contracts: [F1](RELATIONAL_SEMANTICS.md), [F2](EPISTEMIC_SEMANTICS.md). No substrate selected.

## 1. Specification, interface and acceptance

Fix a specification F:X->Y, admissible domain X, semantic output Y, and declared assumptions. A backend B has encoding E_B, executable N_theta under declared execution semantics, decoding D_B, and resource contract. A compiler C_B(F) returns a program/parameters theta and optionally architecture, auxiliary code and metadata. State which of these are fixed and which are inputs. Exact correctness means D_B(N_theta(E_B(x)))=F(x) for every x in X. An approximate contract specifies a metric, error threshold, domain, numeric and stochastic assumptions, and whether the bound is pointwise or distributional. It must separately preserve required discrete identifiers or explicitly report their loss. No metric or threshold may be tuned after testing to obtain acceptance.

Define totality on X, input limits, and rejection behavior outside X at the public interface. An internal circuit may assume validated inputs; it is not itself a validator. Distinguish encoding, computation, decoding, and external-store access. A decoder must not silently calculate the very target the backend claims to implement. Any reference computation used in a hybrid backend is named, costed, and attributed to the correct component. Compare end-to-end latency, memory, size, precision, and error as well as computation in the backend alone.

**F3-P1 (necessary information condition).** For deterministic exact execution, equal E_B inputs imply equal decoded outputs. Thus if E_B(x)=E_B(x') but F(x)!=F(x'), no such backend can be exact on X. With side information, the condition applies to the full input available to execution and decoding, including pinned accessible records. This is the F2 recoverability obstruction specialized to the required output, not a guarantee of efficient compilation when the obstruction is absent.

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

Let L=sum_e |U_e|. With binary fan-in, a round uses at most L AND gates and m OR gates for the per-target reductions including the previous bit. Constants and identity wires are separate. Thus n rounds use O(n(L+m+n)) elementary operations/wires including copying state and metadata indices; this is a sparse circuit estimate, not a dense tensor parameter bound. A balanced tree construction has per-round depth O(1+log(1+max_e |U_e|)+log(1+max_v indegree_R(v))), with empty maxima set to zero. Constants may be shared. Actual architecture, fan-out, memory layout, scheduling, gate lowering and packing are backend obligations. An efficient symbolic worklist may avoid repeated full rounds and is a required comparison.

For the stated Boolean expressions, all arithmetic intermediates are small integers between -1 and 2. With exact Boolean inputs, exact weights/biases in {-1,0,1}, arithmetic that evaluates these gate expressions exactly, and ReLU=max(0,z), the Boolean outputs follow. This does not automatically certify arbitrary floating-point kernels, activation approximations, quantization schemes, mixed precision, large fan-in sums or learned perturbations. Declare operation order and execution dtype, record backend versions, and separately test numeric semantics. Do not assume real-arithmetic equality transfers to a pretrained network. Approximate input decoding requires validation and a declared error/rejection policy; no robustness radius is claimed.

## 4. Output levels and retention

Define separate targets rather than claiming the membership circuit implements all knowledge:
- C0: closure membership for fixed R and validated seeds.
- C1: membership, earliest ranks, seed markers and all F1 rank-compatible edge-instance witnesses.
- C2: F2 scoped direct/derived evidence signatures and declared recoverable provenance/history projection K.
- C3: authorized revision/admission workflow and deliberative SCC. Not implemented by C0-C2.

C1 can be obtained by recording round indicators, deriving each earliest rank from its first 1, and evaluating the F1 witness predicate using the retained indexed rule instances. Declare whether these are compiled outputs, auxiliary code, or an external reference implementation, and count their cost. C0 alone cannot recover ranks or individual witnesses for different inputs with equal final closure. C2 adds access to exact admitted evidence identities and the specified historical projection; it may use external storage. C3 requires separately evaluated authority and reasoning, not just a circuit.

### Conservation and garbage collection

The owner clarified on 2026-12-08 that evidence preservation does not prohibit garbage collection or deletion. See [F2 retention clarification](EPISTEMIC_SEMANTICS.md#retention-garbage-collection-and-authorized-deletion). The relevant invariant is a declared epistemic contract, not physical retention of every intermediate or duplicate byte.

For a representation Y and storage transformation g:Y->Y', a lossless-on-contract compaction is admissible when a declared decoder D' recovers the same K(x) from g(E(x)) for all admissible x under the required access conditions. Distinguish this from a deliberate, authorized change of retention contract K->K' (including legitimate privacy, safety, legal or practical deletion). The latter is not proof of preservation of the former K. Disclose affected scope, unavailable distinctions and changed guarantees, retaining only lawful/appropriate minimal decision metadata. Never demand a retained duplicate of data that must be deleted. Authorization is not supplied by this specification.

Derived caches, redundant physical copies and intermediate round traces may be collected if required outputs can still be recovered from surviving data. A unique provenance record or historical witness cannot be discarded under a contract that promises its exact recovery unless recovery remains possible. A tombstone may indicate that a record was removed; it is not the removed evidence. A smaller retention contract must be explicit, prospectively reviewed and not silently weaken an earlier qualification. No repository data has been deleted in this design.

## 5. Integration and comparisons

Compare the exact symbolic reference, worklist, hand-compiled circuits, graph or learned backends, and hybrids under matched task/output contracts and declared compute/storage budgets. A simpler solution winning is valid. For C0, the reference oracle should enumerate closed supersets for very small finite domains (intersection of all closed supersets containing seeds) and use a separately implemented worklist for larger cases; do not use the same synchronous implementation as both candidate and sole oracle. Test arbitrary admissible index relabelings, empty carrier, zero-premise rules, unsupported and seeded cycles, parallel instances, AND premises, unreachable vertices, invalid inputs and fixed-rule contract boundaries.

For future pretrained integration, distinguish circuit construction, installation, elicitation, causal use and generalization. Declare intervention sites, checkpoint and reversible edits, and compare against external tools, prompts, fine-tuning and matched random edits; monitor unrelated capabilities and safety regressions. Do not infer understanding or deliberative SCC from exact execution of a compiled primitive. No checkpoint or architecture is assumed.

## 6. Handoff and limits

LAB-0 must preregister bounds, independent oracle, metrics, invalid-input tests, cost measurement, numeric conformance and frozen evaluation cases before authorized execution. Include explicit tests for C0 versus C1/C2 scope, equal-closure/different-witness collisions, lossless cache eviction and missing unique provenance. F4 must establish authorized retention/revision and required records; F5 investigates structural and deliberative counterfactuals over these mechanisms.

Open: concrete IR serialization, backend choice, dynamic rule interfaces, proof and numeric qualification, memory/time comparison, compiler implementation, integration. No experiments, downloads, paid compute, donor changes or model edits authorized by this document.
