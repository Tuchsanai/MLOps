"""LAB 4 release names and file excerpts shared across the comic panels."""
from sources import output

PREVIEW, STABLE, PATCH = output('lab4 7ช', 'git tag')
GREP = 'grep 10140 postcodes.txt'
DETACH = 'git switch --detach ' + STABLE
MISSPELT = output('lab4 5ก', GREP)[0]
CORRECTED = output('lab4 6ข', 'git diff')[9][1:]
# The uncommitted line is recorded in the diff after the stash is popped.
PENDING = output('lab4 7ง', 'git diff')[-1][1:]
STASH = output('lab4 4ค', 'git stash list')[0].split(':', 1)[0]
