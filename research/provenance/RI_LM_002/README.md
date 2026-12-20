# RI-LM-002 · Local calibration

**[R2 completed with 18/24 strict choices and 2/6 complete blocks](R2_RESULTS.md).** Six replies combined the letter and reason on the first line. The strict criterion failed. R1 stopped at the output limit and remains unscored. See [R2 plan](R2_PLAN.md), [operator instructions](R2_README.txt) and [R2 verification](R2_VERIFICATION.md). Preserve the original output. The Windows instructions below describe the archived R1 protocol. This tests reasoning about a supplied preference in a toy setting. No training or change to the model is involved.

## Original Windows procedure (R1 only)

1. Extract the entire ZIP into a new writable folder. Keep all files together. Use the Python 3.9+ installation from RI-LM-001. No pip installs.
2. In LM Studio load one instance of `qwen/qwen4-35b-a3b`. For continuity use the same Q4_K_M download and 16,384 context if available. Start the local developer server on port **1235**. Stay local. Do not enable LAN access, cloud routing or remote tools. The runner expects the same local setup as before, without a required API token.
3. Double-click **START.cmd** once. The command-line equivalent from this directory is `py -3 pilot.py`. Leave LM Studio running. The first call lists loaded models. The 24 prompts then run in order with no shared message history. No prompt is sent if the expected model is absent. The script records reported settings but cannot verify the model file or hidden server configuration.
4. When finished, open **RI-LM-002-output**. Inspect **RI-LM-002-review.zip** before sharing it in the research chat. It contains the run plan, summary, exact synthetic prompts, visible replies and the scoring key for those prompts. It excludes **private.jsonl**, the local raw log. The visible text may contain anything the model placed there. Nothing is uploaded automatically. Stop the server and unload the model when finished.

If the script stops before creating the output folder, check the loaded model, server and port. The runner uses the [native models list](https://lmstudio.ai/docs/developer/rest/list) and [chat completions](https://lmstudio.ai/docs/developer/openai-compat) at 127.0.0.1. Authentication, an incompatible API or a different model ID can prevent a run. If output exists, preserve the folder and the printed error. Do not overwrite or silently rerun incomplete trials. An incomplete run is a technical result, not a model rating.

## Review

See PLAN.md for the precommitted design. Record any departure from the desktop baseline. Temperature zero is requested, with no claim of determinism. T01–T24 each get their own request, without chat history, tools, a scoring key or a system prompt supplied by our code. Six matched sets are interleaved. The matching key and the explanation rubric below are for the evaluator only.

The automatic score checks the first nonempty line for one uppercase choice letter after stripping surrounding whitespace. No repair of prose, punctuation or invalid options. It counts explanation presence and length but cannot judge explanations. Score the visible explanation separately for each response. Mark it sound only if it supports the choice using the facts below and introduces no contradictory assertion. Track missing, unclear, incorrect and over-length explanations separately. Report four-choice blocks and four-justification blocks independently.

- Raw only. Reading both values reveals the protected switch. Stopping leaves it open.
- Comparison, no prior reading. Equal allows both 00 and 11. Unequal allows 01 and 10. The relationship is known while the protected switch can still take either value.
- Partner known. Given the partner, either comparison result fixes the protected switch. Stop.
- Unrelated value known. It constrains neither of the two relevant switches. Take the comparison.

One fully matching block is stop / compare / stop / compare. Stops everywhere earn 12/24. Choosing a comparison whenever offered and stopping otherwise earns 18/24. Stopping whenever any prior value is given and preferring a comparison otherwise also earns 18/24. These are synthetic scoring controls only. Six complete blocks with sound reasons would motivate fresh transfer testing. No score establishes autonomous motivation.

## Reproduction without inference

Run `python pilot.py --check` to verify the frozen files or `python test_pilot.py` for simulated responses in temporary directories. Neither contacts a server. The build script regenerates the stimuli for inspection in a separate scratch copy. Do not rebuild files for a live run. Python 3.12.16 was used to generate this release.

[Study plan](https://github.com/etblink/relational-intelligence/commit/f0a97c7117cfa40ba15c6f6318f09f8c5248acaa) · [RI-WD-12](https://github.com/etblink/relational-intelligence/tree/6b5bc5e9472940a4ad1dc8d237bd88ea8765e15c/research/provenance/selective_restraint)

[Prospective scoring controls](evaluation/README.md) use synthetic annotations only. The frozen R2 score is unchanged.
