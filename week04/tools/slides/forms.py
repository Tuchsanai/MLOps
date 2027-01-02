"""Five-row references. Each row is (syntax, example or '', purpose).

Pass summary() an illustration function listed in LAYOUTS. Its coordinates
are relative to the centre of a row's illustration, with row numbers 1–5.
For area diagrams, 'pitch' separates the three named column centres.
"""
from html import escape
import re

from areas import REPO, STAGE, WORK, paper, symbol
from art import (EDGE, HEAD, MAIN, NAVY, WHITE, base, boxdraw, cat, circle, code,
                 group, header, hot, ink, light, path, rect, takeaway, txt, use)
from graph import (Branch, Commit, Head, HALO, HISTORY, arrow, badge, connect, line,
                   tag as branch_label)
from release import label, tag as tie
from sources import output
from zones import GOLD


PARAM = '#ad1457'
EXAMPLE = '#355075'
STASH_ID = output('stash', 'git stash pop')[-1].split('refs/')[1].split()[0]
TAGS = output('lab4 3ข', 'git tag')
REFLOG = output('reflog', 'git reflog -2')


# The thumbnails use the deck's HEAD and branch geometry. Short histories
# omit the hash unless it identifies a command argument or a switch target.
def _commit(c, sha=False):
    color = HISTORY[c.name][2]
    r = c.r
    a = circle(0, 0, r+4, HALO[color]) + circle(0, 0, r, color)
    a += circle(0, 0, r-3.5, 'none', WHITE, 1.8, 'opacity=".5"')
    name = c.name.split('@')[0]
    size = r if len(name) == 1 else 21
    a += code(0, size*.35, name, size, WHITE)
    if sha:
        a += code(0, r+22, HISTORY[c.name][0], 20, color)
    return group(a, c.x, c.y, extra=f'data-commit="{c.name}"')


def _add(x, y):
    a = circle(0, 0, 15, MAIN, ink, 2.5)
    return group(a+path('M-7 0H7M0 -7V7', stroke=WHITE, w=4), x, y)


def switch(row, pitch):
    name, target = (('add-area', 'A3'), ('open-days', '6'), ('fix-v1.0', '6'),
                    ('', '4'), ('main', '6'))[row-1]
    c = Commit(target, 168, -10, 25)
    h = Head(name or target, -162, c.y, 96, 44, 26)
    a = _commit(c, sha=row != 3)
    if row == 3:
        # v1.0 is the same commit 6 as in the tag and hotfix examples.
        a += label('v1.0', c.x, 29, w=86, h=25, fs=21, angle=0)
    if name:
        b = Branch(name, target, 14, c.y, 126 if name == 'main' else 176, 42, 24)
        a += group(branch_label(b, True), extra=f'data-branch="{name}" data-target="{target}"')
        a += connect(b, c, EDGE, active=True)
        a += connect(h, b, HEAD, pointing_at_active=True)
        if row in (2, 3):
            a += group(_add(0, 0), 104, -28, .9)
    else:
        a += connect(h, c, HEAD)
    a += group(badge(h), extra=f'data-head="{h.target}"')
    return group(a, extra=f'data-graph="switch-{row}"')


def _cloud(x, y):
    cloud = 'M-47 28C-84 28 -84 -16 -53 -18C-46 -44 -13 -44 2 -29C20 -48 52 -37 53 -15C86 -12 82 28 49 28Z'
    a = path(cloud, '#daefff', ink, 3.8) + txt(0, 10, 'GitHub', 27, 1, NAVY)
    return group(a, x, y)


def _transfer(start, end, y=0):
    """A transfer of changes, visually separate from the Git pointers."""
    d = abs(end-start)
    shape = f'M0 -6H{d-17}V-14L{d} 0L{d-17} 14V6H0Z'
    return group(path(shape, hot, ink, 3.2), start, y, rot=0 if end > start else 180)


