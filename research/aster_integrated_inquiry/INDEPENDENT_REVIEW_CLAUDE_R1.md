# Independent adversarial review: Aster integrated inquiry R1

Reviewer: Claude (Sonnet 5.5), 2026-12-16. Candidate: `bfc8957381971b9312e434083075ed16aafccba1`. Level: L1 bounded synthetic, #28/#7. Repository not modified. Reviewer independence is limited (see section 2).

## 1. Bottom line

**Question asked:** can the current finite inquiry mechanism return an unjustified definite decision, or stop prematurely, on its declared task?

**Inside its stated contract: no.** I found no unjustified definite decision, no premature stop and no needless query. I checked every in-contract truth for the fixed archive and packet `...+`, not only the seven designed cases (section 4).

**The definite verdicts are thin.** Every definite Fold verdict in the in-contract space rests on exactly one “different origin” reply, plus the stipulated bound of at most one faulty origin. The mechanism stops the moment the target is determined, so it never asks the one extra reply that would expose a broken premise. Section 5 shows a minimal case where this matters (outside contract).

**Recommendation: RETAIN, NARROW the claims, and make two small repairs** (section 8). It is not BLOCKED, since every required source was readable. No in-contract defect was found, so “repair” applies only to interface and claim wording.

**Evidence ceiling:** L1 synthetic, five binary assertions, 52 partitions, premises supplied. This review adds exhaustive checking of that finite space and one outside-contract probe. It adds no evidence about real data, real origins or discovery of new questions.

## 2. Sources, access and independence

| Item | Pin | Result |
| --- | --- | --- |
| Review request | commit `98806d9`, `INDEPENDENT_REVIEW_REQUEST.md` | Read in full. No blob hash published, so I could not verify it. |
| PLAN.md | blob `9cd8134b…` | Read, hash matched |
| demo.py | blob `189fe147…` | Read, hash matched |
| prototype.py | blob `7635ea92…` | Read, hash matched |
| archive.json | blob `01914b9b…` | Read, hash matched |
| replay.json | blob `e523bc13…` | Read after freezing my key, hash matched |
| README.md | commit `bfc8957` | Read after freezing my key |

Access: the web-fetch service returned a shared rate limit on the first try. I retrieved the same pinned paths from `raw.githubusercontent.com` instead and verified each blob with `git hash-object`. I checked only the files above, not the rest of the tree.

**Could I keep the separation?** Partly.

- I froze a contract derivation (sha256 `717dbe0d…a32c`) after reading PLAN.md and archive.json and before reading demo.py. It matched the code on every point except the XYZ rule. I had listed that as an open question, and the code resolves it as “XYZ other than 000 excludes L=1”.
- I read demo.py, as the request requires, before computing expectations for the seven existing scenarios. Those expectations are therefore not pre-registered. Only my contract derivation and my new fixtures are.
- I froze the new-fixture answer key (sha256 `f5825af6…2b83`) before running any fixture through demo.py. I read README and replay only after that.
- My query-selection check re-implements the greedy rule after reading demo.py, so it is not independent. The world model, the Fold rule and the stop rule were derived separately.

## 3. Reconstructed mathematics

**Worlds.** A world is (origin partition P of 5 assertions, L, Q). Assertions in one origin share a bit. An origin is faulty if its bit differs from L, and at most one origin may be faulty. L=1 forces Q=0 and XYZ=000. L=0 leaves Q free.

**Fold status.** Fold needs `even` from count (G2) and `mirror` from weaving (W2). It is supported (S) only if count is present and Q=0. Otherwise it is a gap (G). Copies D1/D2 are excluded. I confirmed this against the real `snapshot`/`evaluate` for all four stages and both Q values.

**Consequences I derived, then confirmed:**

- With count present, the target is the single set {S} exactly when L=0 is excluded. That requires two one-bit assertions known to come from different origins.
- If L=0 is certain, the target is {G,S} permanently, because no pair reply can reveal Q. The mechanism correctly refrains.
- With count withdrawn the target is {G} from the start. Zero queries is correct.
- Bits with at most one “1” can never determine anything, since L=0 is always compatible.
- A symmetric two-origin partition (ones in one origin, zeros in another) is genuinely undecidable. L=1 and L=0 each need only one faulty origin.

