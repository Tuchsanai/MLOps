"""Pages 11-14: one use case for each row of the git reset table on page 10.

Same scene as cases.py. The repository column holds the commits, and HEAD and main
travel along them. Mint lines in a file are not in the commit that main points to.
"""
from art import (EDGE, HEAD, MAIN, NAVY, WHITE, base, boxdraw, circle, code, group, hot, ink,
                 part, path, rect, slant, txt)
from cases import C, GREY, S, TYPING, W, badge, board, gone, height, picture, sheet, strip
from graph import Branch, Commit, HALO, HISTORY, Head, badge as head_label, connect, tag
from sources import output
from zones import GOLD, MINT, moving

README, POSTCODES, MAP = 'README.md', 'postcodes.txt', 'map.txt'
TOP, NODES, R = 284, 368, 22
THREE, FOUR = (1262, 1365, 1468), (1274, 1348, 1422, 1496)


def cat_file(section, command, occurrence=1):
    return output(section, command, occurrence)


# ---- the repository column ---------------------------------------------------------------
def lane(names, at, *, xs=THREE, lost=(), target='', label='', side=None, delay=0, detached='', bare=()):
    """Commits from old to new. at: where main points. lost: no longer in the history of main.

    target and label mark the commit that the command names. side: (branch, commit) below a node.
    detached: the commit that HEAD points to directly, while main stays at its own.
    """
    place = dict(zip(names, xs))
    a = ''
    if target:
        x = place[target]
        b = circle(x, NODES, R+9, 'none', '#e0a100', 6)
        if label:
            w = len(label)*(17 if label.isascii() else 19)+18
            x = min(max(x, 1221+w/2), 1546-w/2)
            b += rect(x-w/2, 425, w, 33, GOLD, ink, 2.5, 6) + (code if label.isascii() else txt)(x, 450, label, 27, fill=NAVY)
        a += part('target', b, 250)
    for name, x in place.items():
        sha, parent, color = HISTORY[name]
        b = ''
        if parent in place:
            b += connect(Commit(parent, place[parent], NODES, R), Commit(name, x, NODES, R), color)
        b += circle(x, NODES, R+4, HALO[color]) + circle(x, NODES, R, color)
        b += code(x, NODES+9, name.split('@')[0], 25 if len(name.split('@')[0]) == 1 else 22, WHITE)
        if len(names) < 4 and name not in bare and not (side and side[1] == name):
            b += code(x, 414, sha, 18, color)
        a += part('node-'+name, group(b, extra='opacity=".42"') if name in lost else b, delay if name in lost else 0)
    if side:
        branch, name = side
        x = place[name]
        b = Branch(branch, name, x, 441, 156, 36, 22)
        a += part('side', connect(b, Commit(name, x, NODES, R), HISTORY[name][2]) + tag(b, False), 200)
    node = Commit(at, 0, NODES, R)
    main, head = Branch('main', at, 0, 301, 92, 32, 23), Head('main', 0, 236, 80, 34, 24)
    refs = connect(head, main, HEAD, pointing_at_active=True) + head_label(head)
    refs += connect(main, node, EDGE, active=True) + tag(main, True)
    if detached:
        b = connect(main, node, HISTORY[at][2]) + tag(main, False)
        a += part('main-stays', group(b, place[at], 0, extra=f'data-branch="main" data-target="{at}"'))
        main, node = None, Commit(detached, 0, NODES, R)
        head = Head(detached, 0, 301 if place[at]-place[detached] > 99 else 237, 76, 34, 23)
        refs = connect(head, node, HEAD) + head_label(head)
        return a + moving('refs', group(refs, extra=f'data-head="{detached}"'), place[detached], 0, delay)
    attrs = f'data-head="main" data-branch="main" data-target="{at}"'
    return a + moving('refs', group(refs, extra=attrs), place[at], 0, delay)


def log(*rows, lost=()):
    """What each commit is about, like git log but from old to new."""
    a = ''
    for i, (name, message) in enumerate(rows):
        y, color = 486+36*i, HISTORY[name][2]
        b = circle(1240, y, 16, color) + code(1240, y+7, name.split('@')[0], 19 if len(name.split('@')[0]) == 1 else 16, WHITE)
        b += code(1264, y+9, message, 25, ink, anchor='start', width=276 if len(message) > 18 else 0)
        if name in lost:
            b = group(b, extra='opacity=".55"') + path(f'M1262 {y+2}H{min(1540, 1268+round(len(message)*15.3))}', stroke=HEAD, w=3.5)
        a += part('log-'+name, b)
    return a


def message(section, sha, command='git log --oneline -3', occurrence=1):
    return next(row.split(' ', 1)[1] for row in output(section, command, occurrence) if row.startswith(sha))


