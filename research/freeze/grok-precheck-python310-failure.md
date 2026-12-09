# Grok standalone precheck attempt — owner-relayed report

2026-12-09. Original probe Git blob 25e130113bb425a7eefbde61a54b90351897af74 (reported unmodified). No machine receipt supplied. External environment feasibility remains unknown.

Command: `python3 -I -S -B /workspace/attachments/precheck.py /workspace/host-precheck.json`
Process exit code: 1. Interpreter: CPython 3.10.22. Output path not created.

```
Traceback (most recent call last):
  File "/workspace/attachments/precheck.py", line 123, in <module>
    result = probe(dest.parent)
  File "/workspace/attachments/precheck.py", line 54, in probe
    'python_executable_sha256': sha(exe), 'machine': platform.machine(),
  File "/workspace/attachments/precheck.py", line 28, in sha
    return hashlib.file_digest(stream, 'sha256').hexdigest()
AttributeError: module 'hashlib' has no attribute 'file_digest'
```

Reported: file_digest absent from hashlib; original script not modified; no elevation or LAB-0 execution. Probe raised before its status and receipt path. Disposition: INCOMPLETE_COMPATIBILITY, not namespace failure or scientific RED. The above is the relayed report, not an independently authenticated host receipt.
