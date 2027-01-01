from art import *
from areas import paper
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, check, cross, lab_header, panel
from lab4 import CORRECTED, DETACH, GREP, MISSPELT, PENDING, STABLE, STASH
from release import GOLD, tag
from sources import output

TITLE = 'การย้ายไปยัง version ที่ส่งมอบแล้วขณะมีงานค้าง'
QUESTION = 'หาก commit การแก้ไขที่ตำแหน่งนี้ทันทีจะเกิดผลอย่างไร'
ANSWER = 'commit ใหม่จะไม่มี branch อ้างอิง จึงต้องสร้าง branch ก่อน'
HINT_ABOUT = 'ฝึกย้าย HEAD ไปตรวจสอบ `v1.0` ขณะมีการแก้ไขที่ยังไม่ได้ commit'
HINT_STEPS = [
    'Git ไม่ย้าย HEAD เนื่องจากการแก้ไขใน `postcodes.txt` จะถูกเขียนทับ ให้นำหลักการจากหัวข้อ HEAD มาประยุกต์ใช้',
    'การแก้ไขถูกจัดเก็บใน `stash@{0}` ข้อความ `WIP on main` ระบุ branch ขณะจัดเก็บ โดย HEAD ยังไม่ได้ย้าย',
    'HEAD ชี้ commit 20 โดยตรง คำสั่ง `grep` ใช้ค้นหาบรรทัด `10140` ซึ่งสะกดชื่อพื้นที่ไม่ครบ โดยขาดอักษร h',
]
GUIDE = ['4ก–4ข', '4ค', '5ก']
STEPS = len(GUIDE)
CAPTIONS = ['ควรดำเนินการอย่างไรกับงานที่ยังไม่ได้ commit',
            'git stash พักงานไว้ Working Directory จึงไม่มีการแก้ไขค้าง',
            'HEAD ชี้ v1.0 โดยตรง และพบชื่อพื้นที่ที่สะกดผิด']


def console(step):
    t = Terminal(4, 91, 874, 36, 29)
    if step == 1:
        a = t.run(237, '4ข', DETACH, (0,), columns=48, size=28, colors=(WARN,), gap=53, leading=41)
        error = output('lab4 4ข', DETACH)
        a += part('file', code(133, 372, error[1], 28, base, anchor='start', extra='style="tab-size:3"'))
        a += part('abort', code(133, 413, error[-1], 28, WARN, anchor='start'))
    elif step == 2:
        a = t.run(237, '4ค', 'git stash')
        a += t.run(319, '4ค', 'git stash list', (0,), gap=75, colors=(OK,))
    else:
        a = t.run(237, '5ก', DETACH)
        a += t.run(319, '5ก', GREP, (0,), gap=75, colors=(WARN,), size=34)
    return rect(30, 155, 989, 291, ink) + a


def history(detached):
    old = Commit('20@lab', 425, 595, 40, 25)
    tip = Commit('21@lab', 777, 595, 40, 25)
    a = path('M37 446H335L44 526ZM837 696L998 609V701Z', 'url(#aqua)', extra='opacity=".22"')
    a += graph('checkout', [old, tip], [Branch('main', tip.name, tip.x, 501, 162, 56, 32)],
               Head(old.name if detached else 'main', old.x, 501, 165, 66, 39))
    a += tag('stable', STABLE, old, 210, 603, w=217, h=87, fs=47)
    return a


def work_sheet(stored):
    # The line slips behind the drawer lip along with the file.
    sheet = paper(-211, 0, 422, 198, 33, stroke=5)
    sheet += code(0, 52, 'postcodes.txt', 33)
    sheet += path('M-185 68H185', stroke=ink, w=3)
    sheet += path(slant(-199, 80, 398, 54, 8), hilite)
    sheet += path('M-184 108h16M-176 100v16', stroke=ink, w=5)
    sheet += code(18, 117, PENDING, 26)
    y = 504 if stored else 395
    sheet += use('paw', -148, 0, .83, -16) + use('paw', 139, 0, .83, 13)
    return part('uncommitted', group(sheet, 1279, y, extra=f'data-x="1279" data-y="{y}"'), 30, 'move')


def spelling():
    a = paper(1068, 395, 422, 206, 33, stroke=5)
    a += code(1279, 446, 'postcodes.txt', 29)
    a += use('paw', 1131, 395, .83, -16) + use('paw', 1374, 397, .72, -22)
    for i, row in enumerate((MISSPELT, CORRECTED)):
        y = 482 + 52*i
        a += path(slant(1089, y-29, 379, 44, 7), light if not i else '#c4f4e1')
        a += (cross, check)[i](1122, y-8, 16)
        a += code(1163, y+2, row, 29, anchor='start')
    return part('spelling', a, 170)


def drawer(step):
    a = rayburst(1290, 353, 350, 267, 21, base, seed=61, inner=.72)
    a += speed(1291, 348, 183, 531, 52)
    a += cat(1289, 320, .80, 4, ['worry', 'wink', 'inspect'][step-1], key='keeper')
    a += path('M1048 570L1106 507H1458L1505 570Z', '#a5cee0', ink, 6)
    if step == 1:
        a += exclaim(1445, 265, .65, 14, hot)
    elif step == 2:
        a += sparkle(1442, 241, 35, GOLD, 7) + sparkle(1468, 286, 17, base)
        a += path('M1468 370v78m-16 -16l16 16l16 -16M1094 370v78m-16 -16l16 16l16 -16', stroke=ink, w=7)
        a += path('M1228 427Q1153 422 1131 501M1340 431Q1396 424 1418 501', stroke=ink, w=47)
    if step == 3:
        a += spelling()
    else:
        a += work_sheet(step == 2)
    a += path('M1048 570H1223L1237 586H1317L1331 570H1505V711H1048Z', hot, ink, 6)
    if step == 1:
        a += cover_panel(slant(1125, 600, 303, 77, 9), 1277, 638, .27)
    else:
        label = rect(1125, 601, 303, 75, base, ink, 5, 7) + code(1277, 652, STASH, 38)
        a += part('stored', label, 235)
    return panel(997, 1558, a, 'drawer', hot)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 4, GUIDE, step, 40)
    o += panel(41, 997, console(step) + history(step == 3), 'checkout', WHITE)
    return o + drawer(step) + takeaway(CAPTIONS[step-1], 1350, 36, .81, step == 1, 255)
