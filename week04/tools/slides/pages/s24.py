from art import *
from release import GOLD, label
from sources import output

TITLE = 'หมายเลข version บอกสิ่งใด?'
QUESTION = 'หากเพิ่มความสามารถใหม่ต่อจาก v1.0.1 ควรกำหนดหมายเลขใด'
ANSWER = 'v1.1 เพราะเพิ่มหมายเลข MINOR'
STEPS = 2
CAPTIONS = ['หากแก้ไขเพียงข้อผิดพลาดใน v1.0 ควรกำหนดหมายเลขใด',
            'การแก้ไขข้อผิดพลาดเพิ่มหมายเลขตำแหน่งสุดท้าย จึงเป็น v1.0.1']
OLD, NEW = output('hotfix', 'git tag')
FIELDS = [('MAJOR', 'เปลี่ยนจนใช้ร่วมกับ\nversion เดิมไม่ได้'),
          ('MINOR', 'เพิ่มความสามารถใหม่'),
          ('PATCH', 'แก้ไขข้อผิดพลาด')]


def presenter(done):
    frame = 'M66 177H461L433 697H38Z'
    a = rayburst(246, 370, 308, 264, 17, base, seed=23)
    a += speed(251, 361, 162, 612, 64, width=1.4)
    a += path('M148 559L383 535L411 715H157Z', ink)
    a += cat(247, 344, 1.03, -6, 'wink' if done else 'curious', key='version')
    a += label(OLD, 248, 506, w=322, h=110, fs=72, angle=-5)
    a += use('paw', 130, 459, .93, -17) + use('paw', 370, 445, .93, 19)
    a += sparkle(102, 290, 24, hot, -4) + sparkle(404, 233, 30, base)
    if done:
        answer = rect(31, 593, 431, 114, NAVY)
        answer += path('M213 578L242 605L271 578', stroke=ink, w=19)
        answer += path('M213 578L242 605L271 578', stroke=GOLD, w=9)
        answer += code(239, 669, NEW, 67, base)
        a += part('next-version', answer, 300, 'reveal')
    return boxdraw(frame, a, 'release-change', hot)


def incompatible():
    # The two connectors can no longer fit together.
    a = path('M-192 21Q-151 21 -122 0M192 20Q157 21 117 0', stroke=ink, w=25)
    a += path('M-192 21Q-151 21 -122 0M192 20Q157 21 117 0', stroke=base, w=12)
    a += rect(-75, -27, 48, 15, GOLD, ink, 5, 5) + rect(-75, 12, 48, 15, GOLD, ink, 5, 5)
    a += path('M-68 -48H-95Q-137 -45 -137 0Q-137 45 -95 48H-68Z', base, ink, 6)
    a += rect(-82, -55, 19, 110, hot, ink, 5, 8)
    a += rect(52, -48, 81, 96, TEAL, ink, 6, 14)
    a += rect(30, -54, 49, 108, base, ink, 5, 15)
    a += rect(43, -17, 19, 34, ink, r=7)
    a += circle(0, -64, 32, hot, ink, 5)
    a += path('M-12 -76L12 -52M12 -76L-12 -52', stroke=ink, w=8)
    a += path('M-14 59L-28 82M2 61L6 92M18 56L36 77', stroke=ink, w=6)
    return group(a, 0, 412, 1, -6)


def feature():
    a = rect(-106, -82, 208, 163, ink, ink, 6, 13)
    a += rect(-112, -88, 208, 163, base, ink, 6, 13)
    a += path('M-110 -47H93', stroke=ink, w=5)
    for i in range(3):
        a += circle(-90+i*22, -67, 6, (hot, GOLD, TEAL)[i], ink, 2)
    a += rect(-89, -25, 54, 73, light, ink, 5, 3)
    a += path('M-54 -25V-6H-35M-77 9h29M-77 23h19M-12 -16H66M-12 4H36', stroke=ink, w=5)
    a += circle(78, 53, 49, '#83ebc8', ink, 6)
    a += path('M56 53h44M78 31v44', stroke=ink, w=13)
    return group(a, -6, 408, 1, -6) + sparkle(114, 306, 24, GOLD, 6)


def patch():
    a = use('file', 0, 400, 1.38, 7)
    plaster = rect(-105, -33, 210, 66, GOLD, ink, 6, 30)
    plaster += rect(-32, -31, 64, 62, '#fff0ae', ink, 4, 7)
    for x in [-80, -57, 57, 80]:
        plaster += circle(x, -9, 4, ink) + circle(x, 9, 4, ink)
    plaster += path('M-16 -1L-4 12L17 -12', stroke=MAIN, w=9)
    a += group(plaster, -4, 425, 1, -23)
    return a + sparkle(-110, 357, 31, base, 7) + sparkle(111, 317, 34, GOLD) + sparkle(90, 295, 12, base)


def field(i):
    name, meaning = FIELDS[i]
    a = rect(-188, 165, 375, 420, 'url(#white)', extra='opacity=".7"')
    if i == 2:
        a += rayburst(0, 413, 210, 176, 15, base, seed=31)
    a += (incompatible, feature, patch)[i]()
    a += rect(-188, 162, 375, 114, GOLD if i == 2 else WHITE, ink, 5)
    a += code(9, 258, NEW[1+2*i], 92)
    a += rect(-187, 518, 374, 187, WHITE)
    a += rect(-187, 517, 374, 64, hot if i == 2 else NAVY)
    a += code(-4, 564, name, 42, ink if i == 2 else base)
    rows = meaning.splitlines()
    for j, row in enumerate(rows):
        a += txt(-9, 648-(len(rows)-1)*19+j*39, row, 28, maxw=308)
    return a


def render(step):
    o = header(TITLE, int(__name__[-2:]), 995, 66, f'{step}/{STEPS}')
    o += presenter(step == 2)
    frame = 'M-153 177H178L150 697H-181Z'
    for i, x in enumerate([659, 1018, 1377]):
        if step == 1:
            panel = cover_panel(frame, 0, 431, .95)
        else:
            panel = part('field-'+str(i), boxdraw(frame, field(i), 'field'+str(i), hot if i == 2 else light),
                         85*i, 'reveal')
        o += group(panel, x)
    return o + takeaway(CAPTIONS[step-1], 1310, 36, .73, step == 1, 310)
