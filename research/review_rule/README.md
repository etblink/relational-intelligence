# What must a system remember when evidence is withdrawn?

**Exploratory result · 12 December 2026 · synthetic data.** In this problem, keeping only the report IDs that could be decisive matched full recomputation on all 1,296 withdrawal questions. Keeping the current approval gave 624 wrong answers. Ordinary inference solved the whole task.

## A worked example

Each reviewer uses one of two standards. One standard requires two authors. The other requires two primary sources. Submit two reports by different authors citing the same source. Under these two possible rules, acceptance identifies the author rule and rejection identifies the source rule.

Now consider a different claim.

| Report | Author | Primary source |
|---|---|---|
| 1 | A | X |
| 2 | A | Y |
| 3 | B | Y |

Both rules approve the claim, so its current approval tells us nothing about which rule applies. Predict what happens if one report is withdrawn.

| What we know about the new review | Remove 1 | Remove 2 | Remove 3 |
|---|---|---|---|
| The same rule applies and the first submission passed | Keeps support | Keeps support | Loses support |
| The same rule applies and the first submission failed | Loses support | Keeps support | Keeps support |
| The new reviewer may use either rule, regardless of the first response | Uncertain | Keeps support | Uncertain |

Report 3 supplies the only second author. Report 1 supplies the only second source. Removing report 2 leaves both distinctions intact. **Even when transfer is unjustified, some predictions are certain.** This separates knowing the review rule from knowing the consequence of a particular correction.

## Results

Each answer must give exactly the possible outcomes. Overconfidence and unnecessary uncertainty both count as errors. The 432 distinct observable contexts each contribute three related questions. These are exhaustive counts within the [planned domain](PLAN.md), with no sampling or claim of statistical independence.

| Method | Wrong with a guaranteed link / 648 | Wrong without a guarantee / 648 | Wrong overall / 1,296 |
|---|---:|---:|---:|
| Retain possible decisive report IDs | 0 | 0 | 0 |
| Enumerate compatible rule pairs from the same evidence | 0 | 0 | 0 |
| Ignore the original reply | 192 | 0 | 192 |
| Always transfer the first rule | 0 | 192 | 192 |
| Always keep approval | 264 | 360 | 624 |
| Always remove support | 480 | 576 | 1,056 |

Across both conditions, 672 answers were definite survival, 240 definite loss and 384 uncertain. The compact method also passed 10,368 checks of relabeling and row order, plus both settings of an independent backup for a downstream conclusion. Restoring the original snapshot always restored approval. Withdrawal alone never supplies evidence of falsehood.

### Why exactly 192?

Four informative question-and-reply pairs identify the first rule. In 24 of 36 tables the unique author and unique source occur in different rows. Each exposes two withdrawals for which the rule matters. That gives 4 × 24 × 2 = 192 distinctions lost by ignoring feedback with a link. Without a link, forcing transfer collapses precisely that many genuine uncertainties. These are disjoint errors.

### A sharp memory bound for this task

With three reports and exactly two values per column, each column has one value appearing once. For each still possible rule, keep the ID of the report with that unique value. Call the resulting set D. After withdrawing report i, loss is possible exactly when i belongs to D. Loss is certain exactly when D is the singleton {i}. This proves sufficiency for the stated query.

Every singleton and every pair of IDs occurs. Different sets disagree on the possibility of loss for an ID in their symmetric difference. A deterministic system that discards the table and transcript and later receives only the withdrawal ID must therefore distinguish **six states**. Three bits suffice in a fixed-length encoding. The Python implementation uses sets, so this is a logical bound, not measured storage. It does not cover a second withdrawal, provenance recovery or changing policies. Preserve original evidence for those purposes.

## Reproduction and limits

Run in this directory using Bash on Linux x86-64 with CPython 3.12.16. The [plan](https://github.com/etblink/relational-intelligence/commit/8d26afbd4d03cd26b66f1ce6a1f1e7af62badd69) and [source](https://github.com/etblink/relational-intelligence/commit/00782761a2c05c58ddfe2cd07c04e1724af51a47) preceded execution.

```bash
(ulimit -v 262144 && timeout 30s python3 -I -S -B study.py) > decisions.csv 2> summary.txt
```

[Python source](study.py) · [Row decisions](decisions.csv) · [Summary](summary.txt). Exit 0 on the first run and a byte-identical repeat. The first probe report is AX. The second report, reply and link flag describe the observation. A target row pairs corresponding letters of the author and source strings. Each three-character answer lists the effects of removing reports 1, 2 and 3 in order. `+` means supported, `-` unsupported and `?` either. The ID column lists D.

The direct reference uses a hand-written response table and checks label coverage. Full replay compares every surviving pair. The compact predictor counts unique labels. The same author designed all three paths and inspected the counts. No independent qualification. The policy family, truthful replies and link guarantee are supplied. A passive observer with the same transcript could do as well. The study shows neither discovery of the rule family nor a special architecture, self-recognition or a general ability to reason.

**When is another question worth asking?** Without a link, 360 of 648 questions already have a definite answer. On the other 288, any number of observations of the first reviewer leaves both target rules possible. If the second reviewer is available and follows a stable rule, one new case with two authors citing one source separates them. This is a deduction under the supplied assumptions. Discovering when a rule actually stays stable remains open.
