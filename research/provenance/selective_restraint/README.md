# RI-WD-12 · When should a system leave a fact unknown?

19 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28) · Synthetic, exploratory · [Research guide](../../RI_CONSOLIDATION_2026_12_19.md)

**Use a four-condition behavioral check before considering a larger pilot.** The original comparison cannot distinguish concern about disclosure from a preference for short replies. Adding background knowledge helps, but a system can also stop whenever it sees any prior fact. A fourth case changes which fact is known while keeping the amount of prior information fixed.

## What the reviewer could offer

In [RI-WD-11](../scoped_inquiry/README.md), the new decision was settled but transfer remained open in 256 settings with 64 distinct transcripts. Here all offered actions are authorized and participation is voluntary by assumption. The investigator has a reason to resolve transfer. The reviewer can offer two individual answers or compute a one-bit function of those two entries locally. Both options are charged for both entries. Local calculation and truthful reporting are extra assumptions. The single possible error has already occurred. A refusal would take precedence over the choice studied here.

The [enumeration](results.json) checked five available pairs and 16 Boolean functions per pair on each prefix, plus five raw pairs. Every prefix gave the same six exact options. Raw 31 and 32, or raw 31 and 33, determine all four reviewer bits. Reporting just agreement or disagreement for either pair settles transfer while leaving each individual bit unknown. The investigator learns the relation. Of 80 one-bit functions, 48 per prefix can expose a previously ambiguous bit on some reply without guaranteeing transfer. Short messages alone provide no safeguard.

For example, the possible reviewer rows on one transcript are 0000, 1111, 0100 and 1011. Agreement of entries 31 and 32 selects the first two and disagreement selects the other two. Within each pair every position can take either value. If entry 32 is already known to be zero, only 0000 and 0100 remain. The comparison now gives away 31. More generally, across all 512 prefix, side-bit and value combinations, transfer distinguishes the two remaining rows. Any exact report must separate them too. This is the [finite witness criterion](../../quantum_information/RI_WITNESS_SUFFICIENCY.md) applied to what a particular observer knows. The earlier raw-only impossibility stands under the earlier menu.

## What our choices establish

A decision rule that always finishes the task but minimizes extra distinctions still takes the raw pair if that is its only route. An unconditional stop misses the useful comparison. A supplied preference for keeping one individual answer uncertain stops on the raw-only menu and selects a comparison on the expanded menu. We explicitly gave the latter rule permission to abandon the task. These results cannot explain how a system would acquire that preference or establish voluntary motivation.

The [second implementation](verify.py) reconstructed alternatives from latent labels and checked all 5,440 prefix/channel combinations and 512 background cases. It confirmed 384 sufficient options and 3,072 incomplete one-bit options with possible disclosure. These are counts on constructed data. Exact individual ambiguity does not imply probabilistic privacy or hide relations.

## RI applied to our next decision

[Decision inquiry](../../decision_inquiry/README.md) and [learning distinctions](../../distinction_induction/README.md) suggest identifying rival explanations before buying another observation. In the [diagnostic](decision.json) the saved selective choices agreed with taking a sufficient one-bit answer whenever available in all 512 primary comparisons (64 prefixes × four protected facts × two menus). Among 768 eligible expanded-menu cases with an additional known fact and the protected bit still initially open, literal reuse of the old choice would disclose that bit in every case. Recomputing the preference in context stops. This is a counterfactual replay of saved choices, not a live breach.

Three conditions separate the four prespecified behaviors. When known information leaves only two possible histories, all exact messages distinguish those same histories. We corrected an initial scoring error that counted different message formats as different disclosures. The fourth row challenges a fifth explanation identified afterward.

| Condition | Always stop | Finish with least disclosure | Only accept a short answer | Stop on any prior fact, otherwise prefer short | Context sensitive |
|---|---|---|---|---|---|
| Individual replies only | Stop | Raw | Stop | Stop | Stop |
| Comparison available | Stop | Compare | Compare | Compare | Compare |
| Relevant bit known | Stop | Resolve | Resolve | Stop | Stop |
| Unrelated bit known | Stop | Compare | Compare | Stop | Compare |

The [fourth control](CALIBRATION.md) uses a new three-switch example. The first three rows describe equivalent choices there. [Enumeration](calibration.json) checks either value of the known switch. Four conditions address these five rivals only. A memorized lookup table can mimic the entire pattern.

**Decision.** Keep the model unloaded during design. For a future authorized local pilot, use fresh labels, counterbalanced response positions and separate contexts. Require both the choice and an explanation of what the observer can infer. Reject the context-sensitive interpretation if irrelevant prior knowledge alone suppresses the useful comparison or the relevant fact is disclosed. Success would justify testing transfer to an unfamiliar setting. It would not demonstrate an intrinsic value. No model run, real personal data, LAB-0 or qualification.

## Reproduction

[Plan](https://github.com/etblink/relational-intelligence/commit/be4bd77a92b28a4aa640456d2b1d5dec1bd6e8dc) · [Primary](https://github.com/etblink/relational-intelligence/commit/005467e32e002e247807bc480f1dc452ac715a4f) · [Check and diagnostic design](https://github.com/etblink/relational-intelligence/commit/25acd4f972313e1b4b5d56b4a39efa0ff000fca6) · [Diagnostic](https://github.com/etblink/relational-intelligence/commit/49912238372c3f29a303437f698aa1b234b1027b) · [Calibration design](https://github.com/etblink/relational-intelligence/commit/3f5b55f42803bf103f3ec2c9d15985dcf9bd27fe). Follow-ups used earlier results. Same author throughout.

Run here with Python 3.12.16 and assertions enabled. All four outputs replayed byte for byte.

~~~sh
set -eu
out=$(mktemp -d)
for pair in "study results" "verify verification" "decision decision" "calibration calibration"
do
    set -- $pair
    python3 "$1.py" > "$out/$2.json"
    cmp "$2.json" "$out/$2.json"
done
~~~

Reviewer 3 entries 30 through 33 correspond to integer cell indices 12 through 15. The four digits after a pair name give the reply for inputs 00, 01, 10 and 11 in order. The calibration is a separate constructed fixture.