def _over(start, end):
    # Bypass the middle area without crossing its icon.
    length = abs(end-start)
    curve = f'M0 -7Q18 -34 52 -34H{length-56}Q{length-29} -34 {length-10} -16'
    point = f'M{length-23} -14L{length-1} -6L{length-9} -29L{length-12} -18Z'
    a = path(curve, stroke=ink, w=12) + path(point, ink, ink, 5)
    a += path(curve, stroke=hot, w=6) + path(point, hot)
    if end < start:
        a = '<g transform="scale(-1 1)">'+a+'</g>'
    return group(a, start)


def _card(x, y, mark='edit', rotation=0):
    """Folded change card. The same marks are used for all four area pages."""
    a = paper(-19, -25, 38, 50, fold=10, stroke=3)
    a += path('M-11 -14H0M-11 -6H9', stroke=ink, w=3)
    if mark == 'edit':
        a += rect(-14, 1, 28, 17, '#9de4d5')
        a += path('M-10 9H-3M-6.5 5.5V13M2 9H10', stroke=MAIN, w=2.8)
    elif mark == 'new':
        a += _add(0, 8)
    elif mark == 'minus':
        a += circle(0, 8, 15, light, ink, 2.5) + path('M-8 8H8', stroke=HEAD, w=5)
    elif mark == 'done':
        a += circle(0, 8, 15, MAIN, ink, 2.5) + path('M-8 8L-2 14L9 2', stroke=WHITE, w=4)
    elif mark == 'cancel':
        a += circle(2, 9, 19, hot, ink, 3)
        a += path('M-6 1L10 17M10 1L-6 17', stroke=ink, w=5)
    elif isinstance(mark, Commit):
        a += circle(0, 10, 12, GOLD, ink, 2) + code(0, 17, mark.name, 20, NAVY)
    return group(a, x, y, rot=rotation)


def _prop(area, x, y=0, active=True):
    scale = {WORK: .52, STAGE: .47, REPO: .52}[area]
    a = symbol(area, x, y, scale)
    return a if active else group(a, extra='opacity=".31"')


def _areas(pitch, active, *, skip=()):
    return ''.join(_prop(area, x, active=area in active)
                   for area, x in zip((WORK, STAGE, REPO), (-pitch, 0, pitch))
                   if area not in skip)


def _restore_source(pitch, all_files):
    source, middle, head = line((pitch-88, pitch-24, pitch+36), -14, r=20, first=4)
    a = group(_commit(middle) + _commit(head), extra='opacity=".8"')
    a += connect(source, middle, MAIN) + connect(middle, head, MAIN)
    a += _transfer(source.x-source.r, -pitch+75, -2)
    a += _commit(source) + circle(source.x, source.y, 24, 'none', GOLD, 8)
    a += circle(source.x, source.y, 28, 'none', ink, 2)
    a += rect(source.x-42, 19, 84, 24, GOLD, ink, 2, 5)
    a += code(source.x, 37, 'HEAD~2', 20, NAVY) + code(head.x, 37, 'HEAD', 20, NAVY)
    if all_files:
        a += _prop(WORK, -pitch+15, -20)
        return a + ''.join(_card(-pitch+3+dx, 15, source, dx/13) for dx in (-44, 0, 44))
    return a + _prop(WORK, -pitch) + _card(-pitch+43, 2, source, 5)


def restore(row, pitch):
    # Rows 1 and 2 copy from the Staging Area to the folder.
    if row == 1:
        return (_areas(pitch, (WORK, STAGE)) + _card(-pitch+30, 10, 'cancel', 7)
                + _transfer(-35, -pitch+54))
    if row == 2:
        a = _areas(pitch, (STAGE,), skip=(WORK,)) + _prop(WORK, -pitch-6, -12)
        a += _transfer(-35, -pitch+54)
        for dx in (-34, 0, 34):
            a += group(_card(0, 0, 'cancel'), -pitch+dx, 16, .79, dx/5)
        return a
    if row == 3:
        # HEAD has no memo.txt. Matching it removes the staged copy only.
        return (_areas(pitch, (WORK, STAGE, REPO)) + _card(-pitch+29, 8, rotation=6)
                + _transfer(pitch-35, 56) + _card(30, 10, 'cancel', 7))
    return _restore_source(pitch, all_files=row == 5)


