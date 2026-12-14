# The Aster archive

**14 December 2026 · exploratory L1 prototype.** Can a program tell when new evidence warrants revisiting an old rejection? Three collections describe one invented pattern. The program has time to check a single fact before the supplementary catalogue closes. Then an earlier finding changes.

In 468 cases a previously opposed proposal ended up with support alone. The program recognized **372** and left **96** open. A simpler rule with the same reply recognized **280**. These are repeated test conditions on two initially opposed proposals. The result depends on how the archive uses words. When we let two words name the same check, a confident error became possible.

[Design](PLAN.md) · [Evidence and limits](EVIDENCE.md) · [Follow-up](FOLLOWUP.md) · [Results](results/summary.txt) · [Code](prototype.py)

## Try a correction

Download [Aster.html](results/Aster.html) and open it in a browser to explore the cases offline. To use the terminal or rebuild the reader from this directory, run either command with standard-library Python 3.12.

```sh
python3 demo.py --packet=+..- --synonyms --proofs
python3 demo.py --html Aster.html
```

The first prints both possible replies with the surviving evidence. The second writes a self-contained interactive file. Open it locally. Each setting selects calculations made by Python. No network access or external data is needed.

In the first example, an old scan opposed **return** and a separate count supported **even**. The Ring proposal requires both, so the archive records a rejection. Music later reports a positive *cadence* check. Weaving reports an adverse *pleat* check. The other two records are missing.

The program chooses to ask what *pleat* means. Then a correction reverses the old scan. The scan and count now support Ring together. The reply determines whether opposition remains.

| Meaning of pleat | Decision on Ring after the correction | Reason |
|---|---|---|
| Mirror | Support alone | The adverse report concerns a different requirement. |
| Even | Conflict | The adverse report challenges one of Ring's two requirements. |

The program can answer without translating *cadence*. Change the reply, withdraw the scan instead of reversing it, or try the two other examples. One reveals a false conclusion caused by assuming two terms must differ. The other makes the origin of the evidence decisive.

## What the prototype does

1. Read typed notes, their source collections, the earlier dispositions and two shared reference specimens. Keep analogies, copies, failed methods and out-of-scope observations separate from admissible evidence.
2. Construct every glossary consistent with the reference observations and the stated vocabulary assumption. Consider both shared and distinct origins for the music and weaving surveys.
3. For each proposal, retain the actual pairs of records supplying support and the individual records supplying opposition. Report every possible status if the interpretations disagree.
4. Compare the possible checks before observing a reply or an edit. Save one reply for the entire collection. Re-evaluate each alternative edit with that same reply and preserve the original judgment.

The task combines [revision](../review_rule/README.md), [source dependence](../source_inquiry/README.md), [memory under future requests](../future_memory/README.md) and [incomplete views](../calibrated_views/README.md). It is a finite symbolic construction. The input schema, shared motif identity, admissibility rule, possible edits and calibration data are supplied. Language understanding, discovery on an unfamiliar archive and any advantage in real research remain open.

## Findings across the three edits

| Method | Correct definite answers | Open | Wrong definite answers |
|---|---:|---:|---:|
| No check | 3,032 | 2,800 | 0 |
| Always check the first weaving term, the best fixed choice | 4,376 | 1,456 | 0 |
| Local rule requiring common evidence, same reply as planning ahead | 4,472 | 1,360 | 0 |
| Choose for today's questions | 4,920 | 912 | 0 |
| Choose for possible edits | **5,016** | **816** | **0** |
| Keep earlier answers after the edit | 3,664 | 864 | 1,304 |

All rows use the original eight interpretations. **The timing result is a tradeoff.** Choosing for possible edits cost 32 present answers and gained 96 across three alternative futures. With one uniformly selected edit, the expected gain is 32. The total ties when today and one future count equally. Only four of the 81 report combinations changed the chosen question.

The larger risk was assuming that different words must denote different checks. The restricted model made **2,414 wrong definite calls in 17,496 cases** outside that assumption. Asking about the surviving term directly reduced this to 1,654. Allowing synonyms and asking directly settled 11,448 correctly, left 6,048 open and made no wrong definite call in that expanded test. [Why the assumption matters](EVIDENCE.md#when-two-words-can-name-one-check)

## Reproduce

```sh
python3 study.py
python3 followup.py
python3 audit.py
```

The first two commands regenerate the [case files](results). The third reconstructs the judgments and retrieval choices from literal assignments. [Methods and checks](EVIDENCE.md#replay-and-checks) explain the separate same-author verification. The interactive file is optional.

**Next question.** Can an additional observation tell the program when two words really are distinct, at a lower cost than treating every glossary as potentially incomplete? The prototype has no general test for that yet. This study uses no private conversations or real archive records. It leaves the [active gate](https://github.com/etblink/relational-intelligence/issues/28) unchanged.
