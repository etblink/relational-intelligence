# RWSP-02 | Which additional observations are worth their cost?

18 December 2026 Pacific · Provisional L1 mathematics · [Frozen design](PLAN.md) · [Decisions](decisions.csv) · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28)

A cheap reading can make the requested change possible in exact arithmetic and still fail under small measurement errors. On our finite menus, we can find the least acquisition cost by testing the noise and size limits on a **single common solution**. In 20 of 450 cases, checking the two limits separately would have approved a request that no available solution could meet.

## What transfers from the earlier work

[RWSP-01](../README.md) used two observable directions $X,Y$ from the [BFSS witness calculation](../../quantum_information/BFSS_WITNESS_SCRAMBLING.md). We read the [archived response rows](../witness.json) directly. After trace normalization the separate probes are $(1,0),(0,1)$ and the pooled probe is $(1,1)$. We want zero nominal change on $X$ and unit change on $Y$. The earlier BFSS calculation supplies the two directions. The probe menu, additive errors, prices and limits are synthetic assumptions. In particular, a new probe supplies a usable feature for the linear readout. Merely inspecting an existing system does not expand its editable features.

[RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) and RWSP-01 establish the factorization route for exact feasibility. Our earlier [accessible-span study](../../quantum_information/RI_TARGET_DIRECTED_RESULTS.md) could keep the cheapest history for each span because downstream feasibility there depended only on the span. Here all single additions give full nominal span when combined with P. Their precision and required coefficients differ. For example, B and E have identical response rows. E costs 1 and permits error 1/5, while B costs 4 and permits error 1/100. At a tolerance of 1/100 and squared size cap 1, only B succeeds among these single additions. A span-only rule that discards B loses a feasible option.

## Least-cost rule

For each purchase set $S$, let $H$ contain the rows for P and the purchases, $w$ the readout coefficients and $\eta_i$ each reading's error radius. On the nominal inputs we require $H^\top w=(0,1)^\top$. For additive errors $|e_i|\le\eta_i$ with all combinations possible,

$$
\max_e |w^\top e|=\sum_i\eta_i |w_i|.
$$

The triangle inequality gives the upper bound and choosing signs matching the coefficients attains it. Protection is exact on the nominal inputs. With reading errors even the protected output can deviate by up to the tolerance. Demanding zero deviation for every error in a box with strictly positive radii forces $w=0$, which cannot produce the desired unit change.

For each set compute

$$
g_S(\tau)=\min\{\|w\|_2^2:H^\top w=(0,1)^\top,\ \sum_i\eta_i|w_i|\le\tau\},
$$

using infinity for infeasibility. Take the cheapest set with $g_S(\tau)\le L^2$, breaking ties by fewer purchases and then alphabetical ID. If none qualifies, abstain within this menu. The empty purchase fails since P alone has equal responses. Exhaustion of the four purchase options proves minimum price on each menu. This uses an explicit fixed menu with known responses and prices. It makes no claim of efficient large-scale search or autonomous discovery.

### A case that separates the two limits

With P, A and B, every nominal solution in that order has $w=(t,-t,1-t)$. Its squared norm is $3t^2-2t+1$ and its worst error is $|t|/10+|1-t|/100$. The smallest error is 1/100 at zero. The smallest squared norm is 2/3 at $t=1/3$.

At tolerance 1/50 and squared cap 3/4, those minima each pass. The error limit requires $t\le1/9$, where the lowest attainable squared norm is $22/27>3/4$. No common solution exists. At tolerance 3/100, $t=2/9$ gives error 3/100 and squared norm 19/27. A alone with P requires squared norm 2, and B alone with P requires 1. Both must be acquired for a total price of 5.

## Frozen results

