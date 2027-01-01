"""Page 8: compare snapshots, then restore one file or both from commit 4."""
from html import escape
from math import atan2, degrees, hypot

from areas import REPO, WORK, copy_arrow, paper, symbol
from art import (MAIN, NAVY, WHITE, base, boxdraw, cat, circle, code, group, hot,
                 ink, light, part, path, rayburst, rect, slant, txt, use)
from graph import Branch, Head, arrow, graph, line
from pages.s05 import ROWS
from sources import output
from zones import GOLD, MINT, moving

README, POSTCODES = 'README.md', ROWS[3][1].split()[-1]
DOT = ROWS[4][1]
SAVED = {name: [output('file versions', f'git show HEAD~{n}:{name}') for n in range(3)]
         for name in (README, POSTCODES)}
OVERVIEW = (632, 993, 1354)
DETAIL = (1066, 1226, OVERVIEW[-1])
BEFORE, AFTER = 239, 628
POSTCODES_Y = 524
BERRY = '#a10042'


def _teacher():
    a = path('M30 576H264L240 712H30Z', hot)
    a += rayburst(143, 676, 138, 104, 14, base, inner=.62)
    a += cat(143, 652, .47, -5, 'teach')
    a += path('M199 697L321 610', stroke=ink, w=13)
    a += path('M199 697L321 610', stroke=base, w=6)
    a += circle(321, 610, 10, GOLD, ink, 3)
    return a + use('paw', 222, 681, .57, -24)


def _layout(split):
    a = rect(30, 150, 1540, 66, light)
    a += path(f'M30 150H166L124 216H30ZM{split} 150h110l-42 66h-68Z', 'url(#white)')
    a += symbol(WORK, 99, 183, .37) + txt(278, 194, WORK, 30, 1)
    a += symbol(REPO, split+36, 183, .37) + txt(split+68, 194, REPO, 28, 1, anchor='start')
    return a + path(f'M42 216H1568M{split} 151V711', stroke=ink, w=4)


def _snapshot():
    """Make HEAD~2 the tab of the folder directly below node 4."""
    folder = ('M-64 363V338Q-64 330 -56 330H56Q64 330 64 338V363H150Q160 363 160 373'
              'V572Q160 582 150 582H-150Q-160 582 -160 572V373Q-160 363 -150 363Z')
    return group(path(folder, GOLD, ink, 3) + txt(0, 390, 'ไฟล์ของ commit 4', 27, 1), DETAIL[0])


def _history(xs):
    nodes = line(xs, 260, r=30, first=4, fs=20)
    main = Branch('main', '6', xs[-1], 184, 106, 38, 25)
    a = circle(xs[0], 260, 39, GOLD)
    a += graph('source', nodes, [main], Head('main', 1216, 184, 98, 43, 28))
    if xs == OVERVIEW:
        y, size = 352, 28
        labels = rect(xs[0]-63, y-18, 126, 36, GOLD, ink, 3, 7)
        # Count to the left, separately from the forward history edges.
        arc = path('M96 0Q0 -82 -87 -6', stroke=BERRY, w=4)
        arc += path('M-97 2L-86 -20L-86 -8L-74 -4Z', BERRY)
        arc += txt(0, 12, 'ย้อน 1', 28, 1, BERRY)
        for left, right in zip(xs, xs[1:]):
            labels += group(arc, (left+right)/2, y)
    else:
        y, size = 346, 26
        labels = _snapshot()
    for x, ref in zip(xs, ('HEAD~2', 'HEAD~1', 'HEAD')):
        labels += code(x, y+10, ref, size, NAVY)
    return a + part('source-count', labels)


