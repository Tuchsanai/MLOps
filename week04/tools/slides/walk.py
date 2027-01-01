"""One complete start, command and result per example, with an optional table."""
from dataclasses import dataclass
from html import escape
import re

import forms
import release
import zones
from areas import WORK, STAGE, REPO, symbol
from art import (EDGE, HEAD, MAIN, NAVY, WHITE, base, boxdraw, cat, chevron,
                 circle, clip, code, group, header, hot, ink, light, part,
                 path, rayburst, rect, sparkle, takeaway, txt, use)
from case import ADDED, FILE, REMOVED, reading
from story import RUN, mark
from graph import Branch, Commit, Head, HISTORY, arrow, badge, connect, graph, tag
from sources import PHAYA, SECTIONS, output
from zones import Change, GOLD, MINT, cancel_mark

TOP, BOTTOM = 311, 618
LEFT, RIGHT = 216, 1550
W, S = 418, 823
DASH = 'stroke-dasharray="9 8"'


@dataclass(frozen=True)
class Example:
    topic: str
    number: int
    syntax: str
    command: str
    section: str
    caption: str
    place: int
    total: int

    @property
    def full(self):
        return self.topic == 'tag'

    @property
    def inset(self):
        # Leave extra room for two lines of clean.py in both repository rows.
        return 12 if self.topic == 'revert' else 0

    @property
    def readonly(self):
        return self.command in ('git tag', 'git tag -n', 'git stash list', 'git reflog -2')

    def lines(self):
        lines = output(self.section, self.command)
        if self.topic == 'stash' and self.number == 4:
            return [lines[4], lines[-1].split(' (')[0]]  # without the 40-character id
        if self.topic == 'revert':
            return lines[:1]
        if self.topic == 'tag' and self.number >= 4:
            return lines[1:]
        return lines


def walkthrough(title, page, topic, rows, captions, reminder='', *, first=1, steps=0, total=0):
    """One step per example: start, command and result together. With a reminder, the table comes first.

    first is the number of the first row among the forms of this command.
    steps and total count the whole page when it goes on with another drawing.
    """
    examples = []
    for i, ((syntax, command, _), caption) in enumerate(zip(rows, captions, strict=True)):
        command, number = command or syntax, first+i
        section = f'form {topic} {number}'
        if topic == 'tag':
            if command == 'git tag -n':
                section, number = 'case tag -n', 3
            else:
                section = f'form tag {(2, 3, 1, 4, 5)[number-1]}'
        elif topic == 'revert':
            section = ('case revert', 'case reapply', 'case no-commit')[i]
        examples.append(Example(topic, number, syntax, command, section, caption, i+1, total or len(rows)))
    steps = steps or len(rows) + bool(reminder)

    def render(step):
        count = f'{step}/{steps}' if steps > 1 else ''
        if reminder and step == 1:
            return forms.summary(title, page, getattr(forms, topic), rows, reminder, count)
        ex = examples[step-1-bool(reminder)]
        return heading(title, page, count, ex) + board(ex) + takeaway(ex.caption, 1400, 34, .78, False, 235)
    return render


def heading(title, page, count, ex):
    a = header(title, page, 650 if ex.topic != 'tag' else 584, 49, count,
               width=595 if ex.topic != 'tag' else 0)
    a += path('M708 11H1257L1239 135H684Z', base)
    a += path('M693 22H703L684 129H674Z', hot)
    a += txt(723, 60, 'รูปแบบที่', 30, 1, NAVY, 'start')
    b = code(918, 60, f'{ex.place}/{ex.total}', 33, forms.PARAM)
    for j in range(ex.total):
        b += path(f'M{993+48*j} 35h35l-7 24h-35Z', hot if j < ex.place else light, ink, 2.5)
    fs = 34 if len(ex.syntax) <= 30 else 31
    available = 536
    b += forms._lettering(716, 117, ex.syntax, fs,
                          width=available if len(ex.syntax)*fs*.62 > available else 0)
    return rect(0, 0, 1600, 3, base) + group(a + part('form', b), y=2)