The [plan commit](https://github.com/etblink/relational-intelligence/commit/b8ae92f6cbb958cc48402c32dd9c4928bffdf2fa) precedes execution. We crossed 15 two-option menus with six tolerances and five squared size caps. The 450 decisions reuse inputs and describe this constructed grid only.

| Disjoint outcome | Decisions |
| --- | ---: |
| Cheapest nominal choice passes | 58 |
| Alternative at the same price passes after tie-breaking picked a failing option | 1 |
| Feasible only at a higher price | 134 |
| No feasible set | 257 |

Of 193 feasible decisions, one addition sufficed in 181 and both were required in 12. The separate-minima rule made 20 false acceptances. [Summary](summary.json) and [raw records](decisions.csv) include the nominal, best single, separate-minima and joint decisions. Blank choice means infeasible. Coefficients follow P then the letters in the choice. Cost units have no monetary interpretation.

[Candidate](check.py) enumerates nonzero supports and projects zero onto the nominal equations and candidate signed error boundaries. At an optimum, within its nonzero support the signs are locally constant. If the error bound is slack the optimum is the minimum-norm point of the nominal affine space on that support. If tight, the same argument applies on the corresponding boundary hyperplane. Otherwise a short feasible step toward that projection would improve the norm. Testing actual feasibility filters extraneous faces. Strict convexity ensures uniqueness when feasible.

[Reference](reference.py) eliminates two variables using P and the first addition. Every addition is independent of P. With two purchases one scalar remains. Intersect all signed inequalities as intervals and clip the unconstrained quadratic minimizer to the intersection. The minimum error alone occurs at a breakpoint or on a flat segment. Both methods agreed on all 154 distinct set/tolerance checks, including uncapped-error solves. All 93 returned vectors met the nominal equations and their predicted worst errors were attained at box corners. Monotonicity, ties, scaling, same-row precision and joint controls passed. The methods share inputs, problem formulation, Python and authorship.

## Follow-up challenge to the size metric

After looking at the results we found four of the twelve pair requirements involved B and E, duplicate nominal rows. Splitting a unit coefficient between two readings as $(1/2,1/2)$ halves its squared norm without changing the nominal map. This is meaningful if actual readout coefficients are the resource. It does not demonstrate a need for two distinct information directions.

[Post-plan audit](audit.py) transcribed the menu separately, used the reference solver to reconstruct every decision field and recomputed costs under a different size measure. On the two fixed input coordinates the induced row is always $(0,1)$ with squared norm 1. Applying the same numerical thresholds to that row changes the question. [Results](audit.json) show 151 decisions feasible under both measures, 42 only under the coefficient cap, 17 only under the induced-map cap and 240 under neither. Of the 151 shared cases, 21 changed their selected set. Under the induced-map cap none of the 168 feasible grid cases required both purchases. This control is coordinate-dependent and the thresholds are illustrative.

### Can a pair still be necessary for precision alone?

Yes, in a [separate designed control](pair_control.py) with the same P, A and D responses. Set A and D error radii to 1/100, keep P at 1/20 and require worst error at most 1/50 with induced squared cap 1. The unique single-purchase solutions are P minus A and half of P plus half of D. Their errors are 3/50 and 3/100. A plus D cancels the protected response without using P, at error 1/50 and price 4. Indeed, for pooled coefficient $t$, the other coefficients are $1-2t,1-t$. The error is bounded below by $(2+2|t|)/100$ by reverse triangle inequalities, attained at zero. [Exact output](pair.json). This deliberately changed precision example is outside the 450 cases.

## Reproduction

From the repository root with Python 3.12.16 and SymPy 1.14.0 as tested, run the following in a shell. The candidate emits decisions on stdout and the summary on stderr. A traceback or failed comparison invalidates that replay.

~~~sh
set -eu
cd research/protected_edits/acquisition
out=$(mktemp -d)
python3 check.py > "$out/decisions.csv" 2> "$out/summary.json"
cmp decisions.csv "$out/decisions.csv"
cmp summary.json "$out/summary.json"
python3 audit.py > "$out/audit.json"
cmp audit.json "$out/audit.json"
python3 pair_control.py > "$out/pair.json"
cmp pair.json "$out/pair.json"
~~~

The saved files reproduced byte for byte. No new Lean or independent scientific qualification, physical access, model edit, training, LAB-0 or gate change. The open question is which resource a real application actually limits and whether separate readings share a source of error. A common error can cancel under subtraction or reinforce under addition. The rectangular error model permits both extremes.
