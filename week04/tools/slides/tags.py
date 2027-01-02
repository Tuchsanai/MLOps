"""Pages 23-27: git tag and git stash, one story that goes on from commit R (data/theory5.txt).

v0.1 is always commit 6 and v1.0 always commit R. Tags change no file, so pages 23-25
give the whole board to the history. Pages 26 and 27 use the scene of resets.py again.
"""
from art import (EDGE, HEAD, MAIN, NAVY, SIDE, WHITE, base, boxdraw, circle, code, group, hot, ink,
                 path, part, rect, slant, txt)
from areas import REPO, WORK
from cases import GREY, S, TYPING, W, badge, board, gone, height, picture, sheet, strip
from graph import (Branch, Commit, HALO, HISTORY, Head, arrow, badge as head_label, connect, graph,
                   tag as branch_label)
from release import label, tag
from resets import HILITE, NODES, R, THREE, TOP, files, lane, log, typed
from sources import output
from zones import GOLD, MINT, moving

README, POSTCODES, MEMO = 'README.md', 'postcodes.txt', 'memo.txt'
FIRST, LAST = output('ver tag', 'git tag')
GITHUB = 1396
RELEASED = ('6', '7', '8', '9', 'R@9')


def scene(name, edges, content, line, extra=''):
    return picture(name) + board(content, edges, extra) + line


def answer(command, row, color=MINT, scopes=()):
    """A command with one long line of output under it."""
    a = path('M66 620l13 13-13 13', stroke=hot, w=6)
    a += part('command', code(100, 645, command, 38, base, anchor='start'), effect='type')
    a += part('printed-0', code(100, 693, row, 27, color, anchor='start', maxw=1420), len(command)*TYPING+120)
    return boxdraw(slant(37, 602, 1528, 112, 12), a, 'terminal', ink, 0, 4)


# ---- the history across the board --------------------------------------------------------
def versions(xs, y, main, head, *, lead=True, tags=(), ring=''):
    """Commits 6 to R. tags: names in place, in the order they were made."""
    place = dict(zip(RELEASED, xs))
    a = ''
    if lead:
        a += rect(545, y-26, 90, 52, '#dfefed', MAIN, 3.5, 26, 'stroke-dasharray="8 6"')
        a += code(590, y+9, '1…5', 26, MAIN) + arrow(635, y, xs[0]-32, y, MAIN)
    if ring:
        a += part('ring', circle(place[ring], y, 43, 'none', '#e0a100', 6), 250)
    nodes = [Commit(n, x, y, 32, 20) for n, x in place.items()]
    stacked = head[0] == main
    a += graph('versions', nodes, [Branch('main', 'R@9', main, y, 104, 46, 27)], Head('main', *head, 92, 42, 28))
    for name in tags:
        target = nodes[0] if name == FIRST else nodes[-1]
        side = 78 if stacked and name == FIRST else -78
        a += tag(name, name, target, target.x+side, y-88, w=132, h=54, fs=29)
    return a


WIDE = dict(xs=(705, 815, 925, 1035, 1145), y=348, main=1300, head=(1462, 348))


def note(big, small, color=NAVY):
    return part('note', txt(1036, 497, big, 40, 1, color) + txt(1036, 551, small, 32), 200)


def name_it(beat):
    """1 the result is right, 2 command, 3 v1.0, 4 command for an old commit, 5 v0.1, 6 list."""
    first = 'git tag -a v1.0 -m "First version"'
    older = 'git tag -a v0.1 -m "Version from Kong" e39464d'
    tags = ((), (), (LAST,), (LAST,), (LAST, FIRST), (LAST, FIRST))[beat-1]
    a = versions(**WIDE, tags=tags, ring={2: 'R@9', 4: '6'}.get(beat, ''))
    a += note(*{1: ('โปรแกรมอ่านถูกแล้ว', 'อ่านรหัสบนซองได้ 10520 พร้อมส่งให้ไปรษณีย์ใช้'),
                2: ('ไม่ระบุ commit', 'tag จะอยู่ที่ commit ปัจจุบัน คือ commit R'),
                3: (f'{LAST} = commit R', 'เรียกชื่อ version แทนรหัส 9fd20f3 ได้แล้ว'),
                4: ('ระบุรหัส e39464d ต่อท้าย', 'tag จะอยู่ที่ commit 6 โดยไม่ต้องย้าย HEAD'),
                5: (f'{FIRST} = commit 6', 'งานที่ก้องส่งมอบให้มิน'),
                6: ('สอง version พร้อมข้อความกำกับ', 'ถ้าไม่ใส่ -n จะแสดงเฉพาะชื่อ')}[beat])
    rows = output('ver tag', 'python reader.py')
    line = {1: strip('python reader.py', rows=rows, colors=(MINT, base), out=620),
            6: strip('git tag -n', rows=[' '.join(row.split()).replace(' ', '   ', 1) for row in output('ver tag', 'git tag -n')],
                     colors=(GOLD, GOLD), out=460)}.get(beat)
    if not line:
        command, name = (first, 'v1.0') if beat < 4 else (older, 'v0.1')
        message = command.split('"')[1]
        scopes = [(name, 'ชื่อ version', GOLD), (f'"{message}"', 'ข้อความกำกับ', MINT)]
        line = strip(command, scopes + ([('e39464d', 'commit 6', HILITE)] if beat > 3 else []))
    return scene(('tag-ready', 'tag-ready', 'tag-on', 'tag-on', 'tag-two', 'tag-two')[beat-1], ((REPO, 520),), a, line)


