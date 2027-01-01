from art import *
from graph import Commit, graph
from lab import OK, WARN, Terminal, lab_header, panel, sheet

TITLE = 'การนำไฟล์ออกจาก Staging Area'
QUESTION = 'ตรวจสอบก่อน commit ได้อย่างไรว่ามีไฟล์ใดบ้าง'
ANSWER = 'ใช้ git status แล้วดูรายการใต้ Changes to be committed'
HINT_ABOUT = 'ฝึกตรวจสอบรายการที่จะอยู่ใน commit ถัดไป และปรับให้มีเฉพาะไฟล์ที่ต้องการ'
HINT_STEPS = [
    '`Changes to be committed` แสดงการเปลี่ยนแปลงของสองไฟล์ แต่ต้องการบันทึกเฉพาะ `README.md`',
    '`memo.txt` ย้ายจากกลุ่ม `Changes to be committed` ไปอยู่ในกลุ่ม `Untracked files` โดยไฟล์ไม่ถูกลบ',
    'ข้อความ `1 file changed` ยืนยันว่า commit 8 เปลี่ยนแปลงเฉพาะ `README.md` ส่วน `memo.txt` ยังอยู่ใน Working Directory',
]
GUIDE = ['4ก', '4ข', '4ค']
STEPS = len(GUIDE)
CAPTIONS = ['จะ commit เฉพาะ README.md ได้อย่างไร',
            'memo.txt ออกจาก Staging Area แต่ไฟล์ยังอยู่',
            'commit นี้มีเฉพาะ README.md ตามที่ต้องการ']


def console(step):
    t = Terminal(1, 94, 741)
    if step < 3:
        cmd = 'git add .' if step == 1 else 'git restore --staged memo.txt'
        a = t.run(267, GUIDE[step-1], cmd, mark='--staged' if step == 2 else None)
        rows = (1, 3, 4) if step == 1 else (1, 3, 5, 7)
        a += t.run(372, GUIDE[step-1], 'git status', rows, leading=61, gap=62,
                   colors=(base, OK, OK if step == 1 else base, WARN))
    else:
        a = t.run(350, '4ค', 'git commit -m "Explain postcodes file"', (0, 1),
                  colors=(OK, base), fs=30, size=29, gap=87, leading=61)
    return panel(41, 863, a, 'stage-shell')


def desk(step):
    a = rect(850, 155, 734, 380, light)
    a += rect(850, 155, 734, 380, 'url(#white)')
    a += rayburst(1373, 371, 216, 205, 15, base, seed=19)
    a += cat(1383, 357, 1.02, 5, ['worry', 'look', 'wink'][step-1], key='sort')
    a += rect(834, 515, 750, 197, WHITE, ink, 5)
    a += txt(1197, 664, 'Working Directory', 32, 1)
    if step < 3:
        a += path('M916 431L953 254H1216L1263 431Z', NAVY, ink, 6)
        a += path('M914 426H1013L1034 443H1146L1164 426H1263V514H914Z', hot, ink, 6)
        a += txt(1088, 491, 'Staging Area', 34, 1)
    else:
        mount = rect(917, 232, 344, 282, base, ink, 6)
        mount += rect(933, 247, 312, 110, light, ink, 4)
        mount += path('M952 419H1224', stroke=MAIN, w=5)
        mount += graph('saved', [Commit('8@lab', 1088, 419, 39, 24)], [])
        a += part('commit-photo', mount)
        a += sparkle(1206, 222, 26, hot)
    a += sheet(1088, 302, 'README.md', key='readme')
    if step == 1:
        a += cover_panel(slant(1066, 535, 262, 86), 1197, 578, .31)
    a += sheet(1088 if step == 1 else 1197, 387 if step == 1 else 578,
               'memo.txt', color='#ffe3a2', key='memo')
    a += use('paw', 1280, 464, .95, -29) + use('paw', 1468, 510, .94, 11)
    return panel(864, 1558, a, 'stage-desk', WHITE)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 1, GUIDE, step, 56)
    return o + console(step) + desk(step) + takeaway(CAPTIONS[step-1], 1290, 38, .81, step == 1)
