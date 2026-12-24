# RI-CR-01 · When can we discard the sign?

[Study and replay](README.md) · [First calculation](reflection.json) · [Follow-up](checks.json)

## The precise question

At fixed context $(y,z)$, put $w=\|z\|^2y-(y\cdot z)z$ and $Q=x\cdot w$. Then $w\cdot z=0$. When may a reasoner replace an expected expression containing $Q$ times a weight by zero? We assume the named expectations exist. All statements about a conditional law hold almost surely in its context. If $w=0$, the answer is immediate. Otherwise let $R$ reflect $x$ across the hyperplane normal to $w$.

[The mathematics review](https://github.com/etblink/math/commit/9133be8812ccf0e01f9270a3b6caf655678519da) explains that $R$ fixes $\|x\|^2$ and $x\cdot z$, reverses $Q$, and preserves any conditional law symmetric in this reflection. This covers independent spherical inputs, discrete reflected pairs, arbitrary dependence on context that retains reflection, and higher odd powers with invariant weights. It gives no general radial integration formula. The original [RI-LEAN-07](../formal/RI_LEAN_07_RESULTS.md) integral theorem retains its own Gaussian hypotheses. A reflection argument for the sign supplies no general justification for reusing a Gaussian moment table under correlated columns.

## One signed measure suffices for a declared family

Let $A=A(x)$ be exactly the information the multiplier may use. Define the signed measure $\nu_A(B)=E[Q\,1_{A\in B}]$. For every bounded measurable $h$,

$$
 E[Qh(A)]=\int h\,d\nu_A,\qquad
 \sup_{|h|\le1}|E[Qh(A)]|=E|E[Q\mid A]|.
$$

Condition first on $A$. The triangle inequality gives the upper bound and choosing the sign of the conditional mean attains it. Thus cancellation for **every** such weight is equivalent to a zero conditional mean. The same zero extends by truncation to unbounded weights when the weighted product is integrable. Replacing Q by an integrable odd power gives the corresponding test for that power. A coarse first-moment condition alone need not control higher powers.

For finite cells keep one unnormalized signed sum per cell. Pooling cells adds the sums and can only decrease the displayed worst-case error. The error lost by substituting zero is at most this number times the weight bound. Absolute errors in estimated cell sums add to that bound. Validating an error tolerance from samples is a further problem.

**How much symmetry is needed?**

- For a constant multiplier only $E Q$ matters.
- For the transfer weights depending on $A=(\|x\|^2,x\cdot z)$, only the indicated signed measure matters. Other observed context can be included explicitly. This family can be smaller than the full invariant polynomial family.
- For all reflection-invariant bounded weights take the complete orbit label $(P_{w^\perp}x, |Q|)$. Each nontrivial orbit has two members with equal and opposite Q. Its conditional mean vanishes exactly when they have equal conditional mass. At $Q=0$ the point is fixed. Here the criterion is equivalent to conditional reflection symmetry.

A law on $x=(s,t,u)$ with equal mass at $(1,1,1)$ and $(-1,1,-1)$ has the second property with $y=e_1,z=e_2$. The two Gram features are constant. It fails the third since $E[su]=1$. Exposing a previously hidden coordinate invalidates the earlier simplification.

**Linear evidence lower bound.** Our 16 atoms have $s=\pm1,\pm2$, $t,u=\pm1$. With $k=1,2,4,8$ cells for the four nested contexts in the experiment, the k signed sums have disjoint supports and independent variation. Moving mass within one reflected pair changes only its own cell, preserving total mass. From the uniform law one can make any sufficiently small combination of these k perturbations. Fewer than k real linear measurements of the probability vector leave a nonzero combination unseen. This produces two valid laws with different cancellation verdicts, one uniform. Thus k measurements are both necessary and sufficient even for the universal zero test on the full simplex, versus 15 independent numbers for the entire normalized law. This applies to fixed linear readouts, also to deterministic adaptive linear queries along the uniform transcript. It gives no lower bound for nonlinear oracles or finite lists of empirical laws. This is the kernel test of [RI-LEAN-06](../formal/RI_LEAN_06_RECEIPT.md) with a separate positivity argument.

## A criterion for correlated conditional Gaussians

Take a conditional Gaussian $x$ of mean $m$ and symmetric positive semidefinite covariance $C$ on $\mathbb R^n$. Allow weights based on $\|x\|^2$ and any list of projections $\ell_j^T x$ with $w\perp\ell_j$. The usual Gram case has $\ell_1=z$. Form

$$
 S=\operatorname{span}\{C^k m,\ C^k\ell_j:0\le k<n,\ \text{all }j\}.
$$

**Claim.** All these weighted first-power transfers hold if and only if $w\perp S$. When they do, every integrable odd-power transfer with these weights holds too.

**Sufficiency.** The span is invariant under C by its characteristic polynomial. Its orthogonal complement is invariant by symmetry of C. Keep S fixed and negate its complement. The transformation preserves m and C, hence the Gaussian law including singular cases. It fixes the measured projections and norm, and negates Q. It can reverse several hidden coordinates together.

**Necessity.** Tilt the conditional law by $\exp(-s\|x\|^2)$ for $s\ge0$ and normalize. In each covariance eigenbasis coordinate of variance $\lambda>0$, completing the square divides both its mean and variance by $1+2s\lambda$. A deterministic coordinate stays fixed. Thus tilted mean and covariance are $(I+2sC)^{-1}m$ and $(I+2sC)^{-1}C$. Test the exponential by itself and times each measured projection. Using the first zero to subtract the mean product gives

$$
 w^T(I+2sC)^{-1}m=0,\qquad w^T(I+2sC)^{-1}C\ell_j=0.
$$

The weighted projection is bounded for positive s and is integrable at zero. The power series at zero forces orthogonality to every indicated power, using the original $w\perp\ell_j$ for degree zero. This proves the criterion. Equivalently, n distinct positive tilts suffice in exact arithmetic since the numerators after clearing the common determinant have degree at most $n-1$. This is a sufficiency bound, with no assertion of minimality or numerical conditioning.

The stronger one-direction reflection itself preserves the conditional Gaussian exactly when $w^Tm=0$ and $Cw$ is parallel to w. This follows by applying the reflection to the mean and checking that the normal and tangential covariance blocks decouple. A conditional mean parallel to z with isotropic residual covariance can therefore retain transfer despite dependence on z. Conversely the review's $x=\rho y+\sqrt{1-\rho^2}\epsilon$ with independent centered isotropic Gaussians of variance v in each coordinate gives $E Q=\rho v^2 n(n-1)$, directly by expanding the two Gram products. Even nonsingular joint covariance does not protect the transfer.

### Correlation hidden from a simple check

Keep $w=e_1,z=e_2,m=0$ and use the covariance

$$
 C=\begin{pmatrix}3&0&1\\0&3&1\\1&1&3\end{pmatrix}.
$$

Both $E Q$ and $E[Q(x\cdot z)]$ vanish. Yet $w^TC^2z=1$ through the third coordinate and $E[Q(x\cdot z)\|x\|^2]=2$. The last equality follows by summing Gaussian fourth moments, or differentiating the tilted cross moment at zero. Removing only the 2–3 covariance restores cancellation for all these Gram weights. The 1–3 covariance still violates the single-direction reflection. Checking all dependencies for independence would reject that valid reduction.

## Discriminating checks

[The first program](reflect.py) enumerates each empirical multiset once, compares signed sums with all binary sign weights on occupied cells, and checks all orbits. [The follow-up](check.py) uses an alternative atom ordering and direct sums. Entries count laws passing all weights for each information set, cumulatively from left to right.

| Draws | Laws | Constant | t | t and squared norm | Full orbit |
|---|---:|---:|---:|---:|---:|
| 4 | 3,876 | 456 | 132 | 132 | 36 |
| 6 | 54,264 | 4,700 | 956 | 752 | 120 |

At four draws no equal-first-and-second-moment pair disagreed on a verdict. Equality of the middle two pass sets was an artifact of this domain. At six draws let $t=u=-1$ throughout. Compare four copies of −1 and two of 2 for s with two copies each of ±1 and one each of ±2. Both have mean zero and second moment two in s, hence the same full mean and covariance. Only the second law cancels for every norm weight. The first has $E[s^3]=2$ and worst bounded error $8/6$. This is also a failure of a higher odd power at constant weight.

For a separate Gaussian check, take all 27 means in $\{-1,0,1\}^3$ and all 27 covariances with diagonal 3 and off-diagonals in that same alphabet. Strict diagonal dominance ensures positive definiteness. The power test and exact rational tilts at 0, 1 and 2 agree across all 729 cases. A separate direct polynomial-moment recursion on weights $1,x_2$ times norm powers through $\|x\|^4$ gives the same verdicts. There are 27 full reflections, six additional valid Gram reductions, 648 failures already at the initial mean or cross moment and 48 exposed by the next power. These are finite design counts. No prevalence, empirical learning or Lean qualification is implied.