def compare(beat):
    """1 two versions, 2 the commits between them, 3 the files that differ."""
    a = versions(**WIDE, tags=(LAST, FIRST))
    log_, stat = 'git log --oneline v0.1..v1.0', 'git diff --stat v0.1 v1.0'
    if beat == 1:
        a += note('ลูกค้าถามว่า version ใหม่มีอะไรเพิ่ม', 'ใช้ชื่อ tag ตอบได้ ไม่ต้องจำรหัส commit')
        line = strip('git tag -n', rows=[' '.join(row.split()).replace(' ', '   ', 1) for row in output('ver tag', 'git tag -n')],
                     colors=(GOLD, GOLD), out=460)
    elif beat == 2:
        b = path('M775 422v12H1185v-12M980 434v10', stroke=MAIN, w=5)
        for i, (name, row) in enumerate(zip(reversed(RELEASED[1:]), output('ver compare', log_))):
            y = 470+32*i
            b += circle(745, y-8, 14, MAIN) + code(745, y-2, name.split('@')[0], 17, WHITE)
            b += code(772, y, row, 25, NAVY, anchor='start')
        a += part('between', b, 300)
        line = strip(log_, [('v0.1..v1.0', 'หลัง v0.1 จนถึง v1.0', GOLD)])
    else:
        new = [row for row in output('ver compare', 'git diff v0.1 v1.0') if row.startswith('+1')]
        b = code(760, 478, POSTCODES, 31, NAVY)
        for i, row in enumerate(new):
            b += rect(600, 492+42*i, 320, 37, MINT, r=4) + code(760, 519+42*i, '+ '+row[1:], 26, MAIN)
        b += code(1240, 478, 'clean.py', 31, NAVY) + txt(1240, 520, 'เหมือนเดิม', 32, 1, MAIN)
        b += txt(1240, 560, 'commit R ยกเลิก commit 8 แล้ว', 27)
        a += part('between', b, 300)
        line = strip(stat, rows=[row.strip() for row in output('ver compare', stat)], colors=(MINT, base), out=870)
    return scene('tag-compare', ((REPO, 520),), a, line)


# ---- GitHub ------------------------------------------------------------------------------
def _cloud():
    d = 'M-47 28C-84 28 -84 -16 -53 -18C-46 -44 -13 -44 2 -29C20 -48 52 -37 53 -15C86 -12 82 28 49 28Z'
    return group(path(d, '#daefff', ink, 2.6), GITHUB, 300, 1.75) + txt(GITHUB, 312, 'commit 1…R', 32, 1, NAVY)


