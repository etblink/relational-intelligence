# RI-WD-09 · Choosing what to remember

19 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · Exploratory · [Research guide](../../RI_CONSOLIDATION_2026_12_19.md)

**In Aster, using the answer to one question to choose the next reduces the worst case from eight questions to five.** Simply knowing the initial decisions already reduces the cost of a fixed checklist from ten to eight. All three rules recover every requested judgment across all 324 histories.

## What is measured

Before the archive is discarded, the writer knows the initial four statuses. It can ask whether positive support or opposition would exist in a hypothetical replay. Each answer costs one bit. The memory must support the exact [RI-WD-08 correction family](../revision_memory/README.md), including a withdrawal followed by a merger. The query is computed while the evidence is accessible. It reveals nothing about whether an upstream relationship actually holds.

The writer chooses questions without the packet, translation, future correction or history identifier. A fixed list is common to all histories. A second rule can choose a list from the initial statuses. A third can also use earlier replies. The observer executing a question can access the original case. The decoder sees the initial statuses and replies, and knows the strategy. It can reconstruct the path without a stored list of question IDs. No hidden case-dependent choice is free.

| Rule | Worst replies | Total replies over 324 histories | Histories fully recovered |
|---|---:|---:|---:|
| Initial statuses only | 0 | 0 | 32 |
| Two merger checks from RI-WD-08 | 2 | 648 | 32 |
| Five fixed questions, greedy | 5 | 1,620 | 122 |
| Five fixed questions, best full recovery | 5 | 1,620 | 168 |
| Smallest complete common list | 10 | 3,240 | 324 |
| Smallest complete list for each initial status | 8 | 1,488 | 324 |
| Conditional tree | 5 | 1,060 | 324 |

The tree saved 428 replies versus the status-specific lists. The tree minimizes worst depth. Its total is for this particular solution and archive frequency. It uses eight roots, 78 internal nodes and 86 leaves. The shared strategy, decoder, initial statuses, cost of evaluating a hypothetical correction and construction time are excluded from reply counts. A direct unrestricted table index already achieves five extra bits in RI-WD-08. This test asks whether interpretable binary questions can attain that bound.

For example, take conflict on all three current decisions and support on the later Ring (`CCCS`). The first check asks if Lake retains support when M1 is withdrawn and all sources except weaving merge. Repeat with W1 withdrawn instead. If the first reply was yes, the third check tests Fold opposition after removing M1. If it was no, test after removing M2. The full tree is in [results.json](results.json) as [question, no branch, yes branch]. Each leaf indexes the earlier [answer table](../revision_memory/composed.json).

## How the bounds were checked

[Writer](writer.py) forms 606 pairs of different answer patterns with matching initial statuses. Each question distinguishes a subset of the pairs. Of 480 binary questions, 18 distinct nonempty subsets remain after merging equivalent questions. All 262,144 subsets of this reduced menu were enumerated. Nine ten-question subsets work and none shorter. The greedy rule, which splits the most remaining pairs with ties in table order, also finished in ten.

[Check](check.py) reconstructs all rows directly from the [earlier set-based key](../selective_revision/key.json). It groups strings, normalizes binary columns within known statuses and checks all nine- and ten-question subsets. Failure at nine excludes smaller lists because adding questions cannot destroy a distinction. It also searches each status separately. The hardest initial groups have 20 patterns. Four binary replies can identify at most 16. The checked five-deep tree meets the lower bound. This applies [finite witness sufficiency](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) to the declared readouts.

The [second calculation](check.json) checked 8,568 five-question subsets. Maximizing complete histories leaves 4,512 of 77,760 cells open. Minimizing open cells leaves 3,228 open but recovers only 98 entire histories. A cell is one judgment for one target in one history. The repeated hypothetical outcomes are correlated. The primary success measure is complete recovery. The two merger probes reduce open cells despite adding no completely recoverable histories.

## Offline calibration and replay

[Task](TASK.txt) gives only the reduced menu and 16 required distinctions. [Generator](task.py) removes redundant constraints and checks equivalence with the full pair test on every subset. This is an attainable fixed-list calibration. It supplies the distinctions explicitly, so success would establish only checklist selection. It cannot demonstrate that a model discovers dependencies, constructs an adaptive policy or learns over time. The task and solutions are public within the repository. No blind evaluation is claimed.

Use Python 3.12.16, standard library, assertions enabled. From this directory run

~~~sh
set -eu
out=$(mktemp -d)
python3 writer.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 check.py > "$out/check.json"
cmp check.json "$out/check.json"
python3 task.py > "$out/TASK.txt"
cmp TASK.txt "$out/TASK.txt"
~~~

All three outputs replayed byte for byte. For a submission use `python3 writer.py selection.json`. Give only TASK.txt to a future participant. Preserve the first raw response. Invalid JSON, repeats, unknown IDs or over-budget lists are invalid submissions. Success requires all 324 histories recovered with zero open cells. A partial list returns a collision when one exists. IDs identify a withdrawal or keep, the partition in scan/count/music/weaving order, R/L/F/T for Ring/Lake/Fold/later Ring, and P/O for positive support/opposition. Equal digits mean shared origin.

Smoke checks passed for the complete list in both orders, the empty list, all ten single omissions and nine invalid inputs. An initial checker lookup missed a valid alias in the old two-question control. It now maps all raw question names during verification. The first task generator assumed all menu options occurred in the reduced constraints. Some were redundant. The explicit menu now includes all 18, and the scorer accepts only that menu. The primary output was unchanged.

[Plan](https://github.com/etblink/relational-intelligence/commit/3c2629e8ae6391446cd1e468814fb2135a136ac8) · [Primary and follow-up design](https://github.com/etblink/relational-intelligence/commit/db2abd1910877f0ccdf157016471f66328a4e150) · [Attribution control](https://github.com/etblink/relational-intelligence/commit/ace8e770ae8d2610244720ad063a5091313dd36a) · [Checks](https://github.com/etblink/relational-intelligence/commit/5cc2275004f302fc8496136f78d263864f8b078f)

Both calculations share an author and archive. No independent review of the semantics, model run, LAB-0 or qualification. Close this Aster comparison. Before committing to inference, test whether the method carries to a different evidence structure with unequal question costs. Track the reliability and cost of obtaining the evidence separately.
