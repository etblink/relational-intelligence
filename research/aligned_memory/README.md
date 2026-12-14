# What two aligned memories can still miss

Two encoders built from separate views of a five-report panel learned identical geometry when given the same training relationships. We tested two ways to choose those relationships, each using **11 bits per panel** and preserving all 121,680 original withdrawal decisions. The choice determined what the encoders could recover when a new report arrived.

| 11-bit memory | Fresh-report decisions open before rechecking | Still open with the restricted archive | Linked-report decisions open before rechecking | Still open with the restricted archive |
|---|---:|---:|---:|---:|
| Prior compact memory | 5,248 | 5,248 | 6,272 | 6,272 |
| One changed report per training pair | 5,248 | 5,248 | 6,272 | 6,272 |
| Two changed reports per training pair | 7,872 | **0** | 9,664 | **0** |

The archive answers only old comparisons between two withdrawn reports. Every initially open decision in the last row was settled by **one** such comparison. With access to all old comparisons, one recheck sufficed for every open decision in all three rows, so the first two memories needed fewer checks. Counts cover 54,080 fresh-report and 162,240 linked-report questions. Each question starts from its original stored message.

## A check on two withdrawn reports can decide the case

Keep reports 1 and 2. The sixth report has a fresh source and shares the author of report 3. The authors of reports 1, 2 and 3 are all different, so the decision turns on whether 1 and 2 have different sources.

| Possible history | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| First sources | X | X | X | X | X |
| Second sources | X | Y | Y | Y | X |

These two histories fit the same memory message under the two-report pairing. The learner considers both, sees that the answers differ, and can ask whether **reports 3 and 5 cited the same source**. A yes rules out support and a no establishes it. The check uses two withdrawn reports. A one-report pairing can instead merge the first history with a history where only report 1 uses a different source. Every comparison among withdrawn reports then agrees, leaving both answers possible.

## Alignment and transfer

The [Balestriero and LeCun preprint](https://arxiv.org/abs/2610.39302) motivated the training-pair comparison. We used a finite spectral fit with the same underlying panels rendered as a token list and a typed match table. The two views reached exact alignment under either common pairing policy. They compressed different distinctions. With different pairings, centered kernel similarity still reached **0.840**, while the two views had no merged pair in common. A bridge calibrated on one paired example per memory state then gave **2,512 wrong definite answers out of 39,360 linked questions** in one transfer direction. Identical pairings gave zero wrong definite answers in that test.

## What to carry forward

Choose the memory together with the observations that will remain available. For the fresh-report test, **7,872 initial rechecks is the minimum at 11 bits if every decision must be recoverable through the restricted archive**. We proved the tradeoff and constructed 329 examples on the bound. With the full archive, the prior compact memory already attains the lower count of 5,248. The alignment score helps diagnose compatibility between views. The archive access determines which memory to use.

Both views were lossless before compression. The simulator supplied their training pairs, and the encoders were fitted on the complete finite population. The transfer split withheld panel correspondences from calibration. The memory budget counts the per-panel message with a shared dictionary. This is exploratory L1 evidence from calculations and a separate same-author replay.

[Evidence and reproduction](EVIDENCE.md) · [Original plan](PLAN.md) · [Tradeoff plan](TRADEOFF.md) · [Previous memory study](../future_memory/README.md)
