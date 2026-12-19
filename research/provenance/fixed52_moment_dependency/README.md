# RI-WD-02 · Which FIXED52 results depend on degree 11?

2026-12-19 · Provisional L1 · [Plan frozen before intervention](https://github.com/etblink/relational-intelligence/commit/59528450c5d5663b46eb51e0a74f79403a6df3c0) · [Exact receipt](receipt.json)

**Decision.** Keep the degree guard and compare the twelve exact reference blocks during regression. A positive final margin could conceal a missing degree. For a quick test of the top degree, check any auxiliary block against its reference. That check alone cannot validate the whole calculation.

## The observed dependency

The [pinned consumer](https://github.com/etblink/math/blob/e90f67e2ba3357f8620c802b23b8130d1ff2fc08/research/computational/python-first-20261124/bfss-physical-implication/local-exact/audit_mgf_integral.py) reads the seven frozen polynomial families and assembles 256 ordered section pairs. Its common integrand includes a mass term multiplied by the degree-two elementary invariant u. The auxiliary assembly multiplies this term by the degree-one trace s. A degree-eight mass term therefore reaches degree eleven. The historical cap-10 attempt produced 2,254 series terms and stopped at s⁹u. We reproduced this hard stop. The successful cap-11 series contains **3,430** terms.

A separate counterfactual set all degree-eleven polynomial reads to zero while keeping the cap at eleven. All four auxiliary blocks changed. Mass and H stayed exactly equal to their references. The auxiliary total became negative. The margin 25M − 66(A + H/16) remained positive and grew by a factor of **27,847.52**. This is a deliberately induced error. The full archived calculation passed, including all twelve block comparisons and all three totals.

| Quantity in the full run | Count | At degree eleven |
|---|---:|---:|
| Nonzero series coefficients generated | 3,430 | 1,176 |
| Distinct Gram indices read by polynomial evaluation | 3,405 | 1,155 |
| Representatives under three-column permutations | 684 | 218 |
| Distinct covariance moments | 155 | 10 |
| Distinct integrated requests | 1,220 | 40 |

The twenty-five unused indices are listed in the receipt. All reads had nonzero moments. Recursion from the requested representatives visited exactly the same 684 representatives, including the constant. This is a sufficient cache for this implementation in the standard covariance basis. Minimality and the cost of a general-covariance proof remain open. A read alone cannot establish sensitivity to an individual coefficient.

## What the RI test adds

[RI-WD-01](../withdrawal_discovery/README.md) uses monotonicity. Restoring evidence must preserve an already true label. Here the twelve removable groups were the homogeneous Gram degrees 0 through 11, chosen by the investigator. A mask retains degree k when bit k is set. Withdrawal zeros the corresponding **polynomial reads** after the provider sanity checks. Lower degrees used internally to compute a retained moment remain available. This semantics isolates the assembly's dependence on homogeneous contributions.

We derived exact signed contributions from the consumer. Every monomial in each request has the same degree, and subsequent reduction, integration and accumulation are linear in those moments. This permits exact recombination for all 4,096 masks. We also directly reran the provider on the degree-eleven withdrawal, the three incomplete masks passing the stronger sign test, and both endpoints of the sign reversal below. Each direct block agreed with recombination.

| Predicate | Passing masks | Incomplete passes | True to false on adding one degree |
|---|---:|---:|---:|
| Strict margin | 2,048 | 2,047 | 1,920 |
| Strict margin and all three totals positive | 4 | 3 | 0 |
| Exact recovery of every block | 1 | 0 | 0 |

The three incomplete passes in the middle row omit degree zero, degree one, or both. Checks of individual blocks also had zero reversals across all 24,576 one-degree additions. The sign test fails monotonicity even with exact arithmetic. Keeping degrees 0–9 gives a positive margin. Restoring degree 11 while 10 stays absent makes it negative. Restoring 10 then makes it positive again. These synthetic omissions do not describe physical trial states.

The unchanged [learner](../withdrawal_discovery/learner.py) received only twelve exact-recovery bits per query. Its 18 masks recovered the following unique minimal degree sets for each ordered width pair. All 49,152 labels agreed with exhaustive arithmetic.

| Block | Required degrees inclusive |
|---|---|
| Mass | 1–8 |
| H | 0–10 |
| Auxiliary | 1–11 |

**Negative result for adaptive search.** The full set and twelve single omissions also recover these labels in 13 queries under a conjunction assumption, verified exhaustively here. The cheaper rule can miss alternative supports elsewhere. The 18 queries describe a simulated learner after exhaustive validation. They do not measure the total cost of discovery. We reconstructed the evaluator from the archived consumer and pinned reference values with investigator-directed instrumentation. Autonomous discovery of an evaluator or of a causal graph remains untested.

## Mathematical bridge and checks

Use the locally replayed [coordinate covariance law](https://github.com/etblink/math/blob/e90f67e2ba3357f8620c802b23b8130d1ff2fc08/research/computational/python-first-20261124/bfss-physical-implication/local-exact/BFSSFixed52CovarianceMoments.lean) and [moment uniqueness](https://github.com/etblink/math/blob/e90f67e2ba3357f8620c802b23b8130d1ff2fc08/research/computational/python-first-20261124/bfss-physical-implication/local-exact/BFSSFixed52MomentUniqueness.lean) as the source. In this note S denotes the inverse precision, so the row covariance is S/2. Write G = XᵀX for nine rows and three columns. Apply the coordinate identity to Xᵣᵦ f(G) and sum over rows. For one formal variable per symmetric entry the product rule gives

$$
2 E[G_{ab} f] = 9 S_{ab} E[f] +
\sum_{i\le j} E[(S_{ai}G_{bj}+S_{aj}G_{bi})\partial_{ij} f].
$$

For S = I, remove a factor Gₐᵦ and recurse on the remaining monomial f. With J(p) = 2^{|p|} E[G^p] the recursion is integral, starts at one and drops one Gram degree per step. The diagonal derivative contributes twice. Column relabeling preserves this standard distribution. Independent column sign flips force zero unless the three off-diagonal exponents have equal parity. Entry order is 00, 11, 22, 01, 02, 12. The determinant-series coefficient is J(p) times 2 raised to the off-diagonal degree, divided by 2 raised to total degree and the product of exponent factorials.

[moments.py](moments.py) enumerated 12,376 indices, including 8,946 zeros, and checked 72,072 oriented pivot choices. All coefficients agreed with the determinant series. Omitting the off-diagonal factor produced 3,066 mismatches. The separate [mathematics exploration](https://github.com/etblink/math/commit/002a051e61ca6d4093a2e586fb73d760c22175ee) also checks the universal table. The contribution here is tracing its actual consumer and testing output sensitivity. The replacement provider bypasses the series. The downstream covariance scaling, orientation and assembly code is shared. This leaves the [native obligations](https://github.com/etblink/math/blob/b731be12bb62f0df40d00609e6c31b525f5d266b/research/computational/python-first-20261124/bfss-physical-implication/FIXED52_SOURCE_TO_INTEGRAL_OBLIGATION_LEDGER_2026_12_19.md) in force, subject to subsequent mathematics-side progress. No new Lean replay, independent review or qualification.

## Reproduction

Run from this directory in the RI checkout with Python 3.12 and assertions enabled. The first command checks the derived arithmetic and learner without private inputs. The complete replay needs the owner certificate and the directory containing the pinned [consumer](https://github.com/etblink/math/blob/e90f67e2ba3357f8620c802b23b8130d1ff2fc08/research/computational/python-first-20261124/bfss-physical-implication/local-exact/audit_mgf_integral.py) and [report](https://github.com/etblink/math/blob/e90f67e2ba3357f8620c802b23b8130d1ff2fc08/research/computational/python-first-20261124/bfss-physical-implication/local-exact/audit_mgf_integral.json) from etblink/math at `e90f67e2ba3357f8620c802b23b8130d1ff2fc08`. Use byte-preserving checkouts.

```sh
python3 withdrawal.py
python3 verify.py "$CERTIFICATE_ZIP" "$LOCAL_EXACT_DIR" > replay.json
cmp receipt.json replay.json
```

[verify.py](verify.py) pins both donor files by SHA-256 and checks the 406-entry ZIP against the [plan](PLAN.md). It copies only three hash-checked JSON inputs to a temporary directory. It executes the pinned Python consumer, then controlled variants. No executable from the ZIP runs. The archive remains outside RI. Full runs yielded byte-identical receipts, SHA-256 `011b84039e07105663e0dd7a9c831124b2078ab5fe268d73f6ce543d083e1b18`. An initial standalone check compared Python tuples with decoded JSON lists. Normalizing the query trace and witness fixed that comparison without changing the serialized receipt. An interruption reset the scratch workspace. Restaging the pinned inputs and replaying the computation recovered the same receipt.

**Next question.** Can the system select a sound validation predicate from available records before asking any withdrawal questions? Preserve this case as a regression challenge. Use a second consumer for any prospective test. The known FIXED52 outcomes preclude a blind retest here.
