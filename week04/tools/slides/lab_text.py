"""Rewrite data/lab1-4.txt from the recorded runs in rec/. Run after tools/labs/run.py."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ESC = re.compile(r'\x1b\][^\x07]*\x07|\x1b\[[0-9;?]*[A-Za-z]|\x1b[=>]|\x1b\([A-Z]')
PROMPT = re.compile(r'^root@devtools:\S*# ?$')
WAIT = 'hint: Waiting for your editor to close the file... '  # Git wipes this line on the real screen

for n in (1, 2, 3, 4):
    out = []
    for step in json.loads((ROOT/f'rec/lab{n}.rec.json').read_text(encoding='utf-8'))['steps']:
        out.append('=== '+step['n'])
        for c in step['cmds']:
            out.append('$ '+c['cmd'])
            if '\x1b[?1049h' in c['raw']:
                out.append('(opens nano)')
                continue
            rows = ESC.sub('', c['raw']).replace('\r\n', '\n').replace('\r', '').split('\n')
            out += [r.replace(WAIT, '') for r in rows[c['cmd'].count('\n')+1:] if not PROMPT.match(r)]
    (ROOT/f'data/lab{n}.txt').write_text('\n'.join(out)+'\n', encoding='utf-8', newline='\n')
