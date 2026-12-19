import json
import subprocess
from pathlib import Path
from audit import assess,controls,need

controls()
published = Path('../RI_SELECTIVE_REVALIDATION_REPLAY.json').read_bytes()
need(subprocess.check_output(['node','../selective_revalidation.js'])==published,'published')
data = json.loads(subprocess.check_output(['node','original.js']))
table = data.pop('rows')
data.update(assess(len(data['inputs']),len(data['names']),table.__getitem__))
print(json.dumps(data,indent=2))