def reset(row, pitch):
    if row < 4:
        # main goes back one commit, as in the examples. The card shows where the work is left.
        old, new = (('5', '6'), ('6', 'U@6'), ('6', 'T@6'))[row-1]
        five, six = Commit(old, pitch-34, 10, 21), Commit(new, pitch+34, 10, 21)
        back = path(f'M{six.x} -14C{six.x-8} -36 {five.x+12} -36 {five.x+5} -18', stroke=hot, w=6)
        back += path(f'M{five.x-7} -23L{five.x+1} -11L{five.x+14} -19Z', hot, hot, 3)
        repo = group(_commit(six), extra='opacity=".35"') + _commit(five) + back
        if row == 3:
            a = _areas(pitch, (WORK, STAGE), skip=(REPO,))
            return a + ''.join(_card(x+30, 10, 'cancel', 7) for x in (-pitch, 0)) + repo
        area, x = ((STAGE, 23), (WORK, -pitch+29))[row-1]
        return _areas(pitch, (area,), skip=(REPO,)) + _card(x, 8, rotation=6) + repo
    if row == 4:
        # The local pointer and GitHub now identify the very same commit.
        c = Commit('6', -9, 0, 28)
        b = Branch('main', c.name, -150, 0, 122, 45, 26)
        a = branch_label(b, True) + connect(b, c, EDGE, active=True)
        return a + _commit(c) + _cloud(134, 1) + arrow(60, 0, c.x+c.r, 0, NAVY, 5, 17)
    a = ''
    for i, line in enumerate(REFLOG):
        sha, ref = line.split()[:2]
        y = -19 + 38*i
        a += code(-90, y+9, ref.rstrip(':'), 27, HEAD)
        a += arrow(-10, y, 29, y, HEAD, 4, 16) + code(106, y+9, sha, 27, MAIN)
    return a


def _drawer(x, filled=False, listing=False, dropped=False):
    # The notched pink front and dark handle follow the drawer on page 9.
    w = 89 if listing else 49
    a = path(f'M{-w} -3L{-w+14} -23H{w-14}L{w} -3V30H{-w}Z', '#a5cee0', ink, 3.5)
    if filled:
        a += _card(-9, -13, rotation=-8) + _card(9, -12, rotation=6)
    face = f'M{-w} -3H-18L-13 3H13L18 -3H{w}V32H{-w}Z'
    a += path(face, hot, ink, 3.5)
    if listing:
        a += rect(-81, -4, 162, 35, base, ink, 3, 4) + code(0, 22, STASH_ID, 26)
    else:
        a += rect(-19, 12, 38, 6, ink, r=3)
    if dropped:
        a += _card(0, -8, 'cancel', 5)
    return group(a, x, 3)


def stash(row, pitch):
    if row in (1, 2):
        a = _prop(WORK, -pitch-17, 11) + _card(-pitch+12, 9, rotation=4)
        if row == 2:
            a += _card(-pitch+48, 8, 'new', 9)
        a += _prop(STAGE, -13, 10) + _card(14, 10, rotation=6)
        a += _drawer(pitch, filled=True)
        a += _over(-pitch+(72 if row == 2 else 38), pitch-51)
        return a + _transfer(40, pitch-53, 14)
    if row == 4:
        return (_prop(WORK, -pitch) + _card(-pitch+31, 8, rotation=6)
                + _prop(STAGE, 0, active=False) + _drawer(pitch)
                + _over(pitch-56, -pitch+54))
    a = _areas(pitch, (), skip=(REPO,))
    return a + _drawer(pitch, filled=row == 3, listing=row == 3, dropped=row == 5)


