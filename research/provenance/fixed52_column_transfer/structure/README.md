# RI-WD-16 · Which three-vector Gram moments agree?

20 December 2026 · Exploratory mathematical argument for review · [Original experiment](../README.md) · [Prediction](PLAN.md) · [Converse check plan](CONVERSE_PLAN.md)

**Within equal radial powers, the exponents alone classify equality of the moment polynomials.** In the archived degree-11 domain, independent angular permutations explain 1,350 pairs beyond direct color permutations. A conditional average explains the remaining 1,464. The converse below concerns equality across all positive integer dimensions. No assertion of originality, independent review or Lean qualification is made.

## Statement and decision procedure

Let $X_0,X_1,X_2$ be independent standard Gaussian vectors in $\mathbb R^n$, $n\ge1$, and $G_{ij}=X_i\cdot X_j$. Consider the expected value of a monomial with nonnegative integer exponents $(p,q,r,i,j,k)$ in entry order $00,11,22,01,02,12$. Its total degree is $d=p+q+r+i+j+k$. In the variance-one-half convention of FIXED52, divide this expectation by $2^d$.

1. Record the labeled radial degrees $e=(2p+i+j,2q+i+k,2r+j+k)$. Any odd component forces zero by sign symmetry. Otherwise $i,j,k$ have the same parity, and the moment is positive by the pairing formula below.
2. Sort the three off-diagonal exponents as $x\le y\le z$. If $x=1$, replace the triple by $(0,y+1,z+1)$. In every other case keep $(x,y,z)$. Call this the reduced triple.
3. **Theorem.** For two nonzero cases with the same **multiset** of radial degrees, the expectations agree for every positive integer $n$ if and only if their reduced triples agree.

The replacement acts on the directional factor alone. Keep the original radial degrees. In particular, preserve their labels for diagonal covariance scaling. Sorting a triple never permits relabeling the physical inputs to a downstream request without restoring those labels.

## Separating lengths and directions

Write $X_\ell=R_\ell U_\ell$. The three lengths are independent of the three independent uniform directions. Put

$$
D_m(n)=\prod_{s=0}^{m-1}(n+2s),\qquad D_0(n)=1.
$$

The even radial moment of order $2m$ is $D_m(n)$ by the chi-square moments. The full expectation is

$$
\left(\prod_{\ell=0}^2 D_{e_\ell/2}(n)\right) F_n(i,j,k),
\quad
F_n(i,j,k)=\mathbb E[(U\cdot V)^i(U\cdot W)^j(V\cdot W)^k].
$$

Every permutation of the three edges of a triangle comes from a vertex permutation. The angular powers can therefore be sorted independently of the radial powers. For example $G_{22}^2G_{01}^2$ and $G_{11}G_{22}G_{02}^2$ share radial degrees $(2,2,4)$ and sorted angular powers $(0,0,2)$. No simultaneous color permutation maps their diagonal powers to one another.

For $x=1$, fix $W$. Conditional on the two projections $s=U\cdot W$ and $t=V\cdot W$, the two residual directions have zero conditional mean and are independent. Thus $\mathbb E[U\cdot V\mid W,s,t]=st$, including in dimension one where the residuals vanish. Multiplying by $s^yt^z$ proves

$$
F_n(1,y,z)=F_n(0,y+1,z+1).
$$

This proves sufficiency. Substituting the product of conditional means for a higher power would discard conditional fluctuations. For instance $F_n(2,0,0)=1/n$ while $F_n(0,1,1)=0$.

## Why the rule is complete across dimensions

The pairing ingredient is the spherical version of Wick's theorem in [Vignat and Bhatnagar, §2](https://arxiv.org/abs/0709.1999). It follows here by applying ordinary Gaussian pairings to a vector $RU$ and dividing out its independent radial moment. The classification argument that follows uses this formula.

