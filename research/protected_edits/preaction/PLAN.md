# RWSP-06 | Prospective test of checking a forecast before use

18 December 2026 Pacific. Provisional L1 under [#28](https://github.com/etblink/relational-intelligence/issues/28), base 47eb7750c2b05d8f45bea0dfe0e9bdd7b53b886b. Depends on [RWSP-05](../forecast/README.md), [RWSP-04](../relative_error/README.md), [coverage](../../formal/RI_LEAN_06_RECEIPT.md) and [costed diagnostic stopping](../../quantum_information/RI_DIAGNOSTIC_STOP_RESULTS.md).

## Question

When a previously exact relationship may break, what check just before use is sufficient, and at what price? Keep a contradiction of the forecast separate from an error guarantee on the intended action. Expect history alone and accepting every uncontradicted forecast to fail. Test whether forecast information can still improve the choice of checks with all action guarantees independent of that forecast. Compare expected cost under a declared finite design with worst case under unrestricted changes. No presumption of a benefit.

## Contract and frozen design

Use thousandths as in RWSP-05. Let p be the one-step point forecast from five exact readings. The actual simultaneous reference contrast d and subsequent live contrast x each belong to [-100,100]. Allow arbitrary departure from p. Two optional checks C and F of the SAME d give readings with absolute errors at most 3 and 1, at prices 1/2 and 1 respectively. Each is available once. Assume the bound |x-d| <= L applies between this common check epoch and use regardless of chosen subset or order. Test L = 0,2,6,10,11. Use A (P minus A, price 1) only with a nonempty certificate of |x| <= 10 for every consistent real completion. B is always available at price 4 under its original guarantee. Reject inconsistent checks separately. Require no error independence, source identities or law persistence for safety. Bound loss if the timing assumption fails by counterexample. No real check access or pricing claimed.

Generate all 135 clean prefixes from the pinned RWSP-05 generator. Predict p from the prefix alone and check it against the clean next value. For scoring use all d = p + shift for shifts 0, ±2, ±6, ±12, ±20. Cross check errors -3,0,3 and -1,0,1, then live changes -L,0,L. Keep multiplicities, including at zero. Weight all rows equally for pricing only. Never shrink a safety interval to this grid. Treat expected cost as a design calculation with the law supplied, no held-out performance claim.

## Comparisons

- Count violations from using a cheap point forecast without checks and from trusting that cheap forecast whenever C fails to refute it at the reference epoch, using B otherwise. Tabulate C contradictions against guaranteed cheap, guaranteed unsafe and undecided live cases. Separate observed outcomes from possible violations.
- Compare always B, each fixed purchase set with no early stop, the best fixed set conditional on p, and optimal sequential purchases with and without access to p for pricing. With no p pool rows by replies. Choose to stop, buy C, or buy F at a node by minimum total expected cost with ties in that order. At stop use A whenever certified, otherwise B. Charge checks on every branch, including fallback. Unknown replies outside the pricing design fall back to B. Give a break-even condition and a worst-case control.
- Verify every interval against a second construction and check all actual completions. Compare the sequential optimum with separate first-action and continuation enumeration, check nesting, boundary equality, incompatible evidence, an undetected harmful change, a detected harmless change, a blind common-mode measurement, and an unrestricted change after checking. Preserve code, raw decisions or lossless reconstruction, costs, adverse results, repairs and open obligations.

Same authorship. Synthetic mathematics only. No model access, actual LAB-0, donor edits, paid compute, physical tests, deployment, gate change or new qualification.
