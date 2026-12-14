# Can the next match or the order of questions be improved?

**December 2026 · follow-up after the [first replay](study.txt).** The shared-comparison protocol needed two designed matches to identify every map. The full-record census contained a few single matches that uniquely identified the map. The first replay also found that calibration followed by a factual check guaranteed exactly as many answers as doing the check first. Investigate both boundaries within the same panel and query family.

## Which panel should be matched?

Use the same 48 possible maps. For each synthetic panel compute, across all possible actual maps, how many maps a learner would retain after receiving its full paired record. Find the best single designed panel by number of actual maps identified from one reply. Separately minimize the largest remaining candidate count. Break ties by the order of the canonical label strings. Check whether a single fixed panel identifies every map in either overlap class. Keep the declared partial-record decoder. Report how the first planned panel compares and retain a full-record witness. This is an exact design problem over a supplied finite family.

## When can doing calibration first matter?

After one shared-comparison match the program has at most two maps. For each live map, find the set of named old comparisons that would settle a particular open decision under that map. If the answer is already definite under a map, every comparison suffices on that branch. With a specified archive, calibration first succeeds if every map has a sufficient comparison available. A fact first succeeds if some available comparison works for every live map.

The original archive supplied only comparisons between withdrawn reports. Test all 190 fixed pairs of old comparison facts, including comparisons involving a surviving report. The cost is still at most one factual question and one additional calibration. A fixed archive policy is the same for all episodes, with no access to their outcomes. Count target cases where calibration first strictly improves the guarantee, and preserve a witness if this ever happens. Also inspect the full archive and determine whether failure to find an ordering effect is due to the available facts or to the two feasible maps themselves.

Use the original [scope and execution limits](PLAN.md). Recheck results by literal identities and deterministic replay. Comparisons outside the original retired archive apply only to this declared follow-up.
