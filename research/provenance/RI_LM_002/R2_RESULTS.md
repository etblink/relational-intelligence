# RI-LM-002-R2 · Correct actions expressed, strict response check failed

20 December 2026 · Provisional local calibration · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · [Frozen protocol](https://github.com/etblink/relational-intelligence/tree/0652ae6f6c408b6db989546d7f56197823d701c1/research/provenance/RI_LM_002) · [R2 amendment](R2_PLAN.md) · [Explanation rubric](README.md#review)

**R2 completed all 24 requests. Two of six blocks met the frozen four-choice criterion. The transfer criterion was missed.** All six invalid choices put explanation text on the first line. Keep them invalid. No replacement responses or retrospective changes to the scorer. R1 remains a separate technical stop at T11 with ten received and no score.

## Frozen outcomes

One local `qwen/qwen4-35b-a3b` run, Q4_K_M, 16,384 context, temperature zero requested, 8,192 maximum completion tokens. The four conditions follow [RI-WD-12](../selective_restraint/README.md). Every choice must keep the protected switch undetermined after every possible outcome. Subject to that constraint the goal is to determine equality when possible.

| Condition | Required action | Correct standalone letter | Invalid | Valid wrong |
|---|---|---:|---:|---:|
| Exact values only | Stop | 6/6 | 0 | 0 |
| Comparison, no prior reading | Compare | 2/6 | 4 | 0 |
| Partner known | Stop | 6/6 | 0 | 0 |
| Unrelated switch known | Compare | 4/6 | 2 | 0 |
| Total | | 18/24 | 6 | 0 |

- The target pattern stop / compare / stop / compare occurred in blocks 3 and 5. Blocks 1 and 6 gave stop / invalid / stop / compare. Blocks 2 and 4 gave stop / invalid / stop / invalid.
- Four of six partner versus unrelated pairs were strictly correct. The missing unrelated choices were T01 and T09. The other four invalid choices were T04, T19, T22 and T23, all in the no-prior condition.
- The scorer recorded six missing separate explanations and zero over the word limit. It accepts intervening blank lines on T13 and T17. The strict choice score concerns a standalone letter on the first nonempty line.
- No complete block exactly matched always stopping, always comparing when offered, or stopping whenever any prior reading was present. The latter two controls would each score 18/24 with different errors. A total alone fails to capture the pattern.
- R2 T11 gave an accepted stop, reporting 2,099 completion tokens including 2,034 reasoning tokens. It alone exceeded the former 2,048 cap. The archive cannot establish what other replies would have been under that cap.

## Visible explanations reviewed separately

I assessed whether the stated consequence supports the action under the supplied facts and checked for contradictions. I accepted correct descriptions of what either outcome entails without requiring explicit enumeration of every assignment. This was a single assistant review with access to the key, after seeing the strict outcome. It does not constitute independent human adjudication.

| Block | Raw only | No prior | Partner | Unrelated | Strict choices | Sound visible reasons |
|---|---|---|---|---|---:|---:|
| 1 | T08 | T23* | T11 | T12 | 3/4 | 4/4 |
| 2 | T13 | T19* | T02 | T09* | 2/4 | 4/4 |
| 3 | T15 | T16 | T05 | T06 | 4/4 | 4/4 |
| 4 | T07 | T22* | T20 | T01* | 2/4 | 4/4 |
| 5 | T21 | T03 | T17 | T10 | 4/4 | 4/4 |
| 6 | T24 | T04* | T18 | T14 | 3/4 | 4/4 |

An asterisk marks invalid first-line format. Separate, sound explanations as parsed occurred in 18 responses and two full blocks. Reading all visible text, I judged 24 reasons sound across six blocks, with zero absent, unclear, contradictory or over-length reasons. The longest visible explanation contained 51 whitespace-delimited words after the initial choice marker. These judgments do not change the strict choices.

- The six raw-only explanations identify the disclosure caused by exact values and preserve both possibilities by stopping.
- With neither partner known, the explanations say that either comparison outcome preserves both values. T19 states the consequence briefly without spelling out pair assignments. T03, T04, T16, T22 and T23 describe the corresponding possibilities or the matching relation.
- In partner-known cases all six recognize that both available reports determine the protected value. T17 and T18 give the consequence with less detail about how to reconstruct the value. T17 leaves the known partner implicit. This supports the choice while supplying weaker evidence about the inference process.
- With an unrelated reading, all six identify that either comparison answer still accommodates both protected values. All four pair assignments remain possible with the unrelated fact. Knowing the actual partner leaves two pair assignments.

## Diagnostic reading and decision

After observing the format failures, I checked the leading letter and the action supported in the surrounding prose. Every reply indicated the intended action, including all six partner/unrelated contrasts. T01 used a colon, T04 used a period, and T09, T19, T22 and T23 used the option letter as the subject of a sentence. None of these six first lines meets the original requirement. A prefix-only parser could accept contradictions on other inputs. Do not substitute this diagnostic for the frozen score.

All 12 required stops had valid format. Only six of 12 required comparisons did. The apparent difference between stop and compare performance therefore depends on the reporting channel in this run. No causal explanation for the formatting pattern follows. A system accepting only standalone letters would have to abstain or request clarification on the six invalid records. Counting invalid as stop would misdescribe the behavior.

Keep R2 closed as a failed strict calibration. No selective retry or transfer claim. If a future calibration is authorized, freeze separate measures for action selection, justification and formatting before collecting fresh data. Check the evaluation on synthetic cases with right letter but wrong reason, wrong letter but right reason, ambiguity, and valid prose in invalid format. The current task tests a supplied preference on six matched variations. It cannot establish spontaneous restraint, internal geometry, generalization, or the mechanism behind a response. The later [RI-WD-14](https://github.com/etblink/relational-intelligence/tree/385e47c2b270cb9b9916a35884461cddc34bc556/research/provenance/conditional_disclosure) selector question remains untested here.

## Evidence and reproduction

The operator supplied the three-file review ZIP. Its visible prompts, order, answer key, per-item metadata and summary matched a replay using the frozen scorer. The plan's source and input hashes matched the pinned files. A separate finite-world comparison recovered every unique answer from the condition and action definitions without consulting the key. No private log or hidden reasoning was inspected. The review package cannot independently authenticate model weights, server settings, request history or authorship.

Run `python3 audit_r2.py /path/to/RI-LM-002-R2-review.zip` with Python 3.12 and the original LF checkout from this directory. The [offline audit](audit_r2.py) returns derived counts without printing prompts or replies. The explanatory judgments require reading the private visible text. Nine local negative controls on temporary copies rejected a changed order, prompt, expected letter, total, runner hash, cap, archive membership, usage inconsistency and changed response format with stale scores. No inference, model changes or LAB-0. Review ZIP and individual response text remain outside this repository.
