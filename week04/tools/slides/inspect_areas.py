"""The same three files in the open folder and the Git inspection panels."""
from areas import REPO, STAGE, WORK, paper, symbol
from art import (MAIN, NAVY, WHITE, base, boxdraw, cat, circle, code, group, hot,
                 ink, light, part, path, rect, slant, txt, use)
from graph import Commit, HISTORY, graph
from sources import output
from zones import Change, GOLD, MINT, moving, sheet


SHA = HISTORY['6'][0]
COMMANDS = ('git status', 'git diff', f'git show {SHA}', f'git show --stat --oneline {SHA}')
STATUS = output('read status', COMMANDS[0])
DIFF, SHOW, STAT = (output('read content', command) for command in COMMANDS[1:])
STAGED = output('read content', 'git diff --staged')

# Pair each heading with its file, omitting Git's usage suggestions.
ENTRIES = [line for line in STATUS[1:] if line and not line.startswith(' ')]
GROUPS = tuple(zip(ENTRIES[::2], ENTRIES[1::2]))
COLORS = (MINT, GOLD, light)
AMBER = '#eda73b'
POSTCODES, README, MEMO = 1, 2, 3
FILENAMES = {n: entry.split()[-1] for n, (_, entry) in enumerate(GROUPS, 1)}


def marker(n, x, y):
    return circle(x, y, 21, COLORS[n-1], ink, 3.5) + code(x, y+9, str(n), 27)


def _file(n, drawing, x, y, pivot=0):
    # Match the chosen edge of the sheet as it changes height between steps.
    return moving('file-'+FILENAMES[n], group(drawing, 0, -pivot), x, y+pivot)


def _closed_folder(x, y):
    """The yellow folder of a desktop, with the cat and the files looking out."""
    a = cat(0, -132, .55, -6, 'look')
    back = 'M-131 110V-88Q-131 -104 -115 -104H-46Q-38 -104 -32 -98L-12 -76H115Q131 -76 131 -60V110Z'
    a += path(back, AMBER, ink, 5.5)
    for dx, top, angle in ((-76, -92, -5), (4, -101, 2), (80, -88, 6)):
        leaf = paper(-38, 0, 76, 120, 20, WHITE) + path('M-24 24H8M-24 40H24', stroke=ink, w=4)
        a += group(leaf, dx, top, rot=angle)
    front = 'M-146 -22Q-148 -38 -132 -38H132Q148 -38 146 -22L133 110Q131 126 115 126H-115Q-131 126 -133 110Z'
    a += group(path(front, ink), 7, 7) + path(front, GOLD, ink, 5.5) + path('M-126 -22H126', stroke=base, w=5)
    return group(a + code(0, 62, 'digit-lab', 42), x, y)


def _window():
    """A file manager showing what the folder holds."""
    d = 'M392 159H1542Q1562 159 1562 179V685Q1562 705 1542 705H392Q372 705 372 685V179Q372 159 392 159Z'
    a = rect(366, 150, 1204, 68, NAVY)
    a += path('M396 204V170H417L424 178H450V204Z', AMBER, base, 3) + path('M396 204L404 185H458L450 204Z', GOLD, base, 3)
    a += code(478, 200, 'digit-lab', 34, base, anchor='start')
    a += path('M1374 190H1398', stroke=base, w=5) + rect(1436, 178, 23, 23, 'none', base, 4.5)
    a += path('M1498 178L1522 202M1522 178L1498 202', stroke=hot, w=6)
    a += rect(366, 218, 1204, 52, light) + path('M366 218H1570M366 270H1570', stroke=ink, w=4)
    a += path('M414 232L402 244 414 256', stroke=ink, w=5)
    a += path('M444 232L456 244 444 256', stroke='#a98d9a', w=5)
    a += rect(484, 226, 1056, 36, WHITE, ink, 3, 8)
    a += code(502, 254, 'workspace', 27, NAVY, anchor='start') + path('M666 235l9 9-9 9', stroke=ink, w=4)
    a += code(692, 254, 'digit-lab', 27, NAVY, anchor='start')
    return boxdraw(d, a, 'folder-window', WHITE, shadow=7)


def _item(n, x):
    """A file as an icon: its real contents on the page, its name underneath."""
    name = FILENAMES[n]
    a = paper(-177, 6, 366, 296, 46, ink) + paper(-183, 0, 366, 296, 46, stroke=5)
    for i, row in enumerate(output('read files', f'cat {name}')):
        a += code(-167, 82 + i*44, row, 26, anchor='start')
    kind = name.split('.')[1].upper()
    a += rect(-167, 270, 92, 42, NAVY, ink, 4, 6) + code(-121, 301, kind, 29, base)
    return _file(n, a + code(0, 356, name, 37, NAVY), x, 300)


