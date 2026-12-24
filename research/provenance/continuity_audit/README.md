# RI-WD-17 · Can a new reader recover the evidence for an open result?

20 December 2026 Pacific · Exploratory L1 · [Active obligations](https://github.com/etblink/relational-intelligence/issues/28) · [Original materials](https://github.com/etblink/relational-intelligence/tree/da093a5df71cd4f59ae7b3c237fb742ebd2fb4db/research/provenance/continuity_audit)

**Decision.** Preserve the main catalog. Use a dated set of pinned links to locate unmerged research. Check the corresponding evidence before carrying a conclusion into another work session. The snapshot describes four open proposals at the time of the audit. Check live PR status separately.

- [Continuity audit](RI-continuity-audit.md) records the comparisons, limitations and proposed handoff.
- [Open research map](RI-open-research.md) points to the inspected revisions of #163, #164, #165 and #166.
- [Study plan](replay/plan.txt) records a same-author check after case inspection. This deposit follows the original study.
- [Navigation data](replay/expected/navigation.json) and [withdrawal data](replay/expected/continuity.json) retain the raw counts. [Build observations](replay/builds.json) identify the three run revisions and four compared files.
- [Reader exercise](replay/README.md) includes five variants. [Evaluator guide](replay/SCORING.md) is separate. The original audit used no fresh model. A [subsequent pilot](pilot_1/README.md) tested five fresh sessions from the same model family.

## Findings and boundaries

The four head indexes collectively cover the seven selected records. The compact link map covers the same seven. Losing an index entry can be repaired when the correct revision and path survive elsewhere. Losing the underlying evidence removes both routes in this test. The conclusion depends on the allowed access paths. Link coverage does not establish comprehension.

For RI-LEAN-07, the consumer file alone was unchanged between two failed runs and a passing run. The four-file comparison distinguished them. A matching set of four blobs does not prove full build equivalence. The run status checks here are frozen observations, with no new Lean qualification. This study follows the withdrawal questions of [RI-WD-15](https://github.com/etblink/relational-intelligence/tree/55a32227fabb17152d13e15830ee9f1db153b345/research/provenance/read_timing) and uses [RI-LEAN-07](https://github.com/etblink/relational-intelligence/blob/0712ec3f024da95e74fe63b435e360e16067c755/research/formal/RI_LEAN_07_RESULTS.md) as a concrete case.

## Replay without a network connection

From this directory, run `python3 offline.py` with Git and Python 3.12. The wrapper uses a temporary directory and disables the two scripts' download fallback. It verifies all eight original output digests and checks the archived copies. No writes to the checkout are needed.

The XZ-compressed JSON fixture holds 23 public inputs from the five [pinned snapshots](replay/conf.json). It contains five Git tree listings, five indexes and thirteen referenced text files. The keys are paths relative to the replay cache. The selected file contents are checked against the recorded Git blob IDs. Tree listings and historical run metadata are frozen evidence, not independently authenticated by this offline check. Fixture SHA-256 is `acb660c4f354f9771b84cb9769806d56f281942ac434636496abc0b72c74897e`.

## Preservation and correction

The [first deposit](https://github.com/etblink/relational-intelligence/commit/da093a5df71cd4f59ae7b3c237fb742ebd2fb4db) retains both original reports and all 16 original package entries unpacked under `replay/`. The earlier read-only finding refers to the audit itself. This follow-up archives it in Git. The initial package SHA-256 was `a4868d14bcf0e82f1265eca258b5dd9398647c30b85a183ebfe54a8d52e1616e`.

The original cached replay matched eight digests. An empty-cache online replay then failed in `probe.py` at `snap/0/AGENTS.md`. The navigation script had never fetched four files required only by the reader exercise. The [first repair](https://github.com/etblink/relational-intelligence/commit/12df9fa23cf8b26673f8750a54501eb3531882ba) added the main instructions and open obligations plus the integral proof and consumer from #166. For online replay, follow the [replay instructions](replay/README.md).

### 21 December 2026 · Clean checkout review

I compared the first deposit with both saved reports and all 16 unpacked entries. They matched byte for byte. With the original scripts and just the 19 inputs used by navigation, the reader step reproduced the missing-file error. After the first repair, a fresh online replay with no cache or reader files retrieved 23 inputs and reproduced all eight digests.

One negative control exposed a separate problem in the offline wrapper. In a disposable copy of the first repair, skipping the write of `reader/02.txt` in `probe.py` still returned success because the wrapper had copied that answer into the work directory. Both replay procedures now start with only scripts, configuration, build observations and the digest list. The offline wrapper also verifies the fixture digest before unpacking it.

| Check with Python 3.12.16 and Git 2.56.1 | Observation |
|---|---|
| Compare the fixture with the five pinned revisions using `git ls-tree -rtl` and `git show` | All five tree listings agreed by path, object ID and size. All 18 text files matched byte for byte. The downloaded JSON listings differ only in whitespace from the compressed copies. |
| Look up push runs for each revision in [builds.json](replay/builds.json) and compare the recorded blob pairs with Git | Two failures and one success agreed with GitHub Actions. All 12 file comparisons matched the record. No Lean build was repeated. |
| Run the corrected offline wrapper without download fallback | All eight regenerated outputs and all eight archived copies matched the original digests. |
| Skip each packet write separately in disposable copies, leaving the archived packet intact | All five omissions failed with the missing filename. |
| Append one byte separately to archived packet 01, the compressed fixture and each of the four restored cache files | The wrapper rejected both archive mutations. The navigation script rejected all four source mutations. |

The reader packets and expected digests are unchanged. The [scoring guide](replay/SCORING.md) now distinguishes the open L1-FREEZE obligation from its blocked FZ-PRECHECK step, as excerpt A does. These are same-project reproduction checks.

The [pilot](pilot_1/README.md) found no critical overclaims, but the reader missing the final obligations asked for a different source. Cross-model replication and independent grading remain open. See also the [separate question on modeling excellence](MODELING_EXCELLENCE.md).
