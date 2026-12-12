# Evidence for the hidden review-rule study

[Findings](README.md) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Research baseline](https://github.com/etblink/relational-intelligence/commit/422e3605fdb8ea7ee10faab552113566ada4353b)

## Fixed schedules

[Plan](https://github.com/etblink/relational-intelligence/commit/3211aeae122a184369e3bdd0c3aa0ad0e96d28f5) → [source](https://github.com/etblink/relational-intelligence/commit/2c638c146eb9c8f1da247c1b25322c43c8844f6d) → [observations](https://github.com/etblink/relational-intelligence/commit/ebdecd1593222bd392129a8090242ddee9d2c533). The fixed results motivated the separate adaptive comparison below.

Write T for the new rule and E for equality of the true original and new rules. The decision after report 3 is withdrawn is a bijective function of T. Knowing T and E determines both rules. Layouts reveal at most one noisy diagnostic bit per queried cell. Faults affect the recorded submission outcomes. They do not change the rules.

**Distance check.** Compare two permitted tables that need different answers. If their visible entries differ in at most two places, a transcript can be within one flip of both. If they differ in at least three, this is impossible. For guaranteed clean replies the threshold is one. The exclusive OR of two tables in this family is another such table. Every difference can be realized against the all-zero table. The minimum distance for T is therefore the minimum visible weight over tables with entry 00 equal to 1. For E, use tables with unequal 00 and 11.

**Graph check.** A consistent set of visible bits fixes all endpoint labels up to simultaneous inversion within each connected component. Connect reviewer i to topic j for each observation ij. T is fixed when its two endpoints are connected. E is fixed when each component contains an even number of the four endpoints of 00 and 11. Check these conditions again after every deletion of up to two observations, including 11. Any ambiguity after deletions corresponds to two tables differing only within the deleted observations on the schedule. The two checks agreed throughout.

**Case-level control.** [study.py](study.py) tested a graph solver with possible single omissions against direct enumeration of 128 tables. Across the three predeclared designs there were 2,048 transcripts, each tested under both error allowances. The 4,096 exact joint answer sets agreed, including empty sets. Under the one-error allowance the counts were as follows.

| Layout | Compatible | Incompatible | T determined | E determined | Both | Copy wrong / overconfident | Vote wrong / overconfident |
|---|---:|---:|---:|---:|---:|---:|---:|
| Shared | 512 | 0 | 384 | 256 | 256 | 192 / 128 | 0 / 128 |
| Separate | 512 | 0 | 512 | 384 | 384 | 256 / 0 | 0 / 0 |
| Crossed | 896 | 128 | 896 | 896 | 896 | 448 / 0 | 0 / 0 |

Copy and vote concern T. Wrong means contradicting a definite target. Overconfident means choosing one target when both were compatible. A vote can be wrong in an actual world even when the transcript cannot settle the question. Incompatible inputs are excluded from both error columns. The rival with a target-specific exception admits both targets for every compatible observation.

[Summary](summary.txt) includes clean counts. [Rows](answers.csv) follow each layout's cell order in [PLAN.md](PLAN.md). Each possible pair gives original rule then new rule, separated from other pairs by a vertical bar. In [distances.csv](distances.csv), read the characters after m in hexadecimal. Bit 4i+j selects ij, with 00 the least significant bit. The eleven-reply extension observation was derived after the survey by checking supersets of the two successful nine-cell layouts.

## Adaptive comparison

[Plan](https://github.com/etblink/relational-intelligence/commit/36d8ceb1f9e3434f6a88cad79127c320bbcc8e0b) → [source](https://github.com/etblink/relational-intelligence/commit/3775bb910765f265c788ad86653e761b73f767cd) → [terminal histories](https://github.com/etblink/relational-intelligence/commit/3edc4279c45f0b4e43e709116e8c3e3f6e8f4df3) → [second search](https://github.com/etblink/relational-intelligence/commit/298685360a2884282c82c7ea6bd70fd38c0398c2).

[adaptive.py](adaptive.py) tracks tables agreeing exactly and those already requiring one error. It asks 11 first. Subsequent choices depend only on the public history. For a transcript admitting an exact fit, XOR with a fitting table maps it to all zeros. This bijection preserves disagreement counts and the ability to distinguish the required pair, up to known flips. Once no perfect fit remains, every remaining reply must be truthful. The search requires a winning continuation on every possible branch. A fixed answer is permitted only when both rules are determined.

[check_eight.py](check_eight.py) separately expands each table into sixteen deterministic scenarios, one clean and one per possible faulty cell. It uses the first row and column to generate truth and makes no symmetry reduction. At each node it tries every question that splits the live scenarios. Each useful question costs one. Previously asked cells cannot split the survivors. This recursion is exact by induction on remaining depth. Both initial replies failed with seven more questions and succeeded with eight more.

[Adaptive results](adaptive.txt) · [All distinct terminal histories](adaptive.csv). Both strategies produced 320 distinct leaves. Every replay checked question legality, consistent choice at identical histories, and both answers. The hand strategy used seven questions in 1,280 settings and nine in 768. The search policy used seven in 1,408 and nine in 640. Settings are not independent samples. No average-case optimum is claimed.

## Reproduction

Use Bash with standard-library CPython 3.12.16 on Linux x86-64. Copy the three Python files into an empty directory. The programs write their results to the current directory.

```bash
(ulimit -v 262144 && timeout 30s python3 -I -S -B study.py) > summary.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B adaptive.py) > adaptive.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B check_eight.py)
```

The fixed and adaptive programs each exited 0 on first execution. The repeat runs produced byte-identical CSV and text outputs. The separate search also exited 0. All three paths share authorship and assumptions. These are bounded calculations without independent qualification, model access, paid compute, external deployment or formal LAB-0 execution.