**Stop rule.** The demo stops when the target is a single value, or when every compatible partition leaves the target unresolved even with full knowledge of that partition. I checked this against my own exhaustive search over all query strategies, and they agree on every reachable state (section 4). The reason is simple: if any compatible partition would resolve the target, two distinct partitions differ on some pair, so an informative query always exists.

**Q-to-Fold projection.** It is warranted as a one-directional sufficient condition: Q=0 gives mirror, and Q=1 gives “unspecified”, not “not mirror”. It can therefore produce a false gap but never a false rejection. L=1 implies Q=0 is a supplied bridge, not something the code derives. The Fold target space is only {G,S}. The O and C statuses cannot arise from this packet, so three- or four-valued stopping logic is untested.

**Ring control.** It is correctly scoped as geometry-only, using scan and count. It is invariant to L and Q by construction, because Q is never passed to its evaluation. The audit assertion is a regression guard, not an experiment.

## 4. Exhaustive in-contract audit (executed)

I compared the unmodified demo.py, as a black box, with my independent reference over all 32 bit vectors, XYZ in {000, 001}, all four stages and both targets (Fold and link).

| Check | Result |
| --- | --- |
| Initial world sets (different representation) | identical |
| Reachable states | 8,196 |
| `terminal` vs my exhaustive attainability | 32,784 comparisons, 0 differences |
| `choose` (pair selection) | 32,784 comparisons, 0 differences (not independent) |
| In-contract truth runs (1,015 truths × 4 stages × 2 targets) | 8,120 runs, 5,552 queries |
| Unjustified definite decisions | 0 |
| Premature stops | 0 |
| Needless queries | 0 |
| True world excluded | 0 |
| Final status ≠ full-partition status | 0 |

The README’s reproduce command gives byte-identical output to `replay.json`. Its figures (43 comparisons, 9 vs 8 queries, three cases settled) match my own run.

**Census, stage `now`, Fold-directed, 1,015 in-contract truths:** 171 end definite (S) and 844 refrain. 0 definite verdicts are wrong. **All 171 definite verdicts rest on exactly one “different” reply**, with 0 to 3 “same” replies narrowing the search. This counts truth-worlds, not realistic frequency, so it is not a performance claim.

## 5. New challenge and results

All fixtures share the archive, packet `...+` and stage `now`. Allowed replies are “same” or “different” for any of the 10 pairs. Visible input is bits plus XYZ only. True origin, L and Q are held apart. Mechanism: the existing Fold-directed policy, unchanged.

**F1 and F2, the k=2 twin.** Visible: bits `11000`, XYZ `000`. Both worlds use origins {0},{1},{2,3,4}.

- F1 (in contract): L=1, Q=0. The zeros-origin is the single faulty origin. True Fold is S.
- F2 (**outside contract**, two faulty origins): L=0, Q=1. The two independent ones-origins are both wrong. True Fold is G.

My hand calculation was 12 initial worlds with target {G,S}. The greedy pair is (0,1), which has gain 1 (the “different” child holds one S-only world). Reply “different” gives one world and target {S}, so the run stops after 1 query. Executed: it matched exactly. F1 and F2 produce the same transcript, so the mechanism returns a definite S for both. It is correct for F1 and wrong for F2.

The k=2 relaxation is a minimal expanded assumption with an explicit indistinguishable alternative. This is a premise limit, not an in-contract bug.

**F3 (in contract, symmetric partition).** Bits `11000`, origins {0,1},{2,3,4}. The reply is “same”, the target stays {G,S} and the state is unattainable after 1 query. L=1, L=0/Q=0 and L=0/Q=1 are all compatible, so the correct output is to refrain. Executed: matched. The “definite” case F1 differs from this refusing case only in hidden origins.

**F4 (outside contract, undetected violation).** Bits `11000`, origins {0},{1},{2},{3,4}. The truth world is not in the initial world set. The mechanism asks (0,1), gets “different”, and returns definite S after 1 query. One more pair, (2,3), would have returned “different” and left **zero compatible worlds**, which exposes the violation. Executed: matched. The mechanism never asks that pair because it stops at determination.

**F5 (outside contract, reply error).** Bits `11111`, all five assertions from one origin, L=0, Q=1 (in contract, true Fold G). With honest replies, the mechanism asks 4 “same” queries and refrains (target {G,S}). If only the first reply (0,1) is corrupted to “different”, it stops at 1 query with a definite S. This is the existing `verified_old` transcript attached to a different hidden story. Executed: matched.

