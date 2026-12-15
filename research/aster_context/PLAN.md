# Can Aster justify a missing distinction and use it?

Exploratory L1 · [Issue #28](https://github.com/etblink/relational-intelligence/issues/28) · [Scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Previous test](https://github.com/etblink/relational-intelligence/tree/161404bc801c7ee318df07018051ec58384b6cab/research/aster_meaning)

**Smallest question.** If one recorded reply could be wrong, what is the least evidence that one table of meanings cannot explain the observations? Then test whether that evidence suffices to recover a single withheld decision in a fresh context.

## One decision, no new tests

Reuse the weaving terms, endpoint results and three geometry edits from the earlier Aster work. Score only Fold with packet `...+` after withdrawing the scan. The count supplies even. A positive pleat report supplies mirror precisely when pleat fails on the even-only specimen. Call that test Q. Q = 0 means support, Q = 1 a gap. We never ask Q of the target. We know the reference endpoints 00 and 11 in every context. The only other replies available are X (selvedge at 10), Y (selvedge at 01) and Z (pleat at 01). A profile is a four-bit QXYZ string. All 16 strings are permitted.

The observations come from anonymous contexts. Each context uses one profile for both terms. At most one observed mixed-specimen bit across the entire history and target may be wrong. No error is required. Shared endpoints, packet, source labels and the geometry edit are fixed. Count each binary cell once. Repetition of a missing or unobserved cell supplies no evidence.

## Rival explanations

- One profile with at most one bad cell. Seek a smallest refutation, show why fewer cells cannot suffice, and check a one-profile control.
- At most two profiles with the same error budget. Infer possible Q values over **all** compatible profiles and assignments, including unbalanced populations and the possibility that a profile first occurs at the target. Reject an empty fit. A detected need for a distinction is a lower bound. The two-profile cap is a separate assumption.
- Challenge that cap. Can a third profile reverse the conclusion on an identical transcript? Check whether dropping the requirement that both words share a context assignment can also matter. The task concerns sufficiency of this representation for one decision. It cannot identify the cause of disagreement.

## Controlled census

For evaluation only, use all unordered pairs of distinct profiles. Each appears three times in the six historical contexts, in all 20 placements. The target uses either one. Read four historical bits per context and three target bits. Try no error and every single flip. Stratify by whether Q differs and the number of companion bits X, Y, Z that differ. Predict that an old table can be ruled out before the target is decidable. When Q differs, test whether all three companion contrasts are necessary and sufficient for guaranteed transfer. Preserve an indistinguishable pair for every failing distance. Use constant histories with all possible flips as the false-alarm control.

## What must be read before the target arrives?

Restrict this acquisition comparison to the predicted transferable class with opposite Q and all three companion bits different. Keep all six historical Q records and the three target probes. Only the number of historical companion cells varies. Freeze the historical selection before seeing any target bits. Compare the full 18 cells, a schedule fixed without readings and one selected using the six recorded Q values. Use the same broad two-profile decoder. The evaluator also flips cells a schedule does not read, so these denominators include repeated visible transcripts.

- Fixed schedule omits X on histories 1 and 2, Y on 3 and 4, Z on 5 and 6. Predict a minimum of 12 historical companion cells for a fixed schedule.
- If the Q replies split three and three, assign X, Y and Z once each in each reply group in context order. For a four and two split, read X on the first two majority and first minority contexts, Y on the remaining two majority and last minority contexts. Predict a minimum worst case of six cells if Q can guide acquisition. Outside those reply counts, report the schedule as outside this design. Test necessity against any selection made before the target, even one allowed to inspect prior acquired cells.
- The lower bounds concern sufficient evidence under the decoder's assumptions. The decoder does not get the generator's multiplicities, complementarity or hidden labels. If any condition is necessary, document it.

## Checks and limits

Require no false detection on constant controls, no exclusion of a true target in its own family, and no wrong definite prediction. Verify with a separate literal calculation, reconcile counts and replay witnesses. Confirm the Q-to-Fold bridge against the previous study. A single counterexample defeats a guarantee. Record failures and any repair. Use deterministic standard-library Python 3.12, 256 MiB address space and 60 seconds per invocation. All observations are synthetic. No VM, paid compute, model, private data, formal laboratory execution or qualification.