def send(beat):
    """1 git push sends no tag, 2 command, 3 one tag, 4 command, 5 the rest."""
    a = versions((590, 695, 800, 905, 1010), 400, 1130, (1130, 318), lead=False, tags=(LAST, FIRST)) + _cloud()
    sent = {3: (LAST,), 4: (LAST,), 5: (LAST, FIRST)}.get(beat, ())
    slots = {LAST: (GITHUB, 428), FIRST: (GITHUB, 515)}
    starts = {LAST: (932, 312), FIRST: (668, 312)}
    flight = ''
    for name, (x, y) in slots.items():
        drawing = label(name, 0, 0, w=178, h=68, fs=36, angle=-3)
        if name in sent:
            flight += moving('send-'+name, drawing, x, y, 150, effect='fly')
        else:
            a += part('slot-'+name, rect(x-95, y-34, 190, 68, 'none', '#a9a5b0', 3.5, 8, 'stroke-dasharray="11 9"')
                      + txt(x, y+11, f'ไม่มี {name}', 29, 1, GREY))
            flight += moving('send-'+name, '', *starts[name], effect='fly')
    a += part('hint', txt(868, 535, {1: 'GitHub มี commit ครบ แต่ยังไม่มี tag', 2: 'ระบุชื่อ tag ที่ต้องการส่ง', 3: f'GitHub ได้รับ {LAST}',
                                     4: 'ส่งทุก tag ที่ GitHub ยังไม่มี', 5: 'GitHub มีครบทั้งสอง version'}[beat], 36, 1, NAVY))
    pushed = lambda command: [row.strip() for row in output('ver push', command) if 'new tag' in row]
    one, rest = 'git push origin v1.0', 'git push origin --tags'
    line = {1: strip('git push', rows=output('ver push', 'git push'), colors=(HILITE,), out=420),
            2: strip(one, [('v1.0', 'tag ที่ส่ง', GOLD)]), 3: strip(one, [('v1.0', 'tag ที่ส่ง', GOLD)], pushed(one), (MINT,), 720),
            4: strip(rest, [('--tags', 'ทุก tag', GOLD)]), 5: strip(rest, [('--tags', 'ทุก tag', GOLD)], pushed(rest), (MINT,), 760)}[beat]
    picture_name = ('tag-send', 'tag-send', 'tag-half', 'tag-half', 'tag-sent')[beat-1]
    return scene(picture_name, ((REPO, 520), ('GitHub', 1236)), a, line, flight)


# ---- page 26: git stash ------------------------------------------------------------------
def drawer(x, y, s):
    a = path('M-49 -3L-35 -23H35L49 -3V30H-49Z', '#a5cee0', ink, 4)
    a += path('M-49 -3H-18L-13 3H13L18 -3H49V32H-49Z', hot, ink, 4) + rect(-19, 12, 38, 6, ink, r=3)
    return group(a, x, y, s)


SHELF = ((WORK, 520), ('stash', 880), (REPO, 1214))


def ahead():
    """main has gone on to N, and v1.0 stays at R."""
    a = lane(('9', 'R@9', 'N'), 'N', xs=THREE, bare=('9', 'R@9'))
    a += tag('stable', LAST, Commit('R@9', THREE[1], NODES, R), THREE[1]-62, 436, w=112, h=44, fs=25)
    return a + log(('R@9', 'Revert "Keep dark…"'), ('N', 'Add Min Buri'))


def shelve(beat):
    """1 refused, 2 git stash, 3 -u, 4 list, 5 pop, 6 drop."""
    s = 'ver stash'
    work = ['…'] + output(s, 'tail -3 '+POSTCODES)
    clean = ['…'] + output(s, 'tail -2 '+POSTCODES)
    note_, new = output(s, 'cat '+MEMO), work[-1:]
    here = beat in (1, 5)                       # the edit is in the folder
    memo_here = beat != 3
    second = TOP+height(4)+12
    a = ahead() + drawer(921, 183, .62)
    flight = ''
    draft = sheet(POSTCODES, work, good=new)
    if here:
        flight += moving('draft', draft, W, TOP, 120, effect='fly')
    else:
        a += part('clean', group(sheet(POSTCODES, clean), W, TOP), 300)
    if memo_here:
        flight += moving('memo', sheet(MEMO, note_), W, second, effect='fly')
    else:
        a += part('no-memo', group(gone(1, 'ไม่มี memo.txt'), W, second), 300)
    if beat in (2, 3, 4):
        flight += moving('draft', draft, S, TOP, 120, effect='fly')
        a += part('name', badge(S, 'stash@{0}', GOLD), 800, 'pop')
        if beat == 3:
            flight += moving('memo', sheet(MEMO, note_), S, second, 220, effect='fly')
    else:
        a += part('empty', group(gone(4, {1: 'ว่าง', 5: 'นำออกแล้ว', 6: 'ลบทิ้งแล้ว'}[beat]), S, TOP), 300)
    state = {1: ('งานค้าง 2 ไฟล์', HILITE), 2: ('memo.txt ยังอยู่', HILITE), 3: ('ไม่มีงานค้าง', MINT), 4: ('memo.txt ยังอยู่', HILITE),
             5: ('งานกลับมาแล้ว', MINT), 6: ('งานนั้นหายไป', HILITE)}[beat]
    a += part('state', badge(W, *state), 700 if beat > 1 else 0, 'pop')
    switch = 'git switch --detach v1.0'
    line = {1: answer(switch, output(s, switch)[0], HILITE),
            2: answer('git stash', output(s, 'git stash')[0]),
            3: answer('git stash -u', output('ver stash -u', 'git stash -u')[0]),
            4: answer('git stash list', output(s, 'git stash list')[0]),
            5: answer('git stash pop', output(s, 'git stash pop')[-1].split(' (')[0]),
            6: answer('git stash drop', output('ver drop', 'git stash drop')[0].split(' (')[0], HILITE)}[beat]
    return scene(('stash-phone', 'stash-in', 'stash-in', 'stash-in', 'stash-out', 'stash-drop')[beat-1], SHELF, a, line, flight)


