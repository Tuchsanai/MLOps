from art import *
from case import ADDED, FILE, MESSAGE, SHOW, reading
from graph import Branch, Head, arrow, graph, line
from sources import DIGITS, output
from story import RUN, flow, handwriting, mark, pixels, postmaster

TITLE = 'commit ใดทำให้ผลการอ่านเปลี่ยนไป?'
QUESTION = 'เหตุใด commit 9 จึงอ่านผิดด้วย ทั้งที่เพิ่มเพียงพื้นที่ Phaya Thai'
ANSWER = 'commit 9 พัฒนาต่อจาก commit 8 จึงมี code ที่ผิดพลาดรวมอยู่ด้วย'
HINT_ABOUT = 'วิเคราะห์หา commit ที่เป็นสาเหตุ โดยย้าย HEAD ไปทดสอบทีละ commit แล้วตรวจสอบเนื้อหาด้วย `git show`'
HINT_STEPS = [
    '`git switch --detach` ย้าย HEAD ไปชี้ commit 8 โดยตรง สถานะนี้เรียกว่า detached HEAD ส่วน `main` ยังชี้ commit 9 ผลยังผิดเช่นเดียวกัน',
    'commit 7 ให้ผลถูกต้อง แต่ commit 8 ผิด ผลลัพธ์จึงเปลี่ยนแปลงที่ commit 8',
    '`git switch main` นำ HEAD กลับมาก่อน แล้ว `git show` แสดงบรรทัดที่ commit 8 เพิ่ม ซึ่งตัดพิกเซลที่จางออกมากเกินไป',
]
CAPTIONS = [
    'ย้าย HEAD ไปทดสอบ commit 8 ผลยังผิด',
    'ย้าย HEAD ไปทดสอบ commit 7 ผลถูกต้อง',
    'กลับมาที่ main แล้วใช้ git show ตรวจสอบ commit 8',
]
STEPS = 3


def flag(node):
    value, ok = reading('case find', 10-int(node.name))
    color = '#baf4d8' if ok else light
    a = path('M-82 -26H82V26H65L123 74L25 26H-82Z', color, ink, 3.5)
    a += code(-26, 10, value, 29)
    a += txt(49, 10, 'ถูก' if ok else 'ผิด', 28, 1)
    return part('result-'+node.name, group(a, node.x-170, 212), 110)


def history(step):
    nodes = line([445, 783, 1121], 304, 44, first=7, fs=26)
    main = Branch('main', '9', 1370, 304, 164, 58, 34)
    target = (nodes[1], nodes[0], main)[step-1]
    head = Head(target.name, target.x, 212, 132, 52, 33)
    a = rect(107, 273, 148, 62, '#dfefed', MAIN, 4, 30, 'stroke-dasharray="8 6"')
    a += code(181, 315, '1 … 6', 30, MAIN)
    a += arrow(255, 304, 401, 304, MAIN)
    a += graph('find', nodes, [main], head)
    return a + ''.join(flag(n) for n in nodes if int(n.name) >= max(7, 9-step))


def test(step):
    switch = ('git switch --detach 7b804db', 'git switch --detach f25d8a7')[step-1]
    value, ok = reading('case find', step+1)
    a = code(92, 475, switch, 36, base, anchor='start')
    a += code(92, 539, RUN, 36, '#97f6d2', anchor='start')
    a += path('M94 568H752', stroke='#746c81', w=3)
    for i, row in enumerate(output('case find', RUN, step+1)):
        a += code(92, 621+46*i, row, 32, '#97f6d2' if ok else '#ffda83', anchor='start')
    a += group(handwriting(), 1012, 522, 1, -4)
    a += code(995, 660, value, 47, MAIN if ok else HEAD)
    a += mark(1115, 641, ok, 24)
    return a


def inspect():
    a = code(92, 475, 'git switch main', 36, base, anchor='start')
    a += code(92, 539, SHOW, 36, '#97f6d2', anchor='start')
    a += path('M94 568H752', stroke='#746c81', w=3)
    a += code(92, 616, MESSAGE, 29, '#ffda83', anchor='start')
    a += code(752, 616, FILE, 29, base, anchor='end')
    a += code(84, 666, ADDED, 26, '#97f6d2', anchor='start', extra='xml:space="preserve"')
    original = DIGITS[3]
    for x, threshold in ((923, 1), (1114, 14)):
        a += rect(x-66, 470, 132, 132, WHITE, ink, 5, 8)
        a += pixels(original, x-60, 476, 15, threshold)
    a += flow(996, 1041, 536)
    a += txt(923, 652, f'เลข {original["digit"]}', 30, 1)
    a += txt(1114, 652, 'ตัดสีจาง', 30, 1)
    return a


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1148, 63, f'{step}/{STEPS}')
    a = path('M45 156H216L45 247Z', 'url(#aqua)', extra='opacity=".25"')
    a += history(step)
    a += rect(34, 413, 1530, 302, base, ink, 5)
    a += postmaster(('shock', 'relief', 'inspect')[step-1])
    a += path('M26 413H830L810 725H26Z', ink)
    a += test(step) if step <= 2 else inspect()
    o += boxdraw('M65 159H1556L1529 701H38Z', a, 'find', WHITE)
    return o + takeaway(CAPTIONS[step-1], 1350, 36)
