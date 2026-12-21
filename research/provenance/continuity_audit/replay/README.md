# RI continuity audit replay

Dated 20 December 2026 Pacific. Nothing runs automatically. No model results are included.

## Reader exercise

The reader folder contains five plain-text variants. Each is self-contained. Provide only one text file per separate fresh session after deciding to run an independent evaluation. Keep SCORING.md separate. No executable connects to a model or sends responses anywhere.

## Deterministic replay

Python 3.12.16 and Git 2.56.1 were used. For the offline check, run `python3 ../offline.py` from this directory. For a fresh online replay, start here and copy only the required inputs to a new directory. An existing reader packet could otherwise hide a skipped write. No access token is needed for the public snapshots. The online path needs api.github.com and raw.githubusercontent.com. Record a missing revision or rate limit as a retrieval failure.

```sh
(
  set -eu
  work=$(mktemp -d)
  echo "Replay directory is $work"
  mkdir "$work/expected"
  cp audit.py probe.py compare.py conf.json builds.json "$work/"
  cp expected/digests.json "$work/expected/"
  cd "$work"
  python3 audit.py
  python3 probe.py
  python3 compare.py
)
```

The first script retrieves five pinned public trees and selected documents into a disposable snap directory. It compares blob IDs and sizes and runs git merge-file -p on copies of the indexes. The second generates reader variants and compares the frozen historical source identities in builds.json. It does not call GitHub Actions or Lean. The last compares regenerated files against the archived digests. No downloaded code is executed. No credentials, local model files or original user output are needed.

The expected directory contains the two original JSON outputs and SHA-256 digests. The map and reader files are regenerated in place. Source records remain in Git. The ground truth in conf.json was selected after inspecting the PRs. The map builder uses new links in the added rows independently of that target list. The historical status readings in builds.json were captured through GitHub and can be checked at https://github.com/etblink/relational-intelligence/actions/runs/RUN_ID using the listed run numbers. Each sources row gives the file path, review snapshot blob, and run revision blob. The subset check compares these four files only. It is a follow-up to the plan. The field unique_files_in_four_branch_minimum is the byte sum of unique blobs across the six entry documents for the four PRs, not a proven minimum.

The evidence-withdrawal test checks presence and byte identity, with a fixed mapping of excerpts to questions. It cannot score understanding. A route removed from the list is recoverable from a known target path, while removing the only evidence makes both routes fail. These findings depend on the chosen access rules.