def folder():
    beam = path('M300 436L384 166V698L300 566Z', GOLD, extra='opacity=".5"')
    a = part('folder-closed', beam + _closed_folder(178, 480)) + _window()
    return a + ''.join(_item(n, x) for n, x in ((MEMO, 967), (README, 575), (POSTCODES, 1359)))


def _sheet(n, x, top, label=''):
    name = FILENAMES[n]
    rows = output('read files' if label else 'source dot', f'cat {name}')
    height = 58 + 32*len(rows)
    a = paper(-177, 4, 362, height, 28, ink)
    a += paper(-181, 0, 362, height)
    a += code(-5, 32, name, 29, NAVY)
    a += path('M-165 43H165', stroke='#ccc9c2', w=2)
    for i, row in enumerate(rows):
        y = 72 + 32*i
        if label and i == len(rows)-1:
            a += rect(-173, y-24, 346, 32, COLORS[n-1], r=4)
        a += code(-165, y, row, 26, anchor='start')
    if not label:
        key = 'committed-file' if n == README else 'committed-'+name
        return part(key, group(a, x, top), delay=210)

    shape = slant(-184, 0, 368, 46, 9)
    tag = group(path(shape, ink), 4, 4) + path(shape, COLORS[n-1], ink, 3.5)
    tag += txt(0, 33, label, 30, 1)
    return (_file(n, a, x, top, height//2 if n == POSTCODES else 0)
            + part('label-'+name, group(tag, x, top+height+13), delay=230))


def _change(rows, x, y, focus=False, number=None):
    name = next(row.removeprefix('+++ b/') for row in rows if row.startswith('+++ b/'))
    change = Change(name, rows[-1][1:])
    a = rect(x-193, y-55, 388, 114, GOLD, r=8) if focus else ''
    card = sheet(change, compact=True)
    if number:
        card += marker(number, -181, -19)
        return a + _file(number, card, x, y, -44 if number == README else 0)
    return a + part('committed-file', group(card, x, y), delay=210)


def _working(focus):
    a = _change(DIFF, 312, 296, focus, number=README)
    memo = paper(-181, -31, 362, 62, 22) + marker(MEMO, -181, 0)
    memo += code(-75, 10, FILENAMES[MEMO], 29, NAVY)
    memo += txt(87, 11, 'ไฟล์ใหม่', 27, 1)
    return a + _file(MEMO, memo, 312, 391, 31)


def panels(step):
    if step == 2:
        # Match the baselines of each file with its copy in commit 6.
        readme, postcodes = 296, 436
        files = _sheet(README, 312, readme, 'แก้ไขแล้ว')
        files += _sheet(MEMO, 312, 532, 'สร้างใหม่')
        files += part('peek', cat(803, postcodes-48, .46, -6, 'look'), delay=230)
        files += _sheet(POSTCODES, 803, postcodes, 'แก้ไขแล้ว')
        paws = use('paw', 742, postcodes-7, .43, -12) + use('paw', 864, postcodes-7, .43, 12)
        files += part('paws', paws, delay=230)
        repo = _sheet(README, 1234, readme) + _sheet(POSTCODES, 1234, postcodes)
        repo += part('before-edit', txt(1290, 639, 'ยังเป็นเนื้อหาก่อนแก้ไข', 29, 1, MAIN)
                     + txt(1290, 679, 'และยังไม่มี memo.txt', 29, 1, MAIN), delay=230)
    else:
        files = _working(step == 4) + _change(STAGED, 803, 335, number=POSTCODES)
        repo = _change(SHOW, 1234, 335, step in (5, 6))
    repo += graph('show', [Commit('6', 1485, 318, 35, 23)], [])
    a = ''
    for area, left, right, description in (
        (WORK, 40, 566, 'งานที่ยังไม่ได้ git add'),
        (STAGE, 580, 1016, 'git add แล้ว รอ commit'),
        (REPO, 1030, 1560, 'ไฟล์ที่ commit แล้ว'),
    ):
        frame = slant(left, 159, right-left, 542 if step == 2 else 282, 16)
        b = rect(left, 150, right-left, 84, light)
        b += path(f'M{left} 150h192l-64 84H{left}ZM{right} 234h-116l116 -84Z',
                  'url(#white)')
        b += symbol(area, left+77, 197, .48)
        b += txt((left+right)/2+52, 209, area, 35, 1)
        b += path(f'M{left} 234H{right}', stroke=ink, w=5)
        banner = part(f'inspect-header-{left}', b, delay=105)
        if step == 2:
            note = txt((left+right)/2, 274, description, 29, fill=NAVY)
            banner += part(f'inspect-note-{left}', note, delay=105)
        if area == REPO:
            banner += repo
        a += boxdraw(frame, banner, f'inspect-{left}', WHITE, shadow=6)
    # Travelling sheets must be above the panel clips in both directions.
    return a + files
