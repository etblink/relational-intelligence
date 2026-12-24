# Is it the system, or the way we looked?

23 December 2026 Pacific · L1 analytical and documentary · provisional, not qualified · same-author checks only · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28)

**Question.** When can an intelligence tell a property of a system from a property introduced by the means used to investigate it? A related project raised this.

**Answer.** When no admissible change in the apparatus could imitate a change in the property, given all the records. Varying the apparatus can show that a feature is not intrinsic. Agreement cannot show that it is, unless the variation reaches every component the runs share, or a separate argument covers what they share.

RI already held the pieces. This record assembles them and states where they stop. A worked application is kept separately because its source is not public.

## What RI already had

Baseline: [main at 36e1e3b](https://github.com/etblink/relational-intelligence/tree/36e1e3b22003dc30bdc0d30738a9176f063832d2).

| Piece | Record | Status |
|---|---|---|
| A target is recoverable exactly when it is constant on each set of indistinguishable worlds | [F5-P3](../specifications/STRUCTURAL_COUNTERFACTUALS.md) | elementary argument, provisional specification |
| The linear case: recovery fails exactly when some change is invisible to the records but alters the target | [RI-LEAN-06](formal/RI_LEAN_06_RECEIPT.md), `defect_iff` | strict Lean kernel pass at its stated scope |
| A test is indispensable when it alone separates some required pair | [F5-P2](../specifications/STRUCTURAL_COUNTERFACTUALS.md) | elementary argument, provisional |
| Changing only the observer is a measurement effect, not a system effect | [F5, sections 4 and 7](../specifications/STRUCTURAL_COUNTERFACTUALS.md) | design |
| Choosing probes only to fit a model can leave no power to reject that model | [Affine family audit](quantum_information/RI_FAMILY_AUDIT_RESULTS.md) | analytical and exact replay |
| Calibration can pass while the assumed error model is wrong | [Channel calibration](quantum_information/RI_CHANNEL_CALIBRATION_RESULTS.md) | analytical and exact replay |
| Matching readings do not establish separate or shared origin | [RWSP-03](protected_edits/shared_errors/README.md) | exact finite study |
| Two analyses can share one fault while their headline results agree | [RI-WD-06](provenance/shared_origin/README.md) | controlled intervention, replayed |
| Passive data can leave hidden causes ambiguous that an upstream intervention separates | [RI-ME-05 and RI-ME-06](https://github.com/etblink/relational-intelligence/tree/0e1c671dc6af2a90baad7ee7a1a86cb2c1eb6ec5/research/modeling_excellence) (unmerged branch) | exact finite study |

**No RI result is scientifically qualified under [F4](../charter/GOVERNANCE.md).** RI-LEAN-06 is the strongest item: a kernel-checked theorem about linear maps. Applying it below is a mapping made here, not part of that check.

## The conditions

Let a world be a pair (s, a): system s, apparatus a. Let O(s, a) be everything recorded, and let H be the worlds considered possible.

1. **Recoverability.** An intrinsic target T(s) is recoverable from the records exactly when O(s, a) = O(s', a') implies T(s) = T(s') throughout H. *(F5-P3.)*
   In the linear case, with records Sx + Nz and target t(x), recovery fails exactly when some (x, z) has Sx + Nz = 0 and t(x) ≠ 0: a system change that an apparatus change can cancel. *(`defect_iff` with M(x, z) = Sx + Nz and T(x, z) = t(x).)*
2. **Variation is a one-way test.** If the same system gives different values of a feature under two admissible apparatuses, the feature is not a function of the system alone. If the values agree, that is established only for the apparatuses tried. The test needs grounds for saying the system stayed the same.
3. **Shared blind spots survive repetition.** If one ambiguity is invisible to every run in a family, it is invisible to all of them together. Removing it needs a record of a different kind.
4. **Ideal limits need a bridge.** If the target is a limit that no run reaches, finitely many runs do not fix it without a convergence result or an assumed error law.
5. **A result that could not have been otherwise is no evidence.** If the procedure returns the same value in every world in H, it separates nothing.

These follow directly from the definitions. No novelty is claimed. Identifiability, nuisance parameters, verification practice and the debate over robustness analysis cover the same ground.

## Five ways the apparatus enters

A working grouping, not a proof that the list is complete.

| Way | What exposes it |
|---|---|
| **Description only.** Two descriptions of one system differ | Declare the equivalence, and require tests *not* to react to it |
| **Approximation.** A cut-off, grid or trial family shapes the answer | Vary it |
| **Changed system.** The method alters what is being studied | Name the object actually measured. Returning to the original needs its own argument |
| **Shared component.** Several methods use the same input, formula or code | A reference built by another route |
| **Forced outcome.** The procedure guarantees the result it reports | Insert a known fault and see whether the test reacts |

"Vary it and see" handles only the second. For an existing set of tests, F5-P2 gives a direct check: list inserted faults against the tests that catch them. A test that is the only one to catch some fault cannot be dropped. A test that catches no listed fault has not been shown able to fail.

## Known-answer controls

They illustrate conditions 1, 3 and 4.

- **Agreement at every size, and still not intrinsic.** A free particle's energy spectrum is continuous. In a truncated oscillator basis it is discrete at all seven sizes from 8 to 512. The first gap shrinks from 0.597 to 0.0096, while a true oscillator's gap stays at 1. The trend suggests the answer; a convergence argument is needed to settle it.
- **Repetition does not remove a shared offset.** With records system + shared offset + instrument offset, 1, 2, 5 or 20 instruments all leave one system's own value undetermined. The difference between two systems is determined throughout. One reading of a reference system known to be zero settles it.

```python
import numpy as np
for N in (8, 16, 32, 64, 128, 256, 512):
    a = np.diag(np.sqrt(np.arange(1, N)), 1)
    x, p = (a + a.T) / 2**.5, (a - a.T) / (1j * 2**.5)
    free = np.unique(np.linalg.eigvalsh(p @ p / 2).round(10))
    osc = np.linalg.eigvalsh((x @ x + p @ p) / 2)
    print(N, len(free), round(free[1] - free[0], 4), round(osc[1] - osc[0], 6))

fixed = lambda M, t: np.linalg.matrix_rank(np.vstack([M, t])) == np.linalg.matrix_rank(M)
for J in (1, 2, 5, 20):                    # unknowns: s1, s2, shared offset, J instrument offsets
    e = np.eye(3 + J)
    M = np.array([e[i] + e[2] + e[3 + j] for i in (0, 1) for j in range(J)])
    print(J, fixed(M, e[0]), fixed(M, e[0] - e[1]), fixed(np.vstack([M, e[2] + e[3]]), e[0]))
```

Expected: gaps 0.5969 to 0.0096 against 1.0, then `False True True` for every J.

## Does this advance RI?

**As a test of an existing question, not as a new foundation.** RI's repeated gap is that its methods work when someone supplies the structure. Here the structure is which parts of a result belong to the apparatus, and what several runs share. It also fits [selective revision](provenance/selective_revision/README.md): once an apparatus fault is found, which conclusions fall and which stand?

A pilot on real, already reviewed records would compare this account with an ordinary careful review and a standard verification checklist. It would score wrong attributions, missed ones, needless withdrawals and cost. **Stop if a standard checklist does as well.** Nothing is frozen or authorised here.

## Disposition

- Answered at the level of conditions. No further synthetic study is needed for it.
- No new architecture, gate, model run or physical claim.
- Open: whether a system can find shared components that nobody lists for it.
