from art import (EDGE, HEAD, NAVY, SIDE, WHITE, band, base, boxdraw, cat, circle,
                 clip, code, group, header, hot, ink, light, part, path, rayburst,
                 slant, speed, takeaway, txt, use)
from graph import Branch, Commit, Head, badge, connect, graph, tag
from sources import output
from zones import GOLD, moving

TITLE = 'หาก commit ผิด branch ควรแก้ไขอย่างไร?'
QUESTION = 'หากสลับลำดับของสองคำสั่งนี้ จะเกิดผลอย่างไร'
ANSWER = 'ไม่มี branch ใดชี้ commit D ต้องค้นหารหัสด้วย git reflog ก่อน แล้วจึงสร้าง branch ที่รหัสนั้น'
HINT_ABOUT = 'ศึกษาการย้าย commit ที่สร้างผิด branch โดยใช้ `git branch` ร่วมกับ `git reset --hard`'
HINT_STEPS = [
    'commit D ควรอยู่ใน branch อื่น `git branch` สร้าง branch ที่ตำแหน่งปัจจุบันโดยไม่ย้าย HEAD ขณะนี้ `main` และ `area-map` จึงชี้ D พร้อมกัน',
    'เฉพาะ `main` ที่ย้ายกลับไปยัง commit 6 ส่วน D ยังมี `area-map` อ้างอิง จึงไม่สูญหาย',
]
CAPTIONS = [
    'git branch area-map สร้าง branch ให้ชี้ commit D ไว้ก่อน',
    'git reset --hard HEAD~1 ถอย main กลับ ส่วน D ยังอยู่ใน area-map',
]
STEPS = 2


def action(number, x, y, w, h, command, tail):
    item = path(tail, ink) + band(x, y, w, h, command, 31)
    item += circle(x-12, y+h/2, 24, GOLD, ink, 4)
    item += code(x-12, y+h/2+10, str(number), 30)
    return part(f'action-{number}', item)


def render(step):
    a = header(TITLE, int(__name__[-2:]), 1213, 59, f'{step}/{STEPS}')
    frame = slant(40, 166, 1517, 533, 27)
    cut = 'M26 151H448L276 362H26Z'
    b = path(cut, hot)
    portrait = rayburst(208, 292, 276, 224, 17, base) + speed(208, 292, 129, 552, 46)
    portrait += cat(191, 291, .70, -7, 'focus' if step == 1 else 'wink', key='keeper')
    b += clip('move-cat', cut, portrait)
    b += path('M27 362H276L448 151', stroke=ink, w=6)
    b += use('paw', 252, 361, .62, -12)
    b += path('M1250 155H1568V315ZM24 536L493 706H24Z', 'url(#aqua)',
              extra='opacity=".22"')

    b += path(slant(1147, 201, 360, 118, 14), light, ink, 4)
    b += txt(1327, 249, 'เริ่มต้น', 30, 1, NAVY)
    b += txt(1327, 294, 'main ชี้ commit D', 34, 1)

    nodes = [Commit(name, x, 446, 49, 28) for name, x in
             (('5', 193), ('6', 605), ('D@6', 929))]
    b += graph('move', nodes, [])
    main = output('move commit', 'git log --oneline -2 main')
    latest = output('move commit', 'git log --oneline -2 area-map')[0]
    for node, line in zip(nodes, (main[1], main[0], latest)):
        b += txt(node.x, 593, line.split(' ', 1)[1], 31, 1, NAVY)

    # The red pointer, main and its orange pointer slide as one unit.
    target = nodes[1] if step == 2 else nodes[2]
    branch = Branch('main', target.name, 0, 0, 166, 63, 36)
    head = Head('main', -195, 0, 149, 65, 37)
    refs = badge(head) + connect(head, branch, HEAD, pointing_at_active=True)
    refs += tag(branch, True) + connect(branch, Commit(target.name, 0, 128, target.r),
                                       EDGE, active=True)
    attrs = f'data-head="main" data-branch="main" data-target="{target.name}"'
    b += moving('main', group(refs, extra=attrs), target.x, 318, 80)

    area = Branch('area-map', 'D@6', 1346, 446, 236, 68, 36)
    label = tag(area, False) + connect(area, nodes[-1], SIDE)
    b += group(label, extra='data-branch="area-map" data-target="D@6"')
    b += action(1, 1106, 540, 412, 84, 'git branch area-map',
                'M1315 552L1346 490L1360 552Z')
    if step == 2:
        b += action(2, 568, 188, 534, 73, 'git reset --hard HEAD~1',
                    'M594 247L605 271L640 247Z')
    a += boxdraw(frame, b, 'move-frame', WHITE)
    return a + takeaway(CAPTIONS[step-1], 1410, 34, .77)
