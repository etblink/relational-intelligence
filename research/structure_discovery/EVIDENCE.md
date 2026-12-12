# Structure discovery · methods and evidence

[Findings](README.md) · [Baseline](https://github.com/etblink/relational-intelligence/commit/866972e9e30c0ccfeafad64e5025e471ab157683) · [L1 scope](../L1_ACTIVATION.md#minimum-sufficient-rigor)

## Finite domain

[Initial plan](https://github.com/etblink/relational-intelligence/commit/b0d93e0f19f6ec4f144bbc502f0ef71afa244305) → [source](https://github.com/etblink/relational-intelligence/commit/6d95bd9fd0bdb8bfb40cea342c21999cc426384a) → [outcomes](https://github.com/etblink/relational-intelligence/commit/8e7f67907e147164db15815b30c7bbebcb6c8ca6).

Each four-bit vector of reviewer labels and each four-bit vector of topic labels can be combined by any of sixteen Boolean functions. This gives 4,096 labeled specifications. The observable quotient consists of the binary matrices with at most two distinct rows and two distinct columns. Necessity follows because equal labels give identical profiles. Conversely assign one label to each row class and one to each column class. The response is constant on each product of classes, defining the Boolean function there. Unused entries are free.

[study.py](study.py) compared this criterion on all 65,536 matrices against direct generation from labels. The methods agreed on all memberships and all 520 admitted forms. Numbers below are counts of distinct tables, with no statistical sampling.

| Code | Effective response | Tables |
|---|---|---:|
| 0 / 1 | Constant S / constant A | 1 / 1 |
| 2 / 3 | Reviewer alone / topic alone | 14 / 14 |
| 4 | Checkerboard after merging identical profiles | 98 |
| 5 / 6 | One A block / one S block | 196 / 196 |

Even a complete table can leave the latent function's form uncertain when roles are unused. The two constant tables each permit six latent forms. The 28 one-axis tables each permit four. The remaining 490 determine one form up to label conventions. No claim of recovering intrinsic identities.

## A clean completion criterion

Assume at least one legal completion. Call the block excluding row 0 and column 0 the interior. Consider imposing just the two-row limit. If the interior contains two distinct row patterns, the visible suffix of row 0 must match one of them. All occurrences of that pattern must have the same first entry, since two distinct suffixes already consume the two available row types. Hence the missing entry is forced.

If the interior rows are identical, the rows below row 0 either all agree, leaving room for any completion of row 0, or realize both possible first bits with the same suffix. In the latter case compatibility forces row 0 to have that suffix too, and either first bit works. Exchanging rows and columns gives the dual criterion.

- Under **both** limits the target is forced if either axis has two distinct interior patterns. This is equivalent to a nonconstant interior. There are 456 such tables, each with a distinct visible record.
- Under the **union** of the two limits, evaluate the original compatible records. Both axes must separately force the answer. There are 360 such tables. Another 96 depend on knowing which limit holds. The other 64 remain ambiguous.
- With three roles permitted on both sides, the opposite completion is always admissible for each original table by the single-entry flip argument.

These deductions concern the decision. The joint answer also asks for the observable form. If a complete clean record forces its missing bit, the whole table and therefore its form are fixed.

## Full-access checks

Each row below counts distinct **visible records**, not underlying tables. A valid record has at least one explanation. [observations.csv](observations.csv) preserves all valid records and exact joint sets. A code such as S5 indicates the rule at 00 followed by the form code. A vertical bar separates alternatives. In masks prefixed by m, bit 4i+j describes cell ij. One means A in response records and selected in schedule records.

| Allowed flips | Valid | Both known | Only decision | Only form | Neither | Incompatible |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 488 | 456 | 0 | 24 | 8 | 32,280 |
| 0 or 1 | 5,144 | 3,960 | 456 | 504 | 224 | 27,624 |

The solver tried both completions and allowed repairs of the recorded bits. The reference projected every latent table and generated permitted corruptions. Exact sets matched for all 32,768 records per condition. More valid records under noise reflect a changed domain. Raw counts across those rows do not establish an improvement.

Under the old XOR restriction the 488 clean records gave 360 rejections, 120 justified predictions and eight predictions that were overconfident in the wider two-role family. These last eight looked determinate only after excluding valid rivals.

## Planning and independent checks within one authorship

[Greedy traces](questions.csv) · [all fixed schedules](fixed.csv) · [summary](summary.txt). The maximum fixed scores 368 for the decision, 360 for the form and 280 for both are column maxima. Do not add them. The greedy strategy rewards immediate separation of pairs requiring different answers. Each leaf was re-filtered against the latent generator.

[Follow-up](https://github.com/etblink/relational-intelligence/commit/d3ff634a1aac3808401b2ea93da0f974ab897dfb) → [strategy.py](strategy.py) → [budget results](planning.txt). For a surviving set of tables and a budget, stopping scores the number of originals in the set if the required answer is unique, else zero. Each splitting question yields two disjoint branches. Add the optimal child scores at one less question and maximize over stopping and all useful questions. This is exact by induction. Repeated questions cannot split survivors. A table with a surviving opposite completion even under full observation can never contribute. Such twins give a safe upper bound for early exit. The first question is always 11.

[Optimal nine](optimal_9.csv) · [optimal ten](optimal_10.csv) · [greedy audit](audit_questions.csv) · [nine audit](audit_optimal_9.csv) · [ten audit](audit_optimal_10.csv). Each audit checked public traces, unique coverage, fixed first question, no repeats, no target access and the attained score. Opposing examples in audit files show one completion on either side of an unresolved decision. An empty opposing field means the wider family cannot reverse that answer.

### Robustness comparison

The [additional plan](https://github.com/etblink/relational-intelligence/commit/c0412b1a3409ba394aa63a9822150efda7e09853) followed the 152 result. [robust.py](robust.py) regenerated the larger family via pairs of row patterns and transposition. The union and intersection matched the intrinsic tests. Each policy is scored on the original 520 tables. All 2,872 tables constrain the wider decision, including those scoring zero. A primary point is worth 521 secondary points so the tie break cannot dominate the primary objective. The solver applied the same recursion to both objectives.

[First version](https://github.com/etblink/relational-intelligence/commit/f35ee3f15414d29f53eacbc3ad11bc15ea9d0c66) timed out at 30 seconds during policy reconstruction and checking, exit 124. The [partial CSV](priorities-timeout.csv) and empty stdout are excluded from scoring. [Revision](https://github.com/etblink/relational-intelligence/commit/19dfaa20738b63b5d7b3af14eb4c51b5480b7559) kept the limits, cached early choices and used symmetries. After the initial reply, complementing all entries preserves both objectives and exchanges the two first branches. With 11 fixed and 00 withheld, exchanging indices 2 and 3 on either axis and transposing leaves four possible second-question classes represented by 01, 02, 12 and 22. Later questions are unrestricted. Both resulting trees were checked directly on every table in the larger family.

[Priority scores](robust.txt) · [all terminal traces](priorities.csv) · [post-run comparison](compare.py). The 448 joint count agreed with the earlier search. Of the 194 robust gains relative to the initial plan, 152 used extra questions and 42 occurred at equal length. All six losses occurred at equal length. These are paired descriptive counts. The cases receiving equal-length histories were selected by the policies.

## Reproduce

Copy the four Python files to a clean directory. Run there using Bash with standard-library CPython 3.12.16 on Linux x86-64. Each invocation uses a 30-second limit and a 256 MiB address-space limit. The two import commands explicitly include this directory for the companion study module.

```bash
(ulimit -v 262144 && timeout 30s python3 -I -S -B study.py) > summary.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -c 'import sys; sys.path.insert(0, "."); import strategy; strategy.run()') > planning.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B -c 'import sys; sys.path.insert(0, "."); import robust; robust.run()') > robust.txt
(ulimit -v 262144 && timeout 30s python3 -I -S -B compare.py)
```

Successful runs of the first three commands reproduced their outputs byte for byte. The last command checks the paired counts. All methods share authorship and the stated observation assumptions. No independent scientific qualification.