Let $a=(x+y)/2$, $b=(x+z)/2$ and $P(m)=(m-1)!!$ for even $m\ge0$, with $P(0)=1$. Condition on $V,W$ and pair the $x+y$ projections of $U$. If $t$ pairs cross between the two groups, the remaining pairs are internal and contribute unity. The $t$ cross pairs add $t$ to the exponent of $V\cdot W$. Consequently

$$
F_n(x,y,z)=\frac{1}{D_a(n)}
\sum_{\substack{0\le t\le x\\t\equiv x\pmod 2}}
\binom{x}{t}\binom{y}{t}t!\,P(x-t)P(y-t)
\frac{P(z+t)}{D_{(z+t)/2}(n)}.
$$

The last ratio is the moment of a single projection of a uniform direction. This formula also establishes positivity on the admissible domain. Factors of two in the physical normalization are common because the sum of the radial degrees equals $2d$.

Cancel the common positive radial factor on positive integers. Agreement there implies equality of the angular rational functions, since a nonzero polynomial cannot have infinitely many roots. We may now use their formal poles at nonpositive integers. These are algebraic diagnostics only.

**Recover $b$ and $a$.** Number the possible poles by $s\ge1$ at $n=-2(s-1)$. The maximum pole index is $b$, and the maximum index of a double pole is $a$, assigning zero to an empty set.

- With $x,y$ incident at the conditioned vertex, the denominator divides $D_aD_b$. For $b>0$ only $t=x$ reaches index $b$ in the second factor. Its leading pole cannot cancel, including when $a=b$ and the pole is double.
- Interchange $y,z$ in the formula. Now the first factor is $D_b$, and only $t=x$ reaches $D_a$ in the second factor. If $a>0$, this forces a double pole at index $a$. No larger index can be double. If $a=0$ there is no such pole. If $b=0$ the triple is zero.

**Recover two possible triples.** The leading term at infinity comes from the smallest allowed $t$, either zero or one. The decay exponent is $L=a+\lceil z/2\rceil$. The even candidate has $z=2(L-a)$, $x=2b-z$, $y=2a-x$. Its odd counterpart is $(x+1,y-1,z-1)$. Discard any candidate outside the sorted nonnegative domain.

**Distinguish the candidates.** Suppose both are admissible. For the even candidate set $h=(y-x)/2\ge1$. Evaluate $D_aD_b F_n$ at $n=-2(b-1)$. Only $t=x$ survives. The value is

$$
P(2b)\frac{y!}{2^h h!}.
$$

The odd candidate has the same $a,b$ and changes $y,h$ to $y-1,h-1$. The ratio of its value to the even value is $2h/y=(y-x)/y$. Equality forces $x=0$. The odd candidate then has first entry one and reduces exactly to the even candidate by the conditional average. This proves necessity.

## A second separation argument and the ratio check

This post hoc argument concerns the converse. See [RI-LEAN-07](../../../formal/RI_LEAN_07_RESULTS.md) for the distinct question of forward reuse.

Let $N=D_aD_bF_n$. To derive a recurrence fix $V,W$, take $g$ standard Gaussian, and apply integration by parts to one factor of $g\cdot V$. Differentiating the remaining projections along $V$ produces factors $x-1$ and $y(V\cdot W)$. Divide by the radial moment of order $x+y-2$ and average over $V,W$ to get

$$
(n+x+y-2)F_n(x,y,z)=(x-1)F_n(x-2,y,z)+yF_n(x-1,y-1,z+1).
$$

At $x=1$ omit the zero term. This works in dimension one. For $x\ge2$ both children are sorted and clearing the denominators gives

$$
N(x,y,z)=(x-1)(n+x+z-2)N(x-2,y,z)+yN(x-1,y-1,z+1).
$$

For $x=0,1$ the numerator is the positive constant $P(y+x)P(z+x)$. Induct on $x$. At a node $n=-2j$ with $0\le j<b$, the second child is positive because its upper index is still $b$. The first child has upper index $b-1$ and is multiplied by a positive number at its own nodes and by zero at the last parent node. Thus $N$ is positive at every denominator root. When $b=0$ there are no nodes. This proves coprimality for this denominator even when a different expansion has extra factors that cancel.

