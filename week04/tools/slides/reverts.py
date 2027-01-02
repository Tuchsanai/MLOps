"""Pages 17, 19 and 20: git revert on the nine commits of the opening case.

Same scene as resets.py. main only moves forward here: a revert adds a commit.
"""
from art import HEAD, base, code, part, rect
from case import reading
from cases import S, W, strip
from resets import FOUR, HILITE, KEPT, command, files, lane, log, scene, typed
from sources import output
from story import RUN
from zones import GOLD, MINT

CLEAN, POSTCODES = 'clean.py', 'postcodes.txt'
SHORT = {'R@9': 'Revert "Keep dark…"', '+@R': 'Reapply "Keep dark…"', 'C': 'Revert "Add Bang Rak"'}
LOG = {row.split(' ', 1)[0]: row.split(' ', 1)[1] for row in output('case conflict', 'git log --oneline -5')}


def source(rows):
    """clean.py on the narrow sheet: the comment goes to a line of its own, the indent is halved."""
    lines = []
    for row in rows:
        text, _, comment = row.partition('  # ')
        bare = text.lstrip()
        lines.append('\u00a0'*((len(text)-len(bare))//2) + bare)
        if comment:
            lines.append('\u00a0'*2 + '# ' + comment)
    return lines


WITH = source(output('case find', 'cat '+CLEAN))
WITHOUT = source(output('case revert', 'cat '+CLEAN))
CUT = [row for row in WITH if row not in WITHOUT]


def messages(*names, lost=()):
    from graph import HISTORY
    return log(*((n, SHORT.get(n) or LOG[HISTORY[n][0]]) for n in names), lost=lost)


def result(section, occurrence=1):
    """The badge above the files: what the program reads with these files."""
    value, ok = reading(section, occurrence)
    return f'อ่านเป็น {value}', MINT if ok else HILITE


def both(rows, wrong, label, *, new=(), stage=None):
    item = [(CLEAN, rows, wrong, new)]
    return files('work', W, item, *label), files('stage', S, item, *(stage or label))


def run(section, occurrence=1):
    rows = output(section, RUN, occurrence)
    ok = reading(section, occurrence)[1]
    return strip(RUN, rows=rows, colors=(MINT if ok else HILITE, base), out=620)


# ---- page 17: git revert <commit> ------------------------------------------------------------
def cancel(beat):
    """1 wrong result, 2 try 8, 3 try 7, 4 look into 8, 5 command, 6 commit R, 7 right again."""
    find, done = 'case find', 'case revert'
    names = ('6', '7', '8', '9')
    if beat < 6:
        good = beat == 3
        sheets = both(WITHOUT if good else WITH, CUT if beat in (4, 5) else (), result(find, {2: 2, 3: 3}.get(beat, 1)))
        detached = {2: '8', 3: '7'}.get(beat, '')
        repo = lane(names, '9', xs=FOUR, detached=detached, target='8' if beat in (4, 5) else '',
                    label='7b804db' if beat == 5 else 'ต้นเหตุ' if beat == 4 else '') + messages('7', '8', '9')
    else:
        sheets = both(WITHOUT, (), result(done), stage=('เหมือน commit R', MINT))
        repo = lane(('7', '8', '9', 'R@9'), 'R@9', xs=FOUR) + messages('8', '9', 'R@9')
    if beat == 1:
        line = run(find)
    elif beat in (2, 3):
        switch = ('git switch --detach 7b804db', 'git switch --detach f25d8a7')[beat-2]
        line = typed(switch, RUN, after=output(find, RUN, beat)[0], good=beat == 3)
    elif beat == 4:
        line = typed('git switch main', 'git show 7b804db', after=output(find, 'git show 7b804db')[-2].replace('    ', ' ', 1), good=False)
    elif beat == 7:
        line = run(done)
    else:
        line = command('git revert 7b804db', output(done, 'git revert 7b804db')[0] if beat == 6 else '')
    picture = ('letter-wrong', 'rev-find', 'rev-find', 'rev-find', 'rev-find', 'rev-minus', 'rev-minus')[beat-1]
    return scene(picture, repo, *sheets) + line


# ---- page 19: git revert <commit of a revert>, and --no-commit -------------------------------
def reapply(beat):
    """1 commit R took the work away, 2 command, 3 it is back in a new commit."""
    if beat < 3:
        sheets = both(WITHOUT, (), result('case revert'), stage=('เหมือน commit R', MINT))
        repo = lane(('7', '8', '9', 'R@9'), 'R@9', xs=FOUR, target='R@9' if beat == 2 else '', label='9fd20f3')
        repo += messages('8', '9', 'R@9')
    else:
        sheets = both(WITH, (), result('case reapply'), stage=('เหมือน commit +', MINT))
        repo = lane(('8', '9', 'R@9', '+@R'), '+@R', xs=FOUR) + messages('9', 'R@9', '+@R')
    line = (strip('git log --oneline -4', rows=output('case revert', 'git log --oneline -4')[:3], colors=(GOLD, base, base), out=700)
            if beat == 1 else command('git revert 9fd20f3', output('case reapply', 'git revert 9fd20f3')[0] if beat == 3 else ''))
    return scene('rev-minus' if beat < 3 else 'rev-plus', repo, *sheets) + line


def hold(beat):
    """1 main at 9, 2 command, 3 the inverse waits in the Staging Area, 4 commit it."""
    s = 'case no-commit'
    if beat < 3:
        sheets = both(WITH, CUT, result('case find'))
    else:
        sheets = both(WITHOUT, (), *((('ลบบรรทัดแล้ว', MINT),) if beat == 3 else (('commit แล้ว', MINT),)),
                      stage=('รอ commit', GOLD) if beat == 3 else ('commit แล้ว', MINT))
    if beat < 4:
        repo = lane(('6', '7', '8', '9'), '9', xs=FOUR, target='8' if beat == 2 else '', label='7b804db')
        repo += messages('7', '8', '9')
    else:
        repo = lane(('7', '8', '9', 'R@9'), 'R@9', xs=FOUR) + messages('8', '9', 'R@9')
    if beat == 3:
        removed = next(row for row in output(s, 'git diff --staged') if row.startswith('- '))
        line = strip('git diff --staged', rows=[removed.replace('    ', ' ', 1)], colors=(HILITE,), out=620)
    else:
        line = {1: run('case find'), 4: strip('git commit', rows=output(s, 'git commit')[:1], colors=(MINT,), out=420)}.get(beat)
        line = line or command('git revert --no-commit 7b804db')
    return scene({1: 'letter-wrong', 2: 'rev-find', 3: 'tray-minus', 4: 'rev-minus'}[beat], repo, *sheets) + line


# ---- page 20: conflict -----------------------------------------------------------------------
MARKED = output('case conflict', 'cat '+POSTCODES, 2)
CLASH = [row if len(row) < 20 else row[:17]+'…' for row in MARKED]
MARKS = [row for row in CLASH if row[:3] in ('<<<', '===', '>>>')]


def clash(beat):
    """1 before, 2 conflict, 3 edit, 4 continue, 5 the same conflict again, 6 abort."""
    s = 'case conflict'
    before, fixed = output(s, 'cat '+POSTCODES), output('case continue', 'cat '+POSTCODES)
    rak = [before[2]]
    five = ('5', '7', '8', '9')
    waiting = [(POSTCODES, None, 'รอแก้ conflict', 0)]
    if beat in (1, 6):
        label = ('เหมือน commit 9', MINT)
        sheets = (files('work', W, [(POSTCODES, before, rak if beat == 1 else (), ())], *label),
                  files('stage', S, [(POSTCODES, before, (), ())], *label))
    elif beat in (2, 5):
        sheets = (files('work', W, [(POSTCODES, CLASH, (), (), MARKS)], 'เกิด conflict', HILITE),
                  files('stage', S, waiting, 'ยังไม่พร้อม', HILITE))
    else:
        done = beat == 4
        sheets = (files('work', W, [(POSTCODES, fixed, (), ())], *(('commit แล้ว', MINT) if done else ('แก้ไขแล้ว', MINT))),
                  files('stage', S, [(POSTCODES, fixed, (), ())] if done else waiting, *(('commit แล้ว', MINT) if done else ('รอ git add', GOLD))))
    if beat == 4:
        repo = lane(('7', '8', '9', 'C'), 'C', xs=FOUR) + messages('8', '9', 'C')
    else:
        repo = lane(('5', '6', '7', '8', '9'), '9', xs=FIVE, target='5' if beat < 6 else '', label='5687d52') + messages('5', '7', '9')
    conflict = output(s, 'git revert 5687d52')[1]
    line = {1: strip('git log --oneline -1 5687d52', rows=output(s, 'git log --oneline -1 5687d52'), colors=(HILITE,), out=930),
            3: strip('cat '+POSTCODES, rows=fixed[-2:], colors=(MINT, MINT), out=620),
            4: typed('git add postcodes.txt', 'git revert --continue', after=output('case continue', 'git revert --continue')[0], good=True),
            6: typed('git revert --abort', 'git log --oneline -1', after=output(s, 'git log --oneline -1')[0], good=True)}.get(beat)
    line = line or strip('git revert 5687d52', rows=conflict.split(': '), colors=(HILITE, base), out=640)
    return scene({1: 'rev-find', 2: 'conflict', 3: 'conflict-fix', 4: 'rev-minus', 5: 'conflict', 6: 'conflict-back'}[beat], repo, *sheets) + line


FIVE = (1250, 1313, 1376, 1439, 1502)
