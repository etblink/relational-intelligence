# Evidence for revision in the Aster archive

[Overview](README.md) · [Original plan](https://github.com/etblink/relational-intelligence/blob/2406993aefd3a300847ccad140cd59767ae7b9c8/research/archive_revision/PLAN.md) · [Follow-up design](https://github.com/etblink/relational-intelligence/blob/49c1ed9c1f916592880c7e1dc0dae9cb41e44305/research/archive_revision/FOLLOWUP.md) · [Starting study](https://github.com/etblink/relational-intelligence/tree/fbe13d44166b374044fb588cd746a7f4869d8144/research/calibrated_views)

## What is supplied

The [fixture](archive.json) concerns review of three proposals for the same fictional motif. Aster is the explicit join key. Ring requires return and even, Lake requires return and mirror, Fold requires even and mirror. Two positive findings on the required checks from distinct origins supply support. An adverse report on either check supplies opposition. Distinct origins are a policy condition here. Statistical independence cannot be inferred from a source label.

The scan G1 initially opposes return and the count G2 supports even. Historical note H1 records rejections of Ring and Lake. The program reconstructs the old judgments from G1 and G2. H1 cannot become a new adverse finding. H2 is an analogy, H3 reports a failed measurement, H4 concerns another specimen, and D1 and D2 are copies. The program keeps their metadata outside the admissible evidence. It does not infer these types from prose.

Each of four slots can be missing (`.`), favorable (`+`) or adverse (`-`). Read the slots as M1 cadence, M2 couplet, W1 selvedge and W2 pleat. A slot's sign is a reported claim. Reports may disagree, so their signs cannot determine the vocabulary. Within each field the reports have one common origin. A missing finding supplies neither evidence bit. Music and weaving may share an origin. Neither shares with geometry. The scan and count have distinct origins.

The two exact reference cards constrain translation. On K1, the two music words have the same incidence as return and even. On K2, the two weaving terms have the same incidence as even and mirror. Each word must take one matching role. With distinct roles within each field there are two orders per field and two origin relations, giving eight readings. With repetitions allowed there are four choices per field and two origin relations, giving 32. Unavailable reports leave their vocabulary entries on the reference cards.

## Evidence and inquiry

For each admissible reading, [the program](prototype.py) collects positive pairs and adverse singletons. Its four statuses are a gap G, support alone S, opposition alone O and conflict C. A definite gap says the available archive contains no witness of either kind under that reading. An unresolved set such as GS means even the state of the documented evidence is uncertain.

For each possible check, partition readings by reply. Within each reply group and proposal, take the union of possible statuses. A singleton settles that case for every reading in the group. This is exact by enumeration under the supplied family. Zero false definite answers are expected if the actual interpretation belongs to that family and the computation is correct. An inconsistent family would require a separate diagnosis.

The old snapshot is kept. At import, choose one check from the first music term, the first weaving term and shared ancestry. Catalogue access then ends. U1 withdraws the scan. U2 replaces it with a favorable scan G3. U3 withdraws the count. Each alternative acts on the imported snapshot alone.

For each packet there are 24 present decisions and 72 possible revised decisions. Each policy sees all three possible edit types in advance. It sees neither the actual reading, reply nor realized edit at selection time. Score a check by summing the sizes of reply groups with singleton answers across the three proposals for each time of interest. Choose the highest score at the preferred time, breaking ties by the other score, then music, weaving and origin. The direct follow-up switches the word within the selected field, without inspecting hidden readings. If every check ties, the policy still chooses one. The score measures coverage under a budget, not minimum questions asked.

## The price of asking ahead

Across 81 packets, 36 tie on the best present score. Exactly four yield a strict tradeoff, all permutations within the fields of one positive music finding and one adverse weaving finding. See [every question choice](results/questions.csv).

For `+..-`, these counts follow directly from the positive M1 and adverse W2.

| First check | Now | U1 withdraw scan | U2 reverse scan | U3 withdraw count | Future sum |
|---|---:|---:|---:|---:|---:|
| Music | 24 | 8 | 8 | 24 | 40 |
| Weaving | 16 | 16 | 24 | 24 | 64 |
| Origin | 16 | 8 | 8 | 24 | 40 |

Today Ring already faces opposition. Whether it also has support depends on M1. If the scan is reversed, the scan and count together supply support. W2 now determines whether Ring still faces opposition. When the scan is withdrawn, Lake depends on whether W2 means mirror. Following withdrawal of the count, each proposal has opposition and lacks support regardless of the check. Under the original distinctness assumption asking about W1 tells us W2 by elimination.

Across the four packets the future policy loses 32 current answers. Its revision gains are 32, 64 and 0 in the three branches. The loss and average gain cancel with equal weight on today and one uniformly selected revision. A different anticipated edit mix could favor a different policy. Counts include repeated readings of the same visible record and alternative futures. There is no statistical sample of real archives.

## When the decision outlives a particular proof

The [local rule](prototype.py) reasons directly about the possible meanings of individual records. For each evidence bit it requires a named witness valid under every reading, or rules out each candidate witness. Otherwise it abstains. Pairs from the same field can never meet the origin requirement. This lets the rule check each possible cross-field pair locally. It receives the same archive reply as the future policy.

For `..++` after withdrawing G1, Fold needs even and mirror. G2 supplies even. One of W1 and W2 must supply mirror under distinctness, yet neither alone is guaranteed to supply it. Agreement of complete readings settles Fold without a common positive pair. In the entire revision census the program settles 544 additional statuses over the fixed rule, comprising 192 support, 176 conflict and 176 opposition. This tests a particular simplification. Other symbolic methods could exploit the same constraint.

The [case totals](results/totals.csv) include 1,728 true status changes from the imported snapshot. The future policy resolves 1,360 of those changes and leaves 368 open. Keeping earlier answers gives 1,304 wrong and 424 open on those same changes. The earlier answer may have been correct at the time.

A descriptive count after the main run asks when the **original** opposition to Ring or Lake becomes support alone. It includes changes via an intervening conflict. It is a different comparison from counting changes since import.

| Original proposal | Edit | Support alone in full record | Recovered by future policy |
|---|---|---:|---:|
| Ring | U1 | 96 | 64 |
| Ring | U2 | 192 | 192 |
| Lake | U1 | 36 | 4 |
| Lake | U2 | 144 | 112 |

No U3 case qualifies. Across the 468 conditions the local rule recovers 280, no check recovers 192, present-first recovers 356 and future-first recovers 372. The 4 of 36 result for Lake illustrates the remaining difficulty when a withdrawal removes the known scan and no replacement supplies a positive result. These counts describe two old proposals, not hundreds of discoveries.

## When two words can name one check

For the same `..++` example, both weaving terms could instead mean even. Then Fold has no mirror evidence. An additional reading with identical visible notes changes the status from support to gap. No deterministic rule using only these observations can guarantee support in the enlarged family.

The stress test holds the nominal question policy fixed. Score the 24 extra readings per packet separately. None of these allows a distinct pair of translations in both fields. The following results total 17,496 revision conditions per row.

| Permitted meanings | Question within the chosen field | Correct | Open | Wrong |
|---|---|---:|---:|---:|
| Distinct | First word | 12,634 | 2,448 | 2,414 |
| Distinct | Surviving word if only second present | 13,394 | 2,448 | 1,654 |
| Repetition allowed | First word | 10,272 | 7,224 | 0 |
| Repetition allowed | Surviving word if only second present | 11,448 | 6,048 | 0 |

[The follow-up](FOLLOWUP.md) was designed after seeing the failure. It changed the question in 19 packets. Of the original 2,414 errors, 704 became correct and 56 became open. Separately, 160 open cases became correct and 104 correct cases became open. There were no new errors. Under distinct meanings, either word determines the other, and every ordinary answer is unchanged. When repetitions are admitted, direct inquiry also raises coverage on the original eight readings from 3,424 to 3,816 out of 5,832. The price of permitting more interpretations remains substantial. This is a diagnostic on the same family, without a fresh generalization test.

## Text retrieval

[Search](search.py) ranks the same active findings for both methods. Each request gets at most two documents. A hit requires a complete supporting pair or an adverse record as requested. Score only requests having the requested evidence in the actual reading. Conflict may yield one request of each kind, a gap yields neither. BM25 uses lowercase alphabetic tokens, k1 of 1.2, b of 0.75 and positive log IDF with a half-count correction. The query names Aster, the two required checks and the requested sign. Each finding exposes its sign in words. Ties favor earlier record IDs. The structured selector chooses the two records that cover the largest number of compatible readings, breaking ties by ID. It gets typed terms, source relations and the known policy. The no-reply version isolates the value of structure from an extra answer.

| Complete evidence requested | Available | BM25 | BM25 tie range | Structured without reply | Structured with reply |
|---|---:|---:|---:|---:|---:|
| Support | 1,656 | 928 | 792–1,584 | 1,468 | 1,476 |
| Opposition | 4,296 | 3,368 | 2,992–4,032 | 4,296 | 4,296 |

The endpoints allow a different tie choice for each actual reading. The upper endpoint uses information unavailable to an ordinary searcher. The positive ranking depends heavily on how short tied texts are ordered. Most of the observed retrieval gain over the specified lexical ranking was available before any reply. Retrieval does not measure judgment accuracy. These results do not imply superiority over general search on natural documents.

## Replay and checks

Run the [three Python commands](README.md#reproduce) from the study directory. Observed on CPython 3.12.16 with a 256 MiB address space limit and 60 second timeout per invocation. Each completed in under two seconds in the working environment. Standard library only, no randomness. The study writes the main outputs. Run the follow-up before the audit.

[The reference](audit.py) builds a separate literal role and origin table, evaluates record combinations, reconstructs the policy scores, checks reply-conditioned answers, tests all pair selections and recalculates the ranking using the common text length. It reads fixed case outputs for comparison. The final invariance pass imports the prototype and compares the complete witnesses after renaming the local terms, reversing input batches, adding dependent copies and changing irrelevant material. Earlier records remain unchanged. The methods share authorship, task assumptions and the synthetic fixture. This is a same-author cross-check, with no independent qualification.

**Failure retained.** The first separate audit stopped on `...+`, U1, Fold. The restricted answer to the second weaving word was serialized as S then G, in first-encounter order, while the expanded output used G then S. The auditor expected even before mirror. Explicit common reply ordering corrected 74 two-entry fields in the direct report. Every changed field was reversed, with no other case or count change. Rerunning the audit verified 81 choices, 972 decision rows, 729 follow-up rows, 1,458 retrieval rows and all witness checks. The original census was unchanged when the fixed-witness calculation was replaced by its local implementation.

The optional [reader template](reader.html) takes the precomputed Python outcomes from [the exporter](demo.py). A separate JavaScript unit check compared 5,346 displayed groups to the case tables. A first attempt to run that optional check inside the Python address-space bound stopped during JavaScript engine startup. It ran with a separate heap limit of 128 MiB. That display test was outside the scientific evaluation. Browser rendering was not measured.

## Reading the raw files

- [Readings](results/readings.csv) orders the truth vectors. The first four letters label M1, M2, W1 and W2. The final digit is 1 for shared survey origin and 0 for separate origins.
- [Questions](results/questions.csv) gives present/future counts for each check. [Decisions](results/decisions.csv) stores truth for eight original and 24 extra readings, sets with no check and with each reply, and the fixed, stale and expanded controls. Vertical bars separate replies in return/even, even/mirror or separate/shared order. A question mark in the fixed rule denotes abstention.
- [Retrieval](results/retrieval.csv) records selected IDs and eight-bit witness coverage vectors. [Direct follow-up](results/direct.csv) uses the same reply order, including second-word checks. Its two search columns use 1 for a hit under all text ties, 0 for none and ? for a tie-dependent hit.
- [Main summary](results/summary.txt) and [follow-up summary](results/followup.txt) give the totals. The program consumes no files from any other study.