def revert(row, pitch):
    if row in (1, 2):
        old, new = ('9', 'R@9') if row == 1 else ('R@9', '+@R')
        left, right = Commit(old, pitch-43, 0, 23), Commit(new, pitch+38, 0, 26)
        # The files change too, so both areas stay in full colour.
        return (_areas(pitch, (WORK, STAGE), skip=(REPO,)) + _commit(left)
                + connect(left, right, MAIN) + _commit(right))
    if row == 3:
        # No new commit yet: main stays at 9 and the inverse waits in the Staging Area.
        return (_areas(pitch, (WORK, STAGE), skip=(REPO,)) + _card(24, 7, 'minus', 5)
                + _commit(Commit('9', pitch, 0, 27)))
    if row == 4:
        return (_areas(pitch, (STAGE,), skip=(REPO,)) + _card(24, 7, 'done', 5)
                + _transfer(49, pitch-30) + _commit(Commit('C', pitch, 0, 28)))
    # Aborting restores both the file and index, keeping main at 9.
    a = _areas(pitch, (WORK, STAGE), skip=(REPO,))
    a += ''.join(_card(x+30, 10, 'cancel', 7) for x in (-pitch, 0))
    return a + _commit(Commit('9', pitch, 0, 27))


def tag(row, pitch):
    early, current = TAGS
    if row == 3:
        return (label(early, -79, 0, w=128, h=54, fs=28, angle=-5)
                + label(current, 79, 0, w=128, h=54, fs=28, angle=-5))
    if row in (1, 2):
        # v1.0 names the current commit R. v0.1 names 6 by its hash, long after 7 exists.
        left, old, new = (-133, '9', 'R@9') if row == 1 else (15, '6', '7')
        older, tip = Commit(old, left, -8, 25), Commit(new, left+110, -8, 25)
        a = _commit(older, True) + connect(older, tip, MAIN) + _commit(tip, True)
        if row == 1:
            return a + tie('current', current, tip, 107, -4, w=120, h=48, fs=27)
        return a + tie('older', early, older, -115, -4, w=120, h=48, fs=27)
    a = _cloud(95, 2) + _transfer(-47, 17)
    if row == 4:
        return a + label(current, -113, 0, w=112, h=46, fs=26, angle=-5)
    return (a + label(early, -113, -22, w=107, h=38, fs=25, angle=0)
            + label(current, -113, 22, w=107, h=38, fs=25, angle=0))


# Keep the same reading order and row heights. Long invocations need more
# of the left column, while the drawer diagram needs two independent arrows.
# Diagram function -> (column boundaries, cat pose, tilt, legend lines).
REVISION = '<commit> = hash, HEAD~N, branch หรือ tag'
LAYOUTS = {
    switch:  (685, 1143, 'teach',   -6, ('<branch> = ชื่อ branch', REVISION)),
    stash:   (468, 1026, 'focus',    6, ('-u = รวมไฟล์ใหม่', STASH_ID+' = รายการล่าสุด')),
    restore: (781, 1195, 'check',   -7, ('<file> = ชื่อไฟล์', 'HEAD~N = ย้อนจาก HEAD จำนวน N commit')),
    reset:   (640, 1108, 'worry',    5, (REVISION, 'HEAD~N = ย้อนจาก HEAD จำนวน N commit')),
    revert:  (682, 1153, 'idea',    -3, (REVISION, '<commit ของ Revert> = รหัสของ Revert')),
    tag:     (798, 1182, 'wink',     7, ('<name> = ชื่อ tag    <message> = ข้อความ', REVISION)),
}


def _lettering(x, y, value, size, *, width=0, legend=False):
    """Colour entire placeholders, leaving quotes, options and '=' literal."""
    face = 'Mitr' if legend else 'SpaceMono, Mitr'
    color = NAVY if legend else ink
    weight = 500 if legend else 600
    fit = f' textLength="{width}" lengthAdjust="spacingAndGlyphs"' if width else ''
    spans = ''
    for token in re.split(r'(<[^>]+>|stash@\{0\}|^-u|^HEAD~N|(?<==)HEAD~N)', value):
        if not token:
            continue
        s = escape(token)
        if token.startswith('<') or token in ('-u', STASH_ID, 'HEAD~N'):
            s = f'<tspan fill="{PARAM}" font-weight="600" font-family="SpaceMono, Mitr">{s}</tspan>'
        spans += s
    return (f'<text x="{x}" y="{y}" font-family="{face}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}"{fit}>{spans}</text>')


