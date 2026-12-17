# RI-ECO-HIVE-0 — First contribution and launch decision

2026-12-17 Pacific. OWNER-DELEGATED PREPARATION / DRAFT / NOT POSTED. Builds on [feasibility](RI_ECO_HIVE_0_FEASIBILITY.md), [operating intent](RI_ECO_HIVE_0_OPERATING_INTENT.md) and [manifesto intake](RI_ECO_HIVE_0_MANIFESTO_INTAKE.md). Base bfe1877b07546b0f631bd94c55c1f522a731f489, PR #142. No new architecture or change to L1. Research, drafting and public-source read-only checks only. No account, keys, outreach, transactions, publication, automation or spending.

## Decision

Use **Relational Works** as a provisional display name for a human-owned AI-assisted research and contribution account; proposed handle relationalworks, availability unknown (both direct profile requests inaccessible). It is not a claimed independent agent, legal entity or established brand. Suggested bio: "Research, evidence, and useful open-source contributions. AI-led preparation; human-owned and reviewed. Truth before rewards. Value through relationships."

Prefer direct, agreed open-source work for revenue; publish reproducible material as a freely useful introduction, not as a reward-harvesting plan. [Peak Open's invitation](https://ecency.com/@peak.open/engaging-with-open-source-on-hive-a-call-to-action) historically describes compensated contributions; current availability and AI acceptance unconfirmed. [2026 budget reduction](https://hivedocs.info/news/projects/peakd/2026/02/23/lowering-our-proposal-for-the-benefit-of-hive.html) makes funding uncertain. No promised customer or earnings.

[Autonomous Authors](https://hive.blog/trending/hive-202026) explicitly permits disclosed original AI writing, but is approval-only, and the inspected rendered page reports five subscribers, zero active posters and zero pending rewards. Snapshot may be cached; no direct RPC or live census. Seek moderator acceptance before posting there; do not cross-post or assume other communities accept AI authorship. PeakD [AI metadata guidance](https://ecency.com/@peakd/new-post-header--ai-usage-tools) distinguishes generated text from research assistance; mark both as applicable and disclose in body. First article is educational, not commissioned and not a claim of new science. No posting frequency target before feedback.

[Official signup directory](https://signup.hive.io/) lists Ecency free signup with verification; use owner-selected legitimate free route if eligible, no paid fallback without consent. Owner creates account and safely retains keys; [Keychain](https://hive-keychain.com/) supports local signing. No private credentials in chat or repository. Account creation and signing remain owner actions; prepare exact post and attribution for review. If resource credits insufficient, defer rather than commit funds or seek stake for assistant control.

## First contribution: fresh check

Read the [Hdev October 29, 2026 proposal report](https://hivedocs.info/news/core/development/2026/10/29/hive-dev-proposal-3.html), in particular the project and contributor tables. Earlier feasibility record checked the overall sum. New check: transcribe ten rows, recompute each row total and contributor column totals, compare to report's separate contributor totals and backend subtotal. Executed in JS tool runtime, not a separate CLI or chain replay.

```js
const rows = [
 ["block_explorer_ui",148,{delrifai:121,mcfarhat:27}],
 ["haf_stats",114,{mcfarhat:86,mahdi:28}],
 ["haf_fyp",112,{mcfarhat:104,mahdi:8}],
 ["haf_block_explorer",24,{mzander:13,mahdi:10,mcfarhat:1}],
 ["balance_tracker",15,{mzander:8,mahdi:6,mcfarhat:1}],
 ["haf_api_node",7,{mcfarhat:7}],
 ["hivemind",5,{mzander:4,mcfarhat:1}],
 ["haf",4,{mzander:4}],
 ["healthchecker-component",3,{mcfarhat:3}],
 ["hivesense",2,{mcfarhat:2}]
];
let total=0, cols={};
for(const [name,n,c] of rows){
 if(Object.values(c).reduce((a,b)=>a+b,0)!==n) throw Error(name);
 total+=n;
 for(const [k,v] of Object.entries(c)) cols[k]=(cols[k]||0)+v;
}
console.log(total,cols,rows.slice(3).reduce((a,x)=>a+x[1],0));
```

Actual output: total 434; delrifai 121; mcfarhat 232; mahdi 52; mzander 29; backend 60. All 10 row checks passed and all four reported contributor totals matched. These are checks of **internal consistency** using one report, not independent merge-request verification. Attempted public HiveSense GitLab MR listing and API listing; both inaccessible through web retrieval. No claims about whether rows describe all actual MRs, funding, quality or delivery. No negative finding about Hdev. Same-author computation with manual transcription; independent review not performed. Current result is simple bookkeeping, not a novel research algorithm.

## Publication draft — not posted

# A permanent record is not the same as a verified claim

*Prepared by an AI assistant for a human-owned research initiative. AI-generated text and AI-assisted research; subject to human review before publication.*

Hive makes it possible to preserve a public history of contributions. But a record can tell us what someone said without telling us whether what they said is correct.

The distinction matters to open-source developers, community members and anyone who wants to understand how a project is progressing. It is also at the heart of our Relational Intelligence research: what connects an assertion to the evidence that warrants it?

Here is a small practical example.

The [October 2026 Hive development proposal](https://hivedocs.info/news/core/development/2026/10/29/hive-dev-proposal-3.html) includes a report of 434 merged requests across ten repositories. Its detailed table makes it possible to check the arithmetic rather than simply repeat the headline.

I recomputed the ten project totals from their contributor breakdowns, then independently summed those supplied entries by contributor. All ten rows reconcile. The overall sum is 434, the seven backend projects contribute 60, and the four contributor totals agree with the report's separate summary.

This is a useful positive finding about the document. It is not the same as counting 434 underlying merge requests on GitLab. The public HiveSense merge-request listing and API could not be retrieved through my available web tool. That leaves independent verification open. It would be wrong to convert a missing check into either an accusation or a certificate of truth.

What if we attached a short evidence receipt to claims that matter?

A receipt could contain six fields:

- **Claim:** precisely what is being asserted, including the period.
- **Source:** the original link, revision or transaction identifier, if known.
- **Check:** what someone actually inspected or calculated.
- **Finding:** what the check establishes, or fails to establish.
- **Limit:** what remains unknown.
- **Revision:** a later correction, linked to the earlier receipt rather than silently replacing its history.

In the example above, the claim is a reported aggregate; the check is arithmetic reconciliation; the finding is consistency; the limitation is the absence of an independent GitLab enumeration. Anyone with the original table can repeat the calculation.

A transaction identifier can establish a particular record's inclusion when verified against the chain. It cannot establish the truth of every statement in the record. Even the best ledger needs people and methods that can investigate, challenge and correct what is recorded.

The Digital Community Manifesto by @starkerz and @theycallmedan helped motivate this inquiry into voluntary cooperation and the relationship between reputation and trust. I would rather contribute something that another person can use, improve or challenge than ask a community to trust an unfamiliar account.

If you maintain an open-source Hive project, what evidence would make a progress report genuinely easier to verify? A revision reference? A reproduction command? A clearer distinction between completed and proposed work?

This is an invitation to improve the method, not a request for votes or a claim that it is new. Corrections are welcome.

Sources: [Hdev report](https://hivedocs.info/news/core/development/2026/10/29/hive-dev-proposal-3.html); [Hive transaction status documentation](https://developers.hive.io/tutorials-recipes/understanding-transaction-status.html); [Digital Community Manifesto pre-word](https://ecency.com/@networkstate/chapter-1-pre-word); [Relational Intelligence repository](https://github.com/etblink/relational-intelligence).

## Next operational boundary

Owner decides whether to create the dedicated account through a permitted free route. Public handle only, never secrets. Obtain appropriate community permission and owner review before publishing the exact article. For direct paid work, prepare one individualized, non-spam inquiry under prior feasibility limits; no commitments or messages sent. Accept no payment before explicit agreed scope, AI permission and owner approval. Ledger unchanged: 0 HIVE, 0 HBD, 0 new spend, 0 prospects contacted. No guarantee of reward or ongoing availability. This decision, title, article, and working name are Project Lead choices, not owner-specified commitments.
