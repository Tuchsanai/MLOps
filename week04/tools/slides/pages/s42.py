from art import *
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, lab_header, panel
from lab3 import BAD_ID, READER, fault, handwriting, postcode

TITLE = 'การค้นหา commit ที่เป็นสาเหตุ'
QUESTION = 'เหตุใดการย้าย HEAD ในหน้านี้จึงไม่กระทบงานของผู้ร่วมงาน'
ANSWER = 'git switch --detach ย้ายเฉพาะ HEAD ในเครื่อง main และ GitHub ไม่เปลี่ยน'
HINT_ABOUT = 'ฝึกวิเคราะห์หา commit ที่เป็นสาเหตุ โดยย้าย HEAD ไปทดสอบทีละ commit'
HINT_STEPS = [
    'บันทึกผลสองค่าไว้เปรียบเทียบ คือรหัสที่อ่านได้ `10530` และจำนวนที่อ่านผิด 56 จาก 540 ตัว',
    'ที่ commit 13 จำนวนที่อ่านผิดลดเหลือ 6 ตัว และอ่านรหัสได้ถูกต้อง ข้อผิดพลาดจึงเกิดขึ้นหลัง commit นี้',
    'ที่ commit 14 โปรแกรมเริ่มอ่าน `10520` เป็น `10530` และจำนวนที่อ่านผิดเพิ่มจาก 6 เป็น 56 ตัว',
    '`git show` แสดงบรรทัดที่ commit 14 เพิ่ม ซึ่งคงไว้เฉพาะพิกเซลที่มีค่าตั้งแต่ 14 เส้นของเลข 2 จึงไม่สมบูรณ์',
]
GUIDE = ['4ก–4ข', '4ค', '4ง', '4จ']
STEPS = len(GUIDE)
CAPTIONS = ['commit ใดเป็นสาเหตุ: 14, 15 หรือ 16',
            'commit 13 ให้ผลถูกต้อง ข้อผิดพลาดจึงเกิดหลังจากนี้',
            'ผลเปลี่ยนที่ commit 14 จึงเป็น commit ที่เป็นสาเหตุ',
            'commit 14 ตัดหมึกจางทิ้งมากเกินไป เลข 2 จึงถูกอ่านเป็น 3']
TESTS = ('4ข', '4ค', '4ง')
NODES = [Commit(f'{i}@lab', x, 331, 39, 25) for i, x in enumerate((184, 410, 636, 862), 13)]


def history(step):
    a = path('M35 158H495L43 257ZM843 426L1007 371V429Z',
             'url(#aqua)', extra='opacity=".21"')
    if step in (1, 4):
        head = Head('main', 636, 238, 154, 63, 38)
    else:
        target = NODES[step-2]
        head = Head(target.name, target.x, 238, 154, 63, 38)
    if step >= 3:
        a += fault(NODES[1])
    a += graph('tests', NODES, [Branch('main', '16@lab', 862, 238, 146, 55, 31)], head)
    return a


def console(step):
    a = rect(24, 431, 990, 275, ink)
    t = Terminal(3, 89, 863, 35, 33)
    moves = ('git pull', 'git switch --detach HEAD~3', 'git switch --detach '+BAD_ID, 'git switch main')
    a += t.run(483, ('4ก', '4ค', '4ง', '4จ')[step-1], moves[step-1],
               mark=(None, 'HEAD~3', BAD_ID, None)[step-1])
    if step == 4:
        diff = Terminal(3, 89, 863, 35, indent=0)
        return a + diff.run(548, '4จ', 'git show '+BAD_ID, (-2,), gap=86, colors=(WARN,))
    color = OK if step == 2 else WARN
    return a + t.run(548, TESTS[step-1], READER, (0, 1), colors=(color, color), gap=56, leading=50)


def inspection(step):
    a = rayburst(1288, 371, 350, 267, 19, base, seed=32)
    a += speed(1288, 364, 174, 535, 53, width=1.37)
    a += cat(1289, 316, .8, 5, ('shock', 'check', 'inspect', 'look')[step-1], key='observer')
    a += rect(1040, 410, 470, 295, base, ink, 5)
    a += use('paw', 1189, 410, .89, -13)
    if step not in (2, 3):
        a += use('paw', 1386, 410, .89, 15)
    if step == 1:
        a += exclaim(1446, 280, .67, 11, base)
    a += postcode(1144, 489, None) + chevron(1259, 468, NAVY)
    reading = TESTS[min(step-1, 2)]
    a += part('reading', postcode(1406, 489, reading))
    a += handwriting(1144, 595, 0)
    a += chevron(1259, 595)
    if step < 4:
        a += cover_panel(slant(1320, 513, 172, 164, 8), 1406, 595, .47)
    else:
        a += part('filter', handwriting(1406, 595, 14), 170, 'reveal')
    return panel(998, 1558, a, 'microscope', hot)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 3, GUIDE, step, 62, 902)
    a = panel(41, 997, history(step)+console(step), 'find-cause', WHITE)
    return o + a + inspection(step) + takeaway(CAPTIONS[step-1], 1360, 36, .82, step == 1, 335)
