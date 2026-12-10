# RSR-14 — Grounded indexical reference and contextual role acquisition

2026-12-09 Pacific. FORWARD_RESEARCH / ANALYTICAL_MEMORANDUM / REVIEW_PENDING / NOT_RUN / NOT_QUALIFIED.
Owner authorized continuation following RSR-13. Parent revision da282d5b8c752d82fc89daf23d89890caeba9f32, [RSR-13](RSR_13_CONTEXT_SEMANTICS_AND_SELF_REFERENCE.md), blob fce25170b6c383c79dbbc145f97ba4f20e4e74a2. [RSR-12](RSR_12_STRUCTURAL_CAPACITY_AND_RELATIONAL_RECOGNITION.md) and the [joint reassessment](reviews/CLAUDE_RSR_REASSESSMENT_2026_12_09/JOINT_DISPOSITION.md) control the foundational redirection. Main baseline 6c38bb7e5f57310e0b0403645bb3bca9757e8e94. No lab, implementation, experimental execution, or gate authorization.

## 1. Targeted prior art: a close precedent, not a novelty claim

The prior RSR direction treated learning the reference of "self" through interaction as an open research motivation. It is not an unprecedented computational task. The following source passages were inspected, rather than relying solely on paper titles or abstracts. This is limited literature intake, not an exhaustive survey.

