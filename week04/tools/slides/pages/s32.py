from art import *
from lab import OK, WARN, Terminal, cross, lab_header, panel
from sources import output

TITLE = 'การคืนไฟล์ที่ถูกลบหรือเขียนทับ'
QUESTION = 'จุดในคำสั่ง git restore . หมายถึงสิ่งใด'
ANSWER = 'ทุกไฟล์ที่ Git ติดตามใน directory ปัจจุบัน'
HINT_ABOUT = 'ฝึกตรวจสอบและคืนไฟล์ `postcodes.txt` เมื่อไฟล์หรือเนื้อหาในไฟล์สูญหาย'
HINT_STEPS = [
    'ข้อความ `FileNotFoundError` แสดงว่าโปรแกรมไม่พบไฟล์ที่ต้องใช้ ให้พิจารณาว่าคำสั่งใดแสดงสถานะของไฟล์',
    'สถานะ `deleted` ในผลของ `git status` ระบุไฟล์ที่สูญหาย หลังใช้ `git restore` เนื้อหากลับมาครบทั้งสามบรรทัด',
    'ไฟล์เหลือเพียงบรรทัดที่เพิ่มใหม่ โปรแกรมจึงแสดง `unknown` ให้พิจารณาหน้าที่ของเครื่องหมาย `>` ในคำสั่ง',
    'หลังคืนไฟล์แล้วจึงเพิ่มข้อมูลด้วย `>>` เนื้อหาเดิมคงอยู่ครบ และมีบรรทัดใหม่ต่อท้าย ซึ่งต่างจากผลของ `>`',
]
GUIDE = ['2ก', '2ข–2ค', '3ก', '3ข–3ค']
STEPS = len(GUIDE)
CAPTIONS = ['จะตรวจสอบได้อย่างไรว่าไฟล์ใดหายไป',
            'git status ระบุไฟล์ที่หาย และ git restore นำกลับมา',
            'เหตุใดรายการพื้นที่เดิมจึงหายไป',
            '> เขียนทับทั้งไฟล์ ส่วน >> เพิ่มบรรทัดต่อท้าย']


def console(step):
    t = Terminal(1, 100, 840, 36, 31)
    if step == 1:
        a = t.run(304, '2ก', 'rm postcodes.txt')
        a += t.run(499, '2ก', 'python reader.py', (-1,), colors=(WARN,),
                   columns=43, gap=59, leading=55)
    elif step == 2:
        a = t.run(251, '2ข', 'git status', (1, 4), colors=(base, WARN), leading=49)
        a += t.run(426, '2ค', 'git restore postcodes.txt')
        a += t.run(499, '2ค', 'python reader.py', (0,), colors=(OK,))
    elif step == 3:
        a = t.run(351, '3ก', "echo '10110 Khlong Toei' > postcodes.txt", fs=31, mark='>')
        a += t.run(499, '3ก', 'python reader.py', (0,), colors=(WARN,), gap=59)
    else:
        a = t.run(256, '3ข', 'git restore .', mark='.')
        a += t.run(351, '3ค', "echo '10110 Khlong Toei' >> postcodes.txt", fs=31, mark='>>')
        a += t.run(463, '3ค', 'git add postcodes.txt')
        a += t.run(547, '3ค', 'git commit -m "Add Khlong Toei"', (0,), colors=(OK,), gap=68)
    return panel(41, 980, a, 'restore-shell')


def postcodes(step):
    a = rayburst(1269, 382, 391, 301, 17, base, seed=58)
    a += speed(1269, 394, 202, 642, 54)
    pose = ['shock', 'relief', 'worry', 'idea'][step-1]
    a += cat(1275, 321, .83, 4, pose, key='reader')
    if step in (1, 3):
        a += exclaim(1460, 282, .72, 13, base)
    else:
        a += sparkle(1455, 269, 36, hot) + sparkle(1494, 296, 17, base)
    page = 'M1051 407H1491V720H1051Z'
    a += path(page, base, ink, 5, 'stroke-dasharray="14 10"' if step == 1 else '')
    a += use('paw', 1106, 403, .96, -12) + use('paw', 1436, 403, .96, 15)
    a += code(1271, 467, 'postcodes.txt', 34)
    a += path('M1075 485H1467', stroke=ink, w=3)
    rows = output('lab1 5ข', 'cat postcodes.txt')[:4]
    if step == 1:
        a += cross(1448, 458, 23)
    if step in (1, 3):
        # The next version stays closed until the class predicts the result.
        y = 501 if step == 1 else 554
        a += cover_panel(slant(1082, y, 378, 669-y), 1271, (669+y)//2, .59 if step == 1 else .41)
    visible = [[], rows[:3], rows[3:], rows][step-1]
    for i, line in enumerate(visible):
        y = 528 + i*45
        item = ''
        if line == rows[3]:
            item += path(slant(1071, y-32, 393, 43, 9), hilite)
            if step == 4:
                item += path(f'M1084 {y-10}h20m-10 -10v20', stroke=ink, w=4)
        item += code(1117, y, line, 31, anchor='start')
        a += part(f'file-line-{i}', item, 125)
    return panel(981, 1558, a, 'postcodes', hot)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 1, GUIDE, step, 62)
    return o + console(step) + postcodes(step) + takeaway(
        CAPTIONS[step-1], 1300, 37, .83, step in (1, 3))
