# Explanation repair · evidence and limits

[Research summary](README.md) · [Baseline](https://github.com/etblink/relational-intelligence/commit/caf116a2a52173374dbd0abd312bf99871fbf468) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor)

## Structural repair and competing errors

[Plan](https://github.com/etblink/relational-intelligence/commit/c7a339ae14ab4fdf91fe7857cd2ddec7718b03fc) → [program](https://github.com/etblink/relational-intelligence/commit/815a1d5eac53384c4def81f72861303f2827b389) → [results](https://github.com/etblink/relational-intelligence/commit/00aebe87de30d2e30bc2a777c8679c36a5fcbd9e).

A full table is a 16-bit mask. Bit 4i+j is reviewer i on topic j. A is 1 and S is 0. Prefix m denotes hexadecimal. Bit zero is always withheld. Rows and columns with identical profiles define roles. O permits at most two profiles on each side. R requires three row profiles and two column profiles. T reverses those counts. E means an O table with exactly one inverted visible reply. A split and a recording error together are outside this family. No ordering or likelihood is assumed.

[repair.py](repair.py) tries both values of the unseen cell, groups profiles and constructs a parent of each proposed split by merging a singleton profile with another. It checks every possible single correction separately. The reference generates the original 520 tables from binary latent labels and Boolean functions, then splits a member of a repeated group using a distinct pattern over the other roles. The generator and classifier agreed on all 65,536 tables, including 1,008 R and 1,008 T tables. Each [parent witness](splits.csv) was checked for an unchanged opposite partition, a repeated old peer and no change outside the split member. A parent is a possible explanation, not a reconstructed history.

We tested all 32,768 visible records against both procedures. The [record file](records.csv) lists every feasible record. Its row, topic and old columns give possible target standards. AS means either and a dash means none. Each entry in errors gives a cell and its possible target standards if that cell alone was recorded wrongly. The last columns list chosen rechecks for alarm cases. A dash there means none scheduled. The 27,048 absent records had no explanation under the permitted alternatives.

| Visible record | Count |
|---|---:|
| Original clean explanation available | 488 |
| Alarm, only an error fits | 3,456 |
| Alarm, only a split fits | 576 |
| Alarm, error and split both fit | 1,200 |
| Outside the family | 27,048 |

### What a recheck can settle

A verified rereading of cell q returns the true entry. Group explanations by fault location e, with 0 meaning no fault. Rereading q asks exactly whether e equals q. Assign each group the set of hidden answers it leaves possible. To recover all the information that fifteen rereadings would provide, leave unqueried only groups with the same answer set. If group 0 exists its answer set must be retained because it has no queryable location. Otherwise keep a largest group of locations sharing an answer set.

This gives the minimum worst-case count. Any all-negative branch leaving two different answer sets cannot be correct for both. Asking every location outside the retained class works, because a positive response identifies the fault immediately. The same argument applies when the goal is to distinguish error from split. The program cross-checked both counts by decision recursion and replayed every feasible fault location.

| Rechecks for prediction | Rechecks for cause | Alarm records |
|---:|---:|---:|
| 0 | 0 | 3,726 |
| 0 | 1 | 492 |
| 0 | 2 | 300 |
| 1 | 0 | 306 |
| 1 | 1 | 288 |
| 2 | 2 | 120 |

Among the 1,200 dual explanations, 768 gave a common singleton answer before rechecking. In another 24 both explanations retained uncertainty regardless of verification. The remaining 408 required rechecking for the prediction. Each single-route baseline was overconfident on 288 records. See the [complete counts](summary.txt). Matching the information from all rechecks may still mean withholding judgment.

## Clean follow-up and comparison with the prior work

[Follow-up specified after the first counts](https://github.com/etblink/relational-intelligence/commit/24d31ee64c70e3120ee87ddb54cae9d30d8c7fc5) → [replay code](https://github.com/etblink/relational-intelligence/commit/c66fd96ffa830f330709151e4f9630aba99831a7) → [record-level results](https://github.com/etblink/relational-intelligence/commit/9e9ab2f2aed5cb946f08438ca02170820bf7a2d9).

The earlier [observations](../structure_discovery/observations.csv) have 456 clean visible records with unique answers. Flipping just the hidden bit adds at most one new row pattern and one new column pattern. If that flip is allowed by the previous one-side relaxation, at least one axis still has at most two profiles. The opposite table therefore requires exactly one additional role on the other axis. Conversely a single split with the opposite answer is allowed by the relaxation. This proves the two lost sets coincide. The program checked [all 96 keys](collisions.csv) individually. The 96 novel tables giving no alarm account for all missed novelty. The other 1,920 clean novel tables triggered an alarm when all replies were visible.

The original [joint-first policy](../structure_discovery/priorities.csv) was frozen at the baseline. All 352 terminal histories had compatible clean tables in the follow-up family. For each history we checked question legality, determinism, disjointness and complete coverage. The initial methods used the same prefix. Full-record answer labels were reserved for evaluation. Continuation planning used all permissible hypothetical worlds, without access to the actual missing bit.

For each compatible table, the goal after all accessible questions is AS if its opposite completion also belongs to the family, else its own target. Stop when all survivors have the same goal. Otherwise take one plus the smallest worst-child depth among splitting questions. A fixed continuation must hit every pairwise visible difference between worlds with distinct goals. The script enumerated all remaining subsets for that comparison. Adaptive continuation had lower worst-case cost on 68 of 352 prefixes and tied on the rest. This comparison is conditional on each inherited prefix. The actual continuation length ranged from zero to seven. [All terminal histories](continuations.csv) · [depth counts](replay.txt).

[Paired check](paired.py) scores the same 2,016 split witnesses against the terminal histories and preserves [the full transition counts](paired.txt). Of 384 irreducibly ambiguous novel cases, 96 have an original rival and the other 288 have another novel rival. The sensitivity result of 912 certainties with both sides allowed three roles follows by checking the opposite completion for every novel table.

## Reproduce

From this directory in the repository, use standard-library CPython 3.12.16 on Linux x86-64 with Bash. The second command reads the previous study's two CSV files. The third reads the first two programs' outputs.

```bash
(ulimit -v 262144 && timeout 30s python3 -I -S -B repair.py) > summary.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B replay.py) > replay.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B paired.py) > paired.txt
```

Cases share inputs and histories. These are finite counts, without sampling or real-world performance estimates. The separate algorithms and comparisons share authorship. No independent qualification, actual review action, VM, CI or formal LAB-0 evaluation.
