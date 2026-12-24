RI-LM-002-R2 | Local calibration with a larger completion allowance

1. Preserve the original RI-LM-002-output folder. Extract this ZIP to a new writable
   folder. Do not move files into the old run or copy any responses into this one.
2. In LM Studio keep the same single qwen/qwen4-35b-a3b instance, Q4_K_M,
   16,384 context and local server on port 1235. Keep reasoning settings as before.
   No LAN access, cloud routing or tools are needed. Use the same Python 3.9+.
3. Double-click START-R2.cmd once. Do not launch the scripts under study separately.
   Leave LM Studio and the terminal open. Requests can take several minutes.
   The runner prints a waiting line and then a status and token counts per request.
4. After 24 completed requests, inspect RI-LM-002-R2-output/RI-LM-002-R2-review.zip.
   It contains the plan, scores, reported token counts, prompts, visible replies and
   answer key for review. Share only the inspected review ZIP in the research chat.
   Keep private.jsonl on your computer. No automatic uploads.
5. If it stops, save a screenshot of the status, preserve both folders, and stop.
   No score is issued on a partial run. Do not restart or adjust the settings mid-run.

This is a new run starting at T01. All 24 requests use the same 8,192-token cap.
The earlier 2,048-token run is incomplete. R2 uses the same frozen inputs, order,
scorer and criteria. A larger allowance cannot guarantee completion.
Only the completion limit changes in the request body. The local socket timeout
is now 1,200 seconds. Keep the machine awake throughout the run.
The technical plan and rubric are in the study folder. For an offline input check
from the extracted folder, use py -3 -B study\run_r2.py --check
