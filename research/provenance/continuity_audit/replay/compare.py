import hashlib, json
from pathlib import Path

check = json.loads(Path("expected/digests.json").read_text())
for filename, digest in check.items():
    if not Path(filename).is_file():
        raise SystemExit("Missing output: "+filename)
    if hashlib.sha256(Path(filename).read_bytes()).hexdigest() != digest:
        raise SystemExit("Mismatch for "+filename)
print("Matched all",len(check),"replay files.")
