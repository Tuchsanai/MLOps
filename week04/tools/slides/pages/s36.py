from art import *
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, check, lab_header, panel, sheet
from sources import output

TITLE = 'การแก้ไขและรวม commit ด้วย --soft'
QUESTION = 'รหัส commit หลังแก้ไขเหมือนเดิมหรือไม่'
ANSWER = 'ไม่เหมือน Git สร้าง commit ใหม่แทนรายการเดิม'
HINT_ABOUT = 'ฝึกจัดระเบียบ commit สองกรณี คือ commit ที่มีไฟล์ไม่ครบ และงานเรื่องเดียวกันที่แยกเป็นหลาย commit'
HINT_STEPS = [
    'ข้อความ `1 file changed` แสดงว่า commit `3b308dd` บันทึกเฉพาะ `README.md` ส่วน `check.py` ยังอยู่ในกลุ่ม `Untracked files`',
    'ข้อความ `2 files changed` ยืนยันว่ามีครบสองไฟล์ รหัสเปลี่ยนเป็น `68884da` เนื่องจากเป็น commit ใหม่',
    'W1, W2 และ W3 เป็นงานเรื่องเดียวกันที่แยกเป็นสาม commit ให้พิจารณาจำนวน commit ที่ต้องย้อนกลับเพื่อไปถึง commit 10',
    '`HEAD~3` ระบุ commit 10 เป็นเป้าหมาย ส่วน `--soft` คงการเปลี่ยนแปลงไว้ใน Staging Area จึงสร้าง commit 11 แทนทั้งสามรายการได้',
]
GUIDE = ['1ข–1ง', '1จ–1ฉ', '2ก', '2ข–2ค']
STEPS = len(GUIDE)
CAPTIONS = ['จะเพิ่มไฟล์ที่ขาดใน commit นี้ได้อย่างไร',
            'ถอย commit เพิ่มไฟล์ที่ขาด แล้ว commit ใหม่',
            'จะรวมทั้งสาม commit เป็น commit เดียวได้อย่างไร',
            'การเปลี่ยนแปลงของทั้งสาม commit รวมอยู่ใน commit เดียว']
COMMIT = 'git commit -m "Add postcode check"'


def console(step):
    t = Terminal(2, 98, 746, 34, 30)
    if step == 1:
        a = t.run(260, '1ข', 'git add README.md')
        a += t.run(373, '1ง', COMMIT, (0, 1), fs=32, gap=54)
        a += t.run(552, '1ง', 'git status', (1, 3), colors=(base, WARN), gap=52, leading=48)
    elif step == 2:
        a = t.run(231, '1จ', 'git reset --soft HEAD~1', mark='--soft')
        a += t.run(302, '1ฉ', 'git add check.py')
        a += t.run(373, '1ฉ', COMMIT, (0, 1, 2), fs=32, colors=(base, OK, OK), gap=54)
    elif step == 3:
        a = t.run(302, '2ก', 'git log --oneline -4', range(4), gap=94,
                  leading=60, size=33, colors=(WARN, WARN, WARN, base))
    else:
        a = t.run(302, '2ข', 'git reset --soft HEAD~3', mark='HEAD~3')
        a += t.run(437, '2ค', 'git commit -m "Add three more areas"', (0, 1),
                   fs=31, colors=(base, OK), gap=71, leading=54)
    return panel(41, 885, a, 'soft-shell')


def snapshot(step):
    a = rect(868, 156, 728, 578, light)
    a += rect(868, 156, 728, 578, 'url(#white)')
    a += rayburst(1380, 355, 266, 234, 15, base, seed=26)
    a += cat(1384, 322, .86, 5, 'worry' if step == 1 else 'wink', key='amend')
    a += rect(941, 405, 544, 262, base, ink, 6)
    a += rect(961, 428, 504, 138, light, ink, 4)
    a += sheet(1092, 498, 'README.md', 232, 30)
    if step == 1:
        a += cover_panel(slant(1219, 453, 229, 88), 1334, 497, .34)
        a += exclaim(1220, 246, .56, 11, base)
    else:
        a += part('success', check(1087, 308, 56))
    a += sheet(1087 if step == 1 else 1334, 309 if step == 1 else 498, 'check.py',
               227, 30, '#ffe3a2', -8 if step == 1 else 0, 'missing')
    a += use('paw', 1259, 404, .96, -14) + use('paw', 1428, 402, .94, 8)
    section = '1ง' if step == 1 else '1ฉ'
    sha = output('lab2 ' + section, COMMIT)[0].split(']')[0].split()[-1]
    a += part('commit-id', code(1056, 631, sha, 33, MAIN), 130)
    a += path('M1160 619H1420', stroke=MAIN, w=5)
    a += circle(1290, 619, 18, MAIN, ink, 4) + circle(1290, 619, 12, 'none', base, 2)
    return a


def squash(step):
    a = rect(866, 155, 730, 201, light) + rect(866, 155, 730, 201, 'url(#white)')
    a += cat(1391, 286, .67, 7, 'curious' if step == 3 else 'idea', key='combine')
    a += rect(866, 354, 724, 355, WHITE, ink, 5)
    a += use('paw', 1311, 354, .76, -14) + use('paw', 1473, 354, .76, 12)
    a += path('M900 357H1180L891 432Z', 'url(#aqua)', extra='opacity=".25"')
    nodes = [Commit('10@lab', 971, 544, 37, 22)]
    if step == 3:
        a += cover_panel(slant(970, 207, 257, 121), 1099, 267, .46)
        for i, x in enumerate([1127, 1283, 1439], 1):
            nodes.append(Commit(f'W{i}', x, 544, 37, 22))
            a += code(x, 657, ['wip', 'wip 2', 'wip 3'][i-1], 29)
    else:
        # One bundle replaces three work-in-progress snapshots.
        stack = ''
        for i in range(3):
            stack += rect(-96+i*9, -41-i*7, 174, 92, base, ink, 4.5)
        stack += check(9, -9, 31)
        a += part('combined', group(stack, 1099, 272, 1, -6))
        nodes.append(Commit('11@lab', 1439, 544, 37, 22))
        a += code(1500, 657, 'Add three more areas', 27, anchor='end')
    a += graph('soft', nodes, [Branch('main', nodes[-1].name, 1439, 441, 133, 54, 29)],
               Head('main', 1131, 441))
    return a


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 2, GUIDE, step, 50)
    image = snapshot(step) if step <= 2 else squash(step)
    return o + console(step) + panel(886, 1558, image, 'soft', WHITE) + takeaway(
        CAPTIONS[step-1], 1350, 36, .83, step in (1, 3))
