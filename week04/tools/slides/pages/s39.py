from art import *
from graph import Branch, Commit, Head, HISTORY, connect, graph, node
from lab import OK, WARN, Terminal, check, cross, lab_header, panel

TITLE = 'การกู้คืน commit ด้วย git reflog'
QUESTION = 'หากการแก้ไขยังไม่เคย commit จะกู้คืนด้วยวิธีนี้ได้หรือไม่'
ANSWER = 'ไม่ได้ git reflog บันทึกเฉพาะ commit ที่ HEAD เคยชี้'
HINT_ABOUT = 'ฝึกกู้คืน commit ที่สูญหายจากการย้อนกลับเกินจำนวนที่ต้องการ'
HINT_STEPS = [
    'วัตถุประสงค์คือนำ commit T ออกเพียงรายการเดียว แต่ระบุ `HEAD~2` ให้พิจารณา node ที่แสดงเป็นสีจาง',
    'แต่ละบรรทัดประกอบด้วยรหัส ลำดับ `HEAD@{n}` และการดำเนินการ บรรทัดที่เน้นคือการสร้าง commit 13 รหัส `cefd48a`',
    '`main` กลับมาชี้ commit 13 ส่วน commit T ยังไม่อยู่ใน history ซึ่งตรงตามวัตถุประสงค์เดิม',
]
GUIDE = ['5ก–5ข', '5ค', '5ง']
STEPS = len(GUIDE)
CAPTIONS = ['commit ใดหายไปโดยไม่ได้ตั้งใจ',
            'ค้นหารหัสของ commit 13 จากตำแหน่งที่ HEAD เคยชี้',
            'commit 13 กลับมา ส่วน commit T ไม่อยู่ใน history ตามที่ต้องการ']
RECOVER = HISTORY['13@lab'][0]


def console(step):
    t = Terminal(2, 89, 1078, 34, 30, indent=0)
    if step == 1:
        a = t.run(241, '5ก', 'git commit -m "Add temp area"', (0,), gap=52)
        a += t.run(367, '5ข', 'git reset --hard HEAD~2', (0,), colors=(WARN,), mark='HEAD~2', gap=52)
    elif step == 2:
        a = t.run(226, '5ค', 'git reflog -5', range(5), gap=47, leading=37, size=26, highlight=4)
    else:
        a = t.run(241, '5ง', 'git reset --hard ' + RECOVER, (0,), mark=RECOVER, gap=52)
        a += t.run(367, '5ง', 'python check.py', (1,), colors=(OK,), gap=52)
    return rect(22, 162, 1228, 286, ink) + a


def history(step):
    nodes = [Commit(name, x, 578, 33, 23) for name, x in
             [('12@lab', 378), ('13@lab', 701), ('T', 1034)]]
    current = 1 if step == 3 else 0
    target = nodes[current]
    a = path('M30 448H435L15 529ZM1143 701L1227 627V700Z', 'url(#aqua)', extra='opacity=".18"')
    a += graph('recover', nodes[:current+1], [Branch('main', target.name, target.x, 494, 137, 48, 29)],
               Head('main', target.x-199, 494, 139, 56, 33))
    a += txt(378, 677, 'Add Bang Na', 27)
    # Retain the former tip in the drawing, separate from the reachable history.
    for i in range(current+1, len(nodes)):
        n = nodes[i]
        halo, body = node(n)
        edge = connect(nodes[i-1], n, HISTORY[n.name][2])
        a += part('recover-edge-'+n.name, group(edge, extra='opacity=".32"'))
        a += part('recover-node-'+n.name, group(halo+body, extra='opacity=".58"'))
    if step == 2:
        a += part('located', circle(701, 578, 44, 'none', hot, 6))
    a += part('count', txt(701, 677, 'Count areas in check', 27, fill=ink if current else '#77737b'))
    a += txt(1034, 677, 'Add temp area', 27, fill='#77737b')
    a += cross(1096, 558, 21)
    return a


def detective(step):
    a = rayburst(1392, 401, 265, 299, 17, base, seed=18)
    a += speed(1392, 401, 157, 553, 49, width=1.5)
    a += cat(1386, 388, .96, 3, ['shock', 'look', 'relief'][step-1], key='find')
    if step == 1:
        a += exclaim(1469, 244, .61, 15, base)
    else:
        a += sparkle(1395, 229, 30, hot, 5)
    if step == 1:
        a += cover_panel(slant(1243, 491, 267, 158), 1377, 570, .64)
    else:
        tag = path(slant(1243, 491, 267, 158), base, ink, 5)
        tag += rect(1276, 556, 203, 59, '#ffda83', r=5)
        tag += code(1377, 598, RECOVER, 39)
        a += part('found-id', tag, 150)
        if step == 3:
            a += check(1378, 518, 26)
    a += use('paw', 1302, 493, .85, -14)
    a += use('lens', 1386, 388, .96, 3) if step == 2 else use('paw', 1459, 493, .88, 14)
    return panel(1199, 1558, a, 'reflog-cat', hot)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 2, GUIDE, step, 56)
    a = panel(41, 1198, console(step) + history(step), 'reflog', WHITE)
    return o + a + detective(step) + takeaway(CAPTIONS[step-1], 1380, 35, .86, step == 1)
