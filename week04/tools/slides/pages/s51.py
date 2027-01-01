from art import *
from areas import paper, tray
from graph import arrow
from lab import check, cross
from lab4 import STABLE
from people import person
from release import GOLD, label

TITLE = 'แบบฝึก: เลือกคำสั่งให้เหมาะกับสถานการณ์'
QUESTION = 'ข้อ 2 หาก password.txt ถูก commit และ push ไปแล้ว การใช้ git revert เพียงพอหรือไม่'
ANSWER = 'ไม่เพียงพอ รหัสผ่านยังอยู่ใน history จึงต้องเปลี่ยนรหัสผ่านทันที'
HINT_ABOUT = 'ทบทวนการเลือกคำสั่งจากห้าสถานการณ์ โดยพิจารณาสถานะของการเปลี่ยนแปลงเป็นหลัก'
HINT_STEPS = [
    'พิจารณาข้อความที่ระบุสถานะ เช่น ยังไม่ได้ stage ยังไม่ได้ push หรือ push แล้ว ซึ่งเป็นเกณฑ์ในการเลือกคำสั่ง',
    'ข้อ 1 สถานะคือยังไม่ได้ stage เนื้อหาเดิมจึงยังอยู่ใน Staging Area และใช้เป็นต้นทางในการคืนไฟล์ได้',
    'ข้อ 2 สถานะคือ stage แล้ว หากเป็นไฟล์ใหม่ที่ไม่ต้องการบันทึก ควรเพิ่มชื่อใน `.gitignore` เพื่อป้องกันการ stage ซ้ำ',
    'ข้อ 3 สถานะคือยังไม่ได้ push หลัง `git reset --soft` ต้องใช้ `git commit` อีกครั้งเพื่อสร้าง commit เดียวแทนสี่รายการ',
    'ข้อ 4 สถานะคือ push แล้ว เครื่องหมาย `+` และ `-` แสดงว่า commit ใหม่หักล้างผลของ commit เดิมโดยรักษา history',
    'ข้อ 5 สถานะคือมีงานค้าง หลังจัดเก็บด้วย `git stash` จึงสร้าง branch จาก `v1.0` ตามแนวทางของ LAB 4',
]
CAPTIONS = ['แต่ละสถานการณ์ควรเริ่มด้วยคำสั่งใด',
            'ยังไม่ได้ stage จึงคืนไฟล์จาก Staging Area',
            'นำออกจาก Staging Area โดยไฟล์ยังอยู่',
            'ยังไม่ได้ push จึงรวมเป็น commit เดียวได้',
            'push แล้ว จึงเพิ่ม commit ที่ทำตรงข้าม',
            'พักงานก่อน แล้วสร้าง branch จาก v1.0']
STEPS = len(CAPTIONS)
CASES = [
    ('แก้ไข reader.py แล้วใช้งานไม่ได้ และยังไม่ได้ stage', 'git restore reader.py'),
    ('password.txt อยู่ใน Staging Area', 'git restore --staged password.txt'),
    ('มี 4 commit ชื่อ test\nที่ยังไม่ได้ push', 'git reset --soft HEAD~4'),
    ('commit ที่ผิดพลาด\nถูก push แล้ว', 'git revert'),
    ('มีงานค้าง แต่ต้องแก้ไข v1.0', 'git stash'),
]


def reader(done):
    a = person('min', 'smile' if done else 'shock', -230, 0, .62, 6, key='reader-min')
    a += use('laptop', -146, 75, .47, -5)
    a += cat(134, 14, .50, 5, 'wink' if done else 'worry', key='reader-cat')
    file = paper(-68, -56, 136, 116, 29, stroke=5)
    file += path('M-47 -32H7M-47 -17H22', stroke=ink, w=5)
    file += part('reader-result', (check if done else cross)(-1, 20, 28))
    a += group(file, -14, 0, .92, -6)
    a += use('paw', 55, 35, .68, -22) + use('paw', 210, 64, .66, 16)
    if done:
        a += part('restored', sparkle(-108, -28, 25, GOLD, 8) + sparkle(252, -15, 30, base))
    else:
        a += exclaim(-111, -19, .53, 14, base)
        a += path('M241 -14l33 -15M247 4l25 2M239 23l34 18', stroke=ink, w=6)
    return a


def password(done):
    a = cat(-199, 13, .52, -7, 'teach' if done else 'curious', key='staging-cat')
    a += person('kong', 'smile' if done else 'shock', 235, 9, .65, -6, key='staging-kong')
    file = paper(-60, -45, 120, 100, 22, stroke=5)
    file += path('M-14 -4v-10a14 14 0 0 1 28 0v10', stroke=ink, w=7)
    file += rect(-25, -7, 50, 35, GOLD, ink, 4, 5) + circle(0, 8, 5, ink)
    file += use('paw', -65, -8, .66, -28)
    x, y, angle = (-70, -19, -6) if done else (17, 8, 4)
    file = part('secret', group(file, x, y, .86, extra=f'data-x="{x}" data-y="{y}" data-angle="{angle}"',
                                rot=angle), 0, 'move')
    a += path(f'M-162 54Q-144 25 {x-50} {y}', stroke=ink, w=30)
    a += tray(32, 49, .81, file) + use('paw', -264, 66, .66, 12)
    if done:
        a += part('out', path('M91 13v-58M77 -31l14 -14l14 14', stroke=ink, w=6)
                  + sparkle(146, -37, 18, GOLD), 125)
    else:
        a += exclaim(136, -18, .49, 12, hot)
    return a


