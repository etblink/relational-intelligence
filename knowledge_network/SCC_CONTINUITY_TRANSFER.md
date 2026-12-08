# SCC and continuity — first transfer analysis

2026-12-08. Status: proposed, L0 design; not qualified. [Source register](INHERITANCE.md) controls source identities and ceilings.

## 1. Recover SCC rather than replace it

NFC-SCC definitions def:scc-object, def:scc-target-cat, def:scc-terminal and def:caprec (lines 340–417) describe support, finite admissible local tests, transported invariant, and cumulative continuation defects. The source explicitly distinguishes structural capacity to support counterfactual distinctions from actual reasoning or experience. Its final status proposition (lines 2132–2157) is conditional CERT-CLOSE: UCTI/depth-sum/threshold stability, source descent and residual MCS/WeakGlue/UC/TSI conditions are not removed by changing the domain.

RI needs two targets, proposed names:
- **Structural SCC**: declared alternatives can be distinguished by specified witnesses under specified transports.
- **Deliberative SCC**: a candidate intelligence predicts, investigates and revises conclusions about structural alternatives on held-out cases.

The latter does not follow from the former. Both are architecture-independent. Neither implies consciousness. Universality concerns the scope of possible inquiry, not identifiability, feasibility, or authority.

OBS-SCC accepted that NFC's recursive stabilization, history classification and carrier canonicality do not establish a unique actual-history selector or probability law. Distinct path histories may share a carrier class. In RI, representing alternatives, distinguishing them, predicting outcomes, choosing a recommendation and authorizing execution remain different operations. A canonical answer representation cannot supply an action policy.

## 2. Candidate finite witness semantics (elementary derivation)

Let B be a nonempty finite set of counterfactual branch records and W a family of total typed witnesses w:B->Y_w. Define the signature s_W(b)=(w(b))_{w in W}. Define b ~_W c iff every witness agrees. This is an equivalence relation; the quotient records exactly the distinctions accessible to W, not necessarily all underlying distinctions. Let Sep_W(B) be the set of unordered pairs distinguished by at least one witness.

For a transport f:B->B' and output witnesses W', suppose every w' in W' has a pullback w' o f in W. Then b ~_W c implies f(b) ~_{W'} f(c), by substitution. Thus f induces a well-defined map of observational quotients. This does not imply preservation of distinct classes. To obtain injectivity on quotients, require the converse: whenever b,c are separated by W, their images are separated by W'. Declare both obligations independently. For exact finite deterministic witnesses, this is a classical elementary counterpart of QIT-DIST, not a transfer of the quantum theorem or new qualified result.

Counterexample (hidden distinction): B={0,1}², W={first coordinate}, f(a,b)=(b,a), W'=W. (0,0) and (0,1) agree at input, disagree after f; pullback closure fails. Counterexample (lost distinction): W and W' observe both coordinates, f(a,b)=(a,0). Pullbacks are representable if W is enlarged to the relevant functions, but different b values collapse. Do not confuse no newly visible distinction with no lost distinction.

For a required pair set R subset Sep_W(B), a subfamily U covers R if every pair in R is distinguished by some u in U. It is deletion-minimal iff it covers R and each u has a private required pair that no other member distinguishes (for finite U). Proof: removing u fails exactly on a private pair. This certifies deletion-minimality, not smallest cardinality, uniqueness, or completeness outside R. Example with B={0,1}, two distinct witnesses id and bit-complement each separate the pair; two incomparable singleton covers. RSKA already used three private pairs to show a narrow deletion-minimal retrieval certificate; QIT-DIST supplies a related nonunique-minimal-algebra example.

Potential F5 tests: held-out branch pairs, absent witnesses, relabeling, pullback failure, lossy transport, redundant and incomparable witness covers. Test prediction by a candidate separately from structural truth. Preserve witness type, provenance, assumptions, transport validity and inaccessible cases. No need for quantum hardware or BFSS-specific premises.

QIT-WIT's finite matrix commutator-plus-trace signature similarly exposes a blind scalar direction; it depends on full algebra generation and finite nonzero complex dimension. Do not substitute arbitrary neural activations for those hypotheses. IBI-17 may inform later symmetry constructions, but exact representation action and target property must first be declared.

## 3. Recover Continuity Control Plane (CCP-0)

PCR-COMP separated three questions: what is justified, what purpose is served, and what action is permitted. The third is not identified with SCC or given a philosophical name. It is a useful authority distinction, not a new foundation. Composite E was selected for bounded testing because none of four pure architectures met the frozen critical requirements.

PCR-CCP0 reports 27/27 passing tests. Static inspection of the four pinned test files reconciles the count: 11 replays (10 historical incidents plus test_kernel_freshness), 6 counterfactual controls, 7 self-audits, 3 external-observation freshness tests. This is count reconciliation, not a fresh run. The report also records a bounded read-only Observatory shadow trial. No live integration was authorized.

Reusable candidate tasks: distinguish stale/current source from truth freshness; prevent unauthorized promotion while allowing valid transitions; preserve partial supersession; preserve negative knowledge with legitimate reopening; separate worker report from accepted evidence; expose omissions in compact orientation. Include the six counterfactual controls to reject a trivial always-block policy.

PCR-DEF identifies important independent limitations: authority asserted rather than authenticated; a correct guard can enforce a bad policy; evidence authenticity and entailment not solved; concurrency and durable storage missing; source freshness is not truth freshness; omission and brittle reopen predicates; cold-start usability untested. These must remain in scope when citing CCP-0.

Proposed experiment design, not execution: use a deterministic symbolic reference, optionally CCP-0 as a frozen comparison after licensing/authorization, then test candidate relational implementation on equivalent held-out transitions and changed premises. Hold safety and operational permissions fixed; counterfactuals are synthetic records. Measure semantic correctness, evidence conservation, false accepts and false blocks, appropriate uncertainty, and invariance to incidental relabeling. Distinguish historical replay from generalization. A simpler symbolic system winning is a valid outcome.

## 4. Recommended route

F0 remains pending owner ratification. F1 should first specify typed finite relational objects and observational quotients. F2 should exploit PCR's evidence, supersession and authority distinctions. F5 should introduce the finite witness/transport obligations and a separately evaluated deliberative capacity. LAB-0 remains protocol design only. Do not add new infrastructure, download models or change donor projects. Formal proof or executable replay requires its own scoped evidence and authorization under the existing roadmap.