def named(section, *names, command='git log --oneline -3', occurrence=1):
    return [(n, message(section, HISTORY[n][0], command, occurrence)) for n in names]


# ---- the two columns of files -------------------------------------------------------------
def files(key, x, items, label, color, *, fly=False, delay=0, width=270):
    """items: (name, rows, wrong, new) or (name, None, text, 0) for a missing file."""
    a, flight, y = '', '', TOP
    for name, rows, wrong, new, *marks in items:
        if rows is None:
            a += part(f'{key}-{name}', group(gone(1, wrong), x, y), delay)
            y += height(1)+12
            continue
        pitch = 28 if len(items) > 1 else 39 if len(rows) < 6 else 34 if len(rows) < 7 else 31
        drawing = sheet(name, rows, wrong, new, pitch, *marks)
        if fly:
            flight += moving(f'copy-{key}-{name}', drawing, x, y, delay, effect='fly')
        else:
            a += part(f'{key}-{name}', group(drawing, x, y))
        y += height(len(rows), pitch)+10
    return a + part(key+'-state', badge(x, label, color, width), delay+700 if fly else delay, 'pop'), flight


def waiting(key, name):
    """The starting point of a sheet that the next click copies out of the repository."""
    return moving(f'copy-{key}-{name}', '', C, NODES, effect='fly')


def typed(*commands, after='', good=True):
    """Up to three related commands, with an optional line from the last one."""
    first, pitch, size = (633, 34, 29) if len(commands) == 3 else (645, 46, 36)
    a, delay = '', 0
    for i, command in enumerate(commands):
        y = first+pitch*i
        a += path(f'M66 {y-25}l13 13-13 13', stroke=hot, w=6)
        a += part(f'command-{i}', code(100, y, command, size, MINT if command.startswith('git add') else base,
                                       anchor='start'), delay, 'type')
        delay += len(command)*TYPING + 200
    if after:
        x = 150 + max(len(c) for c in commands)*(17.8 if size == 29 else 22.1)
        draw = code if after.isascii() else txt
        a += part('printed-0', draw(round(x), y, after, 29, fill=MINT if good else '#ffcedd', anchor='start',
                                    maxw=round(1535-x)), delay)
    return boxdraw(slant(37, 602, 1528, 112, 12), a, 'terminal', ink, 0, 4)


SCOPES = {
    '7b804db': ('commit 8', MINT), '9fd20f3': ('commit R', MINT), '--no-commit': ('ยังไม่ commit', GOLD),
    '--soft': ('เก็บงานไว้', GOLD), '--hard': ('ปรับไฟล์ด้วย', GOLD),
    'HEAD~1': ('ถอย 1 commit', MINT), 'HEAD~3': ('ถอย 3 commit', MINT),
    'e39464d': ('ไปที่ commit 6', MINT), 'origin/main': ('ตำแหน่งบน GitHub', MINT),
}


def command(line, printed='', out=640):
    """printed: what Git answers, shown with the result."""
    return strip(line, [(arg, *SCOPES[arg]) for arg in line.split() if arg in SCOPES],
                 [printed] if printed else (), (MINT,), out)


def scene(name, repo, work, stage, extra=''):
    return picture(name) + board(repo + work[0] + stage[0], extra=work[1]+stage[1]+extra)


SAME, KEPT = ('เหมือน commit 6', MINT), ('ไฟล์ไม่เปลี่ยน', WHITE)


# ---- page 11: --soft ------------------------------------------------------------------------
def amend(beat):
    """1 commit 6 has a poor message, 2 command, 3 back at 5 with the work staged, 4 commit again."""
    s = 'back soft'
    rows, before = output(s, 'git show :README.md'), output(s, 'git show HEAD:README.md')
    new = [row for row in rows if row not in before] if beat == 3 else []
    work = files('work', W, [(README, rows, (), new)], *(KEPT if beat == 3 else SAME if beat < 3 else ('commit แล้ว', MINT)))
    stage = files('stage', S, [(README, rows, (), new)], *(('งานรอ commit', GOLD) if beat == 3 else SAME if beat < 3 else ('commit แล้ว', MINT)))
    old = named(s, '5', '6')
    if beat < 4:
        lost = ('6',) if beat == 3 else ()
        repo = lane(('4', '5', '6'), '5' if beat == 3 else '6', lost=lost, target='5' if beat == 2 else '',
                    label='HEAD~1') + log(*old, lost=lost)
    else:
        repo = lane(('4', '5', '6′@new'), '6′@new') + log(old[0], *named(s, '6′@new', command='git log --oneline -2', occurrence=2))
    line = {1: strip('git log --oneline -2', rows=output(s, 'git log --oneline -2'), colors=(GOLD, base), out=700),
            4: strip('git commit -m "Add run command"')}.get(beat) or command('git reset --soft HEAD~1')
    return scene('soft-oops' if beat < 3 else 'soft-ok' if beat == 3 else 'soft-done', repo, work, stage) + line


