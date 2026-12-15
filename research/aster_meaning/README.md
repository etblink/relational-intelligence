# Two questions before the archive closes

**Exploratory L1 study · [Aster](../archive_revision/README.md) · [Interactive reader](results/Aster-questions.html) · [Evidence](EVIDENCE.md)**

Can a learner discover when two terms do the same job? Aster can now ask for evidence about how two unnamed checks behave. It can establish that they agree on every input in a small domain without identifying either test. It can also do the reverse for a practical decision, settling a proposal while the relationship between the words stays open.

## Try the same case two ways

Download [Aster-questions.html](results/Aster-questions.html) and open it locally. The first two buttons show two strategies with the same reports, the same first question and compatible replies. Use **Try your own replies** to step through one inquiry. No connection or installation is required.

The old count supports **even**. Both weaving reports are positive. We want to know whether **Fold**, which requires independent evidence for even and mirror, has support after an unrelated scan is withdrawn. Each weaving word could test even, mirror, both, or at least one.

1. Ask whether the words give different answers on a reference pattern that is even but lacks mirror symmetry. They agree.
2. Choose what to ask next.

| Second observation | What we learn about the two words | What we learn about Fold |
|---|---|---|
| They also agree on a pattern with mirror symmetry that is not even. | They are equivalent on all four inputs. | Still open. Both could mean even. Both could mean mirror. |
| The first word fails on the even pattern without mirror symmetry. | Both fail there. They might still disagree on the other pattern. | Supported. Both positive reports imply mirror, and the count supplies even independently. |

All four candidate tests fail when both inputs fail and pass when both pass. Those two reference observations are given. Both example paths are compatible with a world in which both words mean mirror. The first path settles six of nine decisions across the three proposed edits. The second settles all nine.

## What the full experiment found

The program tried every two-question strategy for every visible packet of reports. With 81 packets, 512 possible readings per packet and nine decisions per reading, there were **373,248 decision cases**. There were also 82,944 opportunities to tell whether two terms were equivalent or different. A definite gap or conflict counts as a settled status. The remaining cases are explicitly open.

| Choice before any reply | Settled decisions | Resolved relationships |
|---|---:|---:|
| No observation | 80,896 | 0 |
| Best single observation | 174,848 | 5,120 |
| Best two observations chosen up front | 247,040 | 11,008 |
| Adapt the second question, individual tests or origin only | **256,384** | 5,632 |
| Adapt the second question, also allowing comparisons | **256,384** | 10,880 |
| Prioritize learning whether terms agree | 113,152 | **51,840** |

The two strategies tied at 256,384 each solved **5,920 cases the other missed**. Allowing comparisons helped recover relationships at the same overall decision score. The program could still lose a particular answer by choosing that strategy.

When we restored a missing report, the extra relationship knowledge did not guarantee better reuse. Each question menu reached the same best result when we chose among tied plans using the anticipated arrival schedule. [Transfer results and examples](EVIDENCE.md#what-survives-an-arrival)

## What changed in Aster

The earlier program allowed two words to be synonyms but assumed each was a name for a single known check. This version keeps all binary tests consistent with the two reference rows. The choice of input axes and the rule for crediting evidence remain supplied. Forcing the earlier single-check assumption on the new observations gave **14,916 wrong definite decisions**. In another 52,992 decision cases the observations were impossible under that assumption. Keeping these outcomes separate shows why testing a model only for contradictions can miss errors.

I would keep the comparisons available for learning relationships. For a particular research decision, the program should evaluate the consequences of each possible reply. The next open question is whether it can tell when its own list of input checks is incomplete. With an unobserved third input, agreement here need not transfer to another setting.

## Run the study

Use standard-library Python 3.12 in this directory. The [previous prototype](../archive_revision/prototype.py) and its [fixture](../archive_revision/archive.json) reside in the sibling directory.

```sh
python3 demo.py --packet=..++ --policy=relation --replies=00
python3 demo.py --packet=..++ --policy=decision --replies=00
python3 study.py
python3 transfer.py
python3 demo.py --html results/Aster-questions.html
python3 audit.py
```

Omit the replies to see the first question. Supply one bit to see the second. Zero means no and one means yes. Packet slots represent cadence, couplet, selvedge and pleat in that order. Use a dot for missing, plus for a favorable finding and minus for an adverse one.

[Original plan](PLAN.md) · [Follow-up after the observed tie](FOLLOWUP.md) · [Main results](results/summary.txt) · [Transfer results](results/transfer.txt) · [Verification](EVIDENCE.md#verification)

These are exact, synthetic counts under stated rules. This does not establish natural-language understanding or performance on a real archive. The replay shares authorship. No formal qualification or gate change.
