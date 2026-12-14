# Learning what to remember before the question arrives

**13 December 2026 · exploratory L1 study.** A learner worked out which distinctions it could safely forget before it knew every review rule. After lessons on four-report panels, **two more teaching replies were enough to choose an 11-bit memory for each five-report panel even though 32 combinations of rules still fit**. Identifying the rules completely required seven extra replies.

The limit matters. The learner knew what kinds of questions might come later. At recall it received the final rule and the IDs of the surviving reports. The 11 bits had to contain everything it still needed from that particular panel.

## How a question changes memory

Imagine five reports from five different authors. Their sources are either all X, or X, Y, X, X, X.

| | Report 1 | Report 2 | Report 3 | Report 4 | Report 5 |
|---|---|---|---|---|---|
| Author | A | B | C | D | E |
| First possible history | X | X | X | X | X |
| Second possible history | X | Y | X | X | X |

Three reviewers make decisions. In the actual experiment one requires three distinct authors, one requires three distinct sources, and the third needs a common triple meeting both requirements. The learner starts with 675 decisions on 225 four-report examples. It knows that an approval needs a supporting group of at most four reports. It has to infer which groups work.

The four-report decisions leave seven smaller cases open. Consider two questions for the first reviewer.

- Would three different authors citing **one source** suffice?
- Would three different authors citing **two sources** suffice?

Both answers were yes. The other two reviewers must reject either kind of triple because each occurs inside a four-report case they already rejected. Now the two histories have the same consequences under **every possible withdrawal and every remaining rule**. The learner can give them the same memory state.

Then keep reports 1 and 2 and add a report from a new author citing a new source Z. The first history gives X, X, Z. The second gives X, Y, Z. The source reviewer rejects the first and approves the second. A memory that merged the histories must now admit uncertainty.

## What we measured

The learner had to store each panel before seeing the reviewer, the remaining rules or the withdrawals. For 2,704 panels we checked all three reviewers and every choice of one or two withdrawals. With the final rule given at recall, the results were as follows.

| Memory strategy | Bits per panel | Unresolved out of 121,680 |
|---|---:|---:|
| Save all single-withdrawal answers with the actual rules known | 9 | 23,160 |
| Best fixed choice of 11 individual comparison bits | 11 | 44,720 |
| Best fixed comparisons with joint compression | 11 | 9,192 |
| Group matches but forget which criterion is which | 11 | 37,140 |
| Learn which differences can affect a later answer | 11 | **0** |
| Keep both complete, named equality patterns | 12 | 0 |

The compact grouping from the [previous study](../relational_gram/README.md) still resolved every **joint** question. Its losses came from questions about a named criterion. A simple alternative also achieved zero unresolved withdrawals in 11 bits once it was given all the actual rules.

Our first pair of teaching questions failed. It asked different reviewers, leaving 2,069 states for a budget of 2,048. We then optimized the choice of questions across **all 128 possible rule combinations**. A strategy that adapts to each reply needs at most three questions. A fixed list needs four to guarantee a fit. The two-question result above is specific to the replies we got. [How the learner chose](EVIDENCE.md#choosing-questions).

## When knowledge becomes relevant again

We redesigned the memory to prepare for a new independent report as well. Both designs below used all 2,048 states and remained exact for withdrawals. The new test covers 54,080 author or source questions about two old reports joined by the new one.

| Early replies on the actual path | Rules still possible | Unresolved new questions | Most unresolved for any one panel |
|---|---:|---:|---:|
| Two or three with a suitable selection | 32 or 16 | 5,868 | 7 of 20 |
| Four chosen to distinguish the relevant cases | 8 | **5,248** | **4 of 20** |

These are [sharp bounds within the task](EVIDENCE.md#using-the-whole-budget). At the same storage cost, two more answers let the learner protect another 620 decisions. Learning which distinctions no longer matter for withdrawal makes room to retain other distinctions for a future use. A twelfth bit could preserve both named partitions completely.

## Research decision

Keep separate measures for learning a rule, knowing enough to encode evidence and answering a particular question. Store the alternatives that remain relevant across the intended future uses. Record where that guarantee ends.

The learner used a supplied family of rules, exhaustive search and shared decoding tables. Eleven bits measures per-panel information. We did not charge shared tables against it or establish a practical runtime advantage. The arrival designs were made with that challenge in view. This is a synthetic test of information preservation. It provides no authority to delete original evidence.

The next question is whether a learner can **notice that a new situation crosses the limits of its memory and ask for the missing fact**. For example, once Z arrives, checking whether reports 1 and 2 cited the same source settles the example. The harder case is when the learner no longer knows which observation would help.

[Evidence, proofs and reproduction](EVIDENCE.md) · [Initial plan](PLAN.md) · [First withdrawal study](../review_rule/README.md) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

Same-author, provisional research. L1 stays open. HOST-0 remains paused.
