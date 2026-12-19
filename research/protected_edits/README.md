# RWSP-01 | Can we make the requested change and keep the protected responses?

18 December 2026 Pacific · Provisional L1 mathematical study · [Plan](PLAN.md) · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28)

An exact linear edit may fail even when each requested change works on its own. The decisive test is whether **any linear combination of the inputs lies in the protected space while demanding a nonzero change**. Such a combination gives a short, checkable reason to reject the joint request.

## A two-input example

Protect the first coordinate direction $e_1$. Request change 1 on $e_1+e_2$ and change 0 on $e_2$. Each input admits its own protected edit. Together they demand change 1 on their difference $e_1$. No protected linear map can do that. The best protected least-squares fit gives $1/2$ on both inputs, with total squared error $1/2$. The unprotected row $(1,0)$ fits exactly.

The choice of protected relation matters. If the obligation is to keep the difference of two outputs fixed, it suffices to protect the difference of their inputs. A common shift of 1 on $e_1,e_2$ meets that obligation and fails protection of the two endpoints individually. Use this weaker condition only when the task actually permits common shifts.

## Exact test and its evidence

Let $X\in\mathbb R^{d\times n}$ contain the fixed inputs as columns, $R\in\mathbb R^{m\times n}$ the desired output changes and $B$ any matrix with $d$ rows whose columns span the protected space $S$. Use $P=I-BB^\dagger$ and $Z=PX$, where the dagger denotes the Moore–Penrose inverse. This handles redundant and non-unit columns. For an orthonormal basis $Q$, $P=I-QQ^\top$.

$$
\exists D:\ DX=R,\ DB=0
\quad\Longleftrightarrow\quad
\ker Z\subseteq\ker R.
$$

