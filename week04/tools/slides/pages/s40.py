from art import *
from lab import WARN, cross, divider
from story import postmark
from people import person
from sources import DIGITS, output

TITLE = 'LAB 3: การยกเลิก commit ที่ push แล้วด้วย git revert'
QUESTION = 'เหตุใดจึงใช้ git reset แบบ LAB 2 ไม่ได้'
ANSWER = 'ก้องมี commit นั้นในเครื่องแล้ว การถอย history จะทำให้ repository ไม่ตรงกัน'
HINT_ABOUT = 'แนะนำ LAB 3 ซึ่งฝึกแก้ไข commit ที่ผิดพลาดหลังจากเผยแพร่ให้ผู้ร่วมงานแล้ว'
HINT_STEPS = [
    'รหัสบนซอง `10520` ไม่ตรงกับผลการอ่าน `10530` ลักษณะเดียวกับกรณีศึกษาต้นบท แต่ครั้งนี้ commit อยู่บน GitHub แล้ว',
]
STEPS = 1
SECTION = 'LAB 3'  # starts here


def airmail():
    a = rect(-168, -105, 336, 210, base, ink, 6, 5)
    for y in (-101, 89):
        for i in range(10):
            a += path(slant(-161+33*i, y, 23, 12, 7), NAVY if i % 2 else hot)
    # Reuse the paw postmark from the original handwriting case.
    a += group(postmark(), 120-873*.64, -51-271*.64, .64)
    a += path('M-142 -61h79M-142 -40h51', stroke=ink, w=5)
    return a


def mailbox():
    wrong = output('lab3 4ข', 'python reader.py')[0].split()[1]
    a = path('M978 566V327Q978 238 1064 238H1141Q1226 238 1226 327V566Z', hot, ink, 7)
    a += path('M979 350H1224V558H979Z', 'url(#dot)', extra='opacity=".32"')
    a += rect(994, 349, 216, 44, ink, r=9)
    a += clip('slot', 'M957 212H1233V381H957Z', group(airmail(), 1104, 352, .55, 7))
    a += rect(997, 379, 210, 16, NAVY, ink, 5, 5)
    a += rect(995, 426, 214, 79, base, ink, 5, 8)
    a += rect(1121, 436, 38, 59, hilite, r=4)
    a += code(1102, 485, wrong, 60)
    a += cross(1210, 411, 31)
    return a


def render(step):
    a = rect(0, 160, 1600, 410, 'url(#dot)', extra='opacity=".39"')
    a += rayburst(787, 414, 778, 388, 24, base, seed=29, inner=.72)
    for edge in ('M0 162H378L288 570H0Z', 'M1320 160H1600V560H1238Z'):
        a += path(edge, light, ink, 7) + path(edge, 'url(#white)')
    a += person('min', 'curious', 202, 355, 1.25, 7) + use('laptop', 214, 537, 1.04, -5)
    a += person('kong', 'shock', 1403, 349, 1.28, -6)
    a += exclaim(1263, 235, .55, -14, base)
    a += group(txt(0, 24, '?', 85, 1, hot, stroke=ink, sw=7), 309, 220, 1, 14)
    a += path('M701 466H890L889 565H691Z', ink)
    a += cat(806, 326, .83, 5, 'inspect')
    address = ''.join(str(d['digit']) for d in DIGITS)
    letter = airmail() + rect(23, -5, 46, 73, hilite, r=6) + code(0, 58, address, 75)
    a += group(letter, 515, 384, 1, -8)
    a += path('M686 401Q721 405 746 430', stroke=ink, w=41)
    a += use('paw', 692, 393, .98, 32)
    a += mailbox()
    a += path('M728 460H879V431L977 478L879 525V496H728Z', WARN, ink, 6)
    a += path('M696 470h72M666 489h40', stroke=ink, w=6)
    return divider(TITLE, int(__name__[-2:]), 3, 'ค้นหา commit ที่เป็นสาเหตุ แล้วยกเลิกโดยรักษางานของผู้ร่วมงาน',
                   a, fs=50, length=1293)
