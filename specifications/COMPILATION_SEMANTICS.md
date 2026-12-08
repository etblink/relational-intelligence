# F3 — Compilation semantics (draft)

A specification F: X -> Y has a domain X, output semantics Y, and explicit assumptions. A backend B has encoding E_B, executable N_theta, decoding D_B, and numeric semantics. A compiler C_B(F) returns parameters theta and optionally architecture and auxiliary code. Correctness requires D_B(N_theta(E_B(x))) = F(x) for every admissible x, or a predeclared error bound under a specified metric. Define totality, input limits, and handling of invalid inputs. Finite exhaustive testing proves only the enumerated domain under the tested execution semantics.

## Elementary construction

On x,y in {0,1}, ReLU(x+y-1) computes AND exactly over the reals; OR = x+y-ReLU(x+y-1), NOT = 1-x. These are elementary known identities, not novel findings. A bounded hypergraph closure circuit is a candidate next construction. Prove mathematical semantics separately from floating-point execution.

Compare symbolic algorithms, graph networks, hand-compiled neural circuits, learned implementations and other substrates. RWSP focuses on direct weight construction/editing, not a presumption that all useful computation belongs in weights.

Pretrained integration adds obligations: identify the representation interface, distinguish installing a circuit from eliciting it, test causal use with interventions and reversion, assess generalization and unrelated regressions, and compare against prompts, tools, fine-tuning and matched random changes. Do not claim understanding from benchmark gain alone.

Open: compiler IR, backend selection, precision, complexity bounds, interface and causal integration. No model selected.
