"""The envelope, terminal transcript and shared timeline of the opening case."""
from art import (EDGE, MAIN, NAVY, WHITE, base, boxdraw, cat, circle, code, exclaim, group,
                 hilite, hot, ink, light, part, path, rayburst, rect, slant, sparkle, txt, use)
from graph import Branch, HISTORY, arrow, connect, graph, line, tag
from sources import DIGITS, output


def envelope():
    a=rect(-137,-78,274,156,base,ink,7,7)
    a+=path('M-135 75L-20 -18H20L135 75',stroke=ink,w=5)
    a+=path('M-133 -75L-10 12Q0 19 10 12L133 -75Z',light,ink,6)
    a+=circle(0,7,23,hot,ink,5)+circle(0,7,10,ink)
    return a


def postmark():
    # A paw print and a cancellation mark on the letter
    a=''.join(path(f'M-217 {y}c48 -32 87 32 135 0h26',stroke=NAVY,w=4) for y in [-19,0,19])
    a+=circle(0,0,53,base,NAVY,4)+circle(0,0,45,base,NAVY,2.5)
    a+=path('M-25 15Q-22 3 -10 -4Q0 -11 10 -4Q25 5 25 15Q24 28 12 23Q0 20 -10 23Q-26 27 -25 15',NAVY)
    for x,y in [(-27,-6),(-10,-21),(10,-21),(27,-6)]:
        a+=circle(x,y,7,NAVY)
    return group(a,873,271,.86,-9)