def _columns(draw, left, right):
    a = rect(20, 140, 1560, 68, NAVY)
    a += path(f'M{left+11} 140H{right+11}L{right} 208H{left}Z', light, ink, 4)
    a += txt(66, 188, 'รูปแบบคำสั่ง', 33, 1, base, 'start')
    a += txt(right+23, 188, 'ใช้เมื่อ', 33, 1, base, 'start')
    centre, pitch = (left+right)/2, (right-left)/3
    if draw in (switch, tag):
        a += txt(centre, 188, 'ผลลัพธ์', 33, 1)
    else:
        names = (WORK, STAGE, 'stash' if draw == stash else REPO)
        for i, name in enumerate(names):
            x = centre + pitch*(i-1)
            if name == 'stash':
                a += code(x, 187, name, 30)
            else:
                top, bottom = name.split()
                a += txt(x, 172, top, 23, 1) + txt(x, 197, bottom, 23, 1)
    return a + path('M18 208H1574', stroke=ink, w=4)


def _row(draw, number, row, left, right):
    syntax, example, purpose = row
    fs = 38 if draw == stash else 34
    available = left-84
    # Space Mono occupies .612 em per character. Fit only the longest lines.
    fit = available if len(syntax)*fs*.612 > available else 0
    a = _lettering(65, -7 if example else round(fs*.34), syntax, fs, width=fit)
    if example:
        a += txt(65, 31, 'เช่น', 27, fill=EXAMPLE, anchor='start')
        fit = available-54 if len(example)*30*.612 > available-54 else 0
        a += code(119, 31, example, 30, EXAMPLE, anchor='start', width=fit)
    diagram = draw(number, (right-left)/3)
    a += group(diagram, (left+right)/2, extra='data-illustration=""')
    lines = purpose.splitlines()
    for i, line in enumerate(lines):
        a += txt(right+20, 10+36*i-18*(len(lines)-1), line, 28, anchor='start')
    return group(a, extra=f'data-form="{number}"')


def _paws(draw):
    left = use('paw', 730, 138, .41, -12)
    right = use('paw', 817, 138, .41, 13)
    if draw == stash:
        left = _card(726, 113, rotation=-12) + use('paw', 740, 129, .39, 16)
    elif draw == restore:
        right = ''  # The lens already has a paw.
    elif draw == reset:
        right = use('paw', 818, 111, .42, -19)
    elif draw == tag:
        left = label('', 703, 109, w=68, h=35, angle=11)
        left += use('paw', 731, 120, .39, 32)
    return left + right


def summary(title, page, draw, rows, reminder, step=''):
    """Assemble the final reference panel above the standard takeaway."""
    pitch = 500 / len(rows)
    left, right, pose, tilt, legend = LAYOUTS[draw]
    top = header(title, page, 623 if draw != tag else 595, 50, step, width=570 if draw != tag else 538)
    a = rect(0, 0, 1600, 3, base) + group(top, y=2)
    a += path('M805 17H1262L1244 125H786Z', base)
    a += path('M795 28H804L788 122H779Z', hot)
    a += cat(729, 82, .41, tilt, pose)
    for i, text in enumerate(legend):
        a += _lettering(808, 62+44*i, text, 27, legend=True, width=437 if len(text)>29 else 0)
    frame = 'M48 144H1566L1547 708H29Z'
    b = rect(left, 208, right-left, 500, '#fff6f8')
    b += path(f'M{left} 208V712M{right} 208V712', stroke=ink, w=2.8)
    b += _columns(draw, left, right)
    for n, row in enumerate(rows, 1):
        y = 208 + pitch*(n-1)
        if n > 1:
            b += path(f'M16 {y}H1570', stroke=ink, w=3.2)
        b += group(_row(draw, n, row, left, right), y=208 + pitch*(n-.5))
    a += boxdraw(frame, b, 'forms', WHITE, shadow=6, w=5.5)
    return a + group(_paws(draw), -44) + takeaway(reminder, 1384, 35, .79)
