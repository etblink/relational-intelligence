# RI-CR-01 · What can the seed relations tell us before full recovery?

[Study](README.md) · [Image replay](seed.py) · [Compact matrices and trials](seed.json) · [Separate arithmetic](check.py) · [Checks and counterexample](checks.json)

## Source boundary

The [mathematics team's first reconstruction](https://github.com/etblink/math/commit/fde5b8de1669141cde58cc995ae7bc8771db1ce8) used a floating-point restricted Gram matrix. The near-zero eigenvalue, gap and agreement with native fixtures supply numerical evidence. The subsequent [exact uniqueness memo](https://github.com/etblink/math/blob/9133be8812ccf0e01f9270a3b6caf655678519da/research/computational/python-first-20261124/bfss-physical-implication/FIXED52_SEED_EXACT_UNIQUENESS_2026_12_21.md) makes a distinct argument. It reports qualified invariance of the original seed and an exact lower bound from a nonzero invariant, together with a modular upper bound subject to the representation-theoretic identification and reduction assumptions. The memo identifies the native vacuum coefficient −84 as the scale convention. Its uniqueness argument is not a Lean receipt. The [current handoff at the review](https://github.com/etblink/math/blob/9133be8812ccf0e01f9270a3b6caf655678519da/research/maintenance/PROJECT_LEAD_HANDOFF_2026_12_19.md) records further checks in §§33–36. The small-model bindings and the full O5 obligations keep their own evidence levels.

We used the [pinned certificate program](https://github.com/etblink/math/blob/9133be8812ccf0e01f9270a3b6caf655678519da/research/computational/python-first-20261124/bfss-physical-implication/local-exact/o5_singlet_reduction/exact_uniqueness_certificate.py) with its own two local inputs. The program obtains adapted-mode candidates using numerical linear algebra, rounds and checks integer data, and constructs the restricted system modulo $p=2147483497$. We analyze exactly the resulting finite-field matrices after that step. Our replay shares the donor's construction. It does not independently establish its coverage of the native complex invariant space, the basis identification, the finite-field lift or native seed invariance. In particular, ranks of restricted matrices and modular coordinates alone do not lift to complex coordinates.

## The measurement is an equation

In donor order, seven input sectors have dimensions $(1,1,4,4,4,1,1)$, for 16 coefficients in total. A chosen generator maps each basis state to a sparse image. At each output Fock mask, collect the 16 image coefficients into a row. For invariant coefficients c the observation is that the row times c is zero. This is a constraint on the coefficients, with no readout of the frozen seed table. The task is to deduce selected coordinates or relations. The basis, field and available generators are essential prior information.

| Generator | Nonzero output equations | Rank | Kernel dimension |
|---|---:|---:|---:|
| 0,3 | 32,912 | 15 | 1 |
| 2,8 | 21,584 | 15 | 1 |
| 0,1 within the already constrained group | 0 | 0 | 16 |

The two mixing generators give the same line. Without any scale information the zero solution and all scalar multiples remain. We set the first **model coefficient** to one as a coordinate convention. This is separate from the native normalization. For each generator the first 15 independent rows, with the coordinate anchor prepended, have determinant respectively 1,063,907,160 and 202,034,588 modulo p. The code checks the direction against all raw rows and records mask IDs. Each saved basis row can be found in its occupation group. The compact checker independently computes the two determinants and tests that dropping any selected row from that basis loses rank.

## Why exactly these partial answers survive

In both matrices each output group touches just two adjacent input sectors. The replay verifies this support bound on every nonzero row. The group size is the number of occupied output modes, computed as the population count of the output mask. The table gives indices starting at zero.

| Occupied output modes | Input sectors | Rows for 0,3 | Rows for 2,8 | Rank in either | New coefficients fixed with all earlier groups |
|---:|---|---:|---:|---:|---|
| 2 | 0 and 1 | 12 | 12 | 1 | 1 |
| 6 | 1 and 2 | 1,592 | 1,100 | 4 | 2–5 |
| 10 | 2 and 3 | 14,852 | 9,680 | 7 | 6–9 |
| 14 | 3 and 4 | 14,852 | 9,680 | 7 | 10–13 |
| 18 | 4 and 5 | 1,592 | 1,100 | 4 | 14 |
| 22 | 5 and 6 | 12 | 12 | 1 | 15 |

**Local rank argument.** Let $v$ be the saved normalized solution and $d_i$ the dimension of sector i. Each group's rank is exactly $d_i+d_{i+1}-1$. Hence on its two sectors its kernel is precisely the line spanned by the corresponding restriction of $v$. This holds for either mixing generator, so the two row spaces agree separately at every group despite their different raw supports. Every sector restriction of $v$ is nonzero.

Two adjacent retained groups must use the same scale since they agree on a nonzero shared sector. Along a connected sequence of retained groups there is therefore exactly one free scale until anchored. An isolated sector without a constraint retains its full dimension. Conversely any such choice satisfies every retained row. The anchored component fixes all its coordinates. Every entry of $v$ here is nonzero, so scaling a disconnected component changes each of its coordinates. An isolated sector permits arbitrary coordinate variation. This proves necessity as well as sufficiency for individual coordinate recovery in this chart.

For example, group 2 alone gives $4c_0+715827831c_1=0$, hence $c_1=3c_0$ in the stated field. Keeping only groups 2 and 6 determines coefficients 0 through 5 with ten dimensions still free. Keeping group 10 alone fixes the relative direction across sectors 2 and 3 even though neither sector is connected to the anchor. In that case the homogeneous proportionality relations remain meaningful even if their common scale is zero. A ratio requires checking a nonzero denominator.

[The follow-up](CHECK_PLAN.md) uses direct elimination to check all $3^6=729$ choices of each group absent, supplied by 0,3 or supplied by 2,8. The component prediction agrees for every ambiguity dimension and every fixed coordinate. The unanchored case is a projective characterization only for nonzero solutions. Changing basis can change which individual entries or support patterns are local. Transport the target and constraint maps with the basis.

## When the smallest current summary fails

For a single intact system, 15 independent homogeneous rows are necessary and sufficient among original rows for the entire line. But suppose each retained row must keep its original group, a withdrawal removes all rows of that group, no discarded data can be reread, and the summary must reproduce **the entire solution space for every subset of groups**.

The minimum under this contract is **24 original rows** for either generator. To see necessity, retain each group alone in turn. Its own rank has to survive. The ranks sum to $1+4+7+7+4+1=24$. Keeping a basis per group attains the bound. This argument does not bound the storage for a different encoding, a narrower target or a reconstruction algorithm allowed to regenerate rows.

The global 15-row basis chosen in mask order fails even after a single withdrawal. Remove group 6. With the anchor and all surviving source rows, only one free scale remains. With the surviving rows of that global basis, four dimensions remain. For generator 0,3, the [saved difference](checks.json) is zero on the anchor and all surviving compressed rows but gives 1,431,655,664 on surviving mask 812660 from group 10. This is a concrete lost inference. An implementation might choose to abstain conservatively. Treating the incomplete summary as the whole surviving system would overstate uncertainty. Continuing to use the old anchored solution after the withdrawal could instead overstate certainty.

## What the comparison permits

The relation to Incidence Before Identity is specific. In a specified representation, compatible actions determine a line and compatibility across overlapping sectors propagates relative scale. A separate convention selects a representative. One generator already implicit in the assumptions provides no information at all. Local equivalence of the two mixing generators is established here for the restricted finite-field image. Neither their interchangeability in other representations nor an ontology of identity follows.

This is an application of [RI-LEAN-06](../formal/RI_LEAN_06_RECEIPT.md) and the [revision work](../quantum_information/RI_REVISION_SAFE_RESULTS.md). A linear target is determined on a consistent affine fiber precisely when it annihilates the kernel of the retained equations including any anchor. One may return either a row combination proving that claim or a kernel perturbation defeating it. The compact arithmetic is a new calculation with existing methods. The mathematics program's proof status is unchanged.
