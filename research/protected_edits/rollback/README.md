# RWSP-08 | What must survive an edit for selective rollback?

19 December 2026 Pacific · Provisional L1 · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Prospective plan](https://github.com/etblink/relational-intelligence/commit/77f755fa443baaa72c0b7b6fc89b1d19d049a74d) · [Methods pinned before reversal](https://github.com/etblink/relational-intelligence/commit/ce9af743a7eb1e8349d8d362c680418185784b3c)

**In this finite family, undoing the first repair while retaining the second requirement needs three additional bits in the worst case. Guaranteeing either withdrawal needs four.** This is the cost of the historical message given the current row, known ordered constraints and shared decoder. The result assumes the surviving requirement has an independent justification.

## What counts as recovery?

Start with an original row w. The first edit sets its response on direction r to zero. The next edit sets the response on s to b while keeping r fixed. Each update moves the row by the smallest Euclidean distance allowed. Call the intermediate and final rows u and y. Withdrawing the first requirement asks for z, the closest row to **w** that satisfies the second requirement alone. Withdrawing the second asks for u. Withdrawing neither keeps y. Restoring w literally is a fourth task.

The distinction matters even when the first update changed nothing. Start with (0,1,0), require the first coordinate to be zero, then require the sum of the first two coordinates to be zero. Both constraints produce (0,0,0). Withdrawing the first should give (−1/2,1/2,0). Subtracting its original zero change leaves a row that meets the later requirement but misses the target. Starting instead with (1,0,0) gives the same joint row. Blind subtraction restores (1,0,0) and breaks the later sum.

## What needs to be remembered?

[RWSP-07](../time_of_use/README.md) supplies the one-column update and the obstruction to reversing a projection without history. [RI-LEAN-06](../../formal/RI_LEAN_06_RECEIPT.md) supplies linear factorization and defect criteria. [Target-relative compression](../../quantum_information/RI_TARGET_COMPRESSION_RESULTS.md) and [revision-safe abstraction](../../quantum_information/RI_REVISION_SAFE_RESULTS.md) address memory and available side information. The present question changes which projection the decoder must reconstruct after withdrawal. The new calculation is an elementary specialization, without new formal qualification.

Write $P_s=I-ss^T/(s^Ts)$, treating rows as column vectors in the formulas. The two directions are independent. Orthogonal projection gives

$$z=w+\frac{b-s^Tw}{s^Ts}s,\qquad z-y=P_s(w-y).$$

The displacement w−y is in the span of r and s. Hence z−y lies along the single known direction $P_s r$. A signed coefficient along that direction suffices for the earlier withdrawal. Reversing the later update likewise takes one coefficient along $P_r s$. Knowing both answers determines w because two origins giving the same u and z could differ only by a vector parallel to both independent directions. A real scalar may require arbitrary precision. Bit counts below rely on the finite input alphabet.

For each fixed public state (r,s,b,y), group all possible origins by the requested output. If the largest number of distinct outputs at any public state is M, the minimum extra fixed-width memory at this stage is $\lceil\log_2 M\rceil$ bits. Two different answers at the same public state need different messages. A lexicographic index among the distinct answers attains the bound. For either withdrawal use the ordered pair (u,z) as the output. This bound permits arbitrary deterministic encodings, including nonlinear ones. A chronological position has no special status in the proof.

### Explicit lower bounds

- Let r be the first axis, s the sum of the first two axes and b = 0. Fix the third coordinate at zero. All nine ternary pairs give y = 0. The first-minus-second difference takes five values, giving five distinct z. Two bits cannot suffice.
- Let r and s be the first and second axes with b = 0 and third coordinate zero. The nine pairs again give y = 0. The two rollback answers jointly distinguish all nine origins. Three bits cannot suffice.
- With only the first row u available, the largest class of possible origins has size three. Two bits suffice to carry w to the second transition. The later direction is unknown at that point. The encoder decodes w from u and the message before overwriting them, then re-encodes for the final target.

The [transcript audit](audit.json) and [forward](forward.json) and [reverse](reverse.json) runs establish the upper bounds by enumeration. The maxima were 3 at the first transition, 5 for either specified single rollback and 9 for the pair or exact history. Storing an original ternary triple literally with a single fixed-width index would take five bits for 27 possibilities.

### Common state and computational cost

All methods share exactly the same public state. At the first stage the direction and row can be represented separately by 4 and 6 bits (9 directions and 63 possible rows). At the second stage the ordered directions with b and the current row take at most 8 bits each with separate indices (216 settings and 223 rows). A joint public-state index takes 10 bits for the 1,008 observed public states in this exhaustive domain. These are alternative encodings. None of those public bits are included in the three- and four-bit figures. The decoder is shared, and no previous source queries are available.

The implementation enumerates the 27 public-domain possibilities once per direction for the first book and once per ordered setting for the second, reusing them within each run. The two processes construct 18 first books and 216 second books, for 6,318 enumerated entries. Each second book uses three projections per origin. Encoding and decoding sort at most nine distinct pairs in a public class. Working memory, the shared code, audit outputs and the storage for running a verifier are outside the historical message budget. This small enumerative implementation makes no runtime or practical compression claim.

## Matched-budget results

Both direction orders cover 2,916 cases apiece. They use all 27 ternary rows, each unordered pair of the nine directions in the [plan](PLAN.md), and all three b values. The reverse pass exchanges which direction is imposed first while keeping the first response zero. It checks role asymmetry. The domain and algorithms are supplied.

| Historical record | Additional bits available | Exact after removing first | Exact after removing second |
|---|---:|---:|---:|
| None | 0 | 252 | 252 |
| Latest predecessor only | 3 | 864 | 5,832 |
| Latest predecessor with spare codes used | 3 | 5,112 | 5,832 |
| Earlier withdrawal prioritized | 3 | 5,832 | 864 |
| Either withdrawal guaranteed | 4 | 5,832 | 5,832 |

All remaining answers were justified abstentions. Every definite answer matched full replay and preserved the surviving requirement. All methods retained the current row under no withdrawal. The earlier-withdrawal method uses only the requested output index at the final stage. Its score on the other task is incidental, with no claim of optimal use of spare labels.

**Why 720 abstentions are unavoidable if the latest step must always be reversible with three bits.** There are 360 public states with nine distinct answer pairs. With eight labels at least two origins must share a message in each such state. Exact latest-step recovery forces those origins to share u, so they disagree on z. A sound decoder must abstain on at least two rows per state. The stronger chronological baseline merges just two such origins in each nine-pair state, attaining the limit. We added this control after the initial forward pass and froze it before reversal. This is a real tradeoff between service guarantees. A scheme optimized for one withdrawal does not establish superiority across both.

## Why a log of changes is insufficient by itself

Even with full history, subtracting the original first change from y succeeded in 2,328 of 5,832 cases. It violated the later obligation in 2,592 and preserved it while giving the wrong replay in 912. All 1,944 orthogonal cases succeeded. Overlap accounts for all failures. Literal restoration of w would conflict with the surviving obligation in 4,176 cases.

The decoder assumes that the second requirement is still warranted and that its right-hand side was supplied independently. If it was derived from the retracted evidence, the decision to keep it must itself be revalidated. [Aster](../../aster_retained/README.md) and [selective provenance revalidation](../../provenance/RI_SELECTIVE_REVALIDATION_RESULTS.md) address the applicability of retained evidence. The present solver receives that judgment as input. It does not learn a dependency graph or authorize erasure. The [December 18 priority](../../RI_REASSESSMENT_2026_12_18.md) now has an exact answer in this scope. Stop this benchmark here. The remaining question is how to establish which later obligations still apply when their provenance is incomplete.

## Reproduce and inspect

Run from this directory with Python 3.12.16, SymPy 1.14.0 and the [base revision](https://github.com/etblink/relational-intelligence/tree/43f3b8056138774681d621f0c05438bc1c889a9f/research/protected_edits) dependencies in place.

```sh
set -eu
out=$(mktemp -d)
for order in forward reverse
do
  python3 replay.py "$order" > "$out/$order.csv" 2> "$out/$order.json"
  cmp "$out/$order.csv" "$order.csv"
  cmp "$out/$order.json" "$order.json"
done
python3 audit.py > "$out/audit.json"
cmp "$out/audit.json" audit.json
```

[Encoder](memory.py) · [Stationarity reference and RWSP-07 comparison](reference.py) · [Replay](replay.py) · [Transcript-only audit](audit.py) · [Forward records](forward.csv) · [Reverse records](reverse.csv)

The CSVs identify r and s by zero-based index. Policy fields contain the message index, answer after withdrawing the first requirement and answer after withdrawing the second, separated by vertical bars. A question mark denotes abstention. Only public state and the message reach the decoder. The transcript audit groups records directly by that information and checks nearest-point conditions using geometry. The original and intermediate columns in the files are audit evidence.

The first forward execution stopped on exact row dictionary comparisons. SymPy Rational and Python Fraction represented equal halves with different hashes. The repaired reference normalizes to Fraction before grouping. No tolerance was introduced. [Implementation record](IMPLEMENTATION.md). The reverse run used the pinned encoders without changes. Both CSVs and all three JSON files matched on replay. Same author, shared assumptions and no independent scientific qualification. No model, actual weight change, LAB-0, donor edit, deployment or gate change.
