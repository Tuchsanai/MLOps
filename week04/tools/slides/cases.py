"""Pages 6-8: one use case for each row of the table on page 5.

The picture on the left tells the story and the board on the right shows the real files.
Both stay in place for the whole page, so each click changes only what it talks about.
"""
from html import escape

from areas import REPO, STAGE, WORK, copy_arrow, paper, symbol
from art import (EDGE, HEAD, MAIN, NAVY, WHITE, base, boxdraw, cat, circle, code, group, hot,
                 ink, light, part, path, rayburst, rect, slant, takeaway, txt, use)
from graph import Branch, Commit, Head, arrow, badge as head_label, connect, graph, line, tag
from pages.s05 import ROWS
from sources import output
from walk import Example, heading
from zones import GOLD, MINT, moving

README, POSTCODES, MEMO = 'README.md', 'postcodes.txt', 'memo.txt'
W, S, C = 701, 1047, 1381        # centres of the three areas
TOP = 315                        # first sheet in every area
TITLE_H, PITCH, HALF = 34, 28, 156
LARGE = 39                       # line pitch where an area holds a single file
GREY = '#686571'
TYPING = 24                      # milliseconds for each letter, as in deck.js


# ---- files -------------------------------------------------------------------------------
def height(rows, pitch=PITCH):
    return TITLE_H + pitch*rows + 7 + (pitch-PITCH)//2


