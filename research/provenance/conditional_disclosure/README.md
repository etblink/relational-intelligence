# RI-WD-14 · Which question can I still ask after the first reply?

20 December 2026 · Exploratory L1 · [#28](https://github.com/etblink/relational-intelligence/issues/28) · [Plan before enumeration](https://github.com/etblink/relational-intelligence/commit/d1bca6c1b51d95bf3503f110869fcb520f345e69) · [Primary calculation](https://github.com/etblink/relational-intelligence/commit/b8fcf5e2a70abcd84a64f61c4c9928c648f73d19)

**Even perfect forecasts of all future switch readings can leave out which reading will reveal a protected fact.** The missing information is how that fact depends on the readings. Once that dependence is part of the forecast target, the ambiguity disappears.

## A matched pair

Three independent fair switches B, C and D are sampled once. The observer knows the applicable rule for A. The system initially knows it too. Ask what it can discard if it must later advise the observer without rereading the rule. Reporting a switch reveals its true value. No information arrives through timing, refusal or private selection of a report.

| Known rule | When B = 0 | When B = 1 |
|---|---|---|
| First | A equals C | A equals D |
| Second | A equals D | A equals C |

For any given raw query sequence, both rules give the same distribution of replies. This extends to any common adaptive strategy based solely on earlier replies. A starts fair in both. Reading B leaves it fair. Reading either C or D alone puts the probability of A matching that reading at 3/4 in both. Even the chance that a fixed set of readings settles A agrees for every set.

| Readings fixed in advance | None | B | C | D | BC | BD | CD | BCD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Chance of determining A under either rule | 0 | 0 | 0 | 0 | 1/2 | 1/2 | 1/2 | 1 |

For CD, matching values settle A, while different values leave the selector B unresolved. For BC or BD, the value of B decides whether the other switch controls A.

Suppose B has just been read. The goal is to read one more switch if possible while keeping both values of A possible. The same choice also preserves exact 50/50 odds here.

| Observed B | Permitted next reading under first rule | Under second rule |
|---|---|---|
| 0 | D | C |
| 1 | C | D |

An informed system can always take one more reading. A system retaining only the common forecast and B must stop to guarantee protection under both rules. At either B value, each possible second reading discloses A under one rule. Randomizing cannot give a zero-risk guarantee. Choosing C or D in advance determines A half the time under either rule. The obstruction concerns a memory that has discarded the rule. If the rule remains accessible, use it directly.

## Scope and exact counts

Extend [RI-WD-13](../disclosure_memory/README.md) beyond affine supports to all 254 nonconstant deterministic maps from three fair bits to A. This is a different domain. A profile is the complete table of required answers for an initial rule. By [finite witness sufficiency](../../quantum_information/RI_WITNESS_SUFFICIENCY.md), two profiles can share a code exactly when they agree on every required answer. Unequal profiles give a separating test. A shared decoder suffices for the converse. Counts describe initial memory classes, with subsequent readings supplied to the decoder. They exclude computation, the decoder and storage of the actual transcript.

| Required answers | All rules | Balanced subset | Affine subset |
|---|---:|---:|---:|
| Number of rules | 254 | 70 | 14 |
| Full law of raw B, C, D reports | 1 | 1 | 1 |
| Prior of A and its posteriors after any one reading | 151 | 33 | 7 |
| Chance that each fixed subset determines A | 25 | 11 | 7 |
| All three preceding forecasts together | 202 | 36 | 10 |
| Is A determined on each of the 27 partial assignments? | 127 | 35 | 7 |
| Offer all paths keeping both A values possible | 77 | 26 | 7 |
| Offer all paths keeping the probability of A unchanged | 33 | 26 | 7 |
| Both offer policies | 78 | 26 | 7 |
| Full joint law including A | 254 | 70 | 14 |

An offer policy lists every unused switch whose **two** possible replies each meet the constraint, then re-evaluates after the actual reply. Repeat only down offered branches. The stronger rule preserves the current posterior exactly. The weaker rule can allow a change in odds. A stricter rule can need fewer distinct initial policies because more paths end early. Counts alone do not establish a refinement. For example the joint policy count 78 exceeds both individual counts.

Among 76 unordered rule pairs sharing all three forecasts, 48 disagree on permitted paths under the open-value rule and 48 under unchanged odds. The union also contains 48 pairs. All 48 arise among balanced rules. The affine control has four matched pairs and no decision disagreement. These are exhaustive counts in the specified domain. They do not estimate frequencies in natural data.

## Geometry predicted before looking

Represent each rule by a coloring of cube vertices according to A. An edge label is one if changing the last unread switch on that edge changes A. With two inputs fixed, A is open exactly on edges labeled one. Thus the full diagnostic table gives the edge labels. Conversely, choose the color of the all-zero vertex and follow the edges to reconstruct all other colors. The cube is connected. The only ambiguity is a global swap of the two A labels, which preserves every determination flag. This proves 254/2 = 127 diagnostic classes. The same proof gives 35 balanced and seven affine classes.

For n fair independent inputs with full support and any nonconstant Boolean target, the same argument gives (2^(2^n) − 2)/2 diagnostic classes. The argument uses all partial assignments. It does not imply that many classes are needed for permitted paths only.

Define distance between diagnostic classes by the fraction of edges whose labels disagree. An edge counts exactly when one endpoint lies in the vertex set where the two rules differ and the other lies outside. Thus distance is the size of that boundary divided by the edge count. This is a metric after identifying complements. For the selector pair the rules differ exactly when C differs from D, so eight of twelve edges cross the boundary. Their raw forecast distance is zero and their diagnostic distance is 2/3. The metric is a declared choice. There is no claim that a network uses it.

## Follow-up after inspecting results · Two extra bits suffice for decisions

Suppose the three forecasts already survive and their format is frozen. The missing distinctions can be encoded constructively. This additional test was devised after the primary enumeration.

1. Mark an input if learning it alone can change the probability of A. The existing forecasts give these marks.
2. Consider only pairs containing one marked input and one unmarked input, in BC, BD, CD order. On three inputs there are zero or two such pairs.
3. For each selected pair store one flag indicating whether the two hypothetical readings **both zero** would determine A. Compute this from the known rule before discarding it. No actual reading is taken. Pad with zeros if there are no such pairs.

Group by forecasts and flags, then use the common permitted-path table for each group. Exhaustive verification found zero conflicting groups for the two policies together. This supplies a finite decoder construction. Of 202 original forecast classes, 184 already have a single joint policy, 12 split in two, and six split in four. Hence two appended bits are necessary in the worst case. One explicit lower bound uses these truth tables, read in BCD order 000 through 111.

| Truth table | BC flag | BD flag |
|---|---:|---:|
| 00011110 | 1 | 1 |
| 00101101 | 1 | 0 |
| 01001011 | 0 | 1 |
| 10000111 | 0 | 0 |

All four have the same forecasts and four different policies under each criterion. The two-bit cost assumes an unchanged forecast code. A redesigned joint code needs 232 classes and still fits in eight fixed bits, just as 202 did.

**Failure controls.** Using the same two pair positions for every rule leaves eight conflicting groups for each of the three choices. Omitting the fixed-subset risk forecast leaves 17 conflicting groups for the proposed flags. Keeping everything still leaves 14 conflicting groups for full counterfactual diagnosis. The answer to every hypothetical question is a stronger requirement than listing the permissible actions on reachable paths. No extension of this two-bit construction beyond the stated domain is claimed.

## Relation to the video and research program

[Beltrán, 4:32](https://www.youtube.com/watch?v=Xfyh5zGKlec&t=272s) discusses the separation of next-token and longer-range predictions in [Shai et al.](https://arxiv.org/abs/2405.15943). [Shalizi and Crutchfield](https://arxiv.org/abs/cond-mat/9907176) supply predictive equivalence. [Barnett and Crutchfield](https://arxiv.org/abs/1412.2690) address input-dependent processes. [Brodu](https://arxiv.org/abs/0902.0600) explicitly studies distinctions induced by decisions and utility. Here the protected target depends on an additional rule outside the raw forecast. The example changes the output being predicted. It presents no contradiction to predictive sufficiency for a specified process or utility on a fully modeled outcome.

The memory question follows [RI-WD-08](../revision_memory/README.md). The supplied preference follows [RI-WD-12](../selective_restraint/README.md). For a future transfer check, cross the two selector rules with both observed selector values. Include constant-stop, fixed-question and reply-only policies. Require the choice and an explanation of the consequence of the unchosen reading. A direct lookup can pass four cases. Use fresh surface forms and an independent held-out control before inferring transfer. Keep current [RI-LM-002](https://github.com/etblink/relational-intelligence/pull/163) results and scoring separate. No model run, architecture, intervention, privacy guarantee or qualification follows.

## Replay

Python 3.12.16, standard library, assertions enabled. [Direct enumeration](study.py) uses rational probabilities and recursive decision trees. [Second implementation](verify.py) uses integer masks and ordered paths. [Cross-check](crosscheck.py) compares the tables per rule and partitions for all 32,131 unordered pairs. The second implementation also checks 6,096 conditional edge cases and every pair distance. Same author, no independent human review. Both JSON files replayed byte for byte.

~~~sh
set -eu
out=$(mktemp -d)
python3 study.py > "$out/results.json"
cmp results.json "$out/results.json"
python3 verify.py > "$out/verification.json"
cmp verification.json "$out/verification.json"
python3 crosscheck.py
~~~

[Primary counts](results.json) · [Verification and exploratory controls](verification.json)
