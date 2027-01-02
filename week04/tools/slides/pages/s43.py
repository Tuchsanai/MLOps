from art import *
from graph import Branch, Commit, Head, arrow, graph, tag
from lab import OK, WARN, Terminal, check, cross, lab_header, panel
from lab3 import BAD_ID, READER, TAIL, editor_result, fault
from people import person
from sources import output

TITLE = 'การเปรียบเทียบผลของ git reset และ git revert'
QUESTION = 'origin/main หมายถึงสิ่งใด'
ANSWER = 'ตำแหน่งของ main บน GitHub ตามที่เครื่องของเราทราบล่าสุด'
HINT_ABOUT = 'เปรียบเทียบผลของสองคำสั่งต่อปัญหาเดียวกัน โดยพิจารณาความครบถ้วนของงานจากผู้ร่วมงาน'
HINT_STEPS = [
    'ผลการอ่านถูกต้อง แต่ข้อมูลสองพื้นที่ในไฟล์สูญหาย และ `main` อยู่ที่ commit 13 ขณะที่ `origin/main` อยู่ที่ commit 16',
    'ข้อความ `rejected` แสดงว่า push ไม่สำเร็จ การ reset ไปยัง `origin/main` ทำให้ history กลับมาตรงกับ GitHub',
    'ผลการอ่านถูกต้องเช่นเดียวกัน แต่ข้อมูลทั้งสองพื้นที่ยังอยู่ เนื่องจาก commit 17 ยกเลิกเฉพาะผลของ commit 14',
    'ส่วนบนคือคำสั่งของมิน ส่วนล่างคือคำสั่งของก้อง `Fast-forward` หมายถึงการรับ commit ต่อจาก history เดิมโดยตรง',
]
GUIDE = ['5ก', '5ข–5ค', '6ค–6จ', '6ฉ–6ช']
STEPS = len(GUIDE)
CAPTIONS = ['หากใช้ git push ต่อ จะเกิดผลอย่างไร',
            'GitHub ปฏิเสธ จึงกลับไปให้ตรงกับ origin/main ก่อน',
            'git revert ยกเลิกเฉพาะ commit 14 งานของทุกคนยังอยู่ครบ',
            'ก้องรับการแก้ไขด้วย git pull ตามปกติ']
NODES = [Commit(f'{n}@lab', 1035+(n-13)*104, 531, 31, 21) for n in range(13, 18)]


def console(step):
    t = Terminal(3, 89, 824, 34, 31)
    if step in (1, 3):
        if step == 1:
            a = t.run(236, '5ก', 'git reset --hard HEAD~3', (0,), mark='HEAD~3',
                      gap=52, size=28, key='change')
            a += cover_panel(slant(86, 586, 784, 85, 13), 478, 629, .28)
        else:
            a = t.run(236, '6ค', 'git revert '+BAD_ID, mark=BAD_ID, key='change')
            a += editor_result('inverse', '6ง', 131, 288, 28)
        section = '5ก' if step == 1 else '6จ'
        a += t.run(350, section, READER, (0,), gap=53, colors=(OK,), key='reader')
        a += t.run(467, section, TAIL, (0, 1), gap=49, leading=42,
                   colors=(WARN, WARN) if step == 1 else (OK, OK))
    elif step == 2:
        wide = Terminal(3, 80, 835, 35, 26, indent=0)
        a = wide.run(269, '5ข', 'git push', (1,), gap=71, colors=(WARN,), key='push')
        a += part('break', path('M95 422H875', stroke=base, w=3, extra='stroke-dasharray="8 11" opacity=".5"'))
        a += t.run(523, '5ค', 'git reset --hard origin/main', (0,), gap=72,
                   colors=(OK,), mark='origin/main')
    else:
        a = t.run(236, '6ฉ', 'git push', (-1,), colors=(OK,), gap=59, key='push')
        a += part('break', path('M95 354H875', stroke=base, w=3, extra='stroke-dasharray="8 11" opacity=".5"'))
        a += t.run(432, '6ช', 'git pull', (8,), gap=57, colors=(OK,))
        a += t.run(557, '6ช', READER, (0,), gap=58, colors=(OK,), key='kong-reader')
        for name, y in [('มิน', 222), ('ก้อง', 418)]:
            a += path(slant(718, y-29, 144, 56, 11), light)
            a += txt(790, y+11, name, 31, 1)
    return panel(41, 939, a, 'comparison')


def remote(target):
    # Route through the gap between the two hashes, then up to the rim.
    x, y = target.x, target.y
    ref = Branch('origin/main', target.name, x-132, y+119, 204, 49, 27)
    a = tag(ref, False)
    a += path(f'M{x-52} {ref.y-ref.h/2-1.5}V{y+39}', stroke=MAIN, w=4.6)
    a += arrow(x-52, y+39, x-.8*target.r, y+.6*target.r, MAIN)
    return part('remote', group(a, extra=f'data-branch="origin/main" data-target="{target.name}"'))


def history(step):
    nodes = NODES[:4 if step < 3 else 5]
    local = nodes[0] if step == 1 else nodes[-1]
    tracked = NODES[4 if step == 4 else 3]
    a = path('M920 376H1195L910 452ZM1310 704L1544 600V704Z',
             'url(#aqua)', extra='opacity=".19"')
    a += fault(nodes[1])
    head = Head('main', 1191, 441, 118, 55, 32)
    a += graph('shared', nodes, [Branch('main', local.name, local.x, 441, 116, 48, 27)], head)
    return a + remote(tracked)


def evidence(step):
    a = rect(920, 153, 660, 225, light)
    a += rect(920, 153, 660, 225, 'url(#white)')
    a += rayburst(1080, 306, 198, 146, 17, base, seed=91)
    if step < 4:
        a += cat(1071, 302, .68, -4, ('worry', 'shock', 'wink')[step-1], key='review')
    else:
        a += part('recipient', person('kong', 'thumbs_up', 1116, 278, .79, -4))
    a += rect(1185, 205, 350, 191, base, ink, 5, 5)
    a += code(1365, 248, 'postcodes.txt', 30)
    a += path('M1212 261H1517', stroke=ink, w=3)
    for i, row in enumerate(output('lab3 6จ', TAIL)):
        y = 304+48*i
        shade = light if step == 1 else '#c5f5de'
        badge = cross if step == 1 else check
        a += part('kept-'+str(i), path(slant(1191, y-31, 338, 40, 7), shade)
                  + badge(1218, y-10, 16), 140+60*i)
        a += code(1240, y, row, 26, anchor='start')
    a = clip('portraits', 'M920 165H1570V378H920Z', a)
    a += path('M932 378H1562', stroke=ink, w=5)
    if step < 4:
        a += use('paw', 1008, 377, .65, -12) + use('paw', 1138, 377, .65, 14)
    if step >= 3:
        a += sparkle(1168 if step == 3 else 1004, 225, 18, hot, 5)
    return a


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 3, GUIDE, step, 39)
    b = panel(937, 1558, history(step)+evidence(step), 'effect', WHITE)
    return o + console(step) + b + takeaway(CAPTIONS[step-1], 1370, 36, .73, step == 1, 175)
