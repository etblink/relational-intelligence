# RI-LM-002 · Package validation only

19 December 2026 · [L1 #28](https://github.com/etblink/relational-intelligence/issues/28). Python 3.12.16 on Linux. Distribution RI-LM-002-pilot.zip SHA-256 `d06fbe8df088246e125b0a8a1ca8a9b9646be31e941c4c66d9485ac955e2aef5`.

- The extracted package passed both offline checks. 24 distinct prompts, six matched sets, counterbalanced answer positions, known bits balanced. The expected letters matched the four-condition reference.
- Six simulated runs exercised correct, shortcut and invalid responses. The two single-error-per-block controls scored 18/24 and zero complete blocks. A truncated response, a simulated disconnect and a wrong model identifier each stopped after one attempt. Missing or unloaded models failed the preliminary check. Existing output was protected.
- A temporary local HTTP simulation on 127.0.0.1:1235 supplied the expected model metadata and scripted key letters. The extracted pilot sent exactly 24 independent requests and wrote the three-file review ZIP. The simulated full score tests plumbing only.
- No real LM Studio or Qwen inference. Windows command launcher prepared with CRLF and reviewed but not executed on Windows. The private log and review outputs remain on the operator's computer. The preparation does not change gate authority.
