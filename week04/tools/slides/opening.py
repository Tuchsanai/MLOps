"""Page 3: one commit line for the whole project, and where each topic starts on it."""
from areas import paper
from art import (MAIN, NAVY, WHITE, base, boxdraw, cat, circle, clip, code, group, hot, ink,
                 light, part, path, rayburst, rect, slant, txt, use)
from divider import COVERS
from forms import _cloud as cloud
from graph import Branch, Commit, Head, graph, line
from people import person
from release import GOLD, label, tag
from story import (ADDRESS, PANEL, RUN, SCENE, changed_files, flow, handwriting, mailbox,
                   postmaster, revision)

# Ten places from the first click on, so that no commit moves when R arrives.
Y, R = 292, 42
XS = [120+132*i for i in range(10)]
LINE = line(XS[:9], Y, R, fs=24) + [Commit('R@9', XS[9], Y, R, 24)]
TOPICS = (
    ('restore', ('การแก้ไข', 'ที่ยังไม่ได้', 'commit'), 6, 'file-oops', COVERS[3][1]),
    ('reset', ('commit', 'ที่ยังไม่ได้', 'push'), 6, 'join-many', COVERS[4][1]),
    ('revert', ('commit', 'ที่ push แล้ว'), 9, 'letter-wrong', COVERS[5][1]),
    ('tag', ('version', 'ที่ส่งมอบ'), 10, None, COVERS[6][1]),
)


def history(count, above=False):
    """The newest commit with main and HEAD beside it. above: HEAD over main, where room is short."""
    x = XS[count-1]
    main = Branch('main', LINE[count-1].name, x+142, Y, 128, 50, 30)
    head = Head('main', main.x, 204, 122, 54, 33) if above else Head('main', x+294, Y, 122, 54, 33)
    return graph('project', LINE[:count], [main], head)


def start(n, text, width):
    """A flag over the commit where the examples of a topic begin."""
    d = f'M{-width/2} -24H{width/2}V24H15L0 41L-15 24H{-width/2}Z'
    return part(f'start-{n}', group(path(d, GOLD, ink, 4) + txt(0, 10, text, 28, 1), XS[n-1], 199), 350, 'pop')


def selected(n):
    return part('selected', rect(XS[n-1]-62, 243, 124, 141, light, ink, 4, 14))


def zoom(n):
    x = XS[n-1]
    d = f'M{x-48} 384H{x+48}L828 466H488Z'
    a = path(d, light) + path(d, 'url(#screen)', extra='opacity=".40"')
    return part('zoom', a + path(f'M{x-48} 384L488 466M{x+48} 384L828 466', stroke=ink, w=4))


def floor():
    return (path(SCENE, light) + path(SCENE, 'url(#white)', extra='opacity=".72"')
            + path('M35 411H1555', stroke=ink, w=5))


