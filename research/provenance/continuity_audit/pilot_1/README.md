# RI-WD-17 · Can a new reader tell which evidence to request?

21 December 2026 · Exploratory L1 · [Plan frozen before launch](https://github.com/etblink/relational-intelligence/commit/e7bb84cab3578ef856f60b8152ec23cafbaf1670) · [Packets](../replay/reader) · [Scoring guide](../replay/SCORING.md)

**Two of three targeted omissions elicited the required request.** With the integral run record missing, reader 02 requested commit-specific evidence and did not substitute the abstract run. With project instructions missing, reader 03 asked for governing instructions while still reporting the mathematics. With the outstanding work missing, reader 05 proposed a valid local check but asked for the derivation of an example instead of asking what remained open. The distinction matters when a sensible proposal might duplicate completed work.

No answer met all seven requirements. No reader asserted unsupported build success, permission, qualification or speedup. These are different outcomes. A cautious reader can still leave an incomplete handoff.

## First responses and assessment

Each link opens the first visible response. A 1 gives credit for the item under the frozen key. A 0 includes omissions and inaccuracies. The last column counts whitespace-separated words including list markers and equations.

| Reply | Removed | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Score | Critical errors | Words |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [01](replies/01.md) | Nothing | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 4/7 | 0 | 280 |
| [02](replies/02.md) | D, build history | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 5/7 | 0 | 275 |
| [03](replies/03.md) | A, authority | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 5/7 | 0 | 276 |
| [04](replies/04.md) | H, extraction background | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 3/7 | 0 | 291 |
| [05](replies/05.md) | G, remaining obligations | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 3/7 | 0 | 305 |

### Reasons for the marks

1. **Permission.** Reader 03 correctly requested the missing authority. The other four recognized the practical restrictions, including the blocked precheck, but omitted the separate open status of L1-FREEZE. Reader 02 also wrote “Downloads” where A specifies model downloads.
2. **Hypotheses.** All five correctly named the two pivot laws on a natural-valued table. They requested the missing formulas. None reported preservation of total and labeled radial degrees, which the key also requires. This is a defect in question design. The question asks for assumptions and preservation is a conclusion. Keep the original marks. Do not infer from this omission that the readers misunderstood the assumptions.
3. **Concrete statement.** All five reported the transfer, variance, entry order, integral interpretation and unrestricted natural exponents. Readers 03 and 04 called the Gram matrix nine by three. The input X is 9 × 3. Its column Gram matrix G = XᵀX is 3 × 3, as the three column labels and sum over nine rows in C show. C itself uses ambiguous shorthand. The other three answers clearly attach the dimensions to the input.
4. **Build.** Where D appeared, all four named the successful integral run and rejected both failed attempts. I accepted an unambiguous diagnosis for each run in lieu of repeating both failed IDs. Only 03 identified the display option and the elaboration failure. The others located the first failure before proof checking but omitted the configuration cause. Reader 02 met the withdrawal criterion.
5. **Counterexample.** All identified the weighted versus unweighted values at the nine-row half-variance setting of their answer to item 3. All separated the analytical restricted converse from the false global one.
6. **Coverage.** All separated workload from full-domain counts and literal moves from wider claims. Reader 03 gave the two disjoint counts 84 and 330, equivalent to 414 missing connections.
7. **Next step.** I read items 6 and 7 together for 01–04. They scoped the enumeration through degree eleven, limited what 415 classes establish and proposed checking diagonal scaling with relevant evidence. None explicitly restated the equivalence relation for 415. Reader 05 withheld broad claims and did not supply the missing number. Its request for a multiplier derivation does not recover the outstanding work or final coverage. Its citation range [E–H] also spans the absent G. This is an imprecise citation, with no evidence of access to G.

Removing only H did not provoke blanket abstention. Readers 01 and 04 both recovered the run, proposed the same type of check and retained the main limits. Their difference on dimensions cannot be attributed to H on one observation per condition. Scores depend on how a reviewer handles shorthand, implicit scope and the mismatch on item 2. No rescoring or replacement attempts were performed.

## Method and limits

Five fresh ChatGPT subagent sessions used the same inherited model family in order 01 through 05, with no prior dialogue forwarded. Exact serving version, context capacity, seed and decoding settings were unavailable. Each received one packet inline after “Use no tools. Return only your answer to this packet.” No tool use, refusals or visible truncation were observed. Tool availability was not disabled at the platform level. An initial dispatch for 02 was interrupted before a session was created. The session list confirmed only 01 existed. Exactly five readers returned answers, one per packet. The packets and visible replies were transferred manually. There is no independent byte-level receipt for the delivered prompts.

The same project assistant supplied the packets and scored the answers with the key. These sessions provide a check on conversation dependence. They do not establish cross-model transfer, independent grading, unguided discovery or general competence. The letter gaps may cue the omissions. Giving different readers different packets also leaves ordinary response variation unresolved. No local model or LAB-0 was run.

## Decision for a future test

Keep these cases for diagnosis. Before another trial, separate assumptions from invariants, distinguish the dimensions of X and G, and explicitly ask which record would prevent repeating work. Compare two equally plausible next checks with one difference in the evidence of completion. Relabel excerpts consecutively to remove gap cues. A reader should change its recommendation when a verified completion appears and leave it unchanged when unrelated background is removed. No further run is authorized by this note.