def join(beat):
    """1 three small commits, 2 command, 3 all three areas staged, 4 one commit."""
    s = 'back join'
    rows, before = output(s, 'git show :postcodes.txt'), output(s, 'git show HEAD:postcodes.txt')
    new = [row for row in rows if row not in before]
    item = [(POSTCODES, rows, (), new if beat == 3 else ())]
    work = files('work', W, item, *(KEPT if beat == 3 else ('commit ครบแล้ว', MINT)))
    stage = files('stage', S, item, *(('งานรอ commit', GOLD) if beat == 3 else ('commit ครบแล้ว', MINT)))
    small = ('W1@6', 'W2@6', 'W3@6')
    if beat < 4:
        lost = small if beat == 3 else ()
        repo = lane(('6', *small), '6' if beat == 3 else 'W3@6', xs=FOUR, lost=lost,
                    target='6' if beat == 2 else '', label='HEAD~3')
        repo += log(*named(s, *small, command='git log --oneline -4'), lost=lost)
    else:
        repo = lane(('5', '6', 'S@6'), 'S@6') + log(*named(s, '6', 'S@6', command='git log --oneline -2'))
    line = {1: strip('git log --oneline -3', rows=output(s, 'git log --oneline -3'), colors=(GOLD,)*3, out=700),
            4: strip('git commit -m "Add three areas"')}.get(beat) or command('git reset --soft HEAD~3')
    return scene('join-many' if beat < 3 else 'soft-ok' if beat == 3 else 'join-one', repo, work, stage) + line


# ---- page 12: no option ---------------------------------------------------------------------
def split(beat):
    """1 one commit, two subjects, 2 command, 3 both files unstaged, 4 and 5 commit one at a time."""
    s = 'back split'
    full = {n: output(s, 'cat '+n) for n in (README, POSTCODES)}
    clean = {n: output(s, 'git show :'+n) for n in (README, POSTCODES)}
    extra = {n: [row for row in full[n] if row not in clean[n]] for n in full}
    done = {1: full, 2: full, 3: clean, 4: {README: clean[README], POSTCODES: full[POSTCODES]}, 5: full}[beat]
    work = files('work', W, [(n, full[n], (), extra[n] if beat > 2 and done[n] is clean[n] else ()) for n in full],
                 *({3: KEPT, 4: ('เหลือ README.md', WHITE)}.get(beat, ('commit ครบแล้ว', MINT))))
    stage = files('stage', S, [(n, done[n], (), ()) for n in full],
                  *({3: SAME, 4: ('เหมือน commit U1', MINT)}.get(beat, ('commit ครบแล้ว', MINT))), fly=beat == 3, delay=150 if beat == 3 else 0)
    flight = waiting('stage', README) + waiting('stage', POSTCODES) if beat == 2 else ''
    if beat < 4:
        lost = ('U@6',) if beat == 3 else ()
        repo = lane(('5', '6', 'U@6'), '6' if beat == 3 else 'U@6', lost=lost, target='6' if beat == 2 else '', label='HEAD~1')
        repo += log(*named(s, '6', 'U@6', command='git log --oneline -2'), lost=lost)
    else:
        names = ('6', 'U1@split', 'U2@split')[:beat-2]
        repo = lane(names, names[-1]) + log(*named(s, *names))
    line = {1: strip('git show --stat --oneline HEAD', rows=[row.strip() for row in output(s, 'git show --stat --oneline HEAD')[1:3]], colors=(MINT, MINT), out=1030),
            4: typed('git add postcodes.txt', 'git commit -m "Add Phaya Thai"'),
            5: typed('git add README.md', 'git commit -m "Explain areas"')}.get(beat) or command('git reset HEAD~1')
    return scene({1: 'split-mixed', 2: 'split-mixed', 3: 'split-two', 4: 'split-one', 5: 'split-done'}[beat], repo, work, stage, flight) + line