The pairing sum gives $\deg N=\lfloor x/2\rfloor$ and its leading coefficient from the smallest $t$. For even $x$ it is $P(x)P(y)P(z)$. For odd $x$ it is $P(x+1)P(y+1)P(z+1)$. Consequently the sorted odd neighbor divided by the even candidate has **leading coefficient ratio** $x+1$ and **last-node value ratio** $(y-x)/y$. The two tests agree on equality, with different numerical values in general. For $(2,4,6)$ and $(3,3,5)$ the numerators are $45n+1530$ and $135n+1440$. The ratios are $3$ and $1/2$.

[Exact replay](ratios.py) uses integer coefficients and rational division. The grid has 120 even inputs, 20 of which lack a sorted odd neighbor. The 100 valid pairs passed both comparisons. At maximum edge seven the 40 inputs give 34 reduced images including four outside the box. At maximum eight the 55 inputs pass all 220 node checks and agree with the pairing sum at $\lfloor x/2\rfloor+1$ positive dimensions each. These are bounded checks. Across different radial multisets even the expectations of $G_{00}$ and $G_{01}^2$ coincide at every dimension in the variance-one convention.

## Computational checks and boundaries

The [frozen structural rule](test_rule.py) uses only exponents for grouping. It compares with the archived exact polynomial recurrence and checks the spherical sum both before and after reducing the triple at $d+1$ distinct positive dimensions per nonzero index. Equality of the angular reduction follows from the argument above. The full Gaussian moment is polynomial of degree at most $d$ by expansion over occupied columns.

| Cumulative Gram degree | Indices | Nonzero | Structural classes | Merged distinct polynomials | Split equal polynomials |
|---|---:|---:|---:|---:|---:|
| 11 | 12,376 | 3,430 | 415 | 0 | 0 |
| 18 | 134,596 | 35,299 | 3,086 | 0 | 0 |

The class counts retain the sorted radial degrees. Within equal **labeled** degrees through 11, 378 pairs follow by direct color permutation, 1,350 more by sorting angular powers alone, and 1,464 more by the first-power rule. The other 29,668 pairs disagree. All 136,136 entries at dimensions 1 through 11 reproduce the [column interpolation digest](../newton.json). Across the degree-18 domain there were 577,918 nonzero checks and no extra collisions at $n=9$ within equal sorted radial degrees. Degree 18 is a mathematical stress test. The pinned BFSS provider ends at degree 11.

The [post hoc pole test](poles.py) builds the numerator from the **two largest** incident powers, cancels exact factors, then checks the recovered invariants. Of 1,033 sorted same-parity triples of total edge degree at most 48, 816 exhibited cancellation, 112 had a double pole at the highest index and 25 had no double pole. All invariants matched. The finite comparison found 889 reduced classes. This is a check on the proof, separate from the logical argument.

**Limitations.** Equalities specific to one dimension, different radial multisets, general correlated colors, and four or more vectors are outside the converse. At $n=1$ all admissible angular factors equal one. The simple exponent rule therefore cannot decide equality in every single fixed dimension. A cache may use the rule to select representatives before computing their values, retaining the scaling labels. Separate work is required to demonstrate any reduction in native proof obligations or execution cost. No new physical claim or change to the mathematics repository.

## Replay

From this directory in the review checkout, use Python 3.12 with assertions enabled. The parent directory supplies the recurrence and archived digest. No mathematics checkout or external packages are required.

~~~sh
set -eu
out=$(mktemp -d)
python3 test_rule.py > "$out/results.json"
python3 poles.py > "$out/poles.json"
python3 ratios.py
cmp results.json "$out/results.json"
cmp poles.json "$out/poles.json"
~~~

[Structural results](results.json) · [Cancellation results](poles.json) · [Parent study](../README.md)
