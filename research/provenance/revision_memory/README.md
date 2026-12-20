# RI-WD-08 · What must memory retain to revise a decision?

19 December 2026 · Exploratory L1 · [#28](https://github.com/etblink/relational-intelligence/issues/28) · [Program guide](../../RI_CONSOLIDATION_2026_12_19.md)

**Decide which future corrections matter before compressing a history.** Two histories can agree on every merger and every individual withdrawal yet disagree when a withdrawal is followed by a merger.

## The counterexample

Take the two Aster histories `+-++/EREM` and `-+++/REEM`. The first two findings trade both their roles and signs. In each history music supplies a positive even finding and a negative return finding. Weaving supplies positive even and mirror findings. Count is positive for even. The original scan opposes return. Fold needs even and mirror from distinct origins.

| What happens to Fold? | First history | Second history |
|---|---|---|
| Initially | Supported | Supported |
| Remove the first music finding M1 | Supported | Supported |
| Merge count with weaving alone | Supported | Supported |
| Remove M1, then merge count with weaving | Gap | Supported |

In the first history M1 was the positive even finding. Once it disappears and count merges with weaving, the surviving positive findings have one origin. In the second history M1 was negative. The remaining music finding can still corroborate weaving. Both histories agreed on **all** the separate queries. This witness requires M1 to be present in both. See [composition output](composed.json) and the [original ledger](../../archive_revision/archive.json).

## Memory and missing evidence

[RI-WD-07](../selective_revision/README.md) supplied 324 cases and a set-based answer key for 15 partitions of scan, count, music and weaving. Each produces four judgments, including a later geometry-only Ring. We stored information before the partition was known. A decoder answers only when every history and partition consistent with its memory and replies yields the same status.

| Retained information | All comparisons available, open / 19,440 | Music vs weaving inaccessible, open / 19,440 |
|---|---:|---:|
| Four initial statuses | 648 | 792 |
| Complete merger responses | 0 | 144 |

The 648 avoidable gaps split evenly between Ring and Fold. The remaining 144 under restricted access concern Lake. All definitive answers passed the frozen key and evaluator replay. The counts exhaust a constructed domain. They do not estimate field accuracy.

The archive explicitly links D1 to G1 and D2 to G2. Those two common derivations are recoverable if the copy declarations are true. Removing a link, breaking the chain, creating a cycle or giving a conflicting parent invalidated the affected trace. Matching labels alone did not establish copying. Different terminal records do not establish different upstream causes.

With reliable equivalence replies on the other five pairs, transitivity forces the music/weaving relationship in 11 of 15 partitions (three shared, eight distinct). Two pairs of alternatives survive, 0011 vs 0012 and 0122 vs 0123. All four cross-collection import pairs lack a copy path. The archived evidence cannot distinguish those alternatives. Distinct collection origins would still allow correlated mistakes. No claim of statistical independence follows.

## Cost of promising different kinds of revision

| Future questions promised | Distinct answer tables | Minimum fixed bits per history |
|---|---:|---:|
| Original statuses only | 8 | 3 |
| Any merger | 17 | 5 |
| Any merger plus a separate count withdrawal | 17 | 5 |
| Any merger plus each separate import withdrawal | 76 | 7 |
| Any merger, also after one import withdrawal | 86 | 7 |

For a fixed repertoire of questions, two histories can share a code precisely when they agree on every answer. If there are N answer tables, fewer than N codes force a collision. Indexing the tables attains the bound. This applies the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) to a finite menu. With initial statuses already supplied, the maximum family sizes are four for mergers and twenty for composed corrections, requiring two and five additional bits respectively. Shared decoder storage is extra. The simple uncompressed tables use 2,040 and 41,280 logical bits respectively, excluding lookup metadata, implementation overhead and working space. This establishes no physical memory advantage.

[Challenge](challenge.json) found nine successful pairs among 1,770 pairs of binary support questions and zero successful singles among 60. Opposition is invariant under mergers. One pair asks whether Ring retains positive support under count/music sharing (0112) and whether Fold does under count/weaving sharing (0121). Compute the answers hypothetically from the retained comparisons. They reveal nothing about which merger actually occurred.

The count withdrawal split zero of the 17 classes. Each music withdrawal split 13 and each weaving withdrawal split 14. The four together split 16. Of 1,296 withdrawal requests, 864 removed a present finding and 432 had no effect because it was absent. For example, `++++/EREM` and `++++/REEM` agree under all mergers but differ on Ring and Lake after losing M1. Testing the sequence then split 10 of the 76 classes. Both 76 and 86 fit in seven bits, but the original coding cannot distinguish the extra cases after information has been discarded.

## Provenance and replay

[Discover AI](https://www.youtube.com/watch?v=tSRAlpWwH-Y&t=1067s) raised the issue of adding experience while retaining earlier learning. [Fast Weight External Memory](https://arxiv.org/html/2612.27029v1) by Yuan, Wang and Benti describes interference in its limitations and Appendix E. We used that concern to ask whether future revision remains possible after compression. This is a symbolic test on known Aster data. It measures neither neural interference nor the paper's implementation.

[Initial plan](https://github.com/etblink/relational-intelligence/commit/fbababfb8fe20348a5d8247ca0638ec0d1e78bde) → [primary results and follow-up plan](https://github.com/etblink/relational-intelligence/commit/17f6042e5904f1a05b59a86d228b7d6367ee5387) → [challenge and composition plan](https://github.com/etblink/relational-intelligence/commit/b1263226035f5dcc3d4e8d4da11faf6ffabc44ca) → [composition results](https://github.com/etblink/relational-intelligence/commit/d59113d8bc88f4841f72d9749b895b624534ceb1). The two follow-ups were chosen after seeing the preceding outcomes.

Run in this directory with Python 3.12.16 and assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/receipt.json"
cmp receipt.json "$out/receipt.json"
python3 challenge.py > "$out/challenge.json"
cmp challenge.json "$out/challenge.json"
python3 compose.py > "$out/composed.json"
cmp composed.json "$out/composed.json"
~~~

All three replayed byte for byte. [Primary receipt](receipt.json) includes the class assignments. In [composed.json](composed.json) each code pair is a global row index and an index within an initial-status family sorted lexicographically. Each row starts with four decisions for each partition, followed by three decisions per partition for each of M1, M2, W1 and W2 removed in turn. The later Ring does not depend on imports. G, S, O and C mean gap, support, opposition and conflict.

The set-based key and replay share an author and assumptions. No independent scientific qualification. Stop at this correction family. A further origin claim requires an actual distinguishing record with a justified connection to the upstream process. Preserve original evidence when future corrections are unspecified.
