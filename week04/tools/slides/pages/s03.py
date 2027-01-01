from areas import paper
from art import (MAIN, NAVY, WHITE, base, circle, code, group, header, hilite,
                 ink, light, path, rayburst, rect, slant, takeaway, txt)
from people import person
from sources import output
from story import COMMITS, SCENE, changed_files, revision, test_scene, timeline
from zones import MINT

SECTION = 'ภาพรวม'
TITLE = 'โครงการนี้มีทั้งหมดกี่ commit?'
QUESTION = 'จาก 9 commit นี้ รายการใดมีโอกาสทำให้การอ่านตัวเลขเปลี่ยนไป'
ANSWER = 'commit 8 เพราะแก้ไข clean.py ซึ่งเตรียมภาพก่อนอ่าน ส่วน commit 7 และ 9 เพิ่มเพียงพื้นที่ใน postcodes.txt วิธีตรวจสอบอยู่ในหัวข้อ git revert'
HINT_ABOUT = 'แนะนำโครงการอ่านรหัสไปรษณีย์ซึ่งใช้เป็นกรณีศึกษาตลอดส่วนทฤษฎี ทั้งจำนวน commit ผู้พัฒนา และปัญหาที่พบ'
HINT_STEPS = [
    'แต่ละ node แทนหนึ่ง commit เรียงจากเก่าไปใหม่ รหัสใต้ node คือ hash การ์ดด้านล่างแสดงสิ่งที่ commit 7, 8 และ 9 เปลี่ยนแปลง',
    'เปรียบเทียบรหัสบนซองกับผลลัพธ์ของโปรแกรม ตัวเลขตัวที่สี่เปลี่ยนจาก 2 เป็น 3 พื้นที่ปลายทางจึงเปลี่ยนจาก Lat Krabang เป็น Nong Chok',
]
CAPTIONS = [
    'ก้องสร้าง commit 1–6 ส่วนมินสร้าง commit 7–9',
    'เมื่อรัน code ของ commit 9 โปรแกรมอ่าน 10520 เป็น 10530 จดหมายจึงไปผิดพื้นที่',
]
STEPS = 2


def commit_card(n):
    filename, = changed_files(n)
    if n in (7, 9):
        section = 'story reset' if n == 7 else 'story revert'
        postcode, = output(section, f'tail -1 {filename}')
        message = '+ ' + postcode
    else:
        message = revision(n)[2]

    a = paper(-155, 0, 310, 190, 30)
    a += circle(0, 4, 34, MAIN, WHITE, 4) + code(0, 16, str(n), 35, WHITE)
    a += code(0, 86, filename, 30, NAVY)
    a += rect(-145, 113, 290, 56, MINT if n != 8 else light, r=5)
    a += code(0, 150, message, 24, MAIN if n != 8 else ink, maxw=286)
    return a


def owners():
    a = path(SCENE, light) + path('M304 411H1555V710H284Z', hilite)
    a += path(SCENE, 'url(#white)', extra='opacity=".72"')
    a += path('M35 411H1555M304 411L284 710', stroke=ink, w=5)
    for first, last, x, who in ((1, 6, 174, 'kong'), (7, 9, 414, 'min')):
        name = revision(first)[0]
        left, right = COMMITS[first-1].x, COMMITS[last-1].x
        mid = (left+right)/2
        a += path(f'M{left} 212V196H{mid-52}M{mid+52} 196H{right}V212', stroke=NAVY, w=4)
        a += txt(mid, 207, name, 33, 1, NAVY)
        a += rayburst(x, 542, 118, 120, 17, base, seed=first)
        a += person(who, 'neutral' if first == 1 else 'smile', x, 530, .84, -4 if first == 1 else 4)
        w = 218
        a += path(slant(x-w//2, 618, w, 58, 12), base, ink, 4)
        a += txt(x, 658, f'commit {first}–{last}', 30, 1, NAVY)
    for n, x in enumerate((701, 1031, 1361), 7):
        a += group(commit_card(n), x, 469)
    return a


def render(step):
    a = header(TITLE, int(__name__[-2:]), 1010, 68, f'{step}/{STEPS}')
    if step == 1:
        a += timeline(owners())
    else:
        a += timeline(test_scene(9), selected=9, tested=(9,))
    return a + takeaway(CAPTIONS[step-1], 1450, 35, .85)
