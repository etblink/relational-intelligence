# Evidence and arguments

**December 2026 · exploratory L1.** [Overview](README.md) · [Original plan](PLAN.md) · [Previous memory baseline](https://github.com/etblink/relational-intelligence/tree/5477fbfb0023b954868a0cff3c97159065341f9c/research/future_memory) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor)

## Task and information available

A panel is an ordered pair of equivalence partitions on five labelled reports, one for author and one for source. Enumerate all $52^2=2{,}704$ panels. The earlier task asks three reviewers for decisions after one or two withdrawals. Author and source reviewers require three different identities on their respective axes. The joint reviewer needs a common triple that satisfies both requirements. The 45 requests per panel give 121,680 decisions.

Encode the old panel before receiving a new request. Retain the IDs of two surviving old reports and add a sixth report. A fresh report has two fresh identities. Ask one named reviewer. A linked report shares an identity on one specified axis with one of the three withdrawn reports. Its identity is fresh on the other axis. Ask the joint reviewer. The link and surviving IDs arrive with the question. There are 20 fresh and 60 linked questions per panel. This gives 54,080 and 162,240 cases. All counts concern distinct panel and question combinations. Each starts from its original memory state. Rechecks are exact, each costs one, and the learner may ask one before answering. The restricted archive serves old comparisons between two withdrawn reports on either named axis. The full archive serves any old comparison.

## Fitting the views

The token-list renderer randomly renames authors and sources. The match-table renderer serializes the two signed sets of equality comparisons in a different order. Each renderer independently assigns local IDs to its records. Both are injective on this population. The solver receives local vertices and positive edges. It fits without the other view's IDs or any arrival replies. The simulator does know the relations used to build each training graph.

On an axis with fewer than three identities, represent the partition as five binary labels up to simultaneous complement. A flip at a chosen report switches its class, with relabelling at the end. With one weak axis, hold the other partition fixed. With two weak axes, use the source axis and restrict the author partition to the first ten weak partitions. In either case choose two distinct report positions cyclically from the rank of the fixed partition. The first and second pair policies flip their respective single position. The third flips both. Each holds the previous withdrawal decisions fixed. The process designates 1,312 paired endpoints. Each policy pairs them differently, forming 656 disjoint edges. The other 1,392 panels remain singletons.

For a view with $C$ components on $N$ vertices, let $P$ be the averaging operator on each component. A positive pair in a two-element component is a uniform draw including self pairs. The centered and whitened squared-distance objective can attain zero with $C-1$ dimensions. Every minimizer is constant within each component. The columns must span all mean-zero component indicators. Consequently the centered Gram matrix of any such optimum is $N(P-J)$, where $J$ is the matrix with each entry $1/N$. A component index is an exact finite encoding. All tested graph policies have $C=2{,}048$, so the index fits 11 bits. The high-dimensional spectral embedding is used in the analysis and does not reside in the per-panel message.

This is a finite instance of the setup described in Balestriero and LeCun's [Platonic Representation Hypothesis with JEPAs](https://arxiv.org/abs/2610.39302), section 2.1. Our graphs and their spectrum are explicit. The encoder fits on the full finite vertex set. We do not estimate performance on novel panels, train a neural JEPA or infer the pairing rule from raw multimodal data. The explicit [archived memory](../future_memory/merges.csv) was designed directly for arrivals. It is the equal-budget comparator. The additional withdrawal-only control retains only the named partitions that are viable and uses 1,369 states. It is the smallest storage for the three old rules, and leaves part of the 11-bit capacity unused.

[Population and views](panels.py) · [Fit](fit.py) · [Observed messages](encodings.csv)

## Rechecking a decision

A memory state identifies a set of old panels. Compute the set of possible answers based on that cell and the specified arrival. If it is a singleton, return it. Otherwise search the allowed archive for a comparison whose feasible replies induce subsets with single answers. For binary answers and replies, this is exactly when the comparison separates the two answer classes. Request one such comparison, filter the candidates by the actual reply, then answer. Choose using only the cell and the request. If no comparison guarantees resolution, leave the answer open. For the reported full-archive ceiling, group the candidates by all permissible comparison replies and count panels in groups that still disagree.

The two-report paired record asks one comparison in all 7,872 open fresh cases and all 9,664 open linked cases, even with the restricted archive. The first single-report policy and the archived record need 5,248 and 6,272 rechecks if all comparisons are available. For those memories the restricted archive cannot recover any of those open answers. The other single-report policy also needs 5,248 fresh rechecks and needs 6,656 linked rechecks with the full archive. The withdrawal-only record leaves 16,640 fresh and 16,320 linked answers open before recall. A single unrestricted comparison resolves each of those in the tested domain. Restricting it to withdrawn comparisons leaves them all open. [Scores by axis and archive](scores.csv) · [Witnesses and actual comparison IDs](witnesses.csv)

For paired cells this behavior follows from the shape of a changed weak partition. It changes the fresh decision only if exactly one kept report was flipped and the other was unchanged. For a linked question the anchor must also be on the other axis, where the three needed old identities must be different. Linking on the changed weak axis keeps that axis at fewer than three identities in both alternatives. If a single report was flipped and the kept pair straddles the flip, all withdrawn labels are unchanged, up to names. If two were flipped and exactly one is kept, exactly one other was withdrawn. Two withdrawn comparisons then differ, and either resolves the remaining ambiguity. A reply chosen for its effect on the decision can concern reports absent from the active support.

## How geometry relates to transport

For centered linear CKA on the spectral embeddings, the Frobenius inner product of the centered projectors is the trace of their product. With $C$ equal in both views the score is

$$
\mathrm{CKA}=\frac{\operatorname{tr}(P_A P_B)-1}{C-1}.
$$

With identical cells it is one. If the pairings differ on every paired vertex, the 1,392 singleton cells contribute one each to the uncentered trace. The 1,312 other vertices each have overlap $1/4$, contributing another 328. This yields $1719/2047 \simeq 0.840$. The expected score under uniform permutation of correspondence is $2047/2703 \simeq 0.757$. To see this, average the conjugates of $P_B-J$ by permutations. The result has constant diagonal and constant off-diagonal, annihilates constants, and has trace $C-1$. It therefore equals $(C-1)(I-J)/(N-1)$. This is a mean, not a significance test. The local measure here counts pairs that the two views both merge. It is zero under the differing pairings. This comparison was motivated by the sensitivity of alignment measures to their baseline and scale. [Gröger, Wen and Brbić](https://proceedings.mlr.press/v306/groger26a.html) · [Exact study scores](alignment.csv)

To test a lookup across views, calibrate it on exactly one paired panel per receiving-view message, choosing the lowest local vertex. The donor's message on that panel becomes the proposed decoding key. The other members of two-panel cells give 656 held-out correspondences in each direction. This uses 2,048 matched calibration panels and tests the mapping, with the encoders already fitted. No arrival answer is used to choose the anchor. When the pairing policy agrees, the inferred key is correct on every held-out panel. The decoder then gives exact answer sets, including uncertainty. When two policies rearrange the pairs, the key is wrong on all 656 other members. On the linked questions, using the second single-report view with the first view's decoder gives 2,512 false definite outcomes among 39,360 requests. All original withdrawal decisions survive even this incorrect map because its anchor and recipient share their old answers. [Transfer scores in both directions](transfer.csv) · [False certainty witnesses](transfer_examples.csv)

## The archive tradeoff

Let $U$ count the fresh cases a memory leaves open before querying. Let $B$ count the fresh cases still ambiguous after every restricted archive reply. Both are counts over all worlds and questions. For any deterministic code with at most 2,048 states that preserves the old withdrawal decisions,

$$
U\ge5{,}248, \qquad U+\frac B2\ge7{,}872.
$$

**Pairwise bound.** The original withdrawals ask about every old triple on each named axis. For a viable partition, a pair of reports differs exactly when it belongs to some triple with distinct identities. Thus two panels in the same cell agree on any viable partition and can differ only on weak axes. On one weak axis a difference is a flip of one or two reports, choosing the shorter description up to complement. It changes $r(5-r)$ pair comparisons, which is four or six. The 20 fresh answers are exactly the complements of those 20 equality bits. For distinct panels let $d$ count differing fresh answers and $b$ the subset for which the restricted archive transcript agrees. Then $d\ge4$. If $d=4$, the panels differ at a single report on a single axis. All four differing answers retain that report, so the archive sees the same evidence and $b=4$. Otherwise $d\ge6$. Every pair satisfies $d+b/2\ge6$. The finite check covers all 41,280 pairs in the withdrawal classes.

**From two panels to a whole cell.** In a cell of $s$ panels, let $u$ be the number of questions with both answers. For any one such question at most $s^2/4$ unordered pairs of panels disagree. Thus summing $d$ over pairs gives at most $us^2/4$ and at least $4\binom s2$. The contribution to $U$ is $s u \ge 8(s-1)$.

For one question, partition the cell by the full restricted archive transcript. If $t$ panels share a transcript with both answers, they contribute $t$ cases to $B$ for that question and at most $t^2/4\le st/4$ pairs to the blocked count. Summing over questions in a cell with $B_{\rm cell}$ blocked cases, the sum of $d+b/2$ over all pairs is at most $(s/4)(su+B_{\rm cell}/2)$ and at least $6\binom s2$. Hence $s u+B_{\rm cell}/2\ge12(s-1)$. Summing the cell bounds gives $8(2{,}704-2{,}048)$ and $12(2{,}704-2{,}048)$ respectively.

**Attainment.** Independently flipping two distinct positions gives squares of four panels. Each of the 328 squares admits two paired messages under either the first flip or both flips. A square contributes 16 open and blocked cases with the first pairing, and 24 open and zero blocked cases with both flips. The other panels remain distinct. Switch $q$ squares and the code has

$$
U=5{,}248+8q,\qquad B=5{,}248-16q,\qquad 0\le q\le328.
$$

All these points use 2,048 messages, attain the tradeoff lower bound, and preserve alignment across views using the same choice. At $q=328$ the restricted archive always suffices and one comparison resolves each initially open answer. This is the smallest possible number of worst-case-guaranteed rechecks summed over the fresh cases at this cap when exact answers are required. The bound does not assert optimality for the linked-report family or for streams in which a reply can be reused across questions. [Construction and pair check](tradeoff.py) · [All attained points](tradeoff.csv) · [Output](tradeoff.txt)

## Reproduction

A separate calculation constructs the original and new decisions from literal author and source labels. It reads the saved messages, checks the full population, recreates geometry as sparse averaging tables, and compares recall and transfer results. This shares the same assumptions and authorship as the candidate. [Literal audit](verify.py) · [Audit output](verify.txt)

| Stage | Revision before execution | Outcomes |
|---|---|---|
| Pairing and transfer | [Plan](https://github.com/etblink/relational-intelligence/commit/c2189e45e423ffe0375869eabb8bff4ce7ca0a9f), [rendering and fit](https://github.com/etblink/relational-intelligence/commit/39b0648f77eb811723438960780dcc2a995707d5), [scoring](https://github.com/etblink/relational-intelligence/commit/7568cb7a7710326c157f9dd9dd4c73f07403ef0f) | [Original outputs](https://github.com/etblink/relational-intelligence/commit/a34c2909e79b00bf5c5667b6951eb6e402438ee1) |
| Archive tradeoff | [Follow-up](https://github.com/etblink/relational-intelligence/commit/0e0a8488616e0f29e940ee98d342d7145c0e66ad), [literal checks and sweep](https://github.com/etblink/relational-intelligence/commit/7e71135605d05782bf3718ad3e26609b01eaf5fe) | [Audit and tradeoff](https://github.com/etblink/relational-intelligence/commit/079f35f4ebf342e66d645a44d3c14bc7cc6c668b) |

Run from the repository root with Bash, GNU timeout and standard-library CPython 3.12.16. The replay uses the six Python files and the previously archived pair list. It ran one module at a time under a 256 MiB address-space limit and a 30-second time limit. All ten outputs matched byte for byte.


```bash
set -e
study_dir="$PWD/research/aligned_memory"
scratch_copy=$(mktemp -d)
mkdir -p "$scratch_copy/aligned_memory" "$scratch_copy/future_memory"
cp "$study_dir"/*.py "$scratch_copy/aligned_memory/"
cp "$study_dir/../future_memory/merges.csv" "$scratch_copy/future_memory/"
cd "$scratch_copy/aligned_memory"
for module in study verify tradeoff; do
  (ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c \
    'import importlib, sys; sys.path.insert(0, "."); importlib.import_module(sys.argv[1]).run()' \
    "$module") > "$module.txt"
done
for output in *.csv *.txt; do
  cmp "$output" "$study_dir/$output"
  printf 'matched %s\n' "$output"
done
for original in "$study_dir"/*.csv "$study_dir"/*.txt; do
  test -f "$(basename "$original")"
done
```