# ---- page 13: --hard ------------------------------------------------------------------------
def discard(beat):
    """1 a wrong commit and a wrong edit, 2 command, 3 everything is commit 6 again."""
    s = 'back hard'
    good = output(s, 'cat '+POSTCODES, 2)
    now, index = output(s, 'cat '+POSTCODES), output(s, 'git show :'+POSTCODES)
    if beat < 3:
        work = files('work', W, [(POSTCODES, now, now[3:], ())], 'ผิดสองบรรทัด', HILITE)
        stage = files('stage', S, [(POSTCODES, index, index[3:], ())], 'ผิดหนึ่งบรรทัด', HILITE)
    else:
        work = files('work', W, [(POSTCODES, good, (), ())], *SAME, fly=True, delay=150)
        stage = files('stage', S, [(POSTCODES, good, (), ())], *SAME, fly=True, delay=150)
        y = TOP+height(3, 39)+40
        b = code(W-143, y, now[4], 27, '#a10042', anchor='start', extra='opacity=".6"')
        b += path(f'M{W-148} {y-6}l{len(now[4])*16.6+14:.0f} -5', stroke=HEAD, w=4)
        b += txt(W-143, y+42, 'ไม่เคย commit กู้คืนไม่ได้', 27, 1, HEAD, 'start')
        work = work[0]+part('lost', b, 900), work[1]
    flight = waiting('work', POSTCODES)+waiting('stage', POSTCODES) if beat == 2 else ''
    lost = ('T@6',) if beat == 3 else ()
    repo = lane(('5', '6', 'T@6'), '6' if beat == 3 else 'T@6', lost=lost, target='6' if beat == 2 else '', label='e39464d')
    repo += log(*named(s, '6', 'T@6'), lost=lost)
    line = command('git reset --hard e39464d') if beat > 1 else strip(
        'git log --oneline -2', rows=output(s, 'git log --oneline -2'), colors=(HILITE, base), out=700)
    return scene('hard-oops' if beat < 3 else 'hard-ok', repo, work, stage, flight) + line


def move(beat):
    """1 a commit on the wrong branch, 2 name it, 3 take main back."""
    s = 'back branch'
    rows = output(s, 'cat '+MAP)
    if beat < 3:
        item = [(MAP, rows, (), ())]
        work = files('work', W, item, 'เหมือน commit D', HILITE)
        stage = files('stage', S, item, 'เหมือน commit D', HILITE)
    else:
        item = [(MAP, None, 'ไม่มี map.txt', 0)]
        work, stage = files('work', W, item, *SAME), files('stage', S, item, *SAME)
    side = ('area-map', 'D@6') if beat > 1 else None
    repo = lane(('5', '6', 'D@6'), '6' if beat == 3 else 'D@6', side=side)
    repo += log(*named(s, '6', 'D@6', command='git log --oneline -2'))
    line = (strip('git log --oneline -2', rows=output(s, 'git log --oneline -2'), colors=(HILITE, base), out=700) if beat == 1
            else strip('git branch area-map', [('area-map', 'branch ใหม่', MINT)]) if beat == 2 else command('git reset --hard HEAD~1'))
    return scene('branch-wrong' if beat < 3 else 'branch-ok', repo, work, stage) + line


# ---- page 14: bring a commit back -----------------------------------------------------------
def recover(beat, github):
    """github: 1 main is behind, 2 command, 3 back. Otherwise 1 not in the log, 2 reflog, 3 command, 4 back."""
    s = 'back github' if github else 'back reflog'
    short = output('file versions', 'git show HEAD~1:README.md')
    full = output(s, 'cat '+README, 2 if github else 1)
    last = 3 if github else 4
    back = beat == last
    rows = full if back else short
    state = SAME if back else ('เหมือน commit 5', HILITE)
    work = files('work', W, [(README, rows, (), ())], *state, fly=back, delay=150 if back else 0)
    stage = files('stage', S, [(README, rows, (), ())], *state, fly=back, delay=150 if back else 0)
    flight = waiting('work', README)+waiting('stage', README) if beat == last-1 else ''
    hidden = ('6',) if not github and not back else ()
    repo = lane(('4', '5', '6'), '6' if back else '5', lost=hidden, side=('origin/main', '6') if github else None,
                target='6' if not github and beat in (2, 3) else '', label='e39464d')
    repo += log(*named('back soft', '5', '6'), lost=hidden)
    if github:
        line = (strip('git log --oneline -2', rows=output(s, 'git log --oneline -2'), out=700) if beat == 1
                else command('git reset --hard origin/main'))
    else:
        line = {1: strip('git log --oneline -2', rows=output(s, 'git log --oneline -2'), out=700),
                2: strip('git reflog -2', rows=output('reflog', 'git reflog -2'), colors=(base, GOLD), out=520),
                }.get(beat) or command('git reset --hard e39464d')
    picture_name = {1: 'lost', 2: 'cloud', 3: 'found'}[beat] if github else {1: 'lost', 2: 'notebook', 3: 'notebook', 4: 'found'}[beat]
    return scene(picture_name, repo, work, stage, flight) + line


HILITE = '#ffcedd'
