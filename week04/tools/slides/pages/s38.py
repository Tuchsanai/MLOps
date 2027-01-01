from art import *
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, lab_header, panel

TITLE = 'การย้าย commit ไปยัง branch ที่ถูกต้อง'
QUESTION = 'หากใช้ git reset --hard ก่อนสร้าง branch จะเกิดผลอย่างไร'
ANSWER = 'ไม่มี branch ใดชี้ commit นั้น ต้องค้นหารหัสจาก git reflog'
HINT_ABOUT = 'ฝึกแก้ไขกรณีสร้าง commit ผิด branch โดยย้ายการอ้างอิงไปยัง branch ที่เหมาะสม'
HINT_STEPS = [
    'commit D ควรอยู่ใน branch อื่น ให้พิจารณาว่าหากย้าย `main` กลับทันที จะมี branch ใดอ้างอิง commit D หรือไม่',
    'ขณะนี้ `main` และ `many-letters` ชี้ commit D พร้อมกัน โดย HEAD ยังอยู่ที่ `main`',
    '`main` ย้ายไปยัง commit 13 ส่วน D ยังมี `many-letters` อ้างอิง ลำดับที่ถูกต้องคือสร้าง branch ก่อนใช้ `git reset`',
]
GUIDE = ['4ก', '4ข', '4ค']
STEPS = len(GUIDE)
CAPTIONS = ['จะย้าย commit นี้ออกจาก main ได้อย่างไร',
            'สร้าง branch ไว้ก่อน เพื่อให้มี pointer อ้างอิง commit นี้',
            'main ถอยกลับ ส่วน commit ยังอยู่ใน many-letters']


def console(step):
    t = Terminal(2, 466, 1059, 35, 30)
    if step == 1:
        a = t.run(245, '4ก', 'git commit -m "Start reading many letters"', (0, 2),
                  colors=(WARN, base), gap=63, leading=47)
    elif step == 2:
        a = t.run(239, '4ข', 'git branch many-letters')
        a += t.run(299, '4ข', 'git log --oneline -2', (0,), fs=32, size=26, colors=(OK,), gap=54)
    else:
        a = t.run(253, '4ค', 'git reset --hard HEAD~1', (0,), colors=(OK,), mark='HEAD~1', gap=79)
    return panel(415, 1558, a, 'branch-shell', bottom=385, skew=12)


def flag(step):
    a = rayburst(223, 484, 334, 374, 19, base, seed=62)
    a += speed(223, 477, 171, 582, 48)
    a += cat(205, 496, .99, -6, ['shock', 'focus', 'wink'][step-1], key='flag-bearer')
    if step == 1:
        a += exclaim(158, 288, .83, -14)
    else:
        # The flag stays planted after main moves back.
        pole = path('M337 640L305 215', stroke=ink, w=14)
        pole += path('M337 640L305 215', stroke=base, w=5)
        pole += circle(305, 216, 13, '#ffda83', ink, 4)
        pole += path('M306 230L122 260L156 300L132 341L313 312Z', SIDE, ink, 6)
        pole += path('M192 304L262 291M207 301Q228 296 228 267L248 263', stroke=base, w=5)
        for x, y in [(192, 304), (262, 291), (248, 263)]:
            pole += circle(x, y, 9, base)
        a += part('safety-flag', pole)
        if step == 3:
            a += sparkle(107, 332, 26, hot)
    a += use('paw', 328, 596, .9, -23) + use('paw', 112, 648, 1, 14)
    return panel(41, 402, a, 'keep-branch', hot)


def history(step):
    a = path('M383 396H818L395 484ZM1194 701L1552 623V700Z', 'url(#aqua)', extra='opacity=".19"')
    nodes = [Commit('13@lab', 728, 556, 36, 24), Commit('D', 1114, 556, 36, 24)]
    current = nodes[0] if step == 3 else nodes[1]
    branches = [Branch('main', current.name, current.x, 463, 140, 51, 30)]
    if step == 1:
        a += cover_panel(slant(1245, 502, 253, 108), 1372, 556, .43)
    else:
        branches.append(Branch('many-letters', 'D', 1372, 556, 250, 60, 30))
    a += graph('move', nodes, branches, Head('main', current.x-211, 463, 146, 59, 35))
    a += txt(728, 673, 'Count areas in check', 28)
    a += txt(1114, 673, 'Start reading many letters', 28)
    return panel(399, 1545, a, 'branch-map', WHITE, top=409, skew=15)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 2, GUIDE, step, 47)
    return o + flag(step) + console(step) + history(step) + takeaway(
        CAPTIONS[step-1], 1340, 36, .13, step == 1)