def _file(name, rows, *, selected=False, compact=False, unchanged=False):
    """Pink marks lines absent from the snapshot at HEAD~2."""
    w, title, pitch = (292, 33, 28) if compact else (338, 44, 32)
    x, h = w//2, title + pitch*len(rows) + (5 if compact else 9)
    a = rect(-x-8, -8, w+16, h+16, GOLD, r=8) if selected else ''
    a += rect(2-x, 24, w+1, h-21, ink)
    a += paper(-x, 0, w, h, fold=21, stroke=3 if compact else 4)
    a += code(-60 if unchanged else -5, 24 if compact else 31, name, 25 if compact else 27, NAVY)
    if unchanged:
        a += rect(28, 5, 110, 34, MINT, r=8)
        a += txt(83, 32, 'คงเดิม', 27, 1, MAIN)
    a += path(f'M{12-x} {title}H{x-12}', stroke='#ccc9c2', w=2)
    for i, row in enumerate(rows):
        y = title + pitch*i + 24
        added = row not in SAVED[name][2]
        if added:
            a += rect(7-x, y-22, w-14, 31, light, r=4)
        a += code(14-x, y, row, 25, BERRY if added else ink, anchor='start',
                  width=w-28 if len(row) > 20 else 0)
    # Compact sheets move between the centres of the source and result rows.
    return group(a, y=-h//2) if compact else a


def _command(command):
    """Keep the command selectable as one line, with a bracket under each argument."""
    verb, source, target = command.rsplit(' ', 2)
    a = path('M371 608l16 15-16 15', stroke=hot, w=7)
    a += (f'<text x="412" y="637" font-family="SpaceMono" font-size="42" '
          f'font-weight="600" fill="{base}">{escape(verb)} '
          f'<tspan fill="{GOLD}">{escape(source)}</tspan> '
          f'<tspan fill="{MINT}">{escape(target)}</tspan></text>')
    scope = (1145, 44, 'ทุกไฟล์', MINT) if command == DOT else (1299, 325, 'เฉพาะไฟล์นี้', MINT)
    for x, width, label, color in ((913, 376, 'จาก commit 4', GOLD), scope):
        a += path(f'M{x-width/2} 649v6h{width}v-6M{x} 655v7', stroke=color, w=3)
        a += txt(x, 696, label, 30, 1, color)
    if command == DOT:
        a += txt(1378, 637, 'ไฟล์ที่ติดตามอยู่แต่ไม่มี', 27, 1, light)
        a += txt(1378, 677, 'ใน commit 4 จะถูกลบออก', 27, 1, light)
    return rect(30, 592, 1540, 122, ink) + group(_teacher(), 11, 97, .86) + part('command', a)


def _frame(a):
    return boxdraw(slant(37, 151, 1528, 560, 19), a, 'source', WHITE, 7, 5.5)


def versions():
    a = _layout(437) + _history(OVERVIEW)
    a += part('source-current', txt(BEFORE, 285, 'ไฟล์ตอนนี้', 37, 1, NAVY)
              + txt(BEFORE, 344, 'เหมือน commit 6', 33, 1, MAIN))
    for name, y in ((README, 396), (POSTCODES, 538)):
        a += part('before-'+name, group(_file(name, SAVED[name][0]), BEFORE, y))
        for n, x in zip((2, 1, 0), OVERVIEW):
            sheet = _file(name, SAVED[name][n], selected=n == 2)
            a += part(f'source-{6-n}-{name}', group(sheet, x, y))
    # Start the travelling copy inside the frame that opens on the next step.
    return _frame(a + moving('copy-'+POSTCODES, '', DETAIL[0], POSTCODES_Y))


def _transfer(y, dest):
    start = DETAIL[0]-181
    dx = AFTER+175 - start
    dy = dest - y
    return group(copy_arrow(0, hypot(dx, dy)/.8, 0), start, y, .8, degrees(atan2(dy, dx)))


def _row(command, name, top, middle, source_y):
    selected = command == DOT or name == POSTCODES
    before = output('source dot', 'cat '+name, 1)
    after = output('source dot', 'cat '+name, 2) if command == DOT else output('source file', 'cat '+name)
    a = part('before-'+name, group(_file(name, before), BEFORE, top))
    a += arrow(BEFORE+180, middle, AFTER-181, middle, NAVY, w=5, tip=17)
    saved = _file(name, SAVED[name][2], compact=True)
    opacity = '' if selected else 'opacity=".4"'
    a += part('source-4-'+name, group(saved, DETAIL[0], source_y, extra=opacity))
    if not selected:
        a += part('unchanged-'+name, group(_file(name, after, unchanged=True), AFTER, top))
        return a + moving('copy-'+name, '', DETAIL[0], source_y)
    a += part('arrow-'+name, _transfer(source_y, middle), 100)
    sheet = _file(name, after, selected=True, compact=True)
    return a + moving('copy-'+name, sheet, AFTER, middle, 180)


def taken(command):
    a = _layout(838) + _history(DETAIL)
    for x, label, color in ((BEFORE, 'ก่อน', light), (AFTER, 'หลัง', MINT)):
        a += path(slant(x-64, 234, 128, 42, 9), color, ink, 3)
        a += txt(x, 266, label, 30, 1)
    a += _row(command, README, 294, 349, 432)
    a += _row(command, POSTCODES, 425, 496, POSTCODES_Y)
    return _frame(a + _command(command))
