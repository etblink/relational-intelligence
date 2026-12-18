# RI-LM-001 — Local API smoke test
Status: operator screenshot evidence; infrastructure smoke test passed, not model qualification.
Date: 2026-12-17 local time.
Endpoint: http://127.0.0.1:1235/v1. Operator PowerShell listener check showed 127.0.0.1:1235 only. Model discovery returned qwen/qwen4-35b-a3b and an embedding model.
Request: POST /chat/completions, model qwen/qwen4-35b-a3b, user message `What is 17 multiplied by 19? Respond with only the answer.`, temperature 0, max_tokens 512, stream false.
Observed visible answer: 323; expected 323. Finish reason stop. Returned model and system fingerprint match requested identifier. Usage: prompt 39, completion 17, total 56, reported reasoning tokens 12. No reasoning text retained. Stats empty; latency unknown. Effective sampling behavior, quantization and context configuration not established by this request.
Hardware from earlier operator screenshots: RTX 2060 6 GB dedicated VRAM, 48 GB RAM. Runtime selection CUDA llama.cpp Windows 2.87.1. No direct remote access to loopback; future runner must execute locally. No controlled pilot requests dispatched by this checkpoint.