- [Indexicals, Stanford Encyclopedia of Philosophy, §3.4](https://plato.stanford.edu/entries/indexicals/index.html): Kaplan's distinction between character (context-to-content rule) and content. "I" conventionally designates the agent of a context. Knowing the character does not settle which context/agent an observer occupies. A change of utterance context is not the same operation as varying the world used to evaluate an already fixed content.
- [Self-Locating Beliefs, Stanford Encyclopedia of Philosophy, §§2–3](https://plato.stanford.edu/entries/self-locating-beliefs/): Lewis's two-gods case and Perry's shopper illustrate a possible distinction between descriptive world knowledge and self-location. The entry also discusses objections to treating indexicality as irreducible (§4 and later). Our finite centered-world encoding does not resolve that philosophical dispute.
- Kevin Gold and Brian Scassellati, [Deictic Pronoun Learning and Mirror Self-Identification](https://scazlab.yale.edu/sites/default/files/files/Gold-EpiRob-06.pdf), EpiRob 2006, pp. 1–5 of the PDF (methods, results and conclusion inspected; page 5 screenshot checked). The robot acquired pronoun associations from observed conversations around a ball game, using known linguistic/contextual cues, a supplied property vocabulary, and statistical associations. Motion feedback supplied a distinct localization mechanism. It then used the learned words with its own mirror image and another participant. The reported trials were sensitive to timing confounds: initial self/other correct counts 16/20 and 11/20; revised movement schedule 18/20 and 20/20. Critically, §5 states that correspondence between the robot's actions and the roles of human participants was preprogrammed. The work therefore demonstrates a bounded combination of linguistic learning and sensorimotor grounding, not discovery of every role, correspondence or identity premise. The authors themselves caution against broad self-awareness interpretations.
- Felix J. Binder et al., [Looking Inward: Language Models Can Learn About Themselves by Introspection](https://arxiv.org/html/2410.13787v1), 17 Oct 2024 preprint version, §§1–2,6 inspected; published ICLR 2025. Trained self-prediction versus cross-prediction and adaptation after model behavior changes offer a different operational contrast. The authors report limited success on simple behavioral properties, failures on more complex and distribution-shifted tasks, and propose self-simulation as a possible mechanism rather than a demonstrated unique explanation. This is not grounding the referent of a local expression through interpersonal relationships; unequal internal information can be a legitimate source of predictive advantage without proving a unique self representation. No inference about the current assistant from these results.

The closest precedent is the Gold/Scassellati combination, especially the explicit correspondence limitation. Do not claim that relational pronoun learning is new, that no human-inspired research is useful, or that success requires human comparison. Instead ask which correspondence assumptions can be independently tested, acquired, and revised in a nonhuman relational environment. The design may still need an explicit local-event anchor and a typed observation contract; declaring these is not a failure. Avoid pretending to derive semantics from raw uninterpreted data.

The prior literature audit is incomplete. In particular, read additional primary work on deictic acquisition, learned contingency under mimicry, symbol grounding, self-modeling and later introspection controls before any novelty or readiness claim. No external source is a proof dependency.

## 2. Grounding has two distinct unknowns

Distinguish (i) a contextual role rule or character and (ii) the association of a local event/participant perspective to an external relational record. RSR-13 and LING motivate keeping them separate. For a fixed world, local context c may contain a speaker, addressee, time and event; if the speaker is already known, "I" is a conventionally specified role selection. But an occurrence may be unaligned with the external context or the signal's role convention may itself be unknown.

For a deliberately finite adaptation, declare:
- a world family H with typed participant/event records, distinct externally anchored identities, and independently specified true context associations;
- a role family R, e.g. speaker and addressee, with evaluator-side role function v(h,c,r) returning a participant;
- a signal alphabet S without evaluator-supplied token-to-role labels;
- a mechanism-dependent character assignment k_h:S->R for a restricted language of role-designating signals;
- a binding b_h:E_local->C_h associating local event occurrences to external contexts (partial or set-valued extensions deferred);
- a fixed, admissible observation policy producing transcript O(h), with known role/event evidence and independently justified matching.

For an occurrence (s,e), the declared reference target is
    T_(s,e)(h)=v(h,b_h(e),k_h(s)).
This is an explicit synthetic semantic contract, not a derivation of true reference from arbitrary token behavior. The role vocabulary and operational role facts are stipulated in the first fragment; learning the vocabulary itself is a further problem. The true character and binding need not be supplied to the candidate. Do not use hidden truth to generate candidate-visible role labels that encode the target.

For consistent transcript z, H_z={h:O(h)=z}, the joint possible set J_z={(k_h,b_h):h in H_z}. A target reference is identified iff its value set over H_z is a singleton (F5-P3). With a known role table v and fixed (s,e), a singleton of either marginal does not in general identify T; even singleton T does not imply singleton k or b. Preserve correlations and provenance, not only independent marginal possibilities (RSR-P5/P8). If v varies across worlds, preserve its joint association too. Empty H_z indicates incompatibility, not certainty. If the reference target changes with context, do not compare its values as if the same proposition were fixed.

## 3. RSR-E3 — Learning a contextual rule requires variation

Use three distinct participants A,B,C. Consider role hypotheses for an unknown token t: speaker, addressee, or fixed individual A. In a calibration event c1 with speaker A, addressee B, an independently observed selection of A is compatible with speaker and fixed A, not addressee. In c2 with speaker B, addressee A, selection of B retains speaker and excludes fixed A. In c3 with speaker C and addressee B, the retained hypothesis predicts C before any target selection is revealed.

This illustrates why relational variation rather than repeated instances of one context matters. It is ordinary finite hypothesis elimination under a known role vocabulary, reliable selection witness, and three stipulated hypotheses. Additional fixed-name or context-specific hypotheses might be compatible if admitted; a finite set of observations does not establish an unrestricted universal language rule. Direct selection measures reference in c1/c2, not prediction; c3 is an analytical consequence, not an experimental held-out result. Speaker/addressee facts are assumed visible here; the candidate has not learned those semantic roles from scratch.

An observer with access to the same information may infer the same rule. That is legitimate, not a failure of grounding. Applying it to one's own event requires an additional independently grounded local-to-external association. Avoid evaluating only observer role labeling or copying a target label.

## 4. RSR-N15 — Correct reference can conceal unresolved semantics and binding

Use two external contexts c0=(speaker A, addressee B) and c1=(speaker B, addressee A). Let k(t) be 0 for speaker and 1 for addressee. Let b(e)=c_j, j in {0,1}. Encode A as 0, B as 1. Then reference at e is r=k XOR j (table by direct substitution).

Two admissible information sets:
    J_same={(0,0),(1,1)}
    J_diff={(0,1),(1,0)}
have identical marginals {0,1} for both unknowns, but r is 0 throughout J_same and 1 throughout J_diff. Therefore a correct reference can coexist with uncertainty about both the contextual rule and the event binding, and discarding their correlation can lose a justified reference conclusion. With all four pairs possible r is ambiguous. No method given only the two marginals can return the exact reference set in both cases.

This is an application of the earlier joint-signature obstruction, not a new theorem of consciousness or reference. The sets can be realized as fibers of an abstract observer returning parity, but no natural-language mechanism for acquiring that parity is claimed. A separately grounded binding witness j=0 on J_same fixes k=0; a role witness k=0 similarly fixes j=0. Such additional evidence resolves distinctions not needed for the first reference target but needed for new contexts. Knowing one use of an indexical is not equivalent to knowing its character.

## 5. Operational separation of observation, acquisition and use

Propose distinct claims, not mandatory gates:
A. Context semantics: derive a role rule from witnessed varying contexts, under a declared hypothesis class.
B. Local reference: establish a justified association between a local event and an external relational occurrence, through evidence not a supplied binding answer.
C. Recentered application: use A and B together to resolve or predict a reference in an independently evaluated interaction, including a genuinely other process with its own policy.
D. Revision and counterfactual use: change the semantic convention, routing or interface in a synthetic description, declare what is held fixed, retain uncertainty until evidence resolves it, and predict consequences under a new admissible context.

Controls: identical appearance with different roles; different appearance with same role; invariant token but changing center; same observable transcript with different external binding; correct single reference but wrong or ambiguous character; mimicry/echo causing false apparent association; unresolved event pairing; withdrawal of a previously discriminating witness; role reassignment that is an actual semantic change rather than an isomorphic relabeling. Preserve F2 context keys and active evidence; F5 partial domains and authority. RSR-10's send/receive distinction prevents assuming the local action record is the global event. A static speaker label is not a complete conditional-response model.

The critical difference from the closest robotics precedent is not an asserted new faculty but an explicit research question about how much of the cross-participant role correspondence can be justified from relational evidence rather than programmed or supplied. Test supplied versus acquired correspondence separately. A candidate must not be credited for having discovered a role vocabulary, binding, or interpretation that the evaluator already encoded in its observations. Conversely, an explicitly stated anchor and conventional semantics are acceptable for a scoped reference-identification result. No demand for an unanchored unique identity.

If a transparent realization is later authorized, separate a role-rule acquisition record, binding evidence, joint uncertainty, and downstream decision/forecast dependence. Examine their actual data flow and controlled replacements with sham/restoration and collateral checks. Merely feeding a different reference to a decoder is not acquisition or causal use of an acquired model. An externally equivalent generic posterior may be the correct realization. No behavioral test alone identifies a unique mechanism or subjective awareness.

## 6. Link to NFC-LING, SCC and recursive identity

LING context-response equivalence supplies distinctions relative to declared substitution contexts; REF-INVIS/RECOV distinguish internal behavioral meaning from reference. SCC supplies admissible alternatives, witnesses and transport/defect obligations. No theorem transferred from NFC. The typed binding above is a proposed analogue of a reference-indicating relation, not the actual canonical joint-attention probe. Its validity and evidence must be specified independently. Preserve RSR-13's caveat about internal-data fibers and reference fibers.

The owner's recursive-node intuition suggests studying whether role rules and evidence association can be applied inside a participant (components, events, channels) and outside it (participant relations). A declared correspondence of internal and external roles can permit scoped transfer if its observable and causal semantics commute; identical vocabulary or role patterns alone do not ground a particular occurrence at another scale. An internal self-reference could denote a module in one context and a whole composite at another without proving literal identity. Need separately define the center, scale, reference domain and transport; a change of granularity is not an arbitrary equivalence. Do not infer physical Hopf structure, subjective continuity, or metaphysical identity.

## 7. Next research boundary

Before new implementation or laboratory design, examine the role-correspondence assumption directly: distinguish shared operational role rules from mere word association, and construct an independently typed event model where participants with different internal organization interact through matching functional roles. Determine what correspondence is identifiable from allowed interaction and what remains underdetermined. Include a reciprocal role exchange, and ambiguous mappings even when both systems can predict their own behavior. Compare classical relational hypothesis filtering and contingency approaches; no novelty or performance requirement. Further develop semantic revision under changing contexts (including ambiguity of local event matching) using F2/F5.

All original applicable review blockers remain open; the above is not a revised generator or accepted test. Independent review, human/formal assurance, broader full-text prior-art work, VIDEO-002 donor pin and exact context/authority/target contracts remain outstanding. Same-context check: role and reference distinction, fixed and changed contexts, joint versus marginal uncertainty, no hidden truth, no supplied-anchor overclaim, source evidence ceilings. No code, experiments, CI, model access, paid resources, gate activation, canonical merge or donor change. Main, L1, LAB-0 and preceding RSR records unchanged.
