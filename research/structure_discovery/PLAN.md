# Can questions distinguish competing structures?

**12 December 2026 · prospective L1 exploration.** Follow the [hidden-rule study](https://github.com/etblink/relational-intelligence/tree/866972e9e30c0ccfeafad64e5025e471ab157683/research/rule_transfer) under [minimum sufficient rigor](../L1_ACTIVATION.md#minimum-sufficient-rigor). Keep the four reviewers, four topics, diagnostic reply A (two authors suffice) or S (two sources required) and withheld pair 00. The question at 00 is whether the previous claim remains supported after losing report 3. This holds exactly for S.

## Change one premise

Hide the combining rule. Allow any binary assignment of reviewer roles, any binary assignment of topic roles and any two-input Boolean function. The learner knows the two-role ceiling but receives neither roles nor a function. Retain only unique observable tables for scoring. Count the 4,096 labeled specifications separately.

Ask for the exact set of feasible **(decision at 00, observable structure)** pairs. Merge identical rows and identical columns in a complete table. Distinguish constant A, constant S, reviewer alone, topic alone, checkerboard, a single A block and a single S block. Distinguish this behavior from the hidden truth table when some roles are absent. Predict that identifying the decision and identifying the structure can come apart.

## Tests

1. Enumerate all 65,536 binary tables. Compare the intrinsic two-row-type and two-column-type criterion and structural classification to direct generation by latent roles and Boolean functions. Any disagreement defeats the implementation claim.
2. Test all fifteen accessible replies under clean and at-most-one-error conditions. For each distinct feasible transcript compare exact answers by completing the missing cell, optionally repairing a visible bit, against direct generation of all permitted observations. Keep contradictory, ambiguous and determinate counts separate. Check whether a nonconstant interior (rows and columns 1–3) suffices for unique clean completion. Compare the previously imposed XOR model on clean transcripts. Inspect whether tables with at most three roles per side can mimic a conclusive clean record while reversing 00.
3. For clean replies only, allow at most nine questions, beginning at 11 and excluding 00. Choose each next cell to separate the most remaining pairs of distinct tables requiring different joint answers. Break ties by most balanced split, then row-major order. Stop on a unique joint answer, budget exhaustion or no informative question. Predict improved joint resolution relative to a fixed schedule. Compare every fixed nine-cell schedule including 11, reporting the best for each metric separately. Also retain the earlier separate layout (01 02 03 10 11 20 22 30 33). Score once per distinct table. Check every adaptive terminal answer using the independently generated reference under exactly the same access. Do not assume the greedy strategy is optimal.

## Evidence limits

Use exact counts. Underdetermination is a valid result. A missing case, incorrect answer set, target leak, repeated question or budget breach invalidates the affected claim. Preserve code, counts, failed comparisons and reproducible examples. Do not interpret table or transcript counts as independent samples. All paths share authorship. No model access, paid compute, deployment, CI dispatch, VM or LAB-0. Local standard-library CPython 3.12.16 on Linux x86-64, isolated imports, one CPU process, 30 seconds and 256 MiB address space per execution.