def pixels(digit, x, y, size, threshold=1):
    """Draw one 8×8 sample, retaining ink intensities at or above the cutoff."""
    return ''.join(rect(x+size*(j%8), y+size*(j//8), size, size, ink,
                        extra=f'opacity="{shade/16}"')
                   for j, shade in enumerate(digit['pixels']) if shade >= threshold)


def handwriting():
    """Original 8×8 samples on the front of the same airmail envelope."""
    a = rect(-145, -76, 290, 152, base, ink, 5, 5)
    for y in (-73, 62):
        for j in range(10):
            a += path(slant(-138+28*j, y, 22, 11, 6), hot if j % 2 else NAVY)
    a += path('M-122 -42h69M-122 -25h39', stroke=NAVY, w=4)
    a += group(postmark(), 104-873*.46, -32-271*.46, .46)
    for i, digit in enumerate(DIGITS):
        x = -108+54*i
        a += rect(x-24, -2, 48, 49, WHITE, ink, 2, 3)
        a += pixels(digit, x-20, 3, 5)
    return a


RUN = 'python reader.py'
ADDRESS = ''.join(str(d['digit']) for d in DIGITS)
LOG = 'git log --format="%h  %an  %ad  %s" --date=format:"%d %b %H:%M"'
REVISIONS = {sha: (author, time, message) for sha, author, time, message in
             (row.split('  ', 3) for row in output('story history', LOG))}
AUTHORS = {'Kong': 'ก้อง', 'Somchai Student': 'มิน'}


def revision(n):
    author, time, message = REVISIONS[HISTORY[str(n)][0]]
    return AUTHORS[author], time, message


def changed_files(n):
    """Files on the commit cards, with the entry point first and dotfiles omitted."""
    rows = output('story each commit', f'git show --stat --format=%s main~{9-n}')
    files = [row.split('|')[0].strip() for row in rows if '|' in row]
    return sorted((name for name in files if not name.startswith('.')),
                  key=lambda name: name != 'reader.py')


def reading(n):
    """Commit 1 has no Letter line. Never substitute an answer from a later run."""
    return next(row for row in output(f'story at {n}', RUN) if row.startswith('Letter: '))


def correct(n):
    return reading(n).split()[1] == ADDRESS


def mark(x, y, ok, r=22):
    symbol = 'M-12 -1L-3 9L13 -10' if ok else 'M-9 -9L9 9M9 -9L-9 9'
    return group(circle(0, 0, 22, MAIN if ok else hot, ink, 3.5)
                 + path(symbol, stroke=WHITE if ok else ink, w=5.5), x, y, r/22)


def main_pointer(key, target, x, y, width=139, height=48, fs=30):
    # Show the current branch on its own until the lesson introduces HEAD.
    branch = Branch('main', target.name, x, y, width, height, fs)
    pointer = connect(branch, target, EDGE, active=True) + tag(branch, True)
    return part(key+'-main', group(pointer, extra=f'data-branch="main" data-target="{target.name}"'))


# The overview on page 3 and the example on page 5 use the full width for nodes.
CENTRES = tuple(147+162*i for i in range(9))

# Pages 2 and 4 reserve the rightmost space for the branch pointer.
COMMITS = line([140+145*i for i in range(9)], 280, 50, fs=27)
PANEL = 'M65 159H1556L1529 699H38Z'
SCENE = 'M36 411H1555V707H36Z'


def result(n):
    """Leave the result attached to its own commit as testing moves backwards."""
    x = COMMITS[n-1].x
    ok = correct(n)
    value = reading(n).split()[1]
    flag = path('M-67 0H67V45H11L0 56L-11 45H-67Z', '#b3eee1' if ok else hilite, ink, 3.5)
    flag += code(-21, 31, value, 26)
    flag += txt(42, 31, 'ถูก' if ok else 'ผิด', 27, 1)
    return part(f'result-{n}', group(flag, x, 170, extra=f'data-result="{n}"'), 160)


def timeline(scene, selected=None, tested=()):
    """Keep the same graph, branch and lower panel in every view of the case."""
    a = path('M44 150H420L45 247Z', 'url(#aqua)', extra='opacity=".20"')
    a += path(SCENE, base) + path(SCENE, 'url(#aqua)', extra='opacity=".13"')
    a += path('M35 411H1555', stroke=ink, w=5)
    if selected:
        x = COMMITS[selected-1].x
        a += part('selected', rect(x-67, 219, 134, 165, light, ink, 4, 16))
    a += graph('history', COMMITS, []) + main_pointer('history', COMMITS[-1], 1461, 280, 137, 54, 31)
    a += ''.join(result(n) for n in tested)
    return boxdraw(PANEL, a + scene, 'overview', WHITE)


def zoom(n, bottom=466):
    """Join the bottom edge of the selected node's frame to the monitor header."""
    x = COMMITS[n-1].x
    d = f'M{x-51} 384H{x+51}L828 {bottom}H488Z'
    a = path(d, light) + path(d, 'url(#screen)', extra='opacity=".40"')
    a += path(f'M{x-51} 384L488 {bottom}M{x+51} 384L828 {bottom}', stroke=ink, w=4)
    return part('zoom', a)


def postmaster(pose):
    d = 'M1270 414H1560V710H1186Z'
    a = path(d, hot) + path(d, 'url(#dot)', extra='opacity=".38"')
    a += rayburst(1385, 600, 194, 189, 17, base, seed=27)
    a += cat(1374, 574, .84, -6, pose, key='postmaster')
    a += use('paw', 1276, 690, .85, -19)
    if pose == 'shock':
        a += part('surprise', exclaim(1245, 507, .60, -13, base), 140, 'pop')
    if pose == 'relief':
        a += part('success', sparkle(1242, 507, 32, base, -9) + sparkle(1262, 466, 17, base))
    return a


def flow(left, right, y):
    return (arrow(left, y, right, y, ink, 17, 42)
            + arrow(left, y, right-7, y, hot, 7, 26))


def mailbox(n):
    _, number, district = reading(n).split(' ', 2)
    ok = correct(n)
    a = path('M-129 102V-41Q-129 -102 -67 -102H67Q129 -102 129 -41V102Z', hot, ink, 6)
    a += rect(-125, -42, 250, 140, 'url(#dot)', extra='opacity=".35"')
    a += rect(-99, -72, 198, 30, ink, r=9)
    a += rect(-116, -25, 232, 113, base, ink, 4, 7)
    plate = rect(16, -16, 31, 49, '#b3eee1' if ok else hot, r=4)
    plate += code(0, 25, number, 51, MAIN if ok else ink)
    plate += txt(0, 70, district, 31, 1, NAVY)
    plate += mark(115, -25, ok, 27)
    return group(a + part('address', plate, 115, 'pop'), 1063, 574)


def test_scene(n):
    """Run the code from the highlighted commit on the same letter."""
    a = postmaster('relief' if correct(n) else 'shock') + zoom(n)
    a += group(handwriting(), 238, 526, 1, -5)
    a += rect(253, 623, 31, 49, '#b3eee1', r=4)
    a += code(238, 665, ADDRESS, 51, MAIN)
    a += flow(407, 465, 569) + flow(851, 922, 569)
    a += path('M626 625H690L702 663H614Z', light, ink, 5)
    a += rect(568, 660, 180, 14, base, ink, 5, 6)
    a += rect(476, 466, 364, 174, NAVY, ink, 6, 12)
    a += rect(476, 466, 364, 63, hot, ink, 5, 10)
    a += part('revision', txt(658, 509, f'code ของ commit {n}', 34, 1))
    a += code(658, 599, RUN.split()[1], 49, base)
    return group(a + mailbox(n), extra=f'data-run="{n}"')