def tests(done):
    a = ''
    for i in range(4):
        x = -170 + i*107
        card = rect(-39, -38, 78, 82, base, ink, 4)
        card += rect(-33, -30, 66, 41, light, ink, 3)
        card += code(0, -2, 'test', 25)
        card += path('M-22 27H22', stroke=ink, w=4) + circle(0, 27, 10, MAIN, ink, 3)
        if i:
            a += arrow(x-68, 27, x-39, 27, MAIN, 4, 14)
        a += group(card, x, 0)
    if done:
        a += part('combine', path('M-206 -42v-8H188v8', stroke=NAVY, w=4)
                  + check(211, -20, 14))
    return a


def pushed(done):
    pose = 'smile' if done else 'shock'
    a = person('min', pose, -162, 6, .53, 6, key='pushed-min')
    a += person('kong', pose, 158, 8, .52, -7, key='pushed-kong')
    for i in range(2 if done else 1):
        card = rect(-38, -47, 76, 97, base, ink, 4)
        card += rect(-30, -38, 60, 53, '#baf5df' if i else hilite, ink, 3)
        card += path('M-15 -11H15' + ('' if i else 'M0 -26V4'), stroke=ink, w=7)
        card += path('M-18 31H18', stroke=ink, w=4) + circle(0, 31, 9, MAIN, ink, 3)
        if i:
            a += part('opposite', arrow(-28, 0, 26, 0, MAIN, 5) + group(card, 62, 0, .91, 5), 70)
        else:
            a += group(card, -64, 0, .91, -5)
    return a if done else a + exclaim(48, 3, .66, 12, hot)


def unfinished(done):
    a = cat(-145, 11, .44, -4, 'wink' if done else 'curious', key='busy')
    note = paper(-44, -48, 88, 103, 24)
    note += path('M-29 -24H6M-29 -9H19', stroke=ink, w=4)
    note += rect(-35, 0, 70, 26, hilite)
    note += path('M-28 13h14M-21 6v14M-5 13H24', stroke=ink, w=4)
    note += use('paw', -43, -18, .53, -20)
    y = 19 if done else 0
    a += path(f'M-99 39Q-92 9 -60 {y-19}', stroke=ink, w=22)
    a += part('edit', group(note, -20, y, 1, 8, f'data-x="-20" data-y="{y}"'), 40, 'move')
    if done:
        lip = rect(-96, 28, 156, 42, hot, ink, 5) + rect(-48, 39, 61, 9, ink, r=5)
        a += part('put-away', lip, 160)
    return a + label(STABLE, 142, 1, w=140, h=60, fs=31, angle=-7)


def situation(i, done):
    # Two wide strips accommodate the file names. Each answer has its own cover.
    wide = i < 2
    half = 366 if wide else 239
    outline = f'M{-half+8} 0H{half+8}l-16 260H{-half-8}Z'
    question, answer = CASES[i]
    top = 56 if wide else 79
    a = rect(-400, 0, 800, 260, 'url(#white)', extra='opacity=".71"')
    if i in (0, 3, 4):
        a += rayburst(12, 137, half*1.11, 138, 18, base, seed=20+i)
    if i in (0, 1):
        a += speed(0, 123, 223, 458, 48, width=1.34)
    scene = (reader, password, tests, pushed, unfinished)[i](done)
    a += group(scene, 0, (top+198)//2)
    a += rect(-400, -8, 800, top+8, WHITE, ink, 4)
    a += path(f'M{-half-20} -5h89l-12 {top+5}h-77Z', ink)
    a += code(-half+34, top/2+12, str(i+1), 35, base)
    lines = question.splitlines()
    fs = [28, 32, 28, 28, 29][i]
    for j, line in enumerate(lines):
        a += txt(32, top/2 + fs*.36 + (j-(len(lines)-1)*.5)*32, line, fs, 1, maxw=half*2-84)
    if done:
        strip = rect(-400, 198, 800, 75, NAVY, ink, 4)
        strip += code(-7, 240, answer, 30 if i == 2 else 33, base, maxw=half*2-24)
        a += part('answer-'+str(i+1), strip, 40, 'reveal')
    else:
        a += rect(-400, 198, 800, 75, light, ink, 4)
        a += rect(-400, 200, 800, 72, 'url(#screen)', extra='opacity=".39"')
        a += rayburst(-7, 228, 66, 29, 13, base, seed=34)
        a += txt(-7, 245, '?', 47, 1)
    return boxdraw(outline, a, 'case-'+str(i), hot if i in (0, 3) else light)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1175, 60, f'{step}/{STEPS}')
    for i, x in enumerate([418, 1181, 285, 797, 1309]):
        o += group(situation(i, i+1 < step), x, 157 if i < 2 else 443)
    return o + takeaway(CAPTIONS[step-1], 1300, 36, .8, step == 1, 235)
