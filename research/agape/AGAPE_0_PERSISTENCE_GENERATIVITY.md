# AGAPE-0 — Persistence and generativity
2026-12-14 Pacific. Status: PROVISIONAL_ANALYTICAL / bounded synthetic corroboration / NOT_QUALIFIED. L1 only; related to F0, F1, F5, GEO-0 and NET-0. No new gate, no LAB-0, no model/architecture/weight choice, no donor modification.

## Question and source ceiling
When does persistence of a relational structure force it to enable further relational capacity? This is a precursor question, not a definition of Agape. F0 distinguishes noninstrumental concern from system advantage and requires truthful counterevidence. Start with [Agape source register](../../knowledge_network/AGAPE_SOURCES.md); the complete four-recording review remains open. No speaker attribution or theological proposition is used as a proof premise.

Historical January 2026 ontology discussions record finite relation tokens, typed partial composition, weak associativity, local finiteness, and a derivability discipline: persistence, identity, time and dynamics are not primitive. The exact January Derivability Ledger document has not been located; the historical reconstruction is not a source-exact axiom list. The later frozen NFC canon is a separate, more explicit source: [NFC canon ledger](https://github.com/etblink/Nested-Fibrational-Cosmology/blob/ed3047c2cbc0abc34d2549dd27754e4d3d05af78/NFC_CANON_LEDGER.md), [authority model](https://github.com/etblink/Nested-Fibrational-Cosmology/blob/ed3047c2cbc0abc34d2549dd27754e4d3d05af78/CANON_AUTHORITY_MODEL.md), [BIO branch](https://github.com/etblink/Nested-Fibrational-Cosmology/blob/ed3047c2cbc0abc34d2549dd27754e4d3d05af78/NFC_BIO_Branch.tex) (blob 750a51a0d3b65dd9cbb56ae481e8b1418a503626, conditional replication/heredity endpoint, conditional EVO/MULTI, open BND), [SCC branch](https://github.com/etblink/Nested-Fibrational-Cosmology/blob/ed3047c2cbc0abc34d2549dd27754e4d3d05af78/NFC_SCC_Branch.tex) (blob 1f340e6c1d191c6ecd2e8b6805fd78078ef26dce, conditional structural endpoint, no consciousness claim). Selected excerpts and summaries only; no source-descent proof or independent replay. See [inheritance](../../knowledge_network/INHERITANCE.md) and [F5](../../specifications/STRUCTURAL_COUNTERFACTUALS.md). Related to RSR-26's source-law adequacy warning: abstract structure alone need not supply a natural cognitive carrier. Attribute NFC to Evan Thomas Kotler, Nested Fibrational Cosmology, DOI 10.5281/zenodo.19154706, CC BY 4.0; this note uses links and original analysis.

## Scoped model and controls
Fix a finite directed graph G=(V,E), a persistence region P subset V, and start s in P. The vertices describe configurations (not ontological primitives); edges are declared admissible transitions, not derived dynamics. E_P is the restriction of E to P. Let R be all vertices reachable from s in (P,E_P), including s. Persistence means an infinite E_P walk from s exists. We assume viability (otherwise universal statements are vacuous). Finite means globally finite in this model, not a consequence of mere local finiteness. We do not claim that actual NFC persistence or the Hopf Persistence Conjecture is equivalent to this definition. Let q:P->N be a declared capacity proxy for another relational role. The role, witness inventory, q and transition system require independent justification before any source transfer. No utility, agent, intention or reward is postulated as an ontological primitive.

Define E_+={(u,v) in E_P: q(v)>q(u)} and H=(R, (E_P minus E_+) restricted to R). An increasing event is not necessarily beneficial or autonomous; q is only a proxy.

Null hypothesis/control: persistence does not require E_+. Falsifier of the unconditional finite claim: two configurations with a two-way cycle and constant q=1; persistence is nontrivial yet every edge is non-increasing. Even mutual dependence of the two roles can be stipulated by requiring their joint configurations for transitions while each has only one continuation; this does not entail independent capacity growth. This is a countermodel to the stated graph claim, not to all NFC axioms or ontological Agape.

## AGAPE-0-P1: exact recurrence criterion
For viable s, equivalent:
1. Every infinite E_P walk from s traverses infinitely many E_+ edges.
2. H is acyclic (self-loops count as cycles).
3. There is a rank r:R->N such that r(v)<r(u) for every edge (u,v) of H.

Proof: a reachable H cycle permits a finite E_P prefix followed by repetition of the cycle, contradicting 1. If an infinite walk eventually avoids E_+, its suffix is an infinite H walk, which repeats a vertex and contains a directed cycle. Thus 1 iff 2. For finite acyclic H, let r(u) be the maximum length of an H path starting at u, a finite integer at most |R|-1. Every H edge decreases r strictly. Conversely a cycle cannot strictly decrease a rank back to its initial value. This establishes 2 iff 3. Viability itself is equivalent to a directed cycle reachable from s in E_P.

Quantitative consequence: if the criterion holds, every contiguous block of |R| transitions of any persistent walk contains an E_+ edge; otherwise that block visits |R|+1 vertices in H and repeats one. In a prefix of length T there are at least floor(T/|R|) increasing edges. This is a recurrence bound, not unbounded net growth. A finite capacity range cannot increase strictly forever without decreases. For q(a)=1, q(b)=2 and only a->b->a, every cycle requires an increase and a decrease; persistence forces renewal, not accumulation.

Interpretation: the rank characterizes a limited budget of non-generative continuation. A separately grounded physical or cognitive resource law establishing a decreasing rank would be a sufficient, noncircular route to recurrence. Merely stipulating that every cycle contains an increase is a characterization, not an ontological derivation. No such source-level rank has been derived here.

## AGAPE-0-N1: remaining separation
The preceding two-state positive example has deterministic transitions, so neither role has a choice even though q can rise. If q counts externally distinguishable states or witness refinements, increases could represent surveillance, control, or forced changes, rather than autonomy. Even a properly validated independently realizable option set can be expanded solely to sustain another role's survival; necessity of the helper's survival is not noninstrumental concern. The cardinality of a set ignores which possibilities are lost or gained. A source-grounded autonomy criterion would need actual intervention/choice rights, refusal and withdrawal semantics, preservation of relevant options, and a model of effects on third parties. No moral conclusion is derived from q alone.

The next minimal question: can a source-licensed structure enable and preserve another role's independently realizable continuations even when that contribution is no longer necessary for its own persistence? Compare matched cases with the helper's dependence removed (with intervention semantics justified by F5); no premise specifying benevolence or maximizing q. Test alternatives including reciprocal exchange, coercion, externally selected growth, and no contribution. A favorable conditional result would still not establish machine experience, universal alignment, theological truth, or safe deployment. No presupposition of a Hopf carrier; any transfer needs explicit source objects, maps, invariants and counterexamples.

## Bounded computational corroboration
Before execution: enumerate all 2^9 directed graphs on three labelled vertices (including loops), all 2^3 binary q assignments and all three starts, P=V. Compare existence of simple cycles on reachable vertices (enumerate permutations) with existence of a length-three walk in the respective graph. Fail on any disagreement; classify only viable cases as forced/avoidable. This checks the graph criterion, not a learned agent or an incidence-source bridge. Executed with Python in the assistant analysis environment, exact source below (standard library, no dependencies or seed).

```python
from itertools import product
from collections import Counter
n=3
def walk(E,S,k):
    for _ in range(k):
        S={v for u,v in E if u in S}
    return S
def reach(E,s):
    R={s}
    while True:
        R1=R|{v for u,v in E if u in R}
        if R1==R:return R
        R=R1
def cycles(E,R):
    from itertools import permutations
    return any(all((p[i],p[(i+1)%k]) in E for i in range(k))
               for k in range(1,len(R)+1) for p in permutations(R,k))
stats=Counter()
for bits in product((0,1),repeat=n*n):
    E={(i,j) for i in range(n) for j in range(n) if bits[n*i+j]}
    for q in product((0,1),repeat=n):
        H={(i,j) for i,j in E if q[j]<=q[i]}
        for s in range(n):
            R=reach(E,s)
            viable=cycles(E,R)
            assert viable==bool(walk(E,{s},n))
            avoided=cycles(H,R)
            assert avoided==bool(walk(H,R,n))
            stats["cases"]+=1
            if viable:
                stats["viable"]+=1
                stats["forced" if not avoided else "avoidable"]+=1
            else:
                stats["nonviable"]+=1
print(stats)
```

Observed (original last expression was stats in notebook): Counter({'cases': 12288, 'viable': 10248, 'avoidable': 9786, 'nonviable': 2040, 'forced': 462}). All assertions passed. walk(H,R,n) cannot leave R because R is forward closed in E. The simple cycle search and walk recurrence are distinct calculations but share inputs, same author and environment; this is corroboration, not independent qualification. Binary q and 3 vertices are a narrow illustrative family; labelled cases are not independent empirical samples or probability estimates. Rank and bound are proved analytically, not separately enumerated. No novelty claim; finite graph recurrence and topological ranking are elementary standard results.

## Review boundary
Same-context adversarial review: nonviable starts excluded; cycle may be reached through an increasing prefix; self-loops included; finite vs locally finite separated; the bound uses |R|, not total universe size; recurrent increase does not entail net gain; q is not intrinsic autonomy; no source theorem is imported; no subjective or normative conclusion. No independent referee, Lean, model download, LAB-0, VM work, architecture selection, or qualified result. The original exact ontology ledger, full philosophical source review, source-level rank, and independent realization criterion remain open. Use this as a provisional forward record under the active L1 scope, not a new gate or change to F0.

## Owner-directed continuity disposition

2026-12-14 Pacific. Owner direction: "I want us to be careful not to diverge from our qualified mathematics. We can expand our extrapolate, but we should not be creating independent architecture". Operational interpretation: expand and extrapolate the qualified mathematical program; do not select an independent intelligence architecture. This is a methodological direction, not ratification of a physical or theological claim, not a change to F0/F4, and not a new execution gate.

AGAPE-0-P1 is retained as a generic finite mathematical characterization and negative control only. Its transition graph, persistence region, capacity proxy and rank have no demonstrated source-native realization. The earlier proposed continuation is **held at the source-bridge boundary**: first identify the actual qualified donor structure and determine whether it already supplies a relevant carrier, witness family and transport or continuation operation. Do not develop an autonomous graph architecture, new reward function, or independent generativity mechanism from this result. Neither generic recurrence nor a favorable synthetic score establishes a cognitive mechanism.

Read-only starting donors (not proof dependencies):
- [IBI-17 strict acceptance](https://github.com/etblink/math/blob/d82a06ef145387798f92b8fac8121963447353e8/research/incidence-before-identity/IBI_QUALIFIED_INTEGRATION_R1_GREEN_43788864430_ACCEPTANCE_2026_11_15.md), tested bbc22c6e7dbb46b09db5f0b11a6ef25270a3b8e4: original boson Gram and signed-triple invariance, native SU2/SO3 coefficient relationships. No ontology theorem or full orbit converse.
- [Qualified reuse review](https://github.com/etblink/math/blob/e629ee4e58d89515bc43a5bc66fcedfff014c3df/research/maintenance/rska-pilot/QUALIFIED_REUSE_REVIEW_2026_12_11.md) and [network snapshot](https://github.com/etblink/math/blob/e629ee4e58d89515bc43a5bc66fcedfff014c3df/research/maintenance/rska-pilot/network-current.json): locate exact witness-completeness, incidence and Hopf records before choosing any extension. The ART-L0B3B index entry records signed witness covariance with trial specialization open; no cognitive consequence is established.
- [FPQ-1T R1](https://github.com/etblink/math/blob/e629ee4e58d89515bc43a5bc66fcedfff014c3df/research/formal-papers-qualification/FPQ1T_R1_GREEN_QUALIFICATION_2026_12_06.md): conditional finite-dimensional uniform Gamma9 gap, not a Hopf bundle isomorphism or physical transfer. Do not identify its spectral gap with AGAPE-0 rank or capacity.

Next obligation: a source-exact bridge audit using the existing atlas and inheritance register. Identify qualified declaration and receipt, native carrier and operations, proposed target meaning, mapping and preserved invariants, extra premises, negative controls and exact non-implications. If no mapping is justified, retain the gap and use generic examples only as controls. NFC conditional results and the Hopf Persistence Conjecture retain their existing evidence ceilings. Alternative computational representations remain permitted as comparators or faithful realizations, not independent foundational architectures. No implementation, LAB-0, donor mutation or qualification is authorized by this clarification.
