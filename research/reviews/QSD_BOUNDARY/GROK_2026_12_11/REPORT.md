The narrow bridges check out. They do not establish F1 closure, F5 causal identification, or a dependency worth importing. QSD-T1 and QSD-T2 should stay pinned external comparators, not RI foundations.

## Reviewer and access

| Item | Value |
|---|---|
| Reviewer | Grok, xAI (Grok Build lineage, April 2026). No finer build id was supplied to this session. |
| Date | 2026-12-11 Pacific (2026-12-12 UTC) |
| Role | Independent mathematical referee. Not an F4 adjudicator. This report does not confer `GREEN_QUALIFIED`. |
| Lean re-execution | Not done. `lean` / `elan` are absent here. |
| Phase A separation | Maintained. Derivations below were fixed from RI `f2345cab` (F1, F5, F4, L1 activation) and QSD `97bbd423` `lean/QSD/EpochI.lean` before any read of `ClosureConsumer.lean`, `WitnessConsumer.lean`, `check.sh`, the workflow, `QSD_TRANSFER.md`, or `finite_crosscheck.js`. Extra Epoch I material outside the cited windows was seen while locating those windows and was not used as a premise. |

Pins actually read:

- RI specifications: `f2345cab9bf73d3da8bc57a0e703161693b917a3`. `origin/main` is still this commit.
- Donor: `97bbd423779f41859f4a05fd47658cad5cb86269` (QSD 0.13.0, Lean `v4.32.2`).
- Verified consumers: `29ff100e728a94e5cfde8c90758e6aefffbb4e02`.
- Consolidation: `37fa2827187c7102320b941667af6afffd051df7`.
- Draft PR [#53](https://github.com/etblink/relational-intelligence/pull/53) head `8f4182bb47927572c991547b19a27cfda2844083` was checked only for blob drift. Post-`37fa282` review prose was not used.

CI inspected through the GitHub API, `gh run view --log-failed` for the red run, and downloaded artifacts `16594033486`, `16594619849`, `16594704960`. Unauthenticated log URLs returned 403. Artifact zip digests were not recomputed. File hashes inside the green artifact were.

## Phase A — independent derivations

### A1. Boolean steps and propositional closure

Fix a type \(A\) of fact tokens, a finite list \(E\) of admitted rule instances, premise enumeration \(U_e\) and target \(v_e\). Define

\[
T(P)(a) \iff P(a)\;\lor\;\exists e\in E.\;(\forall p\in U_e.\,P(p))\;\land\;v_e=a
\]

and \(S_{k+1}=T(S_k)\), \(S_0=\) seed. QSD’s `applyRulesStep` / `iterRuleClosure` is the same operator on `Bool`, with `List.all` / `List.any` in place of the quantifiers. For a finite premise list, `all` is membership, so order and duplicate premises do not change enablement. Empty premises make `all` true, so an admitted `[] ⊢ a` fires at round 1 and not before. That matches F1’s empty-premise case.

By induction on \(k\), if a Boolean seed \(S\) and a propositional seed \(P\) agree pointwise, then `iterRuleClosure k` and \(S_k\) agree pointwise. Iteration is associative: \(k\) then \(m\) equals \(k+m\). Seeds persist.

This is only fact-membership. It is not F1-P1–P4.

Least closure. A finite rule list mentions finitely many conclusions. Atoms outside the seed support and that finite set never become true, so the ascending chain stabilizes after at most as many strict steps as there are distinct conclusions, and the fixpoint is the least set containing the seeds and closed under the rules. F1’s \(n-s\) bound is the same argument on a finite fact carrier. QSD does not have this theorem. `iterRuleClosure_fixpoint_idempotent` assumes a fixpoint. `ClosureOperator.idempotent` is an axiom of a separate structure, not a theorem about `iterRuleClosure`. `GroundDerives` / `GroundDerivesAtMost` (Epoch I 935–993) is the least inductive closure and matches round-depth existence, but nothing in the cited text equates it to `iterRuleClosure`.

What the encoding drops. `GroundRule` is `(premises, conclusion)` with no edge id, context, provenance, or citation-versus-rule bit. Two parallel admitted edges with the same premise list and target become equal values. `any` still fires, so membership is unchanged and instance identity is not recoverable. Unsupported cycles, including self-loops, do not bootstrap: a premise atom that is never seeded never becomes true. Cyclic incidence is not circular justification once a seed or an empty-premise entry exists. That agrees with F1-P3. Equivariance under admissible relabeling is not a QSD theorem. Invalid context or non-fact incidence is not rejected; it is simply not in the model. The correspondence starts after admission.

### A2. Coverage and empty residue

Let \(R\) be a list of ordered branch pairs and \(W\) a list of witness ids, with `observe i : B → Yᵢ`. Coverage means every pair in \(R\) is separated by some id in \(W\). The unresolved residue is the sublist of pairs on which every witness in \(W\) agrees. Coverage holds if and only if that residue is empty. Duplicate pairs do not change coverage. They do change residue length. The empty witness list leaves every pair unresolved. The empty pair list is vacuously covered. A diagonal pair \((b,b)\) is never separated.

QSD’s `CompletenessRelativeToClass` is the same hitting-set shape with different objects: impostor functions are hit when some obligation returns false, assuming a distinguished `fStar` that passes every obligation. `completenessRelativeToClass_iff_unseparated_nil` is that filter characterization. It is correct and nearly the definition of `List.filter`.

A faithful embedding of pair coverage uses a token `none` that is not a branch, obligations that accept `none` and accept an actual pair exactly when the witness does not separate it, and rivals `some p`. Then “fails an obligation” means “separated,” and empty impostor residue means coverage. The `fStar`/`none` conjunct is an encoding artifact.

### A3. Private pairs and deletion minimality

Assume \(W\) covers \(R\). Delete every occurrence of id \(i\). Coverage fails if and only if some required pair is separated by \(i\) and by no id \(j\in W\) with \(j\neq i\).

If \(i\) has no private pair, every pair it separates is also separated by some other id, so the deletion still covers. If it has one, that pair dies with \(i\). Therefore, under coverage, deletion-minimality of every id is equivalent to every id having a private pair.

This is not minimum cardinality. On branches \(\{0,1,2,3,4,5\}\) with required pairs \((0,1)\), \((2,3)\), \((4,5)\):

- three witnesses, each flipping one pair, form a deletion-minimal cover of size 3;
- one witness flipping all three is a deletion-minimal cover of size 1.

Distinct ids with the same function share every pair, so neither is private. Observational duplicates are not deletion-minimal even though the ids differ. Heterogeneous codomains are allowed: separation is inequality in \(Y_i\). The Boolean obligation bridge needs decidable equality on each \(Y_i\). The propositional statement does not.

### A4. Coverage and target identifiability

Let \(O_W(b)\) be the tuple of observations. On a class \(H\), target \(T\) is determined by \(O_W\) if and only if \(O_W(b)=O_W(c)\) implies \(T(b)=T(c)\). If \(R\) contains exactly the ordered pairs with \(T(b)\neq T(c)\), that factorization holds if and only if \(W\) covers \(R\). A missing disagreeing pair makes the hypothesis false. Covering a smaller list can leave residue empty while two branches that agree observationally still differ in \(T\).

Relative completeness against a named impostor list is weaker. Separating each listed rival from a reference does not separate rivals from each other, does not constrain other fibers of the observation map, and does not survive mechanisms outside the list.

Concrete counterexample, read off the donor obligations before seeing the consumer. `obSupportContrast` and `obPolarityContrast` constrain only \((\top,\bot)\), \((\bot,\bot)\), and \((\top,\top)\). The function \(g(p)=p_1\land \neg p_2\) passes both and differs from `xor` at \((\bot,\top)\). Those two obligations accept 2 of the 16 maps `Bool × Bool → Bool`. `concrete_impostor_family_separated_and_minimal` is completeness for three named functions, plus necessity of each obligation for that triple. It is not identification of `truePolSupport`.

`transfer_separation_witness` is a separate non-transfer fact: agreement on \(\{x<0\}\) need not survive \(\{x>0\}\). Observational equivalence on one family is not equivalence on a larger family, and neither is causal equivalence. Nothing in the cited Epoch I text is an intervention calculus, an F5-P1 quotient, or deliberative SCC.

## Phase B — what the Lean actually proves

Green artifact `qualification.log` for run [48924468609](https://github.com/etblink/relational-intelligence/actions/runs/48924468609), head `29ff100`, donor `97bbd423`, Lean 4.32.2 commit `f3b06c705e6c`, six `BUILD_OK`, sentinels `QSD_T1_R1_CHECKS_PASSED` and `QSD_T2_R2_CHECKS_PASSED`. Axiom reports on the 27 named roots use only `propext`, `Quot.sound`, and `Classical.choice`. No `sorryAx` on the green run.

Local SHA-256 of both consumers and all six donor Lean files matches `source-sha256.txt` in artifact `16594704960`. Git blobs of the workflow, `check.sh`, and both consumers are identical at `29ff100`, `04df168`, `37fa282`, and PR head `8f4182b`:

| File | Blob |
|---|---|
| `.github/workflows/qsd-t1.yml` | `7b3e44c9407316694411aaabf3765cc4918f10a3` |
| `research/qsd/check.sh` | `9360f0b00414244a46ee2de7aa41c1255efb2bbb` |
| `ClosureConsumer.lean` | `88bbc50bc7140776de85cec0ac885fb4fad6c7eb` |
| `WitnessConsumer.lean` | `9091639dad54ab98f8a61b701ac0b47895d720b6` |

Recorded toolchain archive hash `5f2069e6f5db73780f374ccb49ce8ea649aa20a0cebf0116816744c999ce72aa` equals the publisher digest on the GitHub release `lean-4.32.2-linux.tar.zst`. The workflow records that hash and does not assert it. The tarball itself was not re-downloaded here.

`one_step`, `all_rounds`, and `seed_persists` are the A1 membership agreement, including arbitrary finite \(k\). `seed_persists` is the one place a donor theorem is load-bearing (`iterRuleClosure_extensive`). The step equivalence is proved by unfolding the donor definition, not by a deep donor lemma. The file header correctly excludes witness rank, finite stabilization, and LAB-0. `groundDerives_iff_exists_depth` is axiom-printed and never connected to `rounds`.

`coverage_iff_relative_complete`, `coverage_iff_residue_empty`, `residue_pair_iff`, `deletion_minimal_iff_private`, and `target_identification_iff_coverage` match A2–A4, with the stated encoding. `residue_pair_iff` is native and does not need `Classical.choice`. Routing emptiness through the donor theorem imports `Classical.choice`. That is an artifact of the dependency, not of the mathematics. Deletion and identification use classical contradiction explicitly. Appropriate for these `Prop` statements, and visible in the axiom log.

T2 R1, run [48924347241](https://github.com/etblink/relational-intelligence/actions/runs/48924347241), head `247773d`, is a real elaboration failure. Artifact `witness-consumer.log` says `unknown tactic` at `by_contra` (lines 108 and 147 of that revision). Lean’s error recovery still printed the sentinel and assigned `sorryAx` to the three unfinished roots. The process exited 1. The red run is not a counterexample. R2 replaces the tactic with `Classical.byContradiction` and changes the sentinel. Same statements.

## Phase C — counterexamples and mismatches

No false theorem was found in the proved statements. The failures are what those statements are not.

**C-X1. Parallel provenance (representation).** Edges \(e_1,e_2\), both premises \([a]\), target \(b\). Both encodings are `⟨[a], b⟩`. After seed \(\{a\}\), round 1 makes \(b\) true whether the admitted list is \(\{e_1\}\), \(\{e_2\}\), or both. F1’s \(W(b)\) distinguishes them. F1-P4’s swap automorphism is not even expressible on `GroundRule`. `parallel_and_empty_premise_control` shows two empty-premise edges firing the Boolean atom `false`, then a second round. It does not show that both instances survive.

**C-X2. Two-cycle versus the executed control.** The control is the self-loop `⟨[true], true⟩` on an empty Boolean seed, still false at round 4. That is a valid non-bootstrap. It is not F1’s two-node cycle. The two-node case is true by A1 and is not an executed fixture: rules `true ⊢ false` and `false ⊢ true`, empty seed, both atoms stay false.

**C-X3. Out-of-class cell.** `unseenCellRival p = p.1 && !p.2` passes both donor contrast obligations and differs from `xor` at `(false, true)`. Confirmed in `unseen_cell_counterexample`, axiom-free. Relative completeness of the three-impostor list stays true and does not identify the operator.

**C-X4. Anchor is not pairwise identification.** `anchorObs` separates `(0,1)` and `(0,2)` and leaves residue `[some (1,2)]`. Completeness relative to rivals `[(0,1),(0,2)]` holds. If `target` is the identity on those branches, observations of 1 and 2 agree and the targets do not. Dropping the “\(R\) enumerates every target disagreement” hypothesis makes identification false while residue of the smaller list is empty. The Lean theorem keeps the hypothesis. The control is the right boundary. It is not F5-P3 for mechanisms, interventions, or causal equivalence.

**C-X5. Deletion minimality is not minimum size.** The disjoint-pair cover of size 3 versus size 1 above. No Lean negative control states it. The prose does. The duplicate-id control is real: ids `true` and `false` with the same `Bool` observation, residue empty before and after deleting one id.

**C-X6. Diagonals, empty lists.** An empty witness list leaves `(0,1)` unresolved. `(1,1)` stays unresolved under a real witness. An empty pair list has empty residue. All three are in the axiom-free control. A diagonal in a “required pair” list makes coverage impossible. F5’s domain excludes diagonals; the formalization does not, so callers must.

**C-X7. Information F1 still requires.** Context rejection, non-fact incidence, citation edges, admissible transport, earliest-rank certificates, and the retained input record for later-enabled rules (`c ⊢ b` when both have rank 1) are outside both consumers. Boolean closure can be right while the witness projection required by F1 is wrong.

## Findings

| ID | Kind | Severity | Finding |
|---|---|---|---|
| F1 | Qualification scope | Major | T1 proves iterator agreement for an already enumerated admission list. It does not prove least closure, the \(n-s\) bound, ranks, or F1-P2–P4. |
| F2 | Representation | Major | `GroundRule` forgets edge identity. Parallel witnesses required by F1 cannot be recovered from the donor value. |
| F3 | Mathematical gap, already disclosed | Minor | No proved link between `iterRuleClosure` and `GroundDerives`. Fixpoint idempotence assumes the fixpoint. |
| F4 | Verification | Minor | Cycle control is a self-loop. Parallel control does not see instance identity. Empty carrier is vacuous and unfixtured. |
| F5 | Scope boundary | Major if over-read | Relative completeness is not target identifiability, not uniqueness on the 16-element function space, and not generalization. C-X3 and C-X4. |
| F6 | Leverage | Major for a dependency decision | The donor facts actually used are extensivity of iteration and “filter is empty iff every element fails a test.” Private pairs, identification, and `residue_pair_iff` are native. Classical choice on the residue-empty theorem is an import artifact. |
| F7 | Correct theorem | None | Deletion-minimality iff private pairs, under coverage, for id deletion of every copy. Not minimum cardinality. C-X5. |
| F8 | Representation | Minor | Identification needs both orientations of every target-differing pair, hence a finite disagreement set. Inequality is symmetric, so the unordered F5 statement is true and not what was formalized. List length is not pair cardinality. |
| F9 | Verification | Minor | Audit is 27 selected roots. `#print axioms` covers their transitive axioms, not the rest of the environment. A lexical scan of the six Lean modules found no `sorry` and no `axiom` declaration. That is not an environment census. |
| F10 | Verification | Minor | Workflow paths are `research/qsd/**` and the workflow file. Edits that touch only `research/qsd_t2/**` do not rerun CI. The workflow is still named QSD-T1 R1. T1 root names are parsed from the consumer; T2 names are frozen in `check.sh`. |
| F11 | Custody | Observation | Toolchain digest matches the release API and was not a preregistered assertion. Green file hashes and the four blobs match the pins. Main is unmoved. PR 53 is an open draft. |
| F12 | Empirical | Observation | `node finite_crosscheck.js` at `37fa282` returned `passed: true` with 1024 / 4096 / 1024 / 2048 / 7828 / 2048. Same-author, \(|V|=2\) rules and 3 branches, no parallel edges, no heterogeneous codomains. It does check least closure in that tiny domain. It is not a proof and not a Lean check. |
| F13 | Rights | Observation | Lean text is CC-BY-4.0. Patent and trademark rights are reserved in the donor license. Not legal advice. Enough to refuse a foundational import. |

T2 R1’s `sorryAx` is a verification event that the green run closed. It is not a remaining mathematical defect.

## Repairs and open obligations

No repair is required to keep the narrow theorems as a frozen certificate. The following block any `depends_on` edge, `GREEN_QUALIFIED`, or main promotion:

1. Keep the claim text at the width of `one_step` / `all_rounds` / the four T2 equivalences. Do not describe that package as F1 or as SCC.
2. Do not import QSD into the development path of F1 or F5. If the certificate stays, it stays a pin check, not a library dependency.
3. The missing mathematics, if it is wanted, is native: least closure on a finite fact carrier, earliest-rank witnesses indexed by edge id, and the parallel-edge automorphism. QSD will not supply them.
4. Hygiene, not qualification: include `research/qsd_t2/**` in the path filter or stop claiming that workflow guards T2; assert the toolchain digest; add the two-node cycle and the size-3 versus size-1 cover as controls.
5. L1-SCHEMA remains open. Nothing proves that a real RI graph, rather than an arbitrary list, was encoded.
6. No LAB-0, no operational change, no RSR-30 movement.

## Dispositions

**QSD-T1.** Accept `one_step`, `all_rounds`, and `seed_persists` as a checked pointwise correspondence between the donor Boolean iterator and the propositional immediate-consequence iterator, for every finite round, under pointwise seed agreement and an explicit edge list. Reject it as relational closure in the F1 sense. Not qualified. CI green is evidence of elaboration, not of F1-P1.

**QSD-T2.** Accept coverage ↔ this relative-completeness encoding, coverage ↔ empty residue, deletion-minimality ↔ private pairs, and identification ↔ coverage when the pair list is exactly the target disagreements. Reject causal equivalence, deliberative SCC, minimum cardinality, and any reading that survives an unlisted rival or an omitted pair. The anchor, diagonal, empty-list, duplicate-id, and unseen-cell controls should be kept as boundaries. Not qualified.

## Dependency recommendation

Not a foundational dependency. Not a selectively imported mathematical dependency. The lemmas that would be imported are elementary, and the consumer already proves the nontrivial direction without them.

Retain QSD `97bbd423` as a pinned external comparator, with the two consumers as a frozen correspondence certificate and falsifier record. That is slightly stricter than “review pending, probably a comparator”: the leverage question is settled. What remains pending is only whether a later F4 pass wants these narrow theorems in the qualified corpus. They can be restated with no donor import, at a lower axiom cost for the residue lemma.

T3 is prospective only. `categoryOfEdges_relation_invariant` assumes an already equal transitive relation on one component type and a strict rank, so the input graph must be acyclic. F1 allows cyclic rule incidence and uses acyclicity only on the rank-decreasing witness projection. A future map from that projection into a dependency category is a coherent question. It is not a theorem of identity emergence, admissible multigraph transport, or self-recognition. It does not reopen RSR-30.

## Next milestone

Inside L1, write a donor-free finite proof of least closure and of the earliest-rank, edge-indexed witness family, including the two-parallel-edge non-equivariance control. Pair it with the schema obligation that admission, context rejection, and premise sets are the lists being closed. Do not open extension calculus, and do not schedule LAB-0, until that native fragment exists.