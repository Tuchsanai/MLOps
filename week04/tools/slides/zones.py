"""Shared three-area diagrams. Coordinates for moves are in the deck's viewBox.

Start with board(), draw the command and repository(), then transfer() the
active Change. When moving into a commit, pass its name as moving to omit
the static copy of that card. Keep the moving card outside clipped panels.
"""
from dataclasses import dataclass

from areas import WORK, STAGE, REPO, copy_arrow, symbol
from art import (EDGE, HEAD, MAIN, NAVY, WHITE, base, boxdraw, cat, circle, code,
                 cover_panel, group, hot, ink, light, part, path, rayburst,
                 rect, slant, sparkle, speed, txt, use)
from graph import Branch, Commit, Head, HISTORY, badge, connect, tag, HALO
from sources import output
from story import changed_files, revision

MINT = '#baf4d8'
GOLD = '#ffda83'
W, S, C = 253, 692, 1133
ROW = 562
POSITIONS = {WORK: W, STAGE: S, REPO: C}
COMMIT5 = HISTORY['5'][0]
REVERT = 'git revert '+COMMIT5


@dataclass(frozen=True)
class Change:
    filename: str
    line: str
    sign: str = '+'


BANG_RAK = Change(changed_files(5)[0], output('revert', 'git show '+COMMIT5)[-1][1:])
README = Change(changed_files(6)[0], output('reset --soft', 'cat README.md')[1])
REVISIONS = {
    '5': (BANG_RAK, revision(5)[2]),
    '6': (README, revision(6)[2]),
    'R': (Change(BANG_RAK.filename, BANG_RAK.line, '-'),
          output('revert', REVERT)[0].split('] ', 1)[1]),
}


def board():
    """Fixed spaces. The command and all traveling parts are drawn above them."""
    a = ''
    for i, (area, left, width, icon, scale, center, fs) in enumerate((
        (WORK, 57, 416, 112, .51, 310, 31),
        (STAGE, 496, 416, 590, .53, 757, 34),
        (REPO, 935, 622, 1053, .51, 1293, 36),
    )):
        d = slant(left-20, 159, width+20, 543, 20)
        banner = rect(left-30, 150, width+50, 97, light)
        banner += path(f'M{left-35} 150h169l-65 100h-104Z'
                       f'M{left+width+5} 152v98h-88Z', 'url(#white)')
        banner += symbol(area, icon, 203, scale)
        banner += txt(center, 216, area, fs, 1)
        banner += path(f'M{left-25} 247h{width+44}', stroke=ink, w=5)
        a += boxdraw(d, banner, 'zone-'+str(i), WHITE, shadow=7)
    return a


def presenter(x, y, pose, scale=1):
    """A little inset comic at the left end of the black command box."""
    d = 'M-98 -77H103L80 77H-117Z'
    b = rayburst(-3, 15, 133, 122, 15, base, seed=63)
    b += speed(-7, 18, 80, 250, 41, ink, width=1.6)
    b += cat(-6, 16, .595, -5, pose, key='operator')
    a = boxdraw(d, b, 'operator-panel', hot, 0, 5)
    a += use('paw', 81, 48, .60, -17)
    if pose in ('teach', 'wink', 'relief', 'idea'):
        a += part('glint', sparkle(-77, -36, 20, GOLD, -12))
    return group(a, x, y, scale)


def terminal(command, pose, *, prepare=(), ask=False, target=False):
    """A command, or a preparation followed by a question / its answer."""
    d = slant(87, 282, 793, 154, 17)
    a = target_pointer(381, compact=True) if target else ''
    a += path(d, ink, ink, 5)
    if len(prepare) == 2:
        # An independent example: show how the two pending changes were made.
        lines = ''
        for i, line in enumerate((*prepare, command)):
            lines += code(310, 325+44*i, line, 30, GOLD if i == 1 else base,
                          anchor='start', width=min(len(line)*14.5, 539))
        a += part('command', lines)
    elif prepare:
        a += code(565, 337, prepare[0], 32, GOLD, maxw=551)
        if ask:
            a += cover_panel(slant(293, 357, 534, 62, 10), 560, 388, .22)
        else:
            a += part('command', code(576, 401, command, 30, base, width=538 if len(command) > 28 else 0))
    elif ask:
        a += cover_panel(slant(302, 301, 525, 116, 13), 565, 360, .39)
    elif ' >> ' in command and len(command) > 34:
        # One line: typed on two lines it would print instead of changing the file.
        a += part('command', code(306, 372, command, 31, base, anchor='start', width=547))
    else:
        a += part('command', code(568, 372, command, 30 if len(command) > 26 else 34, base,
                                  width=544 if len(command) > 26 else 0))
    return a + presenter(189, 359, pose)


def target_pointer(y, compact=False):
    """Connect the right edge of a black box to the yellow hash label."""
    tip = 944
    y2 = 378 if compact else 425
    d = f'M850 {y-19}L{tip} {y2}L850 {y+19}Z'
    return path(d, ink, WHITE, 11)+path(d, ink, ink, 3)


