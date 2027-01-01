from art import *
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, lab_header, panel, sheet

TITLE = 'การแยก commit ที่มีหลายเรื่อง'
QUESTION = 'เหตุใดจึงไม่ใช้ --soft ในขั้นนี้'
ANSWER = '--soft คงทั้งสองไฟล์ไว้ใน Staging Area จึงต้องนำออกก่อนจึงจะแยกได้'
HINT_ABOUT = 'ฝึกแยก commit ที่มีการเปลี่ยนแปลงสองเรื่อง ให้เป็นสอง commit ที่มีขอบเขตชัดเจน'
HINT_STEPS = [
    '`git show --stat` แสดงว่า commit U เปลี่ยนแปลงสองไฟล์ คือข้อมูลพื้นที่และ code ตรวจสอบ แต่ชื่อ `Update` ไม่ระบุสาระของการเปลี่ยนแปลง',
    '`git reset` ที่ไม่ระบุตัวเลือกนำการเปลี่ยนแปลงออกจาก Staging Area อักษร `M` แสดงว่าการแก้ไขทั้งสองไฟล์ยังอยู่ใน Working Directory',
    'ดำเนินการสองรอบ แต่ละรอบใช้ `git add` กับไฟล์เดียวแล้วสร้าง commit จึงได้ commit 12 และ 13 แทน commit U',
]
GUIDE = ['3ก', '3ข', '3ค']
STEPS = len(GUIDE)
CAPTIONS = ['จะแยกเป็นสอง commit ได้อย่างไร',
            'Staging Area ว่าง จึงเลือก git add ใหม่ทีละไฟล์ได้',
            'หนึ่ง commit ต่อหนึ่งเรื่อง ทำให้ตรวจสอบและยกเลิกแยกกันได้']


def console(step):
    t = Terminal(2, 793, 717, 33, 30)
    if step == 1:
        a = t.run(265, '3ก', 'git commit -m "Update"')
        a += t.run(390, '3ก', 'git show --stat --oneline HEAD', range(4),
                   colors=(base, WARN, WARN, base), gap=71, leading=55)
    elif step == 2:
        a = t.run(317, '3ข', 'git reset HEAD~1', (0, 1, 2), fs=38, size=32,
                  gap=91, leading=64, colors=(base, WARN, WARN))
    else:
        a = t.run(245, '3ค', 'git add postcodes.txt')
        a += t.run(307, '3ค', 'git commit -m "Add Bang Na"', (0,), colors=(OK,), fs=31)
        a += path('M806 433H1485', stroke=base, w=2.5, extra='stroke-dasharray="6 11" opacity=".55"')
        a += t.run(508, '3ค', 'git add check.py')
        a += t.run(570, '3ค', 'git commit -m "Count areas in check"', (0,), colors=(OK,), fs=30)
    return panel(731, 1558, a, 'split-shell')


def desktop(step):
    a = rect(10, 155, 766, 350, light)
    a += rect(10, 155, 766, 350, 'url(#white)')
    a += rayburst(218, 362, 251, 220, 16, base, seed=61)
    a += cat(219, 319, .84, -6, ['curious', 'focus', 'teach'][step-1], key='split')
    a += rect(22, 412, 730, 312, WHITE, ink, 5)
    a += use('paw', 125, 411, .89, -9) + use('paw', 311, 409, .83, 16)
    if step == 1:
        # A single backing card holds both changes.
        a += rect(363, 205, 324, 184, NAVY, ink, 5)
        a += cover_panel(slant(100, 441, 174, 84), 187, 483, .345)
    elif step == 2:
        a += txt(519, 392, 'Working Directory', 30, 1)
        a += path('M138 571L191 464H575L622 571Z', light, ink, 6)
        a += path('M138 571H327L344 589H410L431 571H622V659H138Z', hot, ink, 6)
        a += txt(380, 637, 'Staging Area', 35, 1)
    else:
        a += sparkle(360, 232, 25, hot, -7)
    a += sheet(525, [263, 234, 252][step-1], 'postcodes.txt', 292, 29, base,
               -4 if step == 3 else 0, 'areas')
    a += sheet(525, [344, 313, 356][step-1], 'check.py', 292, 30, '#ffe3a2',
               4 if step == 3 else 0, 'check')
    return a


def history(step):
    nodes = [Commit('11@lab', 127, 569, 32, 21)]
    if step == 1:
        nodes.append(Commit('U', 572, 569, 32, 21))
        labels = code(572, 670, 'Update', 29)
    else:
        nodes += [Commit('12@lab', 287, 569, 32, 21), Commit('13@lab', 572, 569, 32, 21)]
        labels = txt(276, 672, 'Add Bang Na', 26)
        labels += txt(542, 672, 'Count areas in check', 26)
    return graph('split', nodes, [Branch('main', nodes[-1].name, 572, 487, 142, 51, 30)],
                 Head('main', 369, 487, 132, 57, 33)) + labels


def render(step):
    a = desktop(step)
    if step != 2:
        a += history(step)
    o = lab_header(TITLE, int(__name__[-2:]), 2, GUIDE, step, 61)
    return o + panel(41, 730, a, 'split', WHITE) + console(step) + takeaway(
        CAPTIONS[step-1], 1360, 36, .24, step == 1)
