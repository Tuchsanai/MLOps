from art import *
from graph import Branch, Commit, Head, graph
from release import label, tag
from sources import output

TITLE = 'จะแก้ไขข้อผิดพลาดใน version ที่ส่งมอบแล้วได้อย่างไร?'
QUESTION = 'หากไม่ merge กลับเข้า main จะเกิดผลอย่างไร'
ANSWER = 'main ยังมีข้อผิดพลาดเดิม และจะปรากฏอีกครั้งใน version ถัดไป'
STEPS = 3
CAPTIONS = ['ควรเริ่มแก้ไขจาก commit 6 หรือ commit 7',
            'เริ่มจาก v1.0 เพื่อไม่ให้รวมงานใน commit 7 ที่ยังไม่ได้ส่งมอบ',
            'merge กลับเข้า main เพื่อให้ version ถัดไปได้รับการแก้ไขด้วย']
OLD, NEW = output('hotfix', 'git tag')
BAD = output('hotfix', 'cat README.md')[0]
GOOD = output('hotfix', 'cat README.md', 2)[0]


def telephone():
    # Receiver and coiled lead on the cat's right ear.
    a = path('M-3 89c0 9 -22 15 -12 27s29 10 21 22s-27 5 -24 24s-6 42 -25 47',
             stroke=ink, w=9)
    a += path('M-10 -90C53 -90 55 101 -12 96L-16 55Q1 54 0 0Q-1 -47 -14 -47Z',
              TEAL, ink, 6)
    for y in (-69, 73):
        a += rect(-31, y-28, 36, 56, '#82edd0', ink, 6, 11)
    return group(a, 611, 352, 1, -8) + use('paw', 621, 349, .8, 66)


def report(step):
    outline = 'M66 175H693L677 464H50Z'
    a = rect(39, 168, 670, 324, 'url(#white)', extra='opacity=".74"')
    a += rayburst(535, 333, 194, 218, 18, base, seed=13)
    a += cat(524, 324, .89, -5, ['worry','look','wink'][step-1], key='maintainer')
    a += telephone()
    a += path('M79 218H440V472H79Z', base, ink, 5)
    a += label(OLD, 173, 226, w=154, h=62, fs=34)
    a += code(347, 254, 'README.md', 29)
    a += path('M99 277H418', stroke=ink, w=3)
    a += rect(93, 301, 331, 53, light) + rect(93, 369, 331, 53, '#c8f5df')
    a += path('M107 319l17 17M124 319l-17 17', stroke=HEAD, w=5)
    a += path('M105 395l8 9l16 -18', stroke=MAIN, w=5)
    a += code(139, 337, BAD, 26, anchor='start')
    a += code(139, 405, GOOD, 26, anchor='start')
    a += use('paw', 454, 430, .72, -20)
    return boxdraw(outline, a, 'report', hot)


def commands(step):
    frame = 'M49 489H676L664 697H37Z'
    if step == 1:
        return cover_panel(frame, 356, 594, .66)
    if step == 2:
        a = code(68, 531, 'git switch -c fix-v1.0 v1.0', 30, base, anchor='start')
        a += code(68, 579, 'git commit -m "Fix README title"', 30, base, anchor='start', width=566)
        # Keep the two lines selectable as a single command.
        a += (f'<text x="68" y="627" font-family="SpaceMono" font-weight="600" font-size="30" '
              f'fill="#ffda83">git tag -a {escape(NEW)}<tspan x="104" y="669"> -m "Fix README title"</tspan></text>')
    else:
        a = code(68, 574.5, 'git switch main', 35, base, anchor='start')
        a += code(68, 633.5, 'git merge fix-v1.0', 35, '#ffda83', anchor='start')
    return boxdraw(frame, part('commands', a), 'hotfix-console', ink)


def branches(step):
    frame = 'M718 175H1555L1529 697H690Z'
    a = path('M1144 161H1584V263ZM679 572L927 707H676Z', 'url(#aqua)', extra='opacity=".23"')
    stable = Commit('6', 946, 359, 40, 24)
    commits = [stable, Commit('7', 1195, 359, 40, 24)]
    merged = step == 3
    branches = [Branch('main', 'M' if merged else '7', 1421 if merged else 1195, 243, 148, 56, 32)]
    if step >= 2:
        fix = Commit('F', 1195, 568, 40, 24)
        commits.append(fix)
        branches.append(Branch('fix-v1.0', 'F', 988, 568, 199, 56, 29))
    if merged:
        commits.append(Commit('M', 1421, 359, 40, 24, True))
    head = Head('fix-v1.0', 794, 568, 130, 56, 34) if step == 2 else Head('main', 811, 243, 130, 56, 34)
    a += graph('hotfix', commits, branches, head)
    a += tag('stable', OLD, stable, 802, 385, w=154, h=72, fs=34)
    if step >= 2:
        a += tag('patch', NEW, fix, 1394, 597, w=205, h=82, fs=34)
    return boxdraw(frame, a, 'hotfix-graph', WHITE)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1223, 50, f'{step}/{STEPS}', width=1147)
    return o + report(step) + commands(step) + branches(step) + takeaway(CAPTIONS[step-1], 1330, 35, .25, step == 1, 245)
