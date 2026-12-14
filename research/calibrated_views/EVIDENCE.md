# Evidence and arguments

**December 2026 · exploratory L1.** [Overview](README.md) · [Original plan](PLAN.md) · [Previous revision](https://github.com/etblink/relational-intelligence/tree/044d37e622c055664cd1fb44f00b9ad7027d0a61/research/aligned_memory) · [Scope](../L1_ACTIVATION.md#minimum-sufficient-rigor)

## Observations and correspondence

Each old panel has five labelled reports. Their authors and sources separately form equivalence partitions. The 52 partitions give 2,704 ordered pairs. The reference report 1 is shared across the views. A view records four exact equality comparisons to it on each axis. In addition, view A observes local pair 23 on both axes, and view B observes local pairs 23 and 45 on both axes. View A names the canonical reports and criteria. View B's four remaining report positions can be permuted, and its two criteria can be exchanged. One such permutation and axis order is fixed across panels. The decoder begins with all 48 choices.

View A admits 400 distinct observations and view B admits 625. To derive the counts on one axis, a known chord between two leaves interacts with the two spokes to those leaves. Two positive spokes force a positive chord. One positive spoke forces a negative chord. Two negative spokes leave the chord open. This gives five possibilities on those three observations. In view A two free spokes remain, giving $20$ one-axis observations. In view B the two pairs of leaves are disjoint, giving $25$. Squaring for independently chosen axes gives the counts above. A dense index can represent each view in 9 or 10 bits respectively. Reading both indices would use 19 bits. The earlier 11-bit study concerned a different retention contract.

The trial with overlapping supplementary comparisons uses local-to-canonical images 1, 3, 2, 5, 4. The trial with complementary comparisons uses 1, 4, 2, 5, 3. Both exchange the criteria. In the first geometry the extra view A pair appears in view B. In the second geometry view A contributes a comparison missing in view B. All 48 maps are evaluated in the calibration census. The arrival counts are from the two declared trial maps. They are separate exhaustive comparisons. [View construction](views.py) · [Candidate count distributions](maps.csv)

## Matching one panel or two

Each calibration example comprises observations from both instruments on the same underlying panel. The chosen first panel uses author labels 00011 and source labels 00101. The four leaves have four different two-bit patterns of matching report 1. When only the shared comparisons are read, each assumed axis order fixes exactly one permutation of the leaves. Thus two maps remain. The second calibration panel uses 01111 and 00000. All leaves differ from report 1 on the first axis and match it on the second. The two possible maps give different responses to this panel, so one additional match identifies the map.

**No single panel suffices when the calibration reads only the spokes.** If a colour occurs on more than one leaf, exchanging two such leaves gives a second map with the same observations. If all four colours are distinct, exchanging the axes and also exchanging the two leaves with opposite off-diagonal colours preserves the spoke record. These alternatives match any true map after composition. We check this on all $48\cdot2{,}704=129{,}792$ panel and map combinations. [Chosen panels](anchors.csv) · [Full census](calibration.csv)

When calibration can also use the chord observations, a single match identified the map in 1,536 combinations. All have complementary supplementary comparisons. For a deliberately designed single panel, the best choice under the declared tie break is 00100 on authors and 01102 on sources. It uniquely identifies 16 of the 48 maps, all in the complementary class, and leaves at most two for every map. In the overlap class the best single panel narrows the set to at most two but none identifies the map outright. The planned balanced panel leaves two even when its chord observations are read. These best-case counts exhaust every single-panel design and compare full partial records. The learner receives the two partial records from a designed panel under this ordering. The map filter uses only the two partial records. [Design sweep](design.csv) · [Output](followup.txt)

## Answering with the viable maps

For each map, transform the right-hand observations into canonical labels. Keep all old panels that satisfy both records. The map must also have been consistent with each calibration example. Form the union of the possible panel sets over those maps. A definite answer requires unanimity about the arrival outcome. A contradiction would produce no candidate states. After the supplied calibration and current observations every actual panel and its map remained admissible. The held-out calculation excludes the two calibration panels from the scoring population, while permitting them as hypotheses if they fit the observations.

For each test panel keep two old reports. A fresh arrival has an unseen author and source. Ask one named reviewer whether the three identities on that axis are distinct. A linked arrival shares an identity on one specified axis with one withdrawn report and is fresh on the other. Ask for a triple with three distinct authors and three distinct sources. The archive answers only old named comparisons between two withdrawn reports. The question is part of the decoding input, with the true old identities available to the reference only.

| Trial geometry | Both views, no match | Both views, one match | Both views, two matches | Definite after one match with two live maps |
|---|---:|---:|---:|---:|
| Overlap | 78,332 open | 70,090 open | 67,381 open | 11,834 |
| Complementary | 67,824 open | 42,966 open | 40,119 open | 5,484 |

Each geometry has 216,160 decision cases. In the overlap trial, the right view with two matches already contains the left observations. The joint score equals the right-only score. In the complementary trial, combining the views with two matches reduces open answers by 27,262 relative to right alone. Without matched anchors the current paired observations still constrain the correspondence. With one anchor there are two live maps for 353 of the held-out overlap panels and 153 complementary panels. Every confident answer carries the available correspondence uncertainty forward to the decision. [Per review family and view](scores.csv) · [Map counts](maps.csv)

A competing control picks the first still possible map and gives a definite answer if its panel set agrees. In the complementary trial this gives 100 wrong definite answers on fresh requests and 460 on linked requests. The overlap map happens to win the chosen tie order, giving zero wrong definite answers there. The control documents a failure of selecting a map without evidence. Its error count depends on that arbitrary ordering. [Guess control](guess.csv) · [Rival histories](witnesses.csv)

## Which question buys an answer?

After one calibration example, fix the current observations and decision. Let $C_m$ be its candidate panel set under map $m$. An allowed archived comparison settles the answer if the resulting outcome is constant in each nonempty reply group within the union of the $C_m$. The additional calibration example guarantees resolution when the answer is constant in each $C_m$. The constants can differ between maps. Score both guarantees over all feasible replies. A guarantee may fail even when it happens to work under the true map.

| Geometry | Open after one match | Fact alone guarantees | Match alone guarantees | Both needed | Still open after knowing the map and reading all retired comparisons |
|---|---:|---:|---:|---:|---:|
| Overlap | 70,090 | 5,460 | 168 | 636 | 55,177 |
| Complementary | 42,966 | 2,208 | 28 | 242 | 36,619 |

The first two action columns have no overlap in these trials. The both-needed count allows one additional calibration and one archived comparison. The final column counts realized test-world and decision combinations still open given the correct map and their entire restricted archive transcript. It measures an identifiability limit for those observations. Some cases outside it need more than the one guaranteed fact or can only be resolved for particular replies. The match is a panel-level calibration that could be shared by many decisions. These are capability counts per request, with no assumption that a new match is paid for on each question. The factual checks and the panel match have separate costs.

The [witnesses](witnesses.csv) preserve at least one example per observed category and question family. For instance, with a fresh independent author and reports 4 and 5 kept, opposite author decisions can be consistent with identical retired comparisons until the map is fixed. For a factual obstruction after the map is fixed, take the complementary fresh-source example 00000/00011 versus 00000/00012 and keep 4 and 5. The views and the whole archive agree, while authors are irrelevant and the two histories disagree about whether the sources of 4 and 5 differ. [Question guarantees](policy.csv)

## Does the order matter?

For a given ambiguous target let $F_m$ be the old comparisons that suffice within $C_m$. If the target is already settled in a branch, every comparison suffices there. With available archive comparisons $A$, calibration first succeeds exactly when $F_m\cap A$ is nonempty for each branch. Asking a factual question first succeeds when $A\cap\bigcap_m F_m$ is nonempty. The former can choose a different comparison after each possible match. The latter must make one choice common to all.

The retired-only archive gave equal results for the two orders in both trials. With access to all old comparisons, calibration first gives a strict improvement on 80 linked-report cases in the overlap trial and 44 in the complementary trial. The order analysis counts contexts with two live maps. Single-map contexts have no order dependence. For fresh-report queries the full archive includes the actual old pair whose equality is the target, so comprehensive availability gives no order advantage there.

We also tested every fixed archive that provides exactly two of the 20 comparison facts. When the two live maps each have a sufficient comparison unavailable as a sufficient check in the other map, a pair of these facts produces an order advantage. A fixed pair applies across all cases and is selected here by exhaustive comparison. In the complementary linked test, providing author comparisons 35 and 45 gives 24 extra guaranteed answers when calibration comes first. One witness keeps reports 1 and 3 and links the new report's author to report 4. Under one map equality on author pair 35 decides the case. Under the other map pair 45 decides it. In either branch we preserve two panels that give the same reply to the other comparison and require opposite decisions. [Summary](order_summary.csv) · [All fixed pairs](order.csv) · [Witnesses](order_witnesses.csv)

## Replay and scope

The main program filters bitsets of worlds indexed by local view records. The [literal audit](audit.py) generates all actual identity partitions independently, checks the outcome by comparing the identities of active reports and calculates sufficient rechecks from pairs of witnesses with opposing answers. It verifies the calibration census, the optimum single-panel design, the safe decision counts, the unsafe control and each fixed archive. The two calculations share the same author and finite assumptions.

| Stage | Plan and source revision | Outcomes |
|---|---|---|
| Calibration and recall | [Plan](https://github.com/etblink/relational-intelligence/commit/aacecb46e4b6bfb49c323e621c0bd8f478d00690), [views and inference](https://github.com/etblink/relational-intelligence/commit/ec97faa5224ee19c09f579dd7d30272e3468c530), [scores](https://github.com/etblink/relational-intelligence/commit/a6d417a8b8b236522bb1cc88645fba9ede197e54), [import correction](https://github.com/etblink/relational-intelligence/commit/5f22bf7e035f39559455bd6a08da25c78767003e) | [First replay](https://github.com/etblink/relational-intelligence/commit/0641ed746675afdcacd11d5e5930b141df5ba8cf) |
| Single-panel design and question order | [Follow-up plan](https://github.com/etblink/relational-intelligence/commit/f7b7ff0bff953317eb5b1ae14eb6d5b42ee9bda6), [source](https://github.com/etblink/relational-intelligence/commit/997596339d64364a44771183640d0090b05e28f0) | [Follow-up replay](https://github.com/etblink/relational-intelligence/commit/9dc48fafb29fd0869d35a3abc2146b4f04058bc9) |
| Literal check | [Audit source](https://github.com/etblink/relational-intelligence/commit/7ce1112a189c14810922f9e2f2dc04739df8416e) | [Audit replay](https://github.com/etblink/relational-intelligence/commit/9b311fcfbf1032c7fb6d433b6d4460d67adc6b0e) |

The first local command stopped before the calculation because the pinned panel generator had yet to be copied into the scratch workspace. The replay below includes it and the existing arrival definitions. Run from the repository root with Bash, GNU timeout and standard-library CPython 3.12.16. Each invocation has a 30-second and 256 MiB address-space limit. All fourteen outputs matched byte for byte on a fresh source-only replay.


```bash
set -e
study_dir="$PWD/research/calibrated_views"
scratch_copy=$(mktemp -d)
mkdir -p "$scratch_copy/calibrated_views" "$scratch_copy/aligned_memory"
cp "$study_dir"/*.py "$scratch_copy/calibrated_views/"
cp "$study_dir/../aligned_memory/panels.py" "$study_dir/../aligned_memory/questions.py" "$scratch_copy/aligned_memory/"
cd "$scratch_copy/calibrated_views"
for module in study followup audit; do
  (ulimit -v 262144 && timeout 30s python3 -I -S -B -u -c \
    'import importlib,sys; sys.path[:0]=[".","../aligned_memory"]; importlib.import_module(sys.argv[1]).run()' \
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