# ---- page 27: fix a version that is already delivered --------------------------------------
def fix(beat):
    """1 bug, 2 branch from v1.0, 3 edit and commit, 4 tag, 5 back to main, 6 merge, 7 pop."""
    s = 'ver fix'
    rows = output(s, 'cat '+README, (1, 1, 2, 2, 3, 4, 5)[beat-1])
    good = beat in (3, 4, 6, 7)
    items = [(README, rows, () if good else rows[:1], rows[:1] if good and beat < 7 else ())]
    if beat == 7:
        tail = output(s, 'tail -2 '+POSTCODES, 2)  # The first tail was on v1.0.
        items.append((POSTCODES, ['…'] + tail, (), tail[-1:]))
    label_ = {1: ('ชื่อโปรแกรมผิด', HILITE), 2: ('ไฟล์ของ v1.0', GOLD), 5: ('main ยังผิดอยู่', HILITE),
              6: ('ถูกต้องแล้ว', MINT), 7: ('งานกลับมาแล้ว', MINT)}
    a, _ = files('work', W, items, *label_.get(beat, ('แก้ไขแล้ว', MINT)))
    # Commits keep their places for the whole page. The fix has the lower row.
    at = {'9': (950, 372), 'R@9': (1110, 372), 'N': (1280, 372), 'F@R': (1280, 492), 'M@N': (1450, 372)}
    names = ['9', 'R@9', 'N'] + (['F@R'] if beat > 2 else []) + (['M@N'] if beat >= 6 else [])
    nodes = {n: Commit(n, *at[n], 30, 19) for n in names}
    tip = nodes['M@N' if beat >= 6 else 'N']
    branches = [Branch('main', tip.name, tip.x, 298, 96, 36, 24)]
    on_main = beat == 1 or beat >= 5
    if beat == 2:
        branches.append(Branch('fix-v1.0', 'R@9', 1110, 298, 142, 36, 20))
        head = Head('fix-v1.0', 1110, 239, 84, 34, 25)
    elif beat > 2:
        branches.append(Branch('fix-v1.0', 'F@R', 1456, 492, 156, 38, 22))
        head = Head('fix-v1.0', 1456, 557, 84, 36, 25)
    if on_main:
        head = Head('main', tip.x, 239, 84, 34, 25)
    a += graph('fix', list(nodes.values()), branches, head)
    a += tag('old', LAST, nodes['R@9'], 963, 290, w=118, h=50, fs=27)
    if beat > 3:
        a += tag('new', 'v1.0.1', nodes['F@R'], 1105, 545, w=148, h=50, fs=27)
    branch = 'git switch -c fix-v1.0 v1.0'
    line = {1: strip('git log --oneline -2', rows=output('ver stash', 'git log --oneline -2'), colors=(base, GOLD), out=700),
            2: strip(branch, [('fix-v1.0', 'branch ใหม่', MINT), (' v1.0', 'เริ่มจาก', GOLD)]),
            3: typed("sed -i 's/Digit reader/Postcode reader/' README.md",
                     'git add README.md', 'git commit -m "Fix README title"'),
            4: strip('git tag -a v1.0.1 -m "Fix README title"', [('v1.0.1', 'แก้บั๊ก เพิ่มเลขท้าย', GOLD)]),
            5: typed('git switch main', 'cat README.md', after=rows[0], good=False),
            6: answer('git merge fix-v1.0', output(s, 'git merge fix-v1.0')[0]),
            7: answer('git stash pop', output(s, 'git stash pop')[-1].split(' (')[0])}[beat]
    name = ('fix-old', 'fix-old', 'fix-old', 'fix-done', 'fix-done', 'fix-merge', 'stash-out')[beat-1]
    return scene(name, ((WORK, 520), (REPO, 880)), a, line)
