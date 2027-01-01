"""Reader results and the change to clean.py in the nine-commit case."""
from sources import output
from story import ADDRESS, RUN

SHOW = 'git show 7b804db'
DIFF = output('case find', SHOW)
MESSAGE = next(row.strip() for row in DIFF if row.startswith('    '))
ADDED = next(row for row in DIFF if row.startswith('+ '))
REMOVED = next(row for row in output('case no-commit', 'git diff --staged') if row.startswith('- '))
FILE = next(row.split('/', 1)[1] for row in DIFF if row.startswith('+++ '))


def reading(section, occurrence=1):
    line = output(section, RUN, occurrence)[0]
    value = line.split()[1]
    return value, value == ADDRESS