A map vanishing on $S$ satisfies $D=DP$, so an exact protected solution factors $R$ through $Z$. Conversely, kernel inclusion gives a linear $A$ with $AZ=R$. Taking $D=AP$ meets both conditions. This instantiates [RI-LEAN-06](../formal/RI_LEAN_06_RECEIPT.md) with domain the **sample coefficient space** $\mathbb R^n$, observation $Z$ and target $R$. Its [tested source](https://github.com/etblink/relational-intelligence/blob/46f8717a50653bc91fc41327b416e1597d0ec2a5/research/formal/RI_LEAN_06_Coverage.lean) supplies factorization_iff and defect_iff. The new projector specialization, rank and error arguments and executables have no new Lean verification.

- A positive certificate is $D_*=RZ^\dagger P$ with both equations checked.
- A negative certificate is a vector $v$ with $Zv=0$ and $Rv\ne0$. If $Xv=0$, the original features already forced a contradiction. If $Xv\ne0$, it is a protected direction. First check unrestricted feasibility before attributing failure solely to protection.

### How much conflict is unavoidable?

When an unrestricted fit exists, the following minimum counts independent output directions that must change on the protected space if one insists on fitting the request.

$$
\min_{DX=R}\operatorname{rank}(DB)=\dim R(\ker Z).
$$

For every fit, $X(\ker Z)=\operatorname{im}X\cap S$. Its image under $D$ equals $R(\ker Z)$ and lies inside $\operatorname{im}(DB)$. For attainment, set $E=R-D_*X=R(I-Z^\dagger Z)$. Its image is exactly $R(\ker Z)$. Since $R$ factors through $X$, every row of $E$ lies in the row space of $X$. Thus $D_*+EX^\dagger$ fits exactly and its action on $S$ has image contained in $\operatorname{im}E$. This proves equality. Rank measures dimension. The magnitude of a violation and its significance to a user require separate measures.

### Separating two sources of error

With $\Pi_X=X^\dagger X$ and $\Pi_Z=Z^\dagger Z$, the row space of $Z$ lies in that of $X$. The best protected squared error therefore splits orthogonally.

$$
\min_{DB=0}\|DX-R\|_F^2
= \underbrace{\|R(I-\Pi_X)\|_F^2}_{\text{fixed features}}
+ \underbrace{\|R(\Pi_X-\Pi_Z)\|_F^2}_{\text{additional cost of protection}}.
$$

Every protected prediction has rows in the row space of $Z$ and $D_*$ attains $R\Pi_Z$. The two terms follow by orthogonal projection. Both can be positive. For instance, take $X=\operatorname{diag}(1,0)$, $R=I_2$ and $S=\operatorname{span}(e_1)$. The second input is zero and the first is protected. Each error term equals 1. A single explanation for every rejection would lose information.

### A size limit matters

For an exact protected request, $D_*$ also has minimum Frobenius norm. Any other solution differs by a map vanishing on $S+\operatorname{im} Z$, while $D_*$ vanishes on the orthogonal complement of that sum. The two maps are orthogonal in Frobenius inner product, proving minimality. Under a Frobenius budget $L$, require both kernel inclusion and $\|D_*\|_F\le L$.

For $S=\operatorname{span}(e_1)$ and a unit change on $e_1+\epsilon e_2$, the required row is $(0,1/\epsilon)$ for nonzero $\epsilon$. In our checks the minimum norm grew from 1 to 10, 100 and 1,000 as $\epsilon$ decreased to 0.001. At zero the request failed. This is an exact sensitivity example. A real deployment would require a justified error model, numerical tolerances and a choice of units.

## Exact enumeration

The [plan frozen before execution](https://github.com/etblink/relational-intelligence/commit/3d44e641f705a0f6ae2a92da5e4de3fa473dd9ff) covers 16 binary input matrices, 81 ternary change matrices and six protected spaces. We compared the projected criterion with a separate two-variable solver that uses a pair of independent original columns when available, handles smaller ranks explicitly and checks every original constraint.

| Fixed-feature error | Extra protection error | Cases |
| --- | --- | ---: |
| Zero | Zero | 1,024 |
| Zero | Positive | 2,384 |
| Positive | Zero | 3,216 |
| Positive | Positive | 1,152 |

The solvers agreed for all 7,776 requests. Every rejection yielded a checked kernel witness. The construction attained the predicted rank for all 3,408 unrestricted feasible requests. The lower bound comes from the argument above. Both paths share inputs, authorship and SymPy. Grid frequencies have no population interpretation. [Source](check.py) · [Output by protected space](result.json)

## Direct BFSS example using archived coefficients

This follow-up was added after the grid. It uses the actual two observable expansions in the [BFSS witness scrambling record](../quantum_information/BFSS_WITNESS_SCRAMBLING.md), here denoted $X_F,Y_F$. The archived reversible construction transports the quadratic observable to a degree-six observable. Its normalized trace inner products give $\tau(X_F^2)=\tau(Y_F^2)=3$ and $\tau(X_F Y_F)=0$. We replayed the existing 512-monomial check and recomputed the two-column Gram from its nine-label coefficient arrays. The 48-label extension uses the source argument.

For each probe $H$ use the scalar feature $\tau(H A)/3$ on the operator argument $A$. Ask for a linear change that is zero on $X_F$ and one on $Y_F$. This normalization sets the units for the example. The table lists the responses to the ordered pair.

| Allowed probes | Feature rows | Outcome |
| --- | --- | --- |
| Original $X_F$ | $(1,0)$ | Target invisible even without protection |
| Sum $X_F+Y_F$ | $(1,1)$ | Target visible but indistinguishable from the protected input |
| Both separately | $(1,0),(0,1)$ | Select the second response |
| Transported $Y_F$ | $(0,1)$ | One response suffices for this request |

The sum and the transported probe have identical response to the target. Only the transported probe allows a selective edit on its own. This supplies a test for probe choice beyond target visibility. The result assumes permission and ability to obtain each listed feature. [Follow-up source](witness.py) · [Output](witness.json)

The [math atlas](https://github.com/etblink/math/blob/e629ee4e58d89515bc43a5bc66fcedfff014c3df/research/maintenance/knowledge-atlas/ATLAS_INDEX_V7.json) identifies SPIN-W0C1. Its [tested source](https://github.com/etblink/math/blob/3f45d2df6c4200086ba2a8ee404d2f4e37524672/lean/OAI/MathematicalPhysics/BFSS/Contrib/Kotler/P3M4W0C1OriginalCommutatorTraceWitnessR2.lean) proves injectivity using trace and all 48 operator-valued commutators. That theorem does not confer completeness on scalar features. The constructed transport is distinct from physical BFSS Hamiltonian evolution. This example uses the ambient operator carrier and claims no physical measurement access. The actual logical dependency for the edit test is RI-LEAN-06. [Witness sufficiency](../quantum_information/RI_WITNESS_SUFFICIENCY.md) gives the prior target-relative interpretation.

## Literature and limits

Lin Yao, [FWSP v4](https://arxiv.org/abs/2611.34612v4), §§3.2–3.4, separates local protection from the frozen affine readout error floor. [AlphaEdit](https://arxiv.org/abs/2410.02355) already uses null-space projection for model editing. This study combines standard linear algebra with our coverage criterion and a concrete BFSS example. No priority claim or replication of published model benchmarks. We use a fixed bias, unrestricted linear change, exact declared features and hard local protection. An editable bias needs augmented inputs with the same convention on protected examples. Preserving a difference then uses a zero last coordinate. Nonlinear downstream behavior, unknown feature extraction, generalization and semantic preservation require other evidence.

## Reproduction and failure history

Run from the repository root with Python 3.12.16, SymPy 1.14.0 and Node 24.24.0 as tested. Use a fresh temporary directory.

~~~sh
out=$(mktemp -d)
q=research/quantum_information
p=research/protected_edits
node "$q/bfss_witness_scrambling_check.js" > "$out/base.json" && cmp "$out/base.json" "$q/bfss_witness_scrambling_results.json"
python3 "$p/check.py" > "$out/grid.json" && cmp "$out/grid.json" "$p/result.json"
python3 "$p/witness.py" > "$out/pair.json" && cmp "$out/pair.json" "$p/witness.json"
~~~

R1 stopped before enumeration at the required-magnitude assertion for epsilon 1. Python produced float 1.0 for the expected entry and SymPy returned integer 1. The matrices compared unequal. R1 Git blob ID 64bb0434ecbd0a00b25a0fd741e27e4502c8888a. R2 replaced 1/eps with Rational(1)/eps in that expectation only (blob 434eb2d0268815b2587726dc4fb285ad0945c08a). The corrected run and replay agreed. The final review added projector assertions, simplified a redundant rank check and checked binary probe responses before JSON conversion. Both outputs remained byte-identical. No independent review, model intervention, LAB-0, scientific qualification or gate change.

Next question for a bounded study: when probe readings carry a known error, which permitted probe set meets a specified output tolerance and edit-size limit at least cost?
