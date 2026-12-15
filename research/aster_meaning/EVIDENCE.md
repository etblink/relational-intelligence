# Evidence and limits

[Overview](README.md) · [Initial plan](https://github.com/etblink/relational-intelligence/blob/90d34227756df4afe8216d754d1aefb59ee0e71e/research/aster_meaning/PLAN.md) · [Transfer plan](https://github.com/etblink/relational-intelligence/blob/043fe8c56e2d947c11679bb31f63d2441d9bf05b/research/aster_meaning/FOLLOWUP.md) · [Parent study](https://github.com/etblink/relational-intelligence/tree/aa781321ddf3e7389a19dea4375246f5f0f92ca4/research/archive_revision)

## What can two words mean?

The Aster fixture supplies the same motif, reference names, origins, proposal requirements and three edits as before. Ring needs return and even. Lake needs return and mirror. Fold needs even and mirror. The first two terms belong to music, which uses return and even. The other two belong to weaving, which uses even and mirror.

The reference specimen in each field shows its two checks passing together. We add an observed all-false specimen for each field. Each word passes the first and fails the second. Assume that the two named inputs completely determine its result. On the remaining specimens the program enumerates two free bits, the responses to 10 and 01 in that order. The four possibilities follow without any labels from a dictionary.

| Bits | Test of local inputs A and B | Positive report implies | Adverse report implies |
|---|---|---|---|
| 00 | A and B | A and B pass | Neither failure individually follows |
| 01 | B | B passes | B fails |
| 10 | A | A passes | A fails |
| 11 | A or B or both | Neither success individually follows | A and B fail |

Only the reference responses are calibration facts. The signed reports on the target motif can disagree and are not used to calibrate themselves. A positive report for both checks still has only one origin. The music reports have one source between them, as do the weaving reports. Those two sources may coincide. The old scan and count have separate origins. Each proposed review requires a positive pair from two different origins. An explicit adverse finding on either check gives opposition. The four evidence states are G (gap), S (support alone), O (opposition alone) and C (conflict).

We reuse the [immutable snapshot logic](../archive_revision/prototype.py) on all 81 four-slot packets. After import, either G1 is withdrawn, G1 is replaced by the positive G3, or G2 is withdrawn. Every alternative starts with the same imported history. The order of columns is Ring, Lake and Fold for each of these edits. Neither event nor proposal can affect which questions are actually asked for a given packet and reply history. The policy plans over all nine targets together.

## What observations establish

The [solver](meaning.py) represents a reading by eight freely varying table bits and one shared-origin bit. All 512 possibilities are present for every packet. The order is M1, M2, W1, W2 with 10 before 01 for each, then the origin bit (1 means shared). Each observation reads a cell, compares two words on the same mixed specimen, or reads origin sharing. A pair question returns just one bit, 1 for different. It can cost two physical test evaluations. No efficiency claim in laboratory time follows from counting replies.

A single disagreement proves different behavior. A single agreement cannot establish equivalence. For example, on input 10 both the test of A and the inclusive disjunction pass. They disagree on 01. In each field 256 of the 512 readings agree on 10. Of those, 128 differ on 01. Conditional on the two supplied endpoints and the two-input assumption, agreement on both remaining rows establishes equivalence. Without the assumption, an unmeasured input could change either result. These fractions count constructed tables, not estimated synonym frequencies.

**A bound for learning relationships.** Each pair of distinct questions partitions the readings into four equal groups. This follows because each question is a different nonzero linear form over the nine binary coordinates, including comparisons as exclusive-or. A first comparison reveals a difference on half of the readings. In that branch the remaining reply can settle the other field on at most half of its readings. In the agreement branch only one field can be settled by the next observation, and comparing the same pair on the other specimen always settles it. A first individual or origin check leaves both fields unresolved. A second check can then certify at most one difference on at most half of that branch. Consequently the maximum expected number of resolved relationships in two replies is

$$
\tfrac12(1+\tfrac12)+\tfrac12(1)=\tfrac54.
$$

This is 640 of 1,024 field cases per packet. The comparison strategy attains it. It resolves 10,368 equivalent pairs and 41,472 distinct pairs across the packet census. Individual readings cannot establish equivalence in two replies because they never verify agreement on both mixed rows. They can expose a difference. Deciding both fields for every possible reading requires four comparison bits in the worst case. Along an all-equal path each query imposes at most one linear condition, while the two equivalences require four independent equalities. Comparing both pairs on both rows suffices.

## Comparing inquiry strategies

There are 13 choices for the first reply, 12 allowed questions in its zero branch and 12 in its one branch. We enumerate all 1,872 trees on each packet, including fixed pairs where the second question is identical in both branches. A leaf receives credit for a proposal and edit exactly when the set of compatible statuses is a singleton. Score the leaf in proportion to its number of compatible readings. This counts all 151,632 trees and 373,248 decision cases across the packets. Answering a gap or conflict correctly counts as a decision. The true reading always remains in the set for an exact, in-family response, so a definite answer is sound by construction.

The [main calculation](study.py) optimizes decisions, then known field relationships, except for the relation-first strategy, which reverses the priorities. Even a tie among the best relationship scores is broken in favor of decisions. A final lexicographic tie break uses M1, M2, W1, W2, Mdiff, Wdiff, each in 10 then 01 order, then origin. Policies see the packet and possible responses. They cannot choose a check using the realized reading or edit.

- Allowing the second question to depend on the first reply settled 9,344 more cases than the best packet-specific fixed pair across 33 packets.
- After maximizing decisions, the extra comparison choices resolved 10,880 field cases against 5,632 for individual checks and origin alone. There was no improvement in aggregate decision counts on any packet. Which particular cases were decided changed.
- Prioritizing relationships reduced settled decisions by 143,232 across 79 packets. Restricting to all 16 packets with no missing fields, the decision-first and individual policies both settled 35,072 cases out of 73,728. Relation-first settled 19,840. The effect survives when both terms in each field have evidence to interpret.

[Totals](results/totals.csv) · [Selected trees](results/policies.csv) · [Nondominated score pairs](results/frontier.csv) · [Leaf answers](results/transcripts.csv)

The projection-only control permits repeated terms, as in the expanded first Aster model, but restricts each term to either input. It receives the exact same transcripts as the decision-first policy. It gives 247,356 correct answers, 57,984 unresolved, 14,916 wrong and 52,992 decision cases where the entire restricted family is inconsistent with the transcript. The last group must stop for model repair. Errors in the third group occur even though some restricted interpretation still fits. The control diagnoses an assumption. It is not a re-optimization under that assumption.

## What survives an arrival

[The follow-up](transfer.py) evaluates the original tie case by case. On the original packets the two decision-oriented policies settled 250,464 of the same cases. Each settled another 5,920 the other left open. Both left 110,944 open.

For a concrete exchange, take two adverse weaving reports and no music reports (`..--`). Withdraw the scan and ask about Lake. Consider two worlds with W1 passing at 10, W2 testing mirror alone, and W1 testing either even alone or the inclusive disjunction. The first reply establishes that W1 passes at 10. The individual policy now reads W1 at 01. The larger menu compares W1 and W2 at 01.

- If only W2 passes at 01, a difference proves that at least one adverse finding implies a mirror failure. The individual reading of W1 alone misses this.
- If both pass at 01, a positive W1 response makes its adverse report sufficient for mirror opposition. Agreement alone also allows both to fail at 01, so the comparison leaves the status open.

Both examples have the same actual Lake status, opposition. [Checked witnesses](results/witnesses.csv) identify the readings and transcripts.

Next restore exactly one missing sign, considering both possible signs at every absent slot. This gives 216 directed arrivals and 995,328 future judgments. Keep the questions and replies chosen on the original packet. Score future utility only after choosing.

| Cases settled after one arrival | Count |
|---|---:|
| Both policies | 485,376 |
| Only the policy allowed to use comparisons | 5,888 |
| Only the individual policy | 7,936 |
| Neither | 496,128 |

The individual policy settled 493,312 and the comparison-enabled policy 491,264. This difference is sensitive to the all-missing packet. On that packet the comparison-enabled policy lost 3,072 future answers in aggregate, while on all other incomplete packets together it gained 1,024. A richer menu includes every individual tree. The apparent loss comes from selecting among current ties by glossary knowledge.

If possible missing-note arrivals are anticipated, maximize current decisions first and then arrival decisions, using glossary knowledge third. Each menu reaches 509,312 with identical counts on every starting packet. The improvement over the original comparison-enabled policy is 18,048. This is an optimum under an explicit schedule, with no observed arrival used in selection. It preserves current counts, without a promise to preserve each particular answer. This follow-up was motivated by the main result and reuses the same artificial universe.

[Overlap per transition](results/overlap.csv) · [Optimal reuse under current score ties](results/reuse.csv) · [Transfer summary](results/transfer.txt)

## Verification

Use the [replay commands](README.md#run-the-study). CPython 3.12.16, standard library, no training, randomness, network access or private archive. Each Python invocation ran with a 60 second timeout and 256 MiB address space. This is an exploratory L1 calculation under [minimum sufficient rigor](../L1_ACTIVATION.md#minimum-sufficient-rigor).

[The audit](audit.py) reconstructs each signed implication by literal table cases, enumerates named sources, computes outcomes by combinations of positive findings and uses explicit lists of readings per reply. It checks the full truth table, all selected and nondominated scores, transcripts, aggregate counts, swaps of local word order, transfer choices, four saved witnesses and all 2,268 reader states. The projection subset agrees with the original Aster implementation on all 23,328 revised decisions. The audit and candidate have the same author and share the study specification. This provides a separate computation and no independent scientific qualification.

[Truth data](results/truth.csv) use hexadecimal bitsets, with bit zero at the right for the all-zero reading. Bit index is the nine-bit reading interpreted as an unsigned integer. In [the transcripts](results/transcripts.csv), field codes S, D and ? mean same, different and unresolved, respectively, in music/weaving order. These field codes are separate from the four outcome codes. Tree triples list the first question followed by the second questions on replies zero and one. The [main summary](results/summary.txt) is regenerated from the case data. The offline reader exports all four two-reply policies and their complete response paths.
