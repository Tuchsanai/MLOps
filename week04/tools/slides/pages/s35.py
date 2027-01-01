from art import *
from lab import divider
from sources import output

TITLE = 'LAB 2: การจัดระเบียบ commit ด้วย git reset'
QUESTION = 'เหตุใด LAB นี้จึงใช้ git reset ได้'
ANSWER = 'commit ทั้งหมดยังอยู่ในเครื่องและยังไม่ได้ push'
HINT_ABOUT = 'แนะนำ LAB 2 ซึ่งฝึกปรับ history ของ commit ที่ยังอยู่เฉพาะใน Local Repository'
HINT_STEPS = [
    'commit ชื่อ `wip` (work in progress) แทนงานย่อยที่ชื่อไม่สื่อความหมาย จึงควรจัดระเบียบก่อน push',
]
STEPS = 1
SECTION = 'LAB 2'  # starts here


def snapshot(x, y, angle, label):
    a = rect(-101, -82, 202, 164, base, ink, 6)
    a += rect(-81, -63, 162, 73, light, ink, 4)
    a += code(0, -14, label, 37)
    a += path('M-58 48H58', stroke=ink, w=6)
    a += circle(0, 48, 16, MAIN, ink, 4) + circle(0, 48, 10, 'none', base, 2)
    return group(a, x, y, 1, angle)


def render(step):
    a = rect(0, 160, 1600, 410, 'url(#dot)', extra='opacity=".4"')
    a += rayburst(932, 428, 809, 412, 22, base, seed=61, inner=.75, var=.12)
    a += path('M0 160H377L292 560H0Z', light, ink, 7)
    a += path('M0 160H377L292 560H0Z', 'url(#white)')
    a += use('min', 200, 355, 1.27, 7) + use('laptop', 215, 525, 1.02, -4)
    a += cat(1351, 352, 1, 7, 'idea')
    a += sparkle(1176, 245, 42, hot, 7) + sparkle(1128, 278, 19, base)
    # Open box, then the cards, then the front lip and the cat's paws.
    a += path('M820 445L877 359H1190L1260 445Z', NAVY, ink, 6)
    a += path('M1236 396Q1170 375 1097 398', stroke=ink, w=43)
    a += path('M820 445L877 359L768 337L712 416ZM1260 445L1190 359L1265 373L1326 462Z', light, ink, 6)
    for i, (x, y, angle) in enumerate([(480, 381, -14), (740, 297, 4), (997, 361, 14)]):
        line = output('lab2 2ก', 'git log --oneline -4')[2-i]
        a += snapshot(x, y, angle, line[line.index('wip'):])
    a += path('M820 445H1260V565H820Z', hot, ink, 7)
    a += rect(963, 480, 154, 23, ink, r=11)
    a += use('paw', 1093, 400, .96, 29) + use('paw', 1237, 451, 1.07, 16)
    a += path('M453 253l-13 -31M430 267l-28 -20M613 442l33 -9M621 469l52 -13', stroke=ink, w=7)
    a += sparkle(1510, 310, 24, base, -9)
    return divider(TITLE, int(__name__[-2:]), 2, 'แก้ไข รวม แยก และย้าย commit ที่ยังไม่ได้ push',
                   a, fs=56, length=1280)
