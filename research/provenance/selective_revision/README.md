# RI-WD-07 · What survives a shared-source correction?

19 December 2026 · Exploratory L1 · [Tracker #28](https://github.com/etblink/relational-intelligence/issues/28) · [Program guide](../../RI_CONSOLIDATION_2026_12_19.md)

**The system traced which source comparisons supported each decision. Checking the most informative relationship first often recovered more decisions, but could leave a valid later obligation unconfirmed.** When a later obligation must be settled, reserve the necessary check first. With enough access for both methods to finish, use the simpler chronological rule.

## A concrete revision

In the [Aster archive](../../archive_revision/README.md), support requires two relevant positive findings from distinct sources. A negative finding counts as opposition independently. For packet `++++` and reading `EREM`, the original evaluator recorded these routes to support. The correction identifies count, music and weaving as a single origin. Scan stays separate.

| Decision | Recorded pairs that could support it | Before | Full replay after correction |
|---|---|---|---|
| Ring | count/music or music/weaving | Conflict | Opposition only |
| Lake | music/weaving | Conflict | Opposition only |
| Fold | count/weaving or music/weaving | Support | Gap |
| Later geometry-only Ring | scan/count | Support | Support |

The coverage policy asked whether music and weaving shared an origin, then whether count and weaving did. Two yes replies forced all three earlier revisions. Scan might still have shared the same source. The policy correctly left the later Ring open. Newest-first established that scan and count were distinct, then found that count and weaving shared a source. It retained the later Ring and left the other three decisions open. [Both traces](controls.json) include possible origin partitions for each outcome.

## Primary comparison

[Plan](https://github.com/etblink/relational-intelligence/commit/df774e24ff95075cf268c27df7663c1285162538) · [Answer key frozen before policy implementation](https://github.com/etblink/relational-intelligence/commit/0dabb79552ef221b0e41fee584d94bed6571525b) · [Frozen observation and policy code](https://github.com/etblink/relational-intelligence/commit/afa5d07376218f18be9ac1630602fde598105c9f) · [All scores](results.json)

The focal correction above was specified before evaluation. Across 81 packets and four translations it changed 252 of 1,296 judgments. It changed multiple judgments together in 36 of 324 cases. Both policies consumed 504 source replies, with a maximum of two per case. The third row is a [post-primary comparison](FOLLOWUP.md).

| Method | Changes resolved / 252 | Unchanged retained / 1,044 | Left open | Valid later decisions left open | Extra branch evaluations |
|---|---:|---:|---:|---:|---:|
| Newest first | 120 | 1,044 | 132 | 0 | 0 |
| Coverage first | 172 | 1,024 | 100 | 20 | 5,688 |
| Later obligation first, then coverage | 132 | 1,044 | 120 | 0 | 1,800 |

Every definitive judgment matched the reference. An open judgment is an abstention. None was incorrectly reversed. Without revalidation, retaining all prior statuses would miss all 252 changes. Coverage resolved 32 more judgments overall, including 52 additional changes at a cost of 20 fewer unchanged confirmations.

### Sensitivity and counterexamples

- Across all 15 partitions, 4,860 cases and 19,440 judgments, newest-first resolved 18,180 and coverage 18,460 at two questions with full access. Both used 7,560 replies. Coverage resolved more in 208 cases and tied in 4,652. The worst individual case resolved one versus two judgments respectively. The coverage policy evaluated 85,320 extra hypothetical answer branches. Both finished by four questions. These are counts of work, not wall-clock speedups.
- Reversing the constructed arrival order eliminated the focal advantage. Both settled 1,212 judgments, with different tradeoffs between revision and retention. The follow-up priority rule also lost to newest-first in 12 of the 4,860 normal-order cases. For example, with `++++/EREM` and partition `0011`, newest-first resolved three decisions and the priority rule resolved two.
- With music/weaving inaccessible, 144 judgments remained ambiguous after exhausting the other comparisons. In `++++/EREM`, partitions `0123` and `0122` give identical accessible replies. Lake is conflicted in one and opposed only in the other. The missing observation is the music/weaving relationship or other trusted evidence separating those worlds. More queries on the same five pairs cannot decide it. At four questions with this restriction, newest-first resolved 19,212 judgments versus 19,188 for coverage.
- Renaming all sources without merging any preserved every status. The primary branch supplied 24 cases with equal supported decisions and disjoint individual proof pairs, but **zero** with entirely disjoint support routes for those two supported claims. The count could also help Fold. The [separate control](controls.py) therefore uses the existing count-withdrawal branch. Fold depends only on music/weaving and the later Ring only on scan/count. Both initially have support. Merging music/weaving alone removes only Fold's support. All 15 partitions matched full replay. This control was added after the primary run.

## How the dependence was recovered

[observe.py](observe.py) wraps source identifiers at the decode boundary of the unchanged [original evaluator](../../archive_revision/prototype.py). The wrapper records comparisons the evaluator actually makes. No per-claim dependency graph or scoring key reaches the policy. There were 720 origin comparisons across the 324 starting records, yielding 17 distinct caches.

For each decision retain a six-bit mask E of distinct positive origin pairs and one opposition bit. A self-pair can never supply independent support. If S is the mask of pairs now judged to share an origin, support survives exactly when E contains a pair outside S. This follows because the original evaluator enumerates all positive pairs without short-circuiting, signs and terms stay fixed, and a correction can merge but cannot split one input key. An early-exit evaluator, an altered translation, or a change to a finding needs a fresh dependency analysis. The cache preserves statuses, not the identities of every underlying proof record.

Both methods receive 28 logical evidence bits, plus identical six-bit masks for queried and affirmative replies. Temporary tables and scoring arithmetic are additional work. These bit counts exclude Python object overhead and public rules. [policy.py](policy.py) maintains all equivalence relations consistent with the replies. It settles a claim only when every remaining partition agrees. This is a finite specialization of [witness sufficiency](../../quantum_information/RI_WITNESS_SUFFICIENCY.md), applying [Aster origins](../../aster_origin_witness/README.md) to [selective revalidation](../RI_SELECTIVE_REVALIDATION_RESULTS.md). It tests the independent-survivor premise in [RWSP-08](../../protected_edits/rollback/README.md) at the level of decisions. No weight edit occurred.

Newest-first prefers a still-variable comparison recorded for the newest unresolved decision. Coverage maximizes the minimum number of claims settled across either possible response, then the sum, then uses the same recency and pair order. Both reuse replies, infer transitive consequences and may inspect other edges when a direct comparison is unavailable. Each checkpoint uses only its prefix of answers. A simulation cache reuses identical runs for scoring. Work counts charge each case separately.

## Replay and evidence limits

[reference.py](reference.py) computes the expected outcomes through set cardinalities without importing the evaluator. [score.py](score.py) checks that key against uninstrumented recomputation with source renaming and checks the two natively supported partitions directly. It also compares every policy checkpoint with the outcomes still possible given just its received answers. The code and data are pinned by SHA-256. The original archive was previously studied. The intervention was prospectively specified and the key withheld from the policy. The reference and policies share an author and interpretation. No independent adjudication or qualification is claimed.

Run here with Python 3.12.16, standard library, assertions enabled.

~~~sh
set -eu
out=$(mktemp -d)
python3 reference.py > "$out/key.json"
cmp key.json "$out/key.json"
python3 score.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 controls.py > "$out/controls.json"
cmp controls.json "$out/controls.json"
python3 score.py --case '++++/EREM' --world 0111 --budget 2
python3 score.py --case '++++/EREM' --world 0122 --access blocked --budget 6
~~~

All three files replayed byte for byte. For any [key](key.json) entry the packet precedes the slash and the four letters specify the two music and two weaving roles (R return, E even, M mirror). Each four-character block gives Ring, Lake, Fold, later Ring in the listed partition order. G, S, O and C denote gap, support, opposition and conflict. Equal digits indicate shared origins in scan, count, music, weaving order. The later decision is a separate branch by design, not a timestamp from actual user activity.

Stop this query-order comparison here. The material gap is how to establish a trustworthy origin comparison when a source is inaccessible. The software can extract which comparisons matter. It still relies on the supplied source semantics and reliable answers.
