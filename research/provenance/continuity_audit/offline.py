"""Reproduce the original eight outputs without accessing the network or editing this checkout."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import lzma
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = ("audit.py", "probe.py", "compare.py")
FIXTURE_SHA256 = "acb660c4f354f9771b84cb9769806d56f281942ac434636496abc0b72c74897e"


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    fixture = (ROOT / "inputs.json.xz").read_bytes()
    check(hashlib.sha256(fixture).hexdigest() == FIXTURE_SHA256, "Fixture digest mismatch")
    inputs = json.loads(lzma.decompress(fixture))
    check(len(inputs) == 23, "Wrong number of inputs")
    with TemporaryDirectory() as tmp:
        work = Path(tmp) / "work"
        # No archived answers or previous run outputs may satisfy the generation check.
        for name in (*SCRIPTS, "conf.json", "builds.json", "expected/digests.json"):
            dest = work / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "replay" / name, dest)
        for name, content in inputs.items():
            dest = (work / "snap" / name).resolve()
            check(dest.is_relative_to(work / "snap"), "Unexpected input path")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(content.encode("utf-8"))
        # The original scripts call urlopen only on a cache miss. Make any miss fatal.
        runner = """import runpy, sys, urllib.request
def reject(*args, **kwargs):
    raise SystemExit("Offline input missing")
urllib.request.urlopen = reject
runpy.run_path(sys.argv[1], run_name="__main__")
"""
        env = dict(os.environ, PYTHONUTF8="1")
        for script in SCRIPTS:
            subprocess.run([sys.executable, "-B", "-c", runner, script], cwd=work,
                           check=True, env=env)
        expected = json.loads((ROOT / "replay/expected/digests.json").read_bytes())
        check(len(expected) == 8, "Unexpected output count")
        for name, digest in expected.items():
            check(hashlib.sha256((work / name).read_bytes()).hexdigest() == digest,
                  "Regenerated output differs: " + name)
            if name == "RI-open-research.md":
                original = ROOT / name
            elif name.startswith("reader/"):
                original = ROOT / "replay" / name
            else:
                original = ROOT / "replay/expected" / name
            check(hashlib.sha256(original.read_bytes()).hexdigest() == digest,
                  "Archived output differs: " + name)
        print("Archived and regenerated outputs agree. Network fallback disabled.")


if __name__ == "__main__":
    main()
