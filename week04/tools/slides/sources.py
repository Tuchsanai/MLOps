"""Use the local teaching transcript verbatim. Sections are split at '=== '."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / 'data'
SECTIONS = {}
for name in ('story', 'theory', 'theory2', 'theory3', 'theory4', 'theory5', 'case', 'forms', 'lab1', 'lab2', 'lab3', 'lab4'):
    for value in ('\n'+(DATA/(name+'.txt')).read_text(encoding='utf-8')).split('\n=== ')[1:]:
        title, *rows = value.splitlines()
        # LAB sections carry the LAB: 'lab2 5ข'. Theory sections keep their own name.
        SECTIONS[f'{name} {title}' if name.startswith('lab') else title] = rows
DIGITS = json.loads((DATA/'digits.json').read_text(encoding='utf-8'))['letter']


def output(section, command, occurrence=1):
    lines=SECTIONS[section]
    start=[n for n,line in enumerate(lines) if line=='$ '+command][occurrence-1]+1
    end=next((n for n in range(start,len(lines)) if lines[n].startswith('$ ') or lines[n]=='[end]'),len(lines))
    return lines[start:end]


POSTCODES=output('restore index','cat postcodes.txt',2)  # main at commit 6 and one more area
AREAS=output('switch','cat postcodes.txt',2)  # add-area at A3; A1 has 3 lines, A2 has 4
PHAYA=output('stash','tail -1 postcodes.txt')[0]