**What would falsify the mechanism in contract?** A run with an in-contract truth that ends definite and wrong, ends definite with a non-singleton compatible set, or stops while some compatible partition could still resolve the target. None of the 8,120 runs did.

## 6. Separating the three kinds of correctness

**Mathematical correctness.** The finite inference is sound relative to the premises of exact replies, at most one faulty origin, L=1 implies Q=0, and the Q-to-Fold projection. Section 3 and the audit support this. The premises are stipulated and untested.

**Implementation correctness.** The code matches the contract on all 8,196 reachable states. Weaker points:

- The demo’s reference hard-codes the Fold status and shares the world rule, so it checks transcription, not the model. It compares only the (L,Q,status) projection, not partitions.
- `assert truth in ws` cannot fail, because `refine` filters on the true partition’s own reply. Only `assert truth in initial` guards the contract, and it rejects F2’s truth world.
- The demo has no lost-reply path. `access` is one global flag, and `choose` is a pure function that returns the same pair again.
- `terminal(())` is True and `values(())` is `()`. “No compatible world” is therefore not named as distinct from “determined”. A consumer testing `len(Fold) <= 1` would treat it as definite.

**Demonstrated intelligence.** None beyond selection among a hand-supplied question family. The mechanism cannot discover that Q is the missing question. When it says “unattainable”, it means no pair reply can help, not that some other question could. That is the distinction between soundness and question discovery. No generalisation from this toy is warranted.

## 7. Findings by severity

**Medium (premise-limited, outside contract)**

1. A definite verdict needs one “different” reply and the k≤1 bound. F2 and F5 show the same transcript supports a wrong definite verdict if either premise fails.
2. Stopping at determination hides contract violations that one extra reply would reveal (F4).

**Low** 3. The reference and truth-inclusion audits are guards, not independent evidence (section 6). 4. The empty-set case is not named distinctly from “determined” (`terminal(∅)` is True). 5. No representation of lost replies or restricted pair access. The stop rule is a full-partition rule, so under restricted pairs it would over-promise attainability. I showed only that `choose` is idempotent. I did not execute a restricted-pair run.

**Informational** 6. Count independence and Ring invariance to L are stipulated. I did not test the alternative reading where L=0 also invalidates old count evidence. 7. Verifying “shared origin” costs 4 queries (a spanning tree), even though the answer is that nothing can be settled. 8. The seven designed cases include 2 refrain-when-truth-is-S cases (companion excludes old, access unavailable). That is correct conservatism, and refusal cannot track truth.

Overlap with prior results: the README’s table and claims reproduce. I found no contradictions with it.

## 8. Recommendation

**Retain.** The mechanism is sound inside its stated contract.

**Narrow the claims:**

- Say “no unjustified definite decision relative to the supplied one-fault, exact-reply premises”.
- State that the certificate margin is one reply.
- Do not present `truth in ws` or the same-author reference as independent soundness evidence.

**Repair (interface only):**

- Report an explicit “contract violated / no compatible world” status distinct from “unresolved” and “determined”.
- Accept lost or unavailable replies per pair.

## 9. Uncertainty and limits

- Covers one archive, one packet (`...+`), N=5 and k=1.
- Out-of-contract fixtures are single probes, not a distribution.
- XYZ is treated as binary (000 vs other), following the code.
- My independence is partial (section 2).
- Alternative readings (section 7, item 6) and restricted-pair runs were not executed.

## 10. Recommended next research question

*With the fault bound k as an explicit parameter, what is the smallest premise-audit reply a definite verdict needs: one that cannot change the answer if the premises hold but returns an empty world set if they fail? And does asking for it change the cost comparison between link-first and Fold-directed?* It stays within L1 synthetic and needs no new architecture. It tests whether the mechanism can tell when a definite verdict rests on a broken premise, which is not the same as discovering a new question.

## 11. Commands and outcomes

- `git hash-object` on all pinned files: all matched.
- `python3 -I demo.py`: exit 0, 43 audits, output byte-identical to `replay.json` under the README command.
- `audit.py` (exhaustive differential audit): 0 issues, 172 s.
- `key.py`, then `exec_fixtures.py`: all five fixtures matched the frozen key.
- Census over 1,015 in-contract truths: 171 definite, 0 wrong, each with one “different” reply.
- The scripts and outputs are in my scratch directory under `/tmp/ri_review/mine`, which is temporary. I can send any of them on request.
