# Metadata sufficiency and ICM bridge
2026-12-21; exploratory, not Lean-qualified.
Prior discussion references RinDig/icm-architect, RinDig/Interpretable-Context-Methodology and arXiv:2603.16021. These references are recovered from prior conversation, not freshly audited. ICM progressive disclosure and inspectable folder context are candidate organizational techniques; IPFS candidate storage; RI inquiry sufficiency is a separate contract. Reuse Aster Archive and existing RSR/witness research before building another prototype.

## Metadata obstruction
Let B={0,1,2,3}, q(x)=x mod 2. Two possible observation specifications r(x)=x mod 2 and s(x)=floor(x/2) have identical domain, binary range, balanced output counts and cost if assigned equal costs. Yet r resolves q and s does not. JS enumeration gives 0 and 2 uncovered conflicting pairs respectively. Any selector seeing only identical metadata cannot certify one as sufficient and reject the other across both possible specifications. More generally a metadata-only universal certificate of sufficiency exists exactly on metadata fibers on which the sufficiency predicate is constant (for a fixed B,q); this follows by factorization. Conservative certificates can abstain on mixed fibers.

## Constructive interface
A sufficient certificate for a candidate observation is a decoder d with q=d∘r on B, together with evidence for that identity and scope. For joint observations use joint decoder. A negative witness is a compatible pair with equal observation and unequal target. Metadata need not include actual observed value. It can include typed scope, assumptions, decoder or witness, evidence provenance, content identifier and availability/cost estimates. Certificates can be more expensive than raw data; no universal compactness or discovery guarantee. Content hashes do not certify semantics.

## Next
Compare an existing Aster/RSR inquiry fixture using (1) flat retrieval, (2) folder/context routing, (3) routing with scoped sufficiency certificates. Measure total metadata+payload bytes, incorrect definitive answers, abstentions, and retrieval cost. Do not assume ICM or IPFS adoption; no implementation, external compute, or repository-wide audit performed.
