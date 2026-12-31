from art import *
from graph import arrow
from release import GOLD, label

TITLE = 'สรุป: การเลือกคำสั่งตามวัตถุประสงค์'
QUESTION = 'คำสั่งใดในหน้านี้เปลี่ยน history เดิม'
ANSWER = 'git reset เพียงคำสั่งเดียว จึงใช้เฉพาะกับ commit ที่ยังไม่ได้ push'
STEPS = 2
SECTION = 'สรุปทฤษฎี'  # starts here
CAPTIONS = ['แต่ละวัตถุประสงค์ควรใช้คำสั่งใด',
            'พิจารณาก่อนว่างานยังไม่ได้ commit, commit แล้ว หรือ push แล้ว']
CHOICES = [
    ('คืนไฟล์ที่แก้ไขผิด', 'git restore'),
    ('นำไฟล์ออกจาก Staging Area', 'git restore --staged'),
    ('พักงานที่ยังไม่ได้ commit', 'git stash'),
    ('จัด commit ในเครื่องใหม่', 'git reset'),
    ('ยกเลิก commit ที่ push แล้ว', 'git revert'),
    ('กำหนด version ที่ส่งมอบ', 'git tag'),
]


def restore():
    a = cat(-135, 8, .6, -7, 'teach')
    a += use('file', 160, 3, .71, 10)
    a += path('M102 -28Q77 -49 47 -33L47 -52L21 -17L58 -2L53 -17Q75 -28 96 -14Z', base, ink, 5)
    clean = path('M-49 -62H19L49 -32V62H-49Z', base, ink, 5)
    clean += path('M19 -62V-32H49M-30 -40H0M-30 -24H0', stroke=ink, w=4)
    clean += circle(0, 19, 28, '#9beccf', ink, 4)
    clean += path('M-14 18L-4 30L15 7', stroke=MAIN, w=7)
    a += group(clean, -24, 7, .88, -8)
    a += use('paw', -67, 43, .61, -12) + sparkle(-58, -46, 19, GOLD, 8)
    return a


def unstage():
    a = cat(114, 11, .62, 8, 'look')
    a += use('tray', -105, -14, .75)
    a += use('file', -41, -17, .62, 12)
    a += use('paw', 4, -9, .61, -26) + use('paw', 166, 67, .64, 14)
    a += path('M-145 1V-51M-163 -33L-145 -51L-127 -33', stroke=ink, w=7)
    a += path('M-109 12l4 -17M-94 11l3 -11', stroke=ink, w=4)
    return a


def stash():
    a = cat(-103, 15, .67, -4, 'focus')
    a += path('M-20 23L7 -2H163L192 23V89H-20Z', NAVY, ink, 5)
    sheet = rect(-55, -52, 110, 122, base, ink, 5)
    sheet += path('M-37 -32H7M-37 -17H23', stroke=ink, w=4)
    sheet += rect(-44, -4, 88, 25, hilite)
    sheet += path('M-37 9h13M-30 2v14M-12 9H34', stroke=ink, w=4)
    a += group(sheet, 70, -9, .91, 8) + use('paw', 26, -44, .63, -19)
    a += rect(-20, 24, 212, 67, hot, ink, 5)
    a += rect(39, 35, 91, 26, base, ink, 4, 4) + rect(53, 43, 63, 9, ink, r=4) + use('paw', -20, 59, .59, 11)
    a += path('M162 -47V0M146 -16L162 0L178 -16', stroke=ink, w=7)
    return a


def reset():
    a = cat(130, 9, .63, 7, 'idea')
    for x in (-167, -76, 15):
        if x != 15:
            a += arrow(x+26, 37, x+65, 37, MAIN, 5)
        a += circle(x, 37, 26, MAIN, ink, 4) + circle(x, 37, 19, 'none', base, 2)
    # The cat moves the orange branch pointer two positions to the left.
    a += path('M-106 -32H11M-91 -49L-109 -32L-91 -15', stroke=ink, w=7)
    a += rect(-210, -57, 86, 42, ACTIVE, ink, 5, 8)
    a += arrow(-167, -13, -167, 11, EDGE, 6)
    a += path('M71 64Q40 -1 14 -29', stroke=ink, w=22)
    a += use('paw', 13, -32, .66, -28) + use('paw', 182, 64, .69, 8)
    return a


def revert():
    a = cat(-124, 4, .61, -4, 'curious')
    for x, added in [(-3, True), (155, False)]:
        card = rect(-49, -55, 98, 118, base, ink, 5)
        card += rect(-38, -43, 76, 69, '#aff4d8' if added else hilite, ink, 4)
        card += path('M-19 -8H19'+('M0 -27V11' if added else ''), stroke=ink, w=8)
        card += path('M-23 44H23', stroke=ink, w=4) + circle(0, 44, 10, MAIN, ink, 3)
        a += group(card, x, 6, 1, -5 if added else 6)
    a += arrow(51, 5, 103, 5, ink, 6, 20)
    a += use('paw', -53, 49, .59, -12)
    a += sparkle(193, -38, 24, GOLD) + sparkle(206, -59, 12, base)
    return a


def deliver():
    a = cat(119, 6, .64, 7, 'wink')
    a += rect(-191, -35, 172, 118, '#fff0ca', ink, 5)
    a += rect(-200, -49, 190, 35, base, ink, 5)
    a += rect(-131, -47, 32, 130, hot, ink, 4)
    a += path('M-117 -48C-194 -52 -155 -88 -117 -48C-76 -88 -41 -54 -117 -48Z', hot, ink, 4)
    a += label('', -26, 23, w=124, h=59, angle=-14)
    a += path('M-113 -47Q-105 32 -66 33', stroke=ink, w=5)
    a += sparkle(-16, 20, 23, base, 6)
    a += use('paw', 36, 43, .63, -23) + use('paw', 162, 64, .63, 9)
    a += sparkle(-187, 31, 23, GOLD)
    return a


def panel(i, done):
    purpose, command = CHOICES[i]
    frame = 'M-232 -128H249L233 128H-248Z'
    a = rect(-260, -85, 520, 168, 'url(#white)', extra='opacity=".68"')
    if i in (0, 4, 5):
        a += rayburst(20, 4, 238, 123, 17, base, seed=52+i)
    if i in (1, 3):
        a += speed(0, 2, 176, 370, 43, width=1.1, seed=63+i)
    a += (restore, unstage, stash, reset, revert, deliver)[i]()
    a += rect(-260, -141, 520, 67, WHITE, ink, 4)
    a += txt(6, -89, purpose, 30, 1, maxw=458)
    if done:
        strip = rect(-260, 72, 520, 71, NAVY)
        strip += code(-7, 112, command, 34, base)
        a += part('answer-'+str(i), strip, 55*i)
    else:
        a += rect(-260, 72, 520, 71, light, ink, 4)
        a += rect(-260, 74, 520, 63, 'url(#screen)', extra='opacity=".42"')
        a += rayburst(-7, 100, 49, 28, 12, base, seed=34)
        a += txt(-7, 116, '?', 45, 1)
    return boxdraw(frame, a, 'purpose-'+str(i), hot if i in (0, 4) else light)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1206, 62, f'{step}/{STEPS}')
    for i in range(6):
        o += group(panel(i, step == 2), [285, 795, 1305][i%3], 285+(i//3)*287)
    return o + takeaway(CAPTIONS[step-1], 1340, 35, .8, step == 1, 340)