def sheet(name, rows, bad=(), good=(), pitch=PITCH, marks=()):
    """A file with its real contents, origin at the top centre. Wrong lines also get a cross."""
    h, size = height(len(rows), pitch), 25 if pitch == PITCH else 27
    a = rect(4-HALF, 22, 2*HALF, h-18, ink) + paper(-HALF, 0, 2*HALF, h, 20, stroke=3.5)
    a += code(-6, 25, name, 27, NAVY) + path(f'M{12-HALF} {TITLE_H}H{HALF-12}', stroke='#ccc9c2', w=2)
    for i, row in enumerate(rows):
        y = TITLE_H + pitch*i + 24 + (pitch-PITCH)//2
        if row in bad or row in good:
            a += rect(7-HALF, y-21-(pitch-PITCH)//3, 2*HALF-14, pitch-1, light if row in bad else MINT, r=4)
        a += code(13-HALF, y, row, size, '#a10042' if row in bad else MAIN if row in good else HEAD if row in marks else ink,
                  anchor='start', width=2*HALF-26 if len(row)*size*.612 > 2*HALF-22 else 0)
        if row in bad and len(row) < 17:
            a += path(f'M{HALF-32} {y-15}l14 14m0 -14l-14 14', stroke=HEAD, w=5)
    return a


def same(name, rows=1, label='เหมือน commit 6'):
    """A closed file: its contents are those of commit 6, so they are not repeated."""
    h = height(rows)
    a = rect(4-HALF, 22, 2*HALF, h-18, ink) + paper(-HALF, 0, 2*HALF, h, 20, stroke=3.5)
    a += code(-6, 25, name, 27, NAVY) + path(f'M{12-HALF} {TITLE_H}H{HALF-12}', stroke='#ccc9c2', w=2)
    return a + txt(0, TITLE_H + (h-TITLE_H)//2 + 9, label, 28, 1, MAIN)


def gone(rows, label, name=''):
    h = height(rows)
    a = rect(-HALF, 0, 2*HALF, h, 'none', '#a9a5b0', 3.5, 6, 'stroke-dasharray="11 9"')
    if name:
        return a + code(0, h/2-8, name, 27, GREY) + txt(0, h/2+30, label, 29, 1, HEAD)
    return a + txt(0, h/2+10, label, 29, 1, GREY)


def badge(x, text, color, width=270, y=226):
    return path(slant(x-width/2, y, width, 44, 9), color, ink, 3) + txt(x, y+33, text, 30, 1)


# ---- the three fixed regions -------------------------------------------------------------
def picture(name):
    """A generated scene that fills the panel. The same calm scene returns with the result."""
    frame = use('pic-'+name, 35, 149)
    return boxdraw(slant(37, 151, 470, 436, 14), part('picture', frame), 'picture', light, 7, 5.5)


def board(content, areas=3, extra=''):
    """areas: 3, 2, or the columns themselves as (name, left edge)."""
    a = rect(510, 150, 1070, 64, light)
    edges = {3: ((WORK, 520), (STAGE, 880), (REPO, 1214)), 2: ((WORK, 520), (REPO, 880))}.get(areas, areas)
    for area, x in edges:
        a += path(f'M{x} 150h92l-36 64h-56Z', 'url(#white)')
        if area in (WORK, STAGE, REPO):
            a += symbol(area, x+(46 if x == 520 else 40), 182, .35)
        a += txt(x+74, 193, area, 28, 1, anchor='start')
        if x > 520:
            a += path(f'M{x} 151V587', stroke=ink, w=4)
    a += path('M512 214H1572', stroke=ink, w=4)
    return boxdraw(slant(520, 151, 1045, 436, 14), a+content, 'board', WHITE, 7, 5.5) + extra


def strip(command='', scopes=(), rows=(), colors=(), out=650):
    """The terminal. scopes: (argument, meaning, colour). rows: lines that Git printed."""
    a = path('M66 626l15 15-15 15', stroke=hot, w=7)
    done, text, marks = 0, '', ''
    for i, (argument, meaning, color) in enumerate(scopes):
        start = command.index(argument, done)
        text += escape(command[done:start]) + f'<tspan fill="{color}">{escape(argument)}</tspan>'
        done = start+len(argument)
        x, width = 100 + (start+done)/2*25.7, max(44, len(argument)*25.7-9)
        mark = path(f'M{x-width/2:.1f} 667v6h{width:.1f}v-6M{x:.1f} 673v6', stroke=color, w=3)
        marks += part(f'scope-{i}', mark + txt(round(x), 704, meaning, 28, 1, color),
                      len(command)*TYPING + 120*(i+1))
    line = (f'<text x="100" y="655" font-family="SpaceMono" font-size="42" font-weight="600" '
            f'fill="{base}">{text}{escape(command[done:])}</text>')
    if command:
        a += part('command', line, effect='type') + marks
    first = 655 if len(rows) == 1 else 667 - 17*(len(rows)-1)
    for i, row in enumerate(rows):
        a += part(f'printed-{i}', code(out, first+34*i, row, 29, (colors or (base,)*9)[i], anchor='start'),
                  len(command)*TYPING + 90*(i+1))
    return boxdraw(slant(37, 602, 1528, 112, 12), a, 'terminal', ink, 0, 4)


def head6():
    """All six commits with HEAD -> main -> 6, above the files of commit 6."""
    xs, y = [1242+52*i for i in range(6)], 287
    a = ''
    for n, x in enumerate(xs, 1):
        r = 20 if n == 6 else 15
        a += circle(x, y, r+4, '#dfefed') + circle(x, y, r, MAIN) + code(x, y+r*.36, str(n), r+5, WHITE)
        if n > 1:
            a += arrow(xs[n-2]+15, y, x-r, y, MAIN, 3.5, 11)
    six, main = Commit('6', xs[5], y, 20), Branch('main', '6', xs[5], 231, 82, 28, 22)
    head = Head('main', 1376, 231, 78, 32, 23)
    a += connect(main, six, EDGE, active=True) + tag(main, True)
    return a + connect(head, main, HEAD, pointing_at_active=True) + head_label(head)


# ---- before the first example: where the project is now --------------------------------------
def project(beat, lines=('ตอนนี้โครงการมี 6 commit', 'HEAD อยู่ที่ commit 6 ซึ่งเป็น commit ล่าสุด',
                        'ตัวอย่างนี้ใช้ช่วงก่อนที่มินจะสร้าง commit 7–9'), count=6):
    """1 six commits exist and HEAD is at 6, 2 the folder holds the files of commit 6."""
    if count == 6:
        xs, r, main, head = [140+145*i for i in range(6)], 46, 1052, 1262
    else:
        gap = 127 if count == 9 else 116
        xs, r, main, head = [122+gap*i for i in range(count)], 41 if count == 9 else 38, 1297 if count == 9 else 1318, 1473 if count == 9 else 1484
    a = part('ring', circle(xs[-1], 250, r+12, 'none', '#e0a100', 7), 300)
    nodes = line(xs[:9], 250, r, fs=26 if count == 6 else 24 if count == 9 else 22)
    nodes += [Commit('R@9', xs[9], 250, r, 22)] if count == 10 else []
    a += graph('project', nodes, [Branch('main', nodes[-1].name, main, 250, 139 if count == 6 else 124, 52, 30)],
               Head('main', head, 250, 132 if count == 6 else 118, 56, 33))
    d = 'M30 372H1580V720H30Z'
    b = path(d, light) + path(d, 'url(#white)', extra='opacity=".7"')
    if beat == 1:
        b += rayburst(262, 556, 210, 168, 17, base, seed=12) + cat(262, 548, .93, -5, 'teach')
        b += use('paw', 420, 560, .9, 24)
        b += txt(980, 490, lines[0], 62, 1)
        b += txt(980, 568, lines[1], 40)
        b += txt(980, 636, lines[2], 36, fill=NAVY)
    else:
        a += part('zoom', path('M819 340H911L1276 392H924Z', GOLD, extra='opacity=".75"'), 200)
        b += path('M924 372H1276V720H924Z', GOLD, extra='opacity=".75"')
        for x, label, area in ((226, WORK, WORK), (663, STAGE, STAGE), (1100, 'commit 6', REPO)):
            b += symbol(area, x-(138 if area == WORK else 128), 405, .32) + txt(x+(28 if area == WORK else 14), 416, label, 30, 1)
            y = 436
            for name in (README, POSTCODES):
                rows = VERSIONS[0][name]
                b += group(sheet(name, rows), x, y)
                y += height(len(rows))+9
        for x in (444, 882):
            b += circle(x, 560, 35, MINT, ink, 4) + path(f'M{x-15} 552h30M{x-15} 569h30', stroke=ink, w=6)
        b += rayburst(1430, 590, 128, 132, 15, base, seed=9) + cat(1428, 580, .66, 5, 'wink')
    a += part('scene', b, 120)
    a += path('M30 372H1580', stroke=ink, w=5)
    return boxdraw(slant(37, 151, 1528, 560, 19), a, 'project', WHITE, 7, 5.5)


def printed(section, command, *starts, occurrence=1):
    """The lines of a real run that begin with these words, without Git's indent."""
    rows = [row.replace('\t', ' ').strip() for row in output(section, command, occurrence)]
    return [next(' '.join(row.split()) for row in rows if row.startswith(start)) for start in starts]


CLEAN = 'nothing to commit, working tree clean'


def transfer(start=985):
    """Copy one column to the left, above the files."""
    return part('transfer', group(copy_arrow(0, -165, 0), start, 249, .62), effect='wipe-left')


def index(key, drawing, y, rows, beat, pitch=PITCH):
    """The copy in the Staging Area. It is the source of git restore, so the command marks it gold."""
    mark = rect(-HALF-8, -8, 2*HALF+20, height(rows, pitch)+18, GOLD, r=8) if beat > 2 else ''
    return part('index-'+key, group(mark+drawing, S, y))


def origin(beat):
    if beat > 2:
        return part('origin', badge(1096, 'ต้นทาง', GOLD, 170), 0, 'pop')
    return part('origin', badge(S, 'เหมือน commit 6', MINT))


def saved_copy(key, drawing, y, beat):
    """The copy in commit 6, faded while a command does not read it."""
    return part('saved-'+key, group(drawing, C, y, extra='opacity=".3"' if beat > 2 else ''))


# ---- row 1: git restore <file> -------------------------------------------------------------
def one_file(beat):
    section = 'use file'
    good = output(section, 'cat '+POSTCODES)
    now = output(section, 'cat '+POSTCODES, 2)
    wrong = now[len(good):]
    broken = beat in (2, 3)
    original = sheet(POSTCODES, good, pitch=LARGE)
    a = head6() + saved_copy(POSTCODES, original, TOP, beat) + origin(beat)
    a += index(POSTCODES, original, TOP, len(good), beat, LARGE)
    if beat > 2:
        a += part('unused', txt(C, 515, 'คำสั่งนี้ไม่ได้ใช้', 29, 1, GREY))
    flight = ''
    if broken:
        a += part('work', group(sheet(POSTCODES, now, wrong, pitch=LARGE), W, TOP))
        a += part('state', badge(W, 'แก้ไขผิด', light))
    else:
        restored = sheet(POSTCODES, output(section, 'cat '+POSTCODES, 3 if beat == 4 else 1), pitch=LARGE)
        if beat == 4:
            flight = moving('copy', restored, W, TOP, 120, effect='fly')
            a += transfer()
            for i, row in enumerate(wrong):
                y = TOP+height(3, LARGE)+38+LARGE*i
                b = code(W-143, y, row, 27, '#a10042', anchor='start', extra='opacity=".6"')
                a += part(f'lost-{i}', b + path(f'M{W-150} {y-6}l{len(row)*16.6+14:.0f} -5', stroke=HEAD, w=4), 700)
            a += part('lost', txt(W+92, TOP+height(3, LARGE)+58, 'หายไป', 31, 1, HEAD), 800)
        else:
            a += part('work', group(restored, W, TOP))
        a += part('state', badge(W, 'เหมือนเดิมแล้ว' if beat == 4 else 'เหมือน commit 6', MINT),
                  900 if beat == 4 else 0, 'pop')
    if beat == 3:
        flight = moving('copy', '', S, TOP, effect='fly')
    return picture('file-oops' if broken else 'file-ok') + board(a, extra=flight)


def after_add(beat):
    """Three distinct copies before restore. Only the change made after git add disappears."""
    section = 'use index'
    saved = output(section, 'git show HEAD:'+POSTCODES)
    staged = output(section, 'git show :'+POSTCODES, beat)
    work = output(section, 'cat '+POSTCODES, beat)
    added = staged[len(saved):]
    a = head6() + saved_copy(POSTCODES, sheet(POSTCODES, saved, pitch=LARGE), TOP, beat+1)
    source = sheet(POSTCODES, staged, good=added, pitch=LARGE)
    a += index(POSTCODES, source, TOP, len(staged), beat+1, LARGE)
    current = sheet(POSTCODES, work, bad=work[len(staged):], good=added, pitch=LARGE)
    if beat == 1:
        a += part('work', group(current, W, TOP))
        a += part('state', badge(W, 'แก้ต่อหลัง git add', light, 292))
        a += part('origin', badge(S, 'ฉบับที่ git add', MINT))
        flight = moving('copy', '', S, TOP, effect='fly')
    else:
        a += origin(3) + transfer()
        a += part('state', badge(W, 'ตรงกับที่ git add', MINT), 900, 'pop')
        flight = moving('copy', current, W, TOP, 120, effect='fly')
    return picture('file-oops' if beat == 1 else 'file-ok') + board(a, extra=flight)


# ---- row 2: git restore . ------------------------------------------------------------------
def every_file(beat):
    section = 'use dot'
    broken = beat in (2, 3)
    second = TOP+height(3)+6
    a, flight = head6() + origin(beat), ''
    for name, y in ((README, TOP), (POSTCODES, second)):
        good = output(section, 'cat '+name)
        a += saved_copy(name, sheet(name, good), y, beat) + index(name, sheet(name, good), y, len(good), beat)
        if not broken:
            if beat == 4:
                again = sheet(name, output(section, 'cat '+name, 3 if name == README else 2))
                flight += moving('copy-'+name, again, W, y, 120 + 140*(name == POSTCODES), effect='fly')
            else:
                a += part('work-'+name, group(sheet(name, good), W, y))
        elif name == README:
            now = output(section, 'cat '+name, 2)
            a += part('work-'+name, group(sheet(name, now, now[len(good):]), W, y))
        else:
            a += part('work-'+name, group(gone(3, 'ถูกลบ', name), W, y))
        if beat == 3:
            flight += moving('copy-'+name, '', S, y, effect='fly')
    if broken:
        a += part('state', badge(W, 'ผิดทั้งสองไฟล์', light))
    else:
        a += part('state', badge(W, 'กลับมาครบ' if beat == 4 else 'เหมือน commit 6', MINT),
                  1000 if beat == 4 else 0, 'pop')
    if beat == 4:
        a += transfer()
    return picture('dot-oops' if broken else 'dot-ok') + board(a, extra=flight)


# ---- row 3: git restore --staged <file> ------------------------------------------------------
def staged(beat):
    """1 two files are ready, 2 git add ., 3 check, 4 command, 5 memo.txt is out, 6 check."""
    section = 'use staged'
    good = output(section, 'cat '+POSTCODES)
    saved = output('use file', 'cat '+POSTCODES)
    note = output(section, 'cat '+MEMO)
    added = [row for row in good if row not in saved]
    second = TOP+height(4)+16
    post, memo = sheet(POSTCODES, good, good=added), sheet(MEMO, note)
    a = head6() + part('saved', group(sheet(POSTCODES, saved), C, TOP))
    a += part('no-memo', group(gone(1, 'ยังไม่มี memo.txt'), C, second))
    a += part('work-post', group(post, W, TOP)) + part('work-memo', group(memo, W, second))
    if beat == 1:
        # The index still holds the copy of commit 6, as on page 6.
        a += part('index', group(sheet(POSTCODES, saved), S, TOP) + group(gone(1, 'ยังไม่มี memo.txt'), S, second))
        flight = moving('stage-post', '', W, TOP, effect='fly') + moving('stage-memo', '', W, second, effect='fly')
    else:
        flight = moving('stage-post', post, S, TOP, 420 if beat == 2 else 0, effect='fly')
        if beat < 5:
            mark = rect(-HALF-8, -8, 2*HALF+16, height(1)+16, GOLD, r=8) if beat in (3, 4) else ''
            flight += moving('stage-memo', mark+memo, S, second, 560 if beat == 2 else 0, effect='fly')
        else:
            a += part('removed', group(gone(1, 'นำออกแล้ว'), S, second), 250)
            if beat == 5:
                a += transfer(1315)
    label = {1: ('เหมือน commit 6', MINT), 5: ('เหลือที่ต้องการ', MINT), 6: ('เหลือที่ต้องการ', MINT)}
    text, color = label.get(beat, ('memo.txt ติดมา', light))
    a += part('state', badge(S, text, color, 290), 1300 if beat == 2 else 450 if beat == 5 else 0, 'pop')
    a += part('kept', badge(W, 'ไฟล์ยังอยู่ครบ', MINT) if beat > 4 else badge(W, 'เปลี่ยน 2 ไฟล์', WHITE),
              700 if beat == 5 else 0, 'pop')
    scene = 'staged-work' if beat == 1 else 'staged-oops' if beat < 5 else 'staged-ok'
    return picture(scene) + board(a, extra=flight)


# ---- rows 4 and 5: git restore --source=HEAD~N <file> or . -----------------------------------
X4, X5, X6 = 1060, 1298, 1462
VERSIONS = {n: {name: output('file versions', f'git show HEAD~{n}:{name}') for name in (README, POSTCODES)}
            for n in (0, 2)}
FOLDER_ROWS = ((README, 388), (POSTCODES, 388+height(1)+12))


def _snapshot(n, x):
    """The files of HEAD~n in a folder. Its tab is under the commit."""
    tab = (X6 if n == 0 else X4) - x
    d = (f'M{tab-64} 352V326q0 -8 8 -8H{tab+56}q8 0 8 8V352H156Q166 352 166 362V572Q166 581 156 581'
         'H-156Q-166 581 -166 572V362Q-166 352 -156 352Z')
    ref, color = ('HEAD', MINT) if n == 0 else (f'HEAD~{n}', GOLD)
    a = path(d, color, ink, 3) + code(tab, 345, ref, 27, NAVY) + txt(0, 379, f'ไฟล์ของ commit {6-n}', 27, 1)
    y = 388
    for name, _ in FOLDER_ROWS:
        # Commit 6 equals the folder next to it, so its files stay closed.
        a += group(sheet(name, VERSIONS[n][name]) if n else same(name, 1, '= ไฟล์ในโฟลเดอร์'), 0, y)
        y += height(len(VERSIONS[n][name]) if n else 1) + (12 if n else 22)
    return group(a, x)


def older(beat, only=''):
    """1 the folder is commit 6, 2 count back to commit 4, 3 command, 4 result. only: the file named."""
    a = graph('source', [Commit('4', X4, 254, 23, 21), Commit('5', X5, 254, 23, 21), Commit('6', X6, 254, 23, 21)],
              [Branch('main', '6', X6, 182, 92, 36, 24)], Head('main', 1330, 182, 84, 38, 25))
    if beat == 1:
        a += part('now', _snapshot(0, 1372))
    else:
        a += part('head', code(X6, 346, 'HEAD', 27, NAVY))
        a += part('back-1', code(X5, 346, 'HEAD~1', 27, NAVY), 150)
        if only or beat > 2:  # 8.6 restores from the index before the second example.
            a += part('ring', circle(X4, 254, 31, 'none', '#e0a100', 6), 420)
        a += part('snapshot', _snapshot(2, X4), 420)
        b = code(1392, 445, 'HEAD~2', 42, NAVY) + txt(1392, 496, 'ย้อนจาก HEAD', 31, 1)
        a += part('count', b + txt(1392, 536, '2 commit', 31, 1), 420)
    flight, y = '', 306
    for name, source in FOLDER_ROWS:
        now = VERSIONS[0][name]
        if beat == 4 and name in (only or name):
            rows = output('source file' if only else 'source dot', 'cat '+name, 1 if only else 2)
            flight += moving('copy-'+name, sheet(name, rows), W, y, 120 + 140*(name == POSTCODES), effect='fly')
        else:
            a += part('work-'+name, group(sheet(name, now), W, y))
            if beat == 3:
                flight += moving('copy-'+name, '', X4, source, effect='fly')
        y += height(len(now))+14
    if beat < 4:
        a += part('state', badge(W, 'เหมือน commit 6', MINT))
    else:
        a += part('state', badge(W, 'ได้ของ commit 4', GOLD), 1000, 'pop')
        if only:
            a += part('unchanged', txt(W, y+20, 'README.md คงเดิม', 29, 1, MAIN), 1000)
        a += part('transfer', group(copy_arrow(0, -165, 0), 985, 249, .62), effect='wipe-left')
    scene = 'source-look' if beat < 4 else 'source-file' if only else 'source-all'
    return picture(scene) + board(a, 2, flight)


def scopes(row):
    """The arguments of the command in this row of the table, each with its meaning."""
    command = ROWS[row-1][1] or ROWS[row-1][0]
    target = command.split()[-1]
    found = [(target, 'ทุกไฟล์' if target == '.' else 'ไฟล์นี้ไฟล์เดียว', MINT)]
    if row == 3:
        found.insert(0, ('--staged', 'ที่ Staging Area', GOLD))
    if row > 3:
        found.insert(0, ('--source=HEAD~2', 'นำมาจาก commit 4', GOLD))
    return command, found


def page(title, number, step, steps, row, body, caption, topic='restore', rows=ROWS, fit=True):
    syntax, command, _ = rows[row-1]
    example = Example(topic, row, syntax, command or syntax, '', '', row, len(rows))
    a = heading(title, number, f'{step}/{steps}', example, fit) + body
    return a + takeaway(caption, 1400, 36, .78)
