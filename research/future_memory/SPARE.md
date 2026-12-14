# Is the advantage just unused capacity?

**13 December 2026 · after the [first arrival comparison](arrival.csv).** The original record after two teaching answers used only 1,719 of 2,048 states. A comparison with the fully occupied redesigned code could conflate early knowledge with available storage. Now allow both to use all 2,048 states and to plan explicitly for arrival. Keep all questions and scoring from the [arrival test](ARRIVAL.md). No change to the earlier output.

Test whether the earlier two-probe record can be split optimally while preserving the withdrawal guarantee for every compatible rule. On the actual teaching path the two budget-fitting pairs differ only by exchange of axes. The successful three-probe transcripts may still induce the same partition. Test that directly.

A calculation before this extension predicts 5,868 unavoidable open questions with the two-probe constraint. Check the distribution of sizes of the classes that may be split. A candidate proof charges a group of size s at least 10s − 12 open questions and adds corrections for singleton and odd classes. Seek a matching encoding and verify by literal future answer tables. Compare with the four-probe optimum of 5,248. Check how much uncertainty can be concentrated on a single panel. Retain failures and use the [same execution limits](PLAN.md).