def cancel_mark(x, y, r=29, ok=False, *, muted=False):
    a = circle(0, 0, 30, MAIN if ok else light if muted else hot, ink, 4)
    a += path('M-15 0L-4 11L15 -12' if ok else 'M-12 -12L12 12M-12 12L12 -12',
              stroke=WHITE if ok else ink, w=7)
    return group(a, x, y, r/30)


def sheet(change, *, compact=False, cancelled=False):
    """Draw the same folded card at the origin, optionally stamped as discarded."""
    h = 44 if compact else 57
    d = f'M-181 {-h}H151L181 {30-h}V{h}H-181Z'
    fold = f'M151 {-h}v30h30Z'
    a = ''
    if not cancelled:
        a += group(path(d, ink), 4, 4)
    a += path(d, base, ink, 4.5, 'stroke-dasharray="11 10"' if cancelled else '')
    a += path(fold, light, ink, 4)
    a += code(-5, -6 if compact else -10, change.filename, 29 if compact else 31, NAVY)
    if change.line:
        y = h//2-2
        bg, color = (MINT, MAIN) if change.sign == '+' else (light, '#9d1446')
        a += rect(-171, y-20, 342, 40, bg, r=3)
        line = change.sign+' '+change.line
        a += code(0, y+9, line, 27, color, width=322 if len(line) > 19 else 0)
    else:
        a += path('M-114 18H52M-114 35H4', stroke='#97949c', w=5)
    if cancelled:
        a = group(a, extra='opacity=".67"') + cancel_mark(156, -h+5, 31)
    return a


def moving(key, art, x, y, delay=0, angle=0, effect='move'):
    """effect='fly' carries the art slowly along an arc, for a file the class should follow."""
    pos = f'data-x="{x}" data-y="{y}" data-angle="{angle}"'
    return part(key, group(art, x, y, 1, angle, pos), delay, effect)


def trail(start, end, y=ROW):
    """Span the panel border, with the tip just outside the arriving card."""
    direct = 1 if end > start else -1
    return copy_arrow(start+direct*147, end-direct*195, y-6)


def transfer(key, change, area, origin=None):
    a = ''
    if origin:
        ghost = group(sheet(change), POSITIONS[origin], ROW, extra='opacity=".16"')
        a += part(key+'-ghost', ghost)
        a += part(key+'-direction', trail(POSITIONS[origin], POSITIONS[area]), 100)
    return a + moving(key, sheet(change), POSITIONS[area], ROW)


def references(node):
    """HEAD and main travel together. Keep the live pointers clear of the file."""
    x, y = 1388, node.y
    node = Commit(node.name, node.x-x, 0, node.r)
    b = Branch('main', node.name, 0, 0, 101, 42, 24)
    h = Head(b.name, b.x, b.y-71, 101, 44, 28)
    refs = (connect(h, b, HEAD, pointing_at_active=True) + badge(h)
            + connect(b, node, EDGE, active=True) + tag(b, True))
    attrs = f'data-branch="main" data-target="{node.name}" data-head="main"'
    return moving('refs', group(refs, extra=attrs), x, y, 70)


def commit_node(node):
    # As in graph.node(), with the hash on the message line for this layout.
    x, y, r = node.x, node.y, node.r
    color = HISTORY[node.name][2]
    a = circle(x, y, r+5, HALO[color]) + circle(x, y, r, color)
    a += circle(x, y, r-4, 'none', WHITE, 2, 'stroke-opacity=".42"')
    fs = round(.94*r)
    a += code(x, y+.35*fs, node.name, fs, WHITE)
    return group(a, extra=f'data-commit="{node.name}"')


def repository(latest='6', *, moving=None, compact=False, target=False,
               reset=False, discard=False):
    """Newest visible commit is latest, except when 6 is the shadow after reset."""
    names = ['5', '6', 'R'][:('5', '6', 'R').index(latest)+1]
    if reset:
        names = ['5', '6']
    ys = (309, 456, 603) if compact else (340, ROW)
    a = ''
    parent = None
    for name, y in zip(names, ys):
        change, message = REVISIONS[name]
        node = Commit(name, 1498, y+(19 if compact else 17), 30 if compact else 32)
        baseline = y+(78 if compact else 95)
        sha, _, color = HISTORY[name]
        row = ''
        if parent:
            row += connect(parent, node, color)
        row += commit_node(node)
        if target and name == '5':
            row += rect(946, baseline-26, 122, 35, GOLD, ink, 3, 6)
        row += code(1007, baseline, sha, 25, color)
        row += code(1087, baseline, message, 26, NAVY, anchor='start',
                    width=226 if compact and name == '6' else 0)
        if name != moving and not (discard and name == '6'):
            row += group(sheet(change, compact=compact), 1127 if compact else C, y)
        if name == '6' and reset:
            row = group(row, extra='opacity=".22"')
        a += part('revision-'+name, row, 155 if parent else 0)
        if name == latest:
            a += references(node)
        if name == '6' and discard:
            a += part('discard', group(sheet(change, cancelled=True), C, y), 90)
        parent = node
    return a