def guide(ex):
    pose = ('teach', 'wink', 'relief', 'shock', 'check')[ex.number-1]
    if ex.readonly:
        pose = 'check'
    elif ex.command.endswith('drop') or ex.command.startswith('git reset --hard'):
        pose = 'worry'
    elif ex.topic in ('tag', 'revert', 'stash'):
        pose = ('focus', 'teach', 'idea', 'inspect', 'wink')[ex.number-1]
    y = 216
    a = rect(20, 140, 194, 595, NAVY)
    a += path('M20 140H220V275H20Z', hot)
    a += rayburst(134, 235, 121, 95, 15, base, inner=.68)
    a += cat(131, y+13, .405 if ex.full else .48, -5, pose, key='cat')
    a += rect(28, 275, 188, 110, NAVY)
    a += path('M34 275H216', stroke=ink, w=5)
    a += use('paw', 85, 272, .45, 10) + use('paw', 177, 272, .45, -13)
    if ex.full:
        a = group(a, y=-23)
        a = rect(22, 150, 192, 580, NAVY) + a
    offset = -33 if ex.full else 0
    top, bottom = 406+offset+ex.inset, 525+offset-ex.inset
    a += rect(25, top, 193, bottom-top, hot)
    a += path(f'M214 141V715M24 {top}H220M24 {bottom}H220', stroke=ink, w=5)
    for i, (x, y, label) in enumerate(((131, 321, 'เริ่มต้น'), (126, 442, 'คำสั่ง'),
                                       (122, 594, 'ผลลัพธ์')), 1):
        if ex.full:
            y += -17 if i == 3 else offset
        compact = i == 2 and ex.inset
        if compact:
            y += 5
        a += circle(x, y, 20 if compact else 23, base if i == 2 else hot, ink, 3.5)
        a += code(x, y+10, str(i), 29)
        a += txt(x, y+(54 if compact else 62), label, 30, 1, ink if i == 2 else base)
    return clip('guide', 'M20 140H216V730H20Z', a)


def columns(ex):
    if ex.topic == 'stash':
        return [(WORK, 579), (STAGE, 810), ('stash', 1166), (REPO, RIGHT)]
    if ex.topic == 'revert':
        return [(WORK, 586), (STAGE, 952), (REPO, RIGHT)]
    if ex.topic == 'reset':
        return [(WORK, 604), (STAGE, 984), (REPO, RIGHT)]
    return [(WORK, 621), (STAGE, 1026), (REPO, RIGHT)]


def grid(ex):
    if ex.full:
        if ex.number >= 4:
            d = 'M1114 143H1570V716H1114Z'
            return path(d, '#eff8ff', ink, 4)
        return ''
    a = rect(212, 140, 1375, 78, light)
    left = LEFT
    for area, right in columns(ex):
        x = (left+right)//2
        a += path(f'M{left} 143h112l-61 73h-51Z', 'url(#white)')
        if area == 'stash':
            a += group(forms._drawer(0, filled=True), x-80, 184, .69)
            a += code(x+34, 195, area, 33)
        elif right-left < 260:
            a += txt(x, 194, area, 28, 1)
        else:
            icon = {WORK: 163, STAGE: 145, REPO: 169}[area]
            a += symbol(area, x-icon+13, 184, .38)
            a += txt(x+33, 194, area, 29 if right-left < 395 else 31, 1)
        if left != LEFT:
            a += path(f'M{left} 145V{408+ex.inset}M{left} {524-ex.inset}V721', stroke=ink, w=4)
        left = right
    return a + path('M215 218H1575', stroke=ink, w=5)


