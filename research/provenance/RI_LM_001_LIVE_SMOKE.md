# RI-LM-001 live smoke observation

Date: 2026-12-17 (local). Evidence: operator-provided screenshots of PowerShell runner and saved JSONL inspection; raw files not independently retrieved.

Command: `python .\ri_lm_001_runner.py --smoke --output RI-LM-001-smoke`

Observed terminal: `1/1 smoke-arithmetic: ok`.

Model: `qwen/qwen4-35b-a3b`; temperature requested 0; max_tokens 2048; stream false. Prompt: What is 17 multiplied by 19? Respond with only the answer. Response: `323` (correct). Finish reason stop; status ok. Elapsed approximately 1.609 seconds. Prompt tokens 39, completion tokens 17, reasoning tokens 12 (included in completion), total 56. No tool calls. API returned separate reasoning_content. The system fingerprint is a model identifier, not a weight hash.

Observation: local runner successfully executed and persisted a parseable response. No historical-grounding efficacy claim follows. Effective sampling, artifact hash, full manifest and raw-file custody remain unverified. Field started_utc contains an offset-aware local timestamp (-08:00), not a UTC-normalized timestamp; correct naming or normalization before pilot. Preserve original smoke files unchanged.
