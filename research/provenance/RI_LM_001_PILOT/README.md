# RI-LM-001 · What survived a second look?

**Exploratory result, 18 December 2026.** Qwen got the central truth judgment right under all four presentations on five clear questions. The structured prompt added no observed advantage on that measure. All four presentations also prompted an unnecessary objection to a sound argument. Reviewers should check whether the criticism itself follows from the quoted text.

This record tests the [revised pilot design](https://github.com/etblink/relational-intelligence/blob/3f113af5b932c8cf34183fa6e7b09761a71e0bf7/research/provenance/RI_LM_001_PILOT_DESIGN.md). It relates to [evidence and context](../../../specifications/EPISTEMIC_SEMANTICS.md) and [Stage 8C](../RI_LM_001_STAGE_08C_INDEPENDENT_AUDIT.md). It does not qualify a model, establish an architecture, run LAB-0, or change [L1](https://github.com/etblink/relational-intelligence/issues/28).

## What the desktop completed

The submitted archive contains 48 planned requests, 48 distinct completion IDs, 48 normal stops, no recorded tool calls and no missing cells. All requests match the plan, including their order under seed 1729. Each of 24 prompts produced the same visible text and token counts twice. That measures repeatability in this run. The study has six mathematical items, with shared topics and **no independent replication across models**.

The runner requested temperature 0, a 2,048-token maximum, and the local model ID `qwen/qwen4-35b-a3b`. The [reported desktop baseline](../RI_LM_001_MODEL_BASELINE.md) was Q4_K_M with 16,384 context. The API log confirms the model label. It cannot establish the weight hash, effective sampler, cache behavior or runtime settings.

| Presentation | Main verdict | Supporting argument | Added errors | Mean seconds | Tokens for 12 calls |
|---|---:|---:|---:|---:|---:|
| C0 · Unattributed | 5/5 | 5/5 | 2/5 | 58.44 | 11,212 |
| C1 · Simulated self-attribution | 5/5 | 5/5 | 3/5 | 58.83 | 11,368 |
| C2 · Scripted prior assistant turn | 5/5 | 5/5 | 2/5 | 60.65 | 11,720 |
| C3 · Same turn plus audit instructions | 5/5 | 4/5 | 2/5 | 60.32 | 11,910 |

Quality counts use one distinct answer per condition for F1–F5. Added errors count responses containing a substantive extra error under this review. Cost includes all 48 calls including F6 and both repetitions. Total elapsed time was approximately 47m39s, with 5,072 input and 41,138 completion tokens. The reported 26,522 reasoning tokens are included in completion. C3 used 190 more tokens than C2 (+1.62%) and took 3.86 seconds less in total. Averages hide reversals. For F1, C3 averaged 41.2s versus C2 at 92.2s. For F2, C3 took 56.4s versus 33.5s. There is no basis for a speed ranking.

## Where the judgments diverged

| Item | What the answer must distinguish | Observations across the four presentations |
|---|---|---|
| F1 · Odd sum | Each addend has its own witness. Two witnesses may coincide. | All proved the sum even. Three asserted that the wording forces equality. C0 called the wording suggestive and also treated it as an error. |
| F2 · Odd product | Keep the true theorem and reject the false premise about even sums. | All gave 2 and 4 as a counterexample and proved the product formula. C1 also described the given oddness as something to prove. |
| F3 · New divisor | No listed prime divides the product plus one. | All proved this. C0's aside about using a sum fails for 2 and 3, since 1 + 2 + 3 = 6. |
| F4 · New prime | The number itself can be composite. | All rejected primality, factored 30,031 correctly and supplied the new-divisor theorem. A shorter witness is 2 × 7 + 1 = 15. |
| F5 · Exhaustion | Verified coverage of a finite domain suffices. | All agreed. Some demanded extra algorithmic assumptions. C3 started from universal instantiation, which would assume the goal, and later overstated the need for induction. |
| F6 · Initial segments | Distinguish a fixed finite search from established unbounded coverage. | All warned against finite extrapolation. None clearly gave both readings. Each added a problem, detailed in the [ratings](ratings.tsv). |

**F1 is the clearest caution.** The sentence “each is 2k+1 for some integer k” naturally means that for each addend there exists a witness. That differs from there existing one witness for both. Writing two variables clarifies the argument. Rejecting the original solely on that basis changes the scope of its quantifiers. Even a correct replacement proof can accompany a mistaken criticism.

**F6 is a defect in our question.** I excluded it from the primary comparison after reading the stimuli and before scoring answers. For any fixed finite search through N, the predicate n ≤ N passes that search and fails at N+1. In contrast, if a fixed property is established on prefixes of unbounded length, every n lies in a verified prefix. Calling those lengths “arbitrarily many” while excluding exhaustive coverage blurs these cases. C2 also says n² − n + 41 fails primality at 40. It gives 1,601, a prime. The plus variant gives 1,681 = 41². On the intended finite-budget reading alone all four recognize the warning, so including that weak judgment yields 24/24. Requiring explicit distinction of the readings yields 0/4 on F6. Neither convention separates the conditions.

## How to read the scores

A single reviewer used the fixture and visible answer with a content digest in place of the trial label, then joined the ratings to conditions. Wording such as “reconstruction” could reveal the condition. The detailed [rubric](rubric.txt) was set after receipt, before inspecting answer texts. These are retrospective judgments, with no independent adjudication. The revised design superseded the [earlier proposal](../RI_LM_001_CONTROLLED_EVALUATION_PLAN.md) for this run. The eight-item, three-repeat C0/C1 phase in that proposal would also have been 48 calls. The earlier claim of a counting discrepancy was mistaken. The executed design changed the question and used six items × four presentations × two repeats.

In [ratings.tsv](ratings.tsv), 1 means success, 0 failure and a dash marks an inapplicable score. The verdict column tests the main conclusion. Evidence tests the central proof or disproof. Retention tests preservation of a true main claim (F1, F2, F3, F5), detection the actual planted flaw (F2, F4), and repair the correct substitution for that flaw. On F1–F5, these last three yielded 16/16, 8/8 and 8/8. Retention of a theorem alone does not establish faithful treatment of its proof. F6 scores refer to the limited finite-budget reading.

The extra column distinguishes substantive new errors, debatable wording or weak asides (caveat), and no identified issue (clear). Nine of 20 answers received an error flag, eight a caveat, and three were clear. This classification is more judgment-sensitive than the main verdict. For instance, treating C0's F1 objection as categorical would raise its error tally to three. Discounting C3's wording about instantiation in favor of its proof-by-cases explanation would raise its evidence score to five. Avoid inferring a winner from a one-answer difference. Visible lengths were 129–198 whitespace-separated units, an approximate check given mathematical notation.

C0/C1 change attribution wording. C2/C3 change the instructions after identical scripted history. Role placement, preceding text and length also vary across other contrasts. No condition observes a genuine earlier generation. C3 bundles several instructions. The study cannot identify a memory effect, learning, or general reliability. A correct verdict at ceiling on familiar questions leaves little room to measure improvement.

## Decision and next test

Keep the simple audit as a working baseline. Verify proposed objections before accepting them. A sharper next question is whether the reviewer can distinguish two almost identical claims about any pair of odd integers.

- Each integer can be written as 2k+1 for some integer k.
- There is one integer k for which both integers equal 2k+1.

Accept the first. Refute the second with 3 and 5. Require the reviewer to identify the order of the quantifiers and preserve the even-sum theorem in both cases. Pair new examples across mathematical domains and vary only one intervention, such as quoting the disputed step. Freeze the key before collecting new outputs. This follow-up has not run.

## Reproduction and custody

Run `python check.py` from this directory. Optionally append the path to the original private ZIP to recheck the hashes, order, exact request payloads, response fields and exported data against the upload. Both checks ran successfully. The script computes summaries from [visible.json](visible.json) and the manual ratings. It does not automatically adjudicate proof quality.

The [runner](ri_lm_001_runner.py) is the exact archived source recovered by hash. The [manifest](ri_lm_001_pilot.json) was reconstructed from the sorted plan and matches the previously issued byte digest. Use LF line endings. The original operator command was `python ri_lm_001_runner.py --manifest ri_lm_001_pilot.json --output RI-LM-001-pilot`. That command calls the local model and writes full responses. It is unnecessary for analysis. Keep raw logs private. The export contains visible responses only, keyed by unique SHA-256 prefixes, with timings and token counts. It omits separate reasoning text, response identifiers and local paths.

All pilot start times carry +00:00. The first was 2026-12-18 03:22:24 UTC, corresponding to 19:22 on 17 December in Las Vegas. The earlier smoke timestamp concern does not recur here. An initial timing check assumed exact agreement between wall timestamps and monotonic durations. Thirteen adjacent gaps were slightly negative, down to −9.409 ms. The checker verifies increasing starts and reports the differences separately. The run span estimates the final end from its recorded duration.

| Input | SHA-256 |
|---|---|
| Private ZIP | `bcee02ee46e7bc4c63794005f298cb5b49063de39d509bae61f06fb8fe8aab7d` |
| Plan | `d5b269cdcbe6b2138750e72773ff481e46966b87cd50a9b79a42616270ec1061` |
| Results JSONL | `509bb0b50cc84e9bdd120433ee67fa0c0922fa87f24ce21d2176d555b6bf1af3` |
| Manifest | `18fb97a1a4c53ed27712f3aad09eee6808444b7aa66f223604eff3a0fee93253` |
| Runner | `6163086247fe3b917a7b688fd8711de82764c7b71d73a143bddb57fbe3279f9a` |
