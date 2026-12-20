# BFSS future witness space — one new generator changes the required memory

20 December 2026 Pacific · L1_SOURCE_NATIVE_ANALYTICAL / LOCAL_EXACT_CHECK / NO_NEW_QUALIFICATION · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · [Plan](https://github.com/etblink/relational-intelligence/commit/7d145227cf53828619a5b3af049de706b3acd894)

**For one specified source moment, the minimal linear memory for every future expectation is 15 under one transformation family and 16,383 after admitting one additional generator.** The additional generator has degree 12 in the original Majoranas. Repeated operations and the allowed control family matter. A single new gate acting alone is insufficient for this expansion.

## 1. Exact source continuity

This work extends [BFSS witness scrambling](../BFSS_WITNESS_SCRAMBLING.md), [witness hierarchy](../BFSS_WITNESS_HIERARCHY.md) and [finite witness sufficiency](../RI_WITNESS_SUFFICIENCY.md), and connects their observation criterion to [RI-WD-13/14](https://github.com/etblink/relational-intelligence/pull/164). Same original 48 normalized Majoranas on Fermion 2, original trace and source spin-block/color labels. The earlier gauge-invariance derivation in [AGAPE-4](../../agape/AGAPE_4_GAUGE_INVARIANT_ENLARGEMENT.md) is used without changing its physical-state restrictions.

Recovered the [math atlas](https://github.com/etblink/math/blob/e629ee4e58d89515bc43a5bc66fcedfff014c3df/research/maintenance/knowledge-atlas/README.md) and reread the exact source blobs named in the earlier record. They supply these premises. The qualification claims are historical; no fresh Lean replay or original artifact rehash.

| Premise and source root | Exact blob | Historical run |
|---|---|---|
| sourceNormalizedGamma_sq_one, sourceNormalizedGamma_pairwise_CAR | 7abc03723b3111e4a03389b722054e50d6a9bf30 | [43811766549](https://github.com/etblink/math/actions/runs/43811766549) |
| originalMajorana_bivector_skewAdjoint | d08200fae8ef6c9c9544414307ad537f1eeaa4a4 | same |
| originalPlane_axes_color_sum | d49e8238115f221cf68d94e95c83661e82e6ab78 | [47409518340](https://github.com/etblink/math/actions/runs/47409518340) |
| adjointColorMatrix_orthogonal | 553869f1287c64893398c3b79c04fe010023bd08 | see [AGAPE-4](../../agape/AGAPE_4_GAUGE_INVARIANT_ENLARGEMENT.md) |
| originalFockTrace_mul_comm | a6f93c62c83bf51a0b89691196f875399d2896fa | [43983772199](https://github.com/etblink/math/actions/runs/43983772199) |
| originalSpin9Central_activeGamma_negative_starAction | 6b7e627d902f7f9c291cc54b1f3aa1e4dfd5bc1d | [43806215702](https://github.com/etblink/math/actions/runs/43806215702) |
| originalFockWitnessSignature_injective | 5fafaa3d73d3761719ea160466b40d94b85d74db | [44208084307](https://github.com/etblink/math/actions/runs/44208084307) |

The CAR and adjoint premises bind the ordered-word algebra and the Hermitian color sums. ART-L0B3A concerns actual ordered source planes under the original G4E fermion gauge unitary. We reread its [R3 GREEN_QUALIFIED receipt](https://github.com/etblink/math/blob/e629ee4e58d89515bc43a5bc66fcedfff014c3df/research/hopf-persistence/HPCARTL0B3A_R3_STRICT_GREEN_47409518340_2026_12_04.md). G3A supplies the square orthogonal color matrix, giving the delta contraction in AGAPE-4. Trace cyclicity and CAR give orthogonality of distinct Majorana supports. CS0 gives evenness under central sign. The full operator-valued commutator signature from W0C1 is strictly a different access contract. We do not substitute a scalar moment for that signature. The new span argument uses the generic [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) kernel/factorization result (R3 strict pass [49714491211](https://github.com/etblink/relational-intelligence/actions/runs/49714491211)).

## 2. A concrete orbit in the original algebra

Order the 16 literal spin blocks and number their three colors consecutively. Fix a=0 and c=15; let K be the other 15 blocks (including a and excluding c). Write

    X = sum_j i gamma_aj gamma_cj.
    A_uv = sum_j i gamma_uj gamma_vj.
    Q_uv = product_j (i gamma_uj gamma_vj)
         = (A_uv^3 - 7 A_uv)/6.

All are Hermitian, and Q_uv is an involution. The color-summed operators are gauge invariant and central-sign even by the preceding premises; so are polynomials and products of them. For any even subset T of K, take Q_T as the product of Q_uv on consecutive pairs of sorted T. Factors act on disjoint even supports and commute. Thus Q_T is itself a Hermitian involution supported on the complete three-color blocks T. The empty product is I. The gate

    U_T(t) = cos(t) I + i sin(t) Q_T

is reversible, gauge invariant and even. In particular U_T(pi/4) is the normalized sum of I and i Q_T used in witness scrambling.

For an odd subset S of K put D_S = S symmetric_difference {a}. Define E_S = Q_D_S X when a belongs to S, and E_S = i Q_D_S X otherwise. D_S is even. Q_D_S commutes or anticommutes with X according to whether a is absent or present in D_S. Hence E_S is Hermitian, E_S^2 = X^2, and ||E_S|| = 3. E_{a}=X.

Each E_S contains three distinct ordered Majorana words. Each contains exactly one c-color label, which identifies its generating term of X. Removing that term's support by symmetric difference then recovers D_S and S. Distinct S therefore have disjoint support words. All words are nonidentity, even, and orthogonal under normalized trace tau on the original finite carrier. In particular tau(E_S E_R)=3 delta_SR.

For a complete-block word Q_T of even grade, commutation with a word depends on the parity of the overlap. With Q_D_S the overlap parity is |T intersect D_S| mod 2, because each common block contributes three. With each term of X it is the indicator of a in T. Adding the parities gives |T intersect S| mod 2, independently of color. At pi/4, conjugation leaves E_S fixed for even overlap; for odd overlap it sends E_S to iQ_T E_S, which equals E_{S symmetric_difference T} up to a real sign. This follows by CAR reduction of complete-block words and Hermiticity. At a general angle the latter case gives cos(2t) E_S + sin(2t) iQ_T E_S.

Consequently each reachable subset represents one independent real direction rather than merely a distinct gate sequence. The reachable span is invariant under every generator with arbitrary real angles, and already spanned by the discrete pi/4 endpoints. Inverses are allowed, so the orbit for Heisenberg observables U* X U has the same span. Even restricting to positive pi/4 gates, their inverses can be generated by repetitions up to a scalar phase.

## 3. Closure, lower bound, and one invariant direction

- Two-block gates: odd overlap means one occupied and one unoccupied block. Symmetric difference swaps them. Starting from the singleton {a}, any singleton is reachable in at most one gate; larger sets are not. Dimension 15.
- Add the fixed four-block gate with T={0,1,2,3}. Pair gates can move any subset of a given cardinality to any other subset of that cardinality. For odd size 1 through 11, there are enough unoccupied blocks to arrange exactly one occupied and three unoccupied in T. The new gate increases occupancy by two. Repeating this argument, all subsets of sizes 1,3,5,7,9,11,13 are reachable. Neither pair nor four-block gates can reach K because K has even overlap with every gate, and each gate is an invertible permutation of subset labels. Hence the span has dimension 2^14 - 1 = 16,383. This is exact for the declared control family, including arbitrary angle gates.
- All four-block gates yield the same eventual span. They shorten the required paths. The full odd subset K remains fixed by every even complete-block Q_T, even if larger even sets are allowed. E_K has degree 44, is independent of every accessible direction, and is invariant under all those conjugations. This is one obstruction within the displayed family; no completeness statement is made for the full invariant algebra.

A single four-block gate changes the reachable capacity **only together with the pair gates**. Disjoint-support products are particular polynomial interactions of degree six or twelve in original Majoranas. They are not asserted to be experimental controls or the BFSS Hamiltonian. No general claim of controllability or computational universality.

| Family | Independent directions | Largest degree among these directions | Max shortest endpoint steps from X |
|---|---:|---:|---:|
| Identity only | 1 | 2 | 0 |
| All 105 pair gates | 15 | 6 | 1 |
| Pair gates + one four-block gate | 16,383 | 42 | 17 |
| Pair gates + all 1,365 four-block gates | 16,383 | 42 | 6 |

The last column counts formal pi/4 gate steps modulo signs, not physical time. At finite step budgets, the exact new-direction counts appear in [results.json](results.json). For the single added gate the eventual span is large, but the per-step growth is much slower than when every quartet is available. No identification of degree with spatial separation or complexity of physical measurement.

## 4. Why this is a memory result

For an ambient state rho write x_S=tr(rho E_S). For a chosen future sequence with known parameters, the expectation of X after it is a known linear combination of x_S for reachable S. Storing those expectations suffices. We ask for an exact linear summary prepared once, before the future sequence is known, and assume the relevant observables can in principle be evaluated on the initial state. This is an expectation-value task, with trace known. It assumes no observation-conditioned physical collapse, state refresh or new measurements at decoding.

Conversely, on W=real span of reachable E_S, fewer independent scalar linear readings have a nonzero common kernel vector H. Every such H is traceless, Hermitian, gauge invariant, and even. In the full ambient algebra, rho_±=(I±epsilon H)/dim(Fermion 2) are normalized positive for sufficiently small positive epsilon. Their old observations are identical. Orthogonality and reachability give a future endpoint whose expectation differs. This proves the lower bound on linear observations even if the decoder is nonlinear. It applies on all ambient states and on the gauge-invariant even ambient family, which contains these perturbations. It is the RI-LEAN-06 defect relation restricted to a source-native observable span. The result measures real coordinates, not bits, data-storage cost, finite-shot access or algorithmic complexity.

Explicit witness pair: take Y=U_T(pi/4) X U_T(pi/4)* for the fixed quartet T. Its odd subset is {1,2,3}, so it is orthogonal to all 15 pair-family witnesses, and ||Y||=3. The normalized densities (I±Y/3)/dim(Fermion 2) have equal expectations of X after every pair-only sequence. The inverse quartet then yields the X expectation gap 2. Their trace distance is 1/2 as in the prior verified calculation, because Y is unitarily conjugate to X. The distinction survived the representation and was outside the earlier family of accessible future expectations. Under every sequence built from all the specified even complete-block gates, perturbations along E_K remain inaccessible to X; an additional direct E_K reading would distinguish them.

For the finite promised null-or-one-witness family, coding which candidate occurred can use far fewer coordinates. For approximate or finite-precision decisions the minimum depends on state promises, tolerance and costs. If future controls are known to be limited, use the appropriate truncated span. None of these dimension results grant measurement permission or justify discarding original evidence. The previous BFSS hierarchy exhibits 8,192 high-degree orthogonal witnesses; this result describes a different, closed orbit of a single moment, including both types of degree counted in the table.

## 5. Connection to computational mechanics and RI

The video on [belief-state geometry](https://www.youtube.com/watch?v=Xfyh5zGKlec&t=272s) motivates preserving distinctions for future tests. [Shai et al.](https://arxiv.org/abs/2405.15943) investigate learned representations. [Barnett and Crutchfield](https://arxiv.org/abs/1412.2690) discuss input-dependent process structure. [Bény, Kempf and Kribs](https://arxiv.org/abs/0705.1574) give an established observable-oriented formulation of quantum error correction. Our result is a linear Heisenberg-orbit closure calculation. It does not apply a quantum error correction theorem or model a stochastic transducer, and makes no novelty claim for general observability or Clifford algebra.

The earlier RI-WD-13/14 distinction is now supported by an analogous source-native construction: agreement under every old future test can coexist with disagreement after admitting one new intervention. A memory sufficient for the old task cannot in general reconstruct the missing direction from its saved values. Reversibility preserves distinguishability globally but gives no guarantee of present or future restricted access. This separates persistence from rigidity in a precisely bounded setting. It supplies neither a neural encoding nor an account of motivation, Agape or consciousness.

Next question: how can the system certify which future interventions are admissible before compressing? The rank jump suggests specifying the transformation contract first and testing a deliberately withheld generator against any proposed summary. Treat unexpected interventions as a scope change. The R2 pilot remains a separate behavioral study. Do not enlarge it in flight.

## 6. Replay and limits

[study.py](study.py) uses exact block-subset closure over all pair and quartet menus, with distances from X. [verify.py](verify.py) does not import it; it uses 48-bit ordered-word support, exact small Gaussian integer coefficients (Python complex values with exactly representable components), the 105 source pair polynomial identities, squares and adjoints and signed transitions. It checks the independent support dictionary including the invariant direction (49,152 distinct words), 1,575 pair-only and 1,736,598 pair-plus-one transitions including reverse-support/sign checks. It verifies the concrete hidden pair by full numerator multiplication, their old blind witnesses and recovered gap. All-four endpoint depths are calculated by the subset argument, not a second exhaustive coefficient search across every quartet. Both implementations are same-author. No physical state preparation, live model computation, new strict qualification, LAB-0 or gate change. The analytic trace and source mapping, rather than a dense 2^24 matrix enumeration, support the ambient statement. Gauge-physical projection can change rank and normalization. No BFSS Hamiltonian evolution, thermal scrambling or Page-curve claim follows.

Run Python 3.12.16 with assertions enabled from this directory.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 verify.py > "$out/verification.json"
cmp verification.json "$out/verification.json"
~~~
