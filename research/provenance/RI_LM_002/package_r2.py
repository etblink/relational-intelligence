"""Build an operator copy from the RI_LM_002 directory. No logs included."""
from pathlib import Path
import zipfile
import hashlib
import run_r2

here = Path(__file__).resolve().parent
run_r2.inputs()
archive = Path('RI-LM-002-R2.zip')
files = {'START-R2.cmd':'START-R2.cmd', 'R2_README.txt':'README.txt'}
for name in ['pilot.py', 'run_r2.py', 'test_r2.py', 'key.json', 'trials.json', 'PLAN.md', 'R2_PLAN.md']:
    files[name] = 'study/' + name
with zipfile.ZipFile(archive, 'x') as z:
    for name, target in files.items():
        raw = (here/name).read_bytes().replace(b'\r\n',b'\n')
        if name.endswith(('.cmd','.txt')):
            raw = raw.replace(b'\n',b'\r\n')
        z.writestr(zipfile.ZipInfo(target), raw)
    text = (here/'README.md').read_text(encoding='utf-8')
    rubric = text.split('## Review\n')[1].split('## Reproduction')[0]
    z.writestr(zipfile.ZipInfo('study/RUBRIC.md'), '# Original explanation and choice rubric\n' + rubric)
print(archive, hashlib.sha256(archive.read_bytes()).hexdigest())
