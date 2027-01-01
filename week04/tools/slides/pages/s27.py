from art import *
from graph import Branch, Commit, Head, graph
from release import label, tag
from sources import output

TITLE = 'จะแก้ไขข้อผิดพลาดใน version ที่ส่งมอบแล้วได้อย่างไร?'
QUESTION = 'หาก commit ไปแล้วโดยไม่ได้สร้าง branch ควรทำอย่างไร'
ANSWER = 'ใช้ git branch ตามด้วยชื่อ branch และรหัส commit เพื่อให้มี branch อ้างอิง โดยค้นหารหัสได้จากข้อความเตือนของ Git หรือ git reflog'
HINT_ABOUT = 'ศึกษาการแก้ไข version ที่ส่งมอบแล้ว ขณะที่ `main` มีการพัฒนาต่อไปแล้ว'
HINT_STEPS = [
    '`-c` สร้าง branch `fix-v1.0` ที่ตำแหน่งของ `v1.0` คือ commit 6 จึงไม่รวมงานใน commit 7 ที่ยังไม่ได้ส่งมอบ',
    'หมายเลข version คือ MAJOR.MINOR.PATCH การแก้ไขข้อผิดพลาดเพิ่มตำแหน่งสุดท้าย `v1.0` จึงเป็น `v1.0.1`',
    'M คือ merge commit ซึ่งรวม commit 7 กับ F เข้าด้วยกัน version ถัดไปจึงได้รับการแก้ไขด้วย',
]
CAPTIONS = [
    'สร้าง branch จาก v1.0 ก่อนแก้ไข',
    'commit การแก้ไข แล้วกำหนดเป็น v1.0.1',
    'merge กลับเข้า main เพื่อให้ version ถัดไปได้รับการแก้ไขด้วย',
]
STEPS = 3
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
        switch = 'git switch -c fix-v1.0 v1.0'
        a = code(73, 576, switch, 33, base, anchor='start')
        a += code(73, 639, output('hotfix', switch)[0], 26, '#97f6d2', anchor='start')
    elif step == 2:
        a = code(73, 536, 'git add README.md', 30, base, anchor='start')
        a += code(73, 582, 'git commit -m "Fix README title"', 30, '#97f6d2', anchor='start', width=560)
        a += (f'<text x="73" y="628" font-family="SpaceMono" font-weight="600" font-size="30" '
              f'fill="#ffda83">git tag -a {escape(NEW)}<tspan x="108" y="672"> -m "Fix README title"</tspan></text>')
    else:
        a = code(73, 570, 'git switch main', 33, base, anchor='start')
        a += code(73, 635, 'git merge fix-v1.0', 33, '#ffda83', anchor='start')
    return boxdraw(frame, part('commands', a), 'hotfix-console', ink)


def version(patched):
    a = rect(685, 571, 870, 140, '#fff6f8', ink, 4)
    a += label(NEW if patched else OLD, 849, 634, w=194, h=71, fs=32)
    values = NEW.lstrip('v').split('.')
    for i, name in enumerate(('MAJOR', 'MINOR', 'PATCH')):
        x = 1040 + i*179
        if i:
            a += code(x-100, 659, '.', 41, NAVY)
        if i == 2:
            a += rect(x-81, 584, 162, 101, '#ffda83' if patched else light, ink, 3, 12)
        a += code(x, 619, name, 28, NAVY)
        if i == 2 and patched:
            a += code(x-45, 668, '0', 36, NAVY)
            a += path(f'M{x-18} 654h36l-12 -10m12 10l-12 10', stroke=ink, w=5)
            a += code(x+45, 668, values[i], 38, MAIN)
        else:
            a += code(x, 668, '0' if i == 2 else values[i], 36, NAVY)
    return a


def branches(step):
    frame = 'M718 175H1555L1529 697H690Z'
    a = path('M1144 161H1584V263ZM679 460L927 571H676Z', 'url(#aqua)', extra='opacity=".23"')
    stable = Commit('6', 1000, 336, 37, 23)
    commits = [stable, Commit('7', 1214, 336, 37, 23)]
    patched, merged = step >= 2, step == 3
    branches = [Branch('main', 'M' if merged else '7', 1433 if merged else 1214, 233, 148, 54, 31)]
    branches.append(Branch('fix-v1.0', 'F' if patched else '6', 1000,
                           478 if patched else 233, 201, 54, 29))
    if patched:
        fix = Commit('F', 1214, 478, 37, 23)
        commits.append(fix)
    if merged:
        commits.append(Commit('M', 1433, 336, 37, 23, True))
    head = Head('main' if merged else 'fix-v1.0', 799, 478 if step == 2 else 233, 127, 54, 32)
    a += graph('hotfix', commits, branches, head)
    a += tag('stable', OLD, stable, 831, 361, w=154, h=72, fs=34)
    if patched:
        a += tag('patch', NEW, fix, 1405, 494, w=196, h=74, fs=34)
    a += version(patched)
    return boxdraw(frame, a, 'hotfix-graph', WHITE)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1223, 50, f'{step}/{STEPS}', width=1147)
    o += report(step) + commands(step) + branches(step)
    return o + takeaway(CAPTIONS[step-1], 1330, 35, .25)
