# Which report matters after a correction?

**Prospective design · 12 December 2026 · exploratory only.** The owner delegated the change of direction to the Project Lead in response to a request for this bounded study. L1 stays open. Pause VM and HOST-0 work at the [staging record](https://github.com/etblink/relational-intelligence/blob/b3f242ae3aa3d058a58547c0ba107560a5aec77f/research/freeze/host0/STAGING_TRANSFER_INTAKE.md). The existing precheck remains blocked. No change to LAB-0, L2, the RSR implementation hold or qualification requirements.

## Question

Can a small system use a review decision to predict which withdrawal will cost a different claim its support? When must it leave more than one answer open?

The [audit proposal, G03](https://github.com/etblink/relational-intelligence/blob/44486dd5b484ee465c0a17ac699179a22a8bef38/research/reviews/RI_AUDIT_0/REPORT.md) motivated the question. The [research baseline](https://github.com/etblink/relational-intelligence/tree/f2345cab9bf73d3da8bc57a0e703161693b917a3) supplies the distinction between a current decision and its evidence. Here the two rules, reliability of feedback and any connection between reviewers are supplied assumptions. Real review standards and self-recognition are outside the claim.

## One episode

1. Submit two distinct reports. A reviewer accepts either by requiring two different authors or by requiring two different primary sources. Their fixed rule is hidden. Try every combination of same/different authors and same/different sources. Observe one yes/no response. There are six possible public question-and-answer pairs.
2. A fresh claim has three reports. Each column uses both of its two possible labels. Take all 6 × 6 ordered tables, including repeated rows with different report IDs. Either the same rule is guaranteed or the second rule is unconstrained. Both rules approve the uncorrected claim.
3. Before any correction, predict the **set of possible decisions** for removing each report separately. Then withdraw one by ID. Update current support, keep the original approval, and preserve a dependent conclusion if it has separate backup. Check both backup settings. Loss of support leaves truth undecided.

## Test and stopping rule

Predict that retaining the IDs that could uniquely supply a required author or source suffices, and that retaining only approval fails. Compare with full enumeration of compatible rule pairs given exactly the same information. Separately check answers by the probe truth table and direct label coverage after deletion. All paths have one author. No claim of independent review.

Use exact sets on all 432 public contexts × 3 withdrawals. Report errors separately for each method, with and without a guaranteed link. Also ignore feedback, always transfer the rule, keep the old approval, and always discard support. Count where feedback changes the warranted answer. Check all row permutations and label swaps, restoration of the historical answer and both backup cases. No random sampling or held-out performance claim. A wrong answer, missing case or failed control invalidates the corresponding claim. Preserve failures and stop before expanding the domain.

One local CPU, standard-library CPython 3.12.16 on Linux x86-64, isolated imports, 30 seconds and 256 MiB address space per run. Synthetic inputs only. No network calls, third-party packages, models, paid compute, CI or operational changes. Preserve the source, command, row-level decisions and summary. No promotion follows from a match.
