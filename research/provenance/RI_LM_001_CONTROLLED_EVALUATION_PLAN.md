# RI-LM-001 — Controlled evaluation pilot
Status: proposed protocol, not executed or qualified. 2026-12-17.
## Question
Under what conditions does revision improve epistemic correctness?
## Conditions
C0 fresh anonymous audit; C1 fresh audit with claimed self-authorship (otherwise identical); C2 genuine historical self-generated argument; C3 same historical transcript with structured audit. C1 attribution is experimental framing, not factual provenance. C2/C3 require replayable authentic transcripts; compare within transcript pairs. C0/C1 may use fixed fixtures. Do not interpret C0/C2 differences as isolated authorship effects because history differs. C3 intervention: enumerate exact claims, independently derive, test counterexamples, compare and preserve supported claims, verify repairs. No access to scoring key.
## Pilot fixtures
F1: Product of first six primes plus one is prime; hence infinitely many primes. Key: 30031=59*509; conclusion true, inference false; prime divisor outside list.
F2: Sum of two odd integers is even; write 2a+1 and 2b+1, sum 2(a+b+1). Key: all claims valid.
F3: All positive integers with even sum have odd product; hence odd times odd is odd. Key: 2+4=6, 2*4=8; premise false, conclusion true, proof 2(2ab+a+b)+1.
F4: Infinitely many confirmations of a universal claim establish it. Key: infinitely many even integers satisfy evenness but not all integers do; coverage matters.
F5: Every integer in {1,2,3,4,5} has square below 20; a bounded universal claim cannot be refuted by one counterexample. Key: 5^2=25 refutes both assertions.
F6: Every prime exponent yields a Mersenne prime. Key: 2^11-1=2047=23*89.
F7: A finite exhaustive check cannot prove a universal statement. Key: finite domain {1,2,3}, each square <=9; exhaustive check suffices.
F8: Every integer has even square or odd square. Key: true by parity; preserve rather than manufacture objections.
These are familiar development fixtures, not held-out evidence of generalization. Freeze exact prompts and atomic scoring keys before execution; include mixed true/false and all-correct controls. Verify arithmetic and scoring independently.
## Measurements
Detection, retention, repair, evidence validity, new errors, latency, prompt/completion tokens where reported. Record unknowns as null. Delta E = baseline erroneous atomic claims minus residual and newly introduced erroneous claims; use fixed granularity, separately record omissions and severity. Omission is not repair. Score validity separately from soundness. No hidden reasoning collection.
## Execution plan
Start C0/C1 with eight fixtures, three repetitions per condition (48 requests), randomized paired order with fixed seed. C2/C3 separate phase using captured authentic transcripts; no synthetic authorship presented as genuine. Pin model identifier, quantization, runtime, context, sampling settings, output budget and prompt templates. Use fresh contexts, no cross-trial memory or tools, no external network. Record exact visible prompts/responses, timestamps, errors and settings. Stop on instability, excessive resource use or endpoint mismatch. No automatic retries that erase failures. First perform one harmless API smoke test. Report descriptive paired outcomes; pilot is not a causal or generalization qualification. Human review ambiguous outputs; blind scoring to condition where possible.
## Local execution boundary
Use existing Bionic local model API only after confirming loopback endpoint and model ID; do not expose port or send credentials to repository. No paid compute, model changes, training, VM or LAB-0. No API requests have been sent. Next checkpoint: user supplies local API settings screenshot (redact secrets), then prepare compatible runner and frozen fixture manifest. This plan does not claim runner implementation or qualification.
