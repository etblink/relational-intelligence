# When is a shared view enough to transfer a decision?

**December 2026 · exploratory L1** · [Baseline](https://github.com/etblink/relational-intelligence/tree/044d37e622c055664cd1fb44f00b9ad7027d0a61/research/aligned_memory) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor) · [Tracker](https://github.com/etblink/relational-intelligence/issues/28)

The previous transfer fit used 2,048 matched panels and two views that were complete before compression. Remove those two advantages. Test whether a program can answer with a partially known correspondence, distinguish a coordinate question from a factual one, and ask for only the evidence that settles the decision.

## Two incomplete views

Use the same 52 author partitions and 52 source partitions on five old reports. Each view reads exact equality comparisons on both of its axes. Both views know the same reference report, report 1. They observe its four incident comparisons. View A also observes 23 in canonical report labels. View B also observes 23 and 45 in local labels. Its four other report labels and its two axis labels are permuted by one unknown, fixed correspondence. There are 48 candidate maps. No actual author or source names, arrival labels or decisions are supplied. Rank-coding the attainable local records is allowed. Count the logical state and bit budgets separately for each view.

In the main replay use two prechosen true maps. Their one-based images of local reports 1 through 5 are 1, 3, 2, 5, 4 and 1, 4, 2, 5, 3. Both swap the axes. The first gives overlapping supplementary comparisons. The second makes them complementary. The program gets local records only. Reserve both calibration panels from testing, leaving 2,702 panels.

## Calibration

Score zero, one and two matched examples. The first panel has author labels 00011 and source labels 00101. Its four reports other than the reference have four distinct pairs of match bits. The second panel is 01111 on authors and 00000 on sources. It contrasts the axes. The simulator deliberately designs these calibration panels from known synthetic relations. The learner sees only their paired view records.

Calibrate first with the shared comparisons. All candidate maps that fit the matches remain live. We predict that shared comparisons from any one panel cannot identify all 48 possibilities uniquely, that the first designed anchor leaves two maps, and that the second distinguishes them. Check every panel and every true map for the single-anchor claim. Also allow all observations of a single calibration panel and count how often the extra comparisons break the symmetry. Include zero matches as a control and count the posterior map set after the current paired observation. A first-map guess is an explicit control to expose unsafe new decisions. A supplied correct map is an upper reference for fixed observations. Compare with each view alone where applicable.

## New decisions and the next question

Reuse the 20 fresh and 60 linked arrival questions, where two old reports survive and a new report arrives. A fresh report has fresh author and source. Ask a named reviewer whether all three identities differ. A linked report joins one named axis to an old withdrawn report and is fresh on the other. Ask whether both criteria hold on the active triple. All outcomes are exact. Answer only when every feasible combination of old panel and correspondence gives the same result.

After one matched example, for each still-open answer measure which action guarantees a decision across all feasible replies.

- Ask one old named comparison between two withdrawn reports.
- Obtain the second matched example, which can settle the correspondence.
- Use both actions, in either order. The second action can depend on the first reply.

The archive comparisons are the same restricted family as in the previous study. The two actions have different real costs. Report their counts separately. Neither action may use the actual old panel when selecting which question to ask. After the reply, verify the resulting target set. Classify residual ambiguity after both the correct correspondence and all allowed retired comparisons. Preserve explicit examples where learning the correspondence helps, where a fact helps sooner, and where even these observations cannot justify a decision. Preserve missing categories if they are empty. Make observationally equivalent alternatives and the source of the relevant distinction explicit.

## Verification

Compare set-valued deductions and question guarantees with a separate calculation using literal identities and exact equality constraints. Require that the real panel and map are always in the feasible set and that every definite result agrees with direct evaluation. Verify score totals, the competing-transport control and retained witnesses. Use deterministic standard-library Python 3.12 with at most 256 MiB address space and 30 seconds per invocation. This is a bounded synthetic L1 study. The fit assumes the family of 48 maps, common reference and accurate archive. Larger-model training, laboratory execution and operational archive changes are outside its scope.
