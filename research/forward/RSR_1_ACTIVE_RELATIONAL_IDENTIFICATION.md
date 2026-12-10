# RSR-1 — Active relational identification and its limits

2026-12-09 Pacific. FORWARD_RESEARCH / ANALYTICAL_PROPOSAL / NOT_RUN / NOT_QUALIFIED.
Parent: [RSR-0](RSR_0_RELATIONAL_SELF_RECOGNITION.md), exact commit [cbf4eed8c55ab758488e3071c7e277c783653260](https://github.com/etblink/relational-intelligence/commit/cbf4eed8c55ab758488e3071c7e277c783653260).
Main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. Owner directed beginning isolated investigation; no advancement of active L1, laboratory execution, paid resources or model access. This note is a mathematical design study, not an experiment.

## 1. Question and scope

RSR-0 asks whether a system can identify aspects of its own causal role through relations without comparing itself with a human or receiving the answer as a self-description. Begin with RSR-A (operational identification), not subjective experience. In particular distinguish passive self-attribution from active inquiry: a system may discover which observation would resolve ambiguity, rather than merely receive observations. This is a candidate use of SCC, not established deliberative SCC.

We do not assume that every system can identify itself, that uniqueness is always meaningful, or that a successful estimator creates a self. An action/observation interface is stipulated as an indexical starting relation; it is not an identity oracle. An externally defined target and finite model class are experimental assumptions, not metaphysical conclusions.

## 2. Literature intake — limited, not novelty determination

- Bongard, Zykov, Lipson, *Resilient Machines Through Continuous Self-Modeling*, Science (2006), DOI [10.1126/science.1133687](https://doi.org/10.1126/science.1133687); [authors' laboratory summary](https://www.creativemachineslab.com/evolutionary-self-modeling.html). The robot inferred a predictive model of physical morphology via action/sensation interactions and used the model to adapt locomotion. This is a precedent for functional self-modeling through interaction, not evidence of subjective self-awareness or a validation of RI. Our proposal abstracts from morphology to typed causal roles and ambiguity. Intake limited to laboratory summary and bibliographic records, not a replication or full methodological review.
- Mussmann and Liang, *Generalized Binary Search For Split-Neighborly Problems*, AISTATS 2018, PMLR 84:1561–1569, [publication page](https://proceedings.mlr.press/v84/mussmann18a.html). Active selection of discriminating queries in sequential hypothesis testing is established work. Its complexity guarantees depend on assumptions. Our finite target-identification statements below are elementary derivations related to that literature and F5-P3; no novelty or transfer of their stronger bounds asserted. Intake limited to publication abstract.
- [F5 structural counterfactuals](../../specifications/STRUCTURAL_COUNTERFACTUALS.md) and [F1 relational semantics](../../specifications/RELATIONAL_SEMANTICS.md) provide scoped factorization and transport concepts. Neither is imported as a qualified implementation.

## 3. RSR-P2 — Active target identification

Let H be a nonempty finite set of possible deterministic mechanisms consistent with the initial evidence. Let T:H -> Y be the operational target in a common, typed codomain. Let Q be a finite family of permissible queries, with total deterministic answer maps a_q:H -> A_q, each A_q finite and typed. Assume queries can be repeatedly applied in any order without changing h or its subsequent response maps (e.g. controlled, reproducibly reset synthetic scenarios). Partial, destructive, history-dependent and stochastic interventions are excluded here.

For a transcript tau=((q_1,r_1),...,(q_k,r_k)), define
```
H_tau = {h in H : a_qj(h)=r_j for all j}
U_tau = {T(h) : h in H_tau}.
```
Report incompatibility for empty H_tau; otherwise report target identified only when U_tau is singleton. The empty transcript is permitted.

**Proposition.** There exists a deterministic adaptive policy guaranteed to identify T on H in finitely many queries iff every h,h' in H with T(h) != T(h') is separated by some q in Q (a_q(h) != a_q(h')). When this holds a policy needs at most min(|Q|, |H|-1) queries in the worst case.

Necessity: if two cross-target mechanisms agree on every query, their transcripts agree inductively under every deterministic policy. Termination cannot yield distinct correct targets for the two. Sufficiency: on a nonempty current version space S, stop if T(S) singleton. Otherwise choose two members with different targets, then a query separating them. The actual answer retains a nonempty strict subset of S, because at least one of the two members is excluded. Thus each query removes at least one candidate, and previously used queries cannot separate the current S. Termination occurs within both stated bounds. No efficiency claim about finding or implementing the policy, the enumeration of H or admissible queries; this is an existence result.

For a fixed query subset Q0, target identification is possible iff Q0 covers all unordered cross-target pairs by separation. Minimum-cardinality nonadaptive query selection is therefore precisely a finite set-cover instance with universe of cross-target pairs and one subset per query. An empty universe permits no queries. Failure to cover yields an explicit indistinguishable pair. Adaptive and nonadaptive budgets are distinct.

If all queries have binary answers and |T(H)|=m, a worst-case decision tree depth d satisfies 2^d >= m (at least one leaf per target); hence d >= ceil(log2 m). The bound is not generally attainable. These are analytical observations, not claims about machine intelligence or practical query cost.

## 4. RSR-N3 — Exact worked role-identification problem

Consider four abstract nodes V={A,B,C,D}. One hidden role s is wired to a local action interface. The estimator sees the same baseline observation (all zero) in all four worlds. It may request a bounded, externally authorized synthetic pulse and observe a predeclared group readout. For q indexed by S subset V the binary readout is 1 iff s lies in S. The readout is stipulated as a deterministic abstraction of a pulse routed to one node, observed through a group detector; it does not expose s as a label. The evaluator knows s. Candidate sees query response only, not routing metadata. Target T(h_s)=s in the current presentation.

With the two group detectors S1={C,D}, S2={B,D}, the analytic answer table is:

| Hidden role | q1 | q2 |
|---|---:|---:|
| A | 0 | 0 |
| B | 0 | 1 |
| C | 1 | 0 |
| D | 1 | 1 |

Two queries identify the role; one binary query cannot distinguish four. This is an optimal construction within this stipulated family. For n roles with arbitrary subset detectors, binary coding uses ceil(log2 n) queries, matching the lower bound (n=1 uses none). No need to assume any relationship to a human.

**Negative control 1: singleton detectors only.** If available queries are only S={v}, an all-negative path eliminates one role per query and at least n-1 queries are necessary in the worst case. Sequential elimination achieves n-1. This is a strict contrast with arbitrary subset detectors for n>=4. Query access, not merely reasoning capacity, controls discoverability.

**Negative control 2: missing detector.** If only q1 remains, target set after response 0 is {A,B}, or after 1 is {C,D}; the correct answer is a class, not a fabricated individual. This is not a deficiency of a candidate that reports ambiguity.

**Negative control 3: semantic relabeling.** Transport the entire typed system, detector memberships and target under any permutation pi of V. Then 1[s in S] = 1[pi(s) in pi(S)], so the same answer transcript identifies pi(s). This checks the task semantics only; an implementation must separately demonstrate equivariance. A fixed label-based tie breaker or lookup against canonical IDs is not adequate. Preserve membership/meaning while permuting labels.

**Negative control 4: direct self-label leak.** If the candidate is supplied with routing metadata revealing s, trivial readout is possible with zero queries. Exclude such side channels from the experimental interface. A lookup table over response patterns is a legitimate baseline; a table of hidden targets is leakage. Demonstrating this toy inference does not distinguish generic system identification from genuine self-model use.

## 5. RSR-P3 — Causal reach is not a system boundary

Two mechanisms have local input a and observed nodes x,y. All inputs and outputs binary. M1: x=a, y=x. M2: x=a, y=a. Under every permitted intervention on a alone, both yield x=y=a. They agree on the complete input/output relation but differ on the intervention do(x=0) at a=1, for which M1 predicts y=0 and M2 predicts y=1. With no admissible x-intervention or additional distinguishing observation, the internal causal edge x->y is unidentifiable even though the system can map its influence over both x and y. The causal reach of an action is not equivalent to its implementation boundary, ownership or identity. This instance of RSR-P1/RSR-P2 prevents treating all responsive external processes as part of the self. No claim that any live-system intervention is permissible.

## 6. What would count as progress toward RSR-B?

The role estimator could succeed without a reusable self-model. A later proposed design must distinguish (i) accurate target inference, (ii) an explicit revisable representation of the inferred role and causal limitations, and (iii) causally useful deployment of that representation on a new held-out task. Compare:
- direct fixed-policy/lookup and generic system-identification baselines with matched observation budgets;
- role-estimator with a representation available to the prediction policy;
- matched intervention on the represented role/evidence (false, ambiguous, corrected or unavailable) with independent output oracle, controlling for collateral disruption.

Use role reassignment, identifier transport and held-out mechanisms to reduce memorization. Include both supported and underdetermined cases; measure wrong assertions separately from justified abstention. Prespecify information access, causal interventions, task target, controls, splits and thresholds before execution. An external evaluator supplies truth labels, not a human resemblance score. Improvement under this test would support only a scoped functional self-model claim; subjective experience and diachronic personal continuity remain separate questions.

Next analytical obligations: stateful query protocols with explicit reset/history semantics; define self-model reuse vs generic prediction with a nontrivial held-out task; review literature and independent objections. Do not choose a neural model, require a human reference, or assume a dedicated server is necessary for these finite tasks.

## 7. Scope and review

Same-context adversarial pass: added total query/reset assumption, finite termination bounds, nonadaptive cover distinction, singleton detector lower bound, label transport, role-leak control and causal boundary counterexample. These are analytical derivations with manually reasoned examples, not executed tests, formal Lean proofs or independent review. No CI or LAB-0 invocation. No source changes outside this new forward document; L1 gate, existing protocol and knowledge index remain untouched. Future empirical protocol, integration or paid infrastructure requires separate review and authority.