def name_tab(x, text, width):
    return path(slant(x-width//2, 626, width, 58, 12), base, ink, 4) + txt(x, 666, text, 31, 1, NAVY)


def author():
    d = 'M1270 414H1560V710H1186Z'
    a = path(d, light) + path(d, 'url(#white)', extra='opacity=".7"')
    a += rayburst(1385, 570, 170, 160, 17, base, seed=27) + person('kong', 'smile', 1385, 535, .84, -4)
    return a + name_tab(1385, 'ก้อง: commit 1–6', 288)


def run(n):
    """The code of commit n reads the same letter: envelope -> reader.py -> mailbox."""
    a = part('corner', author() if n == 6 else postmaster('shock')) + zoom(n)
    a += group(handwriting(), 238, 526, 1, -5)
    a += rect(253, 623, 31, 49, '#b3eee1', r=4) + code(238, 665, ADDRESS, 51, MAIN)
    a += flow(407, 465, 569) + flow(851, 922, 569)
    a += path('M626 625H690L702 663H614Z', light, ink, 5) + rect(568, 660, 180, 14, base, ink, 5, 6)
    a += rect(476, 466, 364, 174, NAVY, ink, 6, 12) + rect(476, 466, 364, 63, hot, ink, 5, 10)
    a += part('revision', txt(658, 509, f'code ของ commit {n}', 34, 1))
    a += code(658, 599, RUN.split()[1], 49, base)
    return a + mailbox(n)


def commit_card(n):
    filename, = changed_files(n)
    a = paper(-143, 0, 286, 178, 30) + circle(0, 2, 33, MAIN, WHITE, 4) + code(0, 14, str(n), 35, WHITE)
    a += code(0, 84, filename, 31, NAVY) + path('M-124 104H124', stroke='#ccc9c2', w=2)
    return a + txt(0, 147, revision(n)[2], 28, maxw=266)


def additions():
    """Three commits by Min, sent to GitHub."""
    a = floor() + rayburst(160, 560, 130, 140, 17, base, seed=7) + person('min', 'smile', 160, 535, .84, 4)
    a += name_tab(176, 'มิน: commit 7–9', 264)
    for i, n in enumerate((7, 8, 9)):
        a += part(f'card-{n}', group(commit_card(n), 474+306*i, 474), 150*i)
    sent = txt(1285, 524, 'push', 32, 1, NAVY) + flow(1243, 1327, 562)
    return a + part('push', sent + group(cloud(0, 0), 1430, 562, 1.1), 500)


def thumbnail(scene):
    frame = 'M-76 -66H76V66H-76Z'
    if scene:
        inside = group(use('pic-'+scene), -77, -71, .325)
    else:
        inside = rect(-76, -66, 152, 132, base) + rayburst(0, 0, 90, 80, 13, light, seed=5)
        inside += cat(-14, 8, .40, -5, 'wink') + label('', 34, 40, w=76, h=36)
    return clip('map-'+(scene or 'tag'), frame, inside) + path(frame, 'none', ink, 4)


def topic_card(i, name, state, scene, color):
    a = rect(-168, 7, 350, 214, ink) + rect(-175, 0, 350, 214, base)
    a += rect(-175, 0, 350, 56, color) + path('M-175 56H175', stroke=ink, w=4)
    a += rect(-175, 0, 350, 214, 'none', ink, 5)
    a += circle(-143, 28, 21, base, ink, 3.5) + code(-143, 39, str(i), 30)
    a += code(18, 41, 'git '+name, 37) + group(thumbnail(scene), -89, 135)
    for j, row in enumerate(state):
        a += txt(80, 146+38*j-19*(len(state)-1), row, 30, maxw=180)
    return a


def road_map():
    a = floor()
    for i, (name, state, n, scene, color) in enumerate(TOPICS, 1):
        x, top = 232+368*(i-1), 464
        # restore and reset leave commit 6 side by side, on separate levels.
        node, bus = XS[n-1]+{1: -15, 2: 15}.get(i, 0), 416 if i == 1 else 437
        d = f'M{node} 386V{bus}H{x}V{top-16}'
        route = path(d, stroke=ink, w=12) + path(d, stroke=color, w=6)
        route += path(f'M{x-14} {top-20}H{x+14}L{x} {top-2}Z', ink)
        a += part(f'topic-{i}', route + group(topic_card(i, name, state, scene, color), x, top), 450*i)
    return a


def versions():
    a = tag('kong', 'v0.1', LINE[5], XS[5]-22, 199, w=136, h=56, fs=31)
    return a + tag('first', 'v1.0', LINE[9], XS[9]-22, 199, w=136, h=56, fs=31)


def opening(step):
    a = path(SCENE, base) + path(SCENE, 'url(#aqua)', extra='opacity=".13"')
    a += path('M35 411H1555', stroke=ink, w=5)
    if step in (1, 3):
        a += selected(6 if step == 1 else 9)
    a += history({1: 6, 4: 10}.get(step, 9), above=step == 4)
    if step == 4:
        a += versions() + road_map()
    else:
        a += start(6, 'เริ่ม git restore และ git reset', 436)
        if step > 1:
            a += start(9, 'เริ่ม git revert', 236)
        a += additions() if step == 2 else run(6 if step == 1 else 9)
    return boxdraw(PANEL, a, 'overview', WHITE)