def reply_text(ex, lines, x):
    if not lines:
        return txt((x+1520)//2, 475, '(ไม่มีข้อความตอบกลับ)', 28, fill='#beb8c6')
    if ex.topic == 'stash' and ex.number < 3:
        # Wrap before the WIP description, preserving all words and spaces.
        split = lines[0].index('WIP')
        lines = [lines[0][:split], lines[0][split:]]
    elif ex.command == 'git stash drop':
        split = lines[0].index('(')
        lines = [lines[0][:split], lines[0][split:]]
    a = ''
    for j, line in enumerate(lines):
        fs = 29 if len(line) <= 42 else 27
        y = 476 + (j*2-len(lines)+1)*21
        color = GOLD if len(lines) == 1 or j else base
        if ex.readonly:
            # Keep the complete original line selectable across the emphasis.
            stop = 9 if ex.topic == 'stash' else 7 if ex.topic == 'reset' else len(line)
            if ex.topic != 'reset' or j:
                a += (f'<text x="{x}" y="{y}" xml:space="preserve" font-family="SpaceMono" '
                      f'font-size="{fs}" font-weight="600" fill="{base}">'
                      f'<tspan fill="{GOLD}">{escape(line[:stop])}</tspan>{escape(line[stop:])}</text>')
                continue
        fit = 1520-x if len(line)*fs*.62 > 1520-x else 0
        a += code(x, y, line, fs, color, anchor='start', width=fit,
                  extra='xml:space="preserve" style="tab-size:2"')
    return a


def terminal(ex, targets):
    """Keep the prompt stationary when Git's reply appears."""
    a = rect(212, 406+ex.inset, 1360, 119-2*ex.inset, ink)
    for x, tip in targets:
        d = f'M{x-19} 409L{x} {tip}L{x+19} 409Z'
        a += path(d, ink)
        if tip <= 392:
            a += path(f'M{x-8} 408L{x} {tip+9}L{x+8} 408Z', hot)
    fs = 30 if len(ex.command) >= 40 or ex.command.endswith('origin/main') else 35
    prompt = path('M248 452l15 14-15 14', stroke=hot, w=7)
    a += prompt + part('command', code(285, 478, ex.command, fs, base, anchor='start'))
    split = max(735, round(285 + len(ex.command)*fs*.615 + 28))
    if ex.topic == 'stash' or ex.command == 'git reflog -2':
        split = 625
    a += chevron(split, 466)
    a += part('reply', reply_text(ex, ex.lines(), split+67), 40)
    return group(a, y=-33 if ex.full else 0)


def board(ex):
    a = grid(ex) + guide(ex)
    before, targets = state(ex, False)
    a += group(before, y=262 if ex.full else TOP+ex.inset//2)
    a += terminal(ex, targets)
    after = state(ex, True)[0]
    if ex.readonly:
        after += same_mark(LEFT)
    a += group(after, y=601 if ex.full else BOTTOM-ex.inset//2)
    return boxdraw('M54 151H1565L1547 711H34Z', a, 'walk', WHITE, 7, 5.5)


def empty(x, y=0):
    return path(f'M{x-20} {y}h40', stroke='#c8c7cf', w=7)


def card(change, *, small=False, width=350, ghost=False):
    """A folded change sheet, with room for a second file when needed."""
    if not small and not ghost and width == 350:
        return zones.sheet(change)
    h, w = (37 if small else 55), width//2
    fold = 22 if small else 28
    d = f'M{-w} {-h}H{w-fold}L{w} {fold-h}V{h}H{-w}Z'
    a = '' if ghost else group(path(d, ink), 4, 4)
    a += path(d, base, ink, 4, DASH if ghost else '')
    a += path(f'M{w-fold} {-h}v{fold}h{fold}Z', light, ink, 3.5)
    fs = 25 if small else 28
    a += code(-4, -7 if small else -10, change.filename, fs, NAVY)
    y = 15 if small else 24
    color, bg = (MAIN, MINT) if change.sign == '+' else ('#9d1446', light)
    a += rect(-w+8, y-16, 2*w-16, 32, bg, r=3)
    line = change.sign + ' ' + change.line
    fs = 24 if small else 26
    a += code(0, y+8, line, fs, color, width=width-24 if len(line)*fs*.615 > width-24 else 0)
    return group(a, extra='opacity=".5"') if ghost else a


def discarded(key, change, x, y=0, small=False):
    width = 310 if small else 350
    a = group(card(change, small=small, width=width, ghost=True), x, y)
    a += path(f'M{x-124} {y+32 if not small else y+21}l248 -13', stroke=HEAD, w=4.5)
    a += cancel_mark(x+width//2-21, y-(19 if small else 34), 25 if small else 31)
    return part(key+'-remove', a, 85, 'pop')


def flow(x1, x2, y=0):
    """Pink outlined arrow distinguishes file movements from history edges."""
    span = abs(x2-x1)
    d = f'M0 -9H{span-29}V-24L{span} 0L{span-29} 24V9H0Z'
    a = path(d, hot, WHITE, 12) + path(d, hot, ink, 4.5)
    a += path(f'M8 -3H{span-27}', stroke=base, w=3)
    return group(a, x1, y, rot=0 if x2 > x1 else 180)


def travel(key, body, start, end, trail, ghost=True):
    """Show direction in the result row without moving cards between examples."""
    a = group(body, *start, extra='opacity=".17"') if ghost else ''
    a += part(key+'-direction', trail, 70)
    return a + part(key, group(body, *end), 55)


def history(key):
    nodes = [Commit(str(i), x, 13, 29, 22) for i, x in enumerate((1115, 1288, 1461), 4)]
    branch = Branch('main', '6', 1461, -58, 124, 40, 27)
    head = Head('main', 1288, -58, 114, 45, 29)
    return graph(key, nodes, [branch], head)


def changes(ex, after):
    """Read tracked file diffs from [start] / [end], including spaces in lines."""
    rows = SECTIONS[ex.section]
    i = rows.index('[end]' if after else '[start]')
    work, stage = rows[i+1:i+3]
    edits, rest = work.split(' new: ')
    new = rest.split(' short:')[0].split()

    def files(row):
        return [Change(name, data.strip(), sign) for name, sign, data in
                re.findall(r'<([^>]+)> ([+-])([^<]+)', row)]
    return files(edits), files(stage), new


def restore(ex, after, key):
    n = ex.number
    work, stage, _ = changes(ex, False)
    a = history(key)
    targets = [(W, 376)]
    if n == 1:
        a += discarded('test', work[0], W) if after else group(card(work[0]), W)
        a += group(card(stage[0]), S)
    elif n == 2:
        for change, y in zip(reversed(work), (-45, 42)):
            if after:
                a += discarded(change.filename, change, W, y, True)
            else:
                a += group(card(change, small=True, width=322), W, y)
        a += empty(S)
        targets = [(W+176, 371)]
    else:
        targets = [(S, 376)]
        paper = card(stage[0], width=324)
        if after:
            a += travel('memo', paper, (S, 0), (W, 0), flow(S-118, W+172))
        else:
            a += empty(W) + group(paper, S)
    return a, targets


def state(ex, after):
    key = 'result' if after else 'start'
    draw = {'restore': restore, 'tag': tags, 'stash': stash,
            'reset': reset, 'revert': revert}[ex.topic]
    return draw(ex, after, key)


def same_mark(x, y=0):
    # An equals sign accompanies two identical drawings for a read-only command.
    a = circle(0, 0, 29, MINT, ink, 4)
    a += path('M-13 -6H13M-13 6H13', stroke=MAIN, w=6)
    return part('unchanged', group(a, x, y), 135, 'pop')


def tags(ex, after, key):
    n = ex.number
    remote = n >= 4
    xs = (297, 454, 611, 768) if remote else (340, 575, 810, 1045)
    names = ('4', '5', '6') if n == 1 else ('4', '5', '6', '7')
    nodes = [Commit(name, x, 27, 34, 23) for name, x in zip(names, xs)]
    branch = Branch('main', names[-1], 895 if remote else 1240, 27, 122, 46, 27)
    head = Head('main', 1048 if remote else 1436, 27, 108, 46, 29)
    a = graph(key, nodes, [branch], head)
    early, current = forms.TAGS
    labels = [(early, nodes[2]), (current, nodes[-1])]
    targets = []
    if n <= 2:
        version, node = labels[2-n]
        x, y = node.x+110, -62
        targets = [(node.x, 396)]
        if after:
            # A new tag is tied to the selected node, leaving the branch in place.
            a += release.tag(key+str(2-n), version, node, x, y, w=153, h=59, fs=31)
            a += sparkle(x+97, y-7, 23, hot, 6)
    else:
        for i, (version, node) in enumerate(labels):
            x = node.x + (70 if remote else 110)
            a += release.tag(key+str(i), version, node, x, -62, w=130 if remote else 153,
                             h=51 if remote else 59, fs=29 if remote else 31)
    if remote:
        targets = [(1326, 375)]
        a += group(forms._cloud(0, 0), 1326, 36, 1.13)
        if n == 5:
            a += release.label(current, 1424, -55, w=139, h=55, fs=29)
        elif not after:
            a += empty(1326, -55)
        idx = 1 if n == 4 else 0
        version, node = labels[idx]
        if after:
            x = 1424 if n == 4 else 1227
            # Keep the second push clear of v1.0, which is already on GitHub.
            trail = flow(919 if n == 4 else 1014, x-81, -55)
            if n == 5:
                trail += sparkle(node.x-23, -68, 23, hot, -8)
            a += part('push', trail, 35)
            a += part('send-'+version, release.label(
                version, x, -55, w=139, h=55, fs=29), 70)
    return a, targets


def memo_card(name):
    d = 'M-157 -26H136L157 -5V26H-157Z'
    a = group(path(d, ink), 4, 4) + path(d, base, ink, 4)
    a += path('M136 -26V-5H157Z', light, ink, 3)
    a += forms._add(-135, 0)
    a += code(-46, 9, name, 25, NAVY)
    return a + txt(78, 9, 'ไฟล์ใหม่', 27, 1, MAIN)


def stash(ex, after, key):
    work, stage, drawer = 397, 694, 988
    n = ex.number
    nodes = [Commit(str(i), x, 13, 29, 22) for i, x in enumerate((1219, 1350, 1479), 4)]
    b = Branch('main', '6', 1479, -58, 107, 40, 25)
    h = Head('main', 1320, -58, 107, 43, 28)
    a = graph(key, nodes, [b], h)
    edits, _, new = changes(ex, False)
    update = edits[0] if edits else Change(zones.BANG_RAK.filename, PHAYA)
    paper = card(update, small=True, width=310)
    if n <= 2:
        note = memo_card(new[0])
        if not after:
            a += group(paper, work, -32) + empty(drawer)
        if not after or n == 1:
            a += group(note, work, 46)
        if after:
            a += travel('tracked', paper, (work, -32), (drawer, -32),
                        flow(work+165, drawer-166, -32))
            if n == 2:
                a += travel('new', note, (work, 46), (drawer, 46),
                            flow(work+165, drawer-166, 46))
        targets = [(work, 393)]
    else:
        targets = [(drawer, 386)]
        saved = group(paper, drawer, -32) + code(drawer, 62, forms.STASH_ID, 29, NAVY)
        if not after or n == 3:
            a += saved
        if n == 4 and after:
            a += travel('pop', paper, (drawer, -32), (work, -32),
                        flow(drawer-160, work+166, -32))
        if n == 5 and after:
            a += discarded('drop', update, drawer, -32, True)
        if n in (4, 5) and after:
            a += group(code(drawer, 62, forms.STASH_ID, 29, NAVY), extra='opacity=".3"')
            a += path(f'M{drawer-80} 59l160 -14', stroke=HEAD, w=4)
        if not after or n != 4:
            a += empty(work)
    if not after or ex.readonly or n == 5:
        a += empty(stage)
    return a, targets


WORK_X, INDEX_X, REPO_X = 410, 794, 1267


def diff_strip(change, name):
    d = 'M-257 -20H238L257 -1V20H-257Z'
    a = path(d, base, ink, 3.5) + path('M238 -20V-1H257Z', light, ink, 3)
    a += circle(-233, 0, 16, MAIN) + code(-233, 8, name.split('@')[0], 22, WHITE)
    dim = 128 if change == zones.README else 192
    a += code(-208+dim/2, 8, change.filename, 24, NAVY, width=dim)
    plus = change.sign == '+'
    left = -200+dim
    a += rect(left, -16, 435-dim, 32, MINT if plus else light, r=3)
    a += code((235+left)/2, 8, change.sign+' '+change.line, 24, MAIN if plus else '#9d1446',
              width=424-dim)
    return a


def compact_node(node, focus=False, dashed=False):
    x, y, r = node.x, node.y, node.r
    sha = HISTORY[node.name][0]
    if dashed:
        a = circle(x, y, r, WHITE, MAIN, 3, DASH) + code(x, y+9, '6', 26, MAIN)
        return group(a, extra='opacity=".62" data-commit="6"')
    a = circle(x, y, r+4, '#d8eeea') + circle(x, y, r, MAIN)
    a += circle(x, y, r-3.5, 'none', WHITE, 1.8, 'stroke-opacity=".46"')
    a += code(x, y+8, node.name.split('@')[0], 24, WHITE)
    if focus:
        a += rect(x-51, y+r+2, 102, 24, GOLD, ink, 2, 5)
    a += code(x, y+r+22, sha, 21, MAIN)
    return group(a, extra=f'data-commit="{node.name}"')


def pointer(x, target, y):
    """A HEAD and branch that move together, both labelled in the graph."""
    b = Branch('main', target, x, y, 105, 34, 24)
    h = Head('main', x-132, y, 92, 36, 25)
    # The branch tag only uses the target for its lane colour.
    label = tag(b, True)
    a = connect(h, b, HEAD, pointing_at_active=True) + badge(h) + label
    return group(a, extra=f'data-branch="main" data-target="{target}" data-head="main"')


def repo(key, names, xs, current, after, *, previous=None, focus=None,
         faded=False, dashed=False, remote=False, wide=False):
    """The node coordinates stay fixed when a pointer or the last diff moves."""
    y, r, above = (13, 29, -58) if wide else (-5, 22, -65)
    nodes = {name: Commit(name, x, y, r) for name, x in zip(names, xs)}
    a = ''
    last = None
    for name, node in nodes.items():
        dim = name == '6' and (faded or dashed)
        if last:
            edge = connect(last, node, MAIN)
            a += group(edge, extra='opacity=".26"') if dim else edge
        cell = compact_node(node, focus == name, dashed and name == '6')
        if faded and name == '6':
            cell = group(cell, extra='opacity=".21"')
        a += cell
        last = node
    x = nodes[current].x
    if previous:
        old = nodes[previous].x
        if after:
            if old > x:
                a += group(pointer(old, previous, above), extra='opacity=".19"')
                a += arrow(old-181, above, x+63, above, hot, 6, 17)
            else:
                ghost = Head('main', old-132, above, 92, 36, 25)
                a += group(badge(ghost), extra='opacity=".20"')
                a += arrow(old-86, above, x-186, above, hot, 6, 16)
    a += part(key+'-main', pointer(x, current, above), 65)
    a += part(key+'-edge', arrow(x, above+24, x, y-r, EDGE, 4.5, 15), 265 if after and previous else 0)
    if remote:
        origin = Branch('origin/main', '6', 1448, y, 178, 43, 24)
        link = connect(origin, nodes['6'], MAIN) + tag(origin, False)
        a += group(link, extra='data-branch="origin/main" data-target="6"')
    return group(a, extra=f'data-graph="{key}"')


def reset(ex, after, key):
    n = ex.number
    if n >= 4:
        forward = n == 4
        main = '6' if after and forward else '5'
        a = repo(key, ('5', '6'), (1184, 1312), main, after,
                 previous='5' if forward else None, remote=forward,
                 dashed=not forward, wide=True)
        a += empty(WORK_X)
        a += empty(INDEX_X)
        return a, [(1448, 358)] if forward else []

    a = repo(key, ('5', '6'), (1184, 1448), '5' if after else '6', after,
             previous='6', focus='5', faded=after)
    strip = diff_strip(zones.README, '6')
    if not after:
        a += group(strip, REPO_X, 66)
    elif n in (1, 2):
        a += group(strip, REPO_X, 66, extra='opacity=".17"')
    else:
        a += group(strip, REPO_X, 66, extra='opacity=".33"')
        a += path('M1075 77L1467 56', stroke=HEAD, w=4)
        a += cancel_mark(1500, 58, 23)

    if n == 3:
        change = changes(ex, False)[0][0]
        a += discarded('pending', change, WORK_X) if after else group(card(change, width=337), WORK_X)
        a += empty(INDEX_X)
    else:
        dest = INDEX_X if n == 1 else WORK_X
        if not after:
            a += empty(INDEX_X) + empty(WORK_X)
        elif n == 1:
            a += empty(WORK_X)
        if after:
            a += travel('readme', card(zones.README, width=332), (REPO_X, 43), (dest, 0),
                        flow(1075, dest+177, 20), ghost=False)
    return a, [(1184, 399)]


def clean_card(diff, commit=None):
    """Show the complete change, wrapping only at the comment."""
    staged = commit is None
    w, h = (162, 64) if staged else (271, 28)
    d = f'M{-w} {-h}H{w-18}L{w} {18-h}V{h}H{-w}Z'
    a = path(d, base, ink, 3.5)
    a += path(f'M{w-18} {-h}v18h18Z', light, ink, 3)
    if staged:
        a += code(0, -28, FILE, 27, NAVY)
    else:
        a += circle(-238, 0, 17, MAIN) + code(-238, 8, commit.split('@')[0], 24, WHITE)
        a += code(-147, 8, FILE, 24, NAVY)
    color, bg = (MAIN, MINT) if diff == ADDED else ('#9d1446', light)
    x, y = (0, 20) if staged else (92, 0)
    a += rect(x-150, y-25, 300, 50, bg, r=4)
    expr, comment = diff.split('  #')
    a += code(x, y-4, expr, 24, color, width=283, extra='xml:space="preserve"')
    a += code(x, y+21, '#'+comment, 24, color, width=283)
    return a


def reader_result(section, occurrence=1):
    value, ok = reading(section, occurrence)
    a = code(401, -26, RUN, 31, NAVY)
    a += rect(257, -3, 288, 68, MINT if ok else light, r=12)
    a += mark(295, 31, ok, 22)
    a += code(399, 44, value, 39)
    return a + txt(500, 42, 'ถูก' if ok else 'ผิด', 31, 1)


def revert(ex, after, key):
    # Each commit has a fixed column, even when the window starts at 8.
    xs = {'7': 1010, '8': 1128, '9': 1246, 'R@9': 1364, '+@R': 1482}
    reapply = ex.number == 2
    focus = 'R@9' if reapply else '8'
    names = ['8', '9', 'R@9'] if reapply else ['7', '8', '9']
    staged = after and ex.number == 3
    if after and not staged:
        names.append('+@R' if reapply else 'R@9')
    tip = names[-1]
    nodes = [Commit(name, xs[name], -13, 20) for name in names]
    a = ''.join(connect(left, right, MAIN) for left, right in zip(nodes, nodes[1:]))
    a += ''.join(compact_node(node, node.name == focus) for node in nodes)
    a += pointer(xs[tip], tip, -70)
    a += arrow(xs[tip], -50, xs[tip], -33, EDGE, 4.5, 15)
    a = group(a, extra=f'data-graph="{key}"')
    change = tip if after and not staged else focus
    a += group(clean_card(REMOVED if change == 'R@9' else ADDED, change), 1253, 64)
    a += group(clean_card(REMOVED), 769) if staged else empty(769)
    if staged:
        a += empty(401)
    elif after:
        a += reader_result(ex.section)
    else:
        a += reader_result('case revert' if reapply else 'case find')
    return a, []
