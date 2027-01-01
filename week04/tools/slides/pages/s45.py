from art import *
from graph import Branch, Commit, Head, graph
from lab import OK, Terminal, lab_header, panel
from lab3 import BAD_ID, READER, REVERT_ID, editor_result, fault, handwriting, postcode
from sources import output

TITLE = 'การนำการเปลี่ยนแปลงที่ยกเลิกแล้วกลับมาใช้'
QUESTION = 'เหตุใดจึงไม่ใช้ git reset เพื่อลบ commit 14 และ 17 ออก'
ANSWER = 'ทั้งสอง commit ถูก push แล้ว และ history แสดงเหตุผลของการเปลี่ยนแปลงแต่ละครั้ง'
HINT_ABOUT = 'ฝึกวิเคราะห์ผลของ `git revert` เมื่อใช้กับ commit ที่เป็นการยกเลิกอยู่แล้ว และปรับปรุงเกณฑ์ให้เหมาะสม'
HINT_STEPS = [
    'commit 14 เพิ่มเงื่อนไข `X >= 14` และ commit 17 นำเงื่อนไขเดียวกันออก ให้คาดการณ์ผลของการยกเลิก commit 17',
    'commit 19 มีชื่อขึ้นต้นด้วย Reapply และนำเงื่อนไข `X >= 14` กลับมา ผลการอ่านจึงผิดเช่นเดียวกับ commit 14',
    'เมื่อปรับเกณฑ์จาก 14 เป็น 2 โปรแกรมตัดเฉพาะพิกเซลที่จางมาก ผลการอ่านจึงถูกต้อง และจำนวนที่ผิดลดเหลือ 5 ตัว',
]
GUIDE = ['8ก', '8ข', '8ค–8จ']
STEPS = len(GUIDE)
CAPTIONS = ['การใช้ git revert กับ commit ที่เป็น Revert ให้ผลอย่างไร',
            'การเปลี่ยนแปลงของ commit 14 กลับมาในรูปของ commit ใหม่',
            'ทดสอบก่อน commit จำนวนที่อ่านผิดลดจาก 6 เหลือ 5']
POSITIONS = (197, 355, 513, 671, 866, 1116, 1383)
ORIGINAL = output('lab3 4จ', 'git show '+BAD_ID)[-2]
REVISED = output('lab3 8ค', "cat > clean.py <<'EOF'")[1]


def change(n):
    # The two opposite patches use the same + and - strips as page 17.
    x = POSITIONS[n-14]
    condition = (REVISED if n == 20 else ORIGINAL).split('(')[1].split(')')[0]
    fg, bg = (HEAD, light) if n == 17 else (MAIN, '#c5f5de')
    outline = 'M-105 -25H-20L0 -32L16 -25H113L104 25H-114Z'
    a = group(path(outline, ink), 3, 3) + path(outline, bg, ink, 4)
    if n == 20:
        a += code(0, 10, condition, 30)
    else:
        a += circle(-76, 0, 18, fg)
        symbol = 'M-86 0h20' + ('M-76 -10v20' if n != 17 else '')
        a += path(symbol, stroke=WHITE, w=4.5)
        a += code(22, 10, condition, 29)
    return part('patch-'+str(n), group(a, x, 407), 170, 'pop')


def history(step):
    commits = [Commit(f'{n}@lab', x, 300, 33, 22)
               for n, x in enumerate(POSITIONS[:4+step], 14)]
    tip = commits[-1]
    a = path('M42 173H502L60 239ZM1200 448L1568 368V448Z',
             'url(#aqua)', extra='opacity=".2"')
    a += fault(commits[0])
    a += graph('reapply', commits, [Branch('main', tip.name, tip.x, 219, 135, 47, 28)],
               Head('main', 630, 219, 130, 53, 32))
    a += change(14) + change(17)
    if step == 1:
        a += cover_panel(slant(1007, 250, 218, 178, 11), 1116, 339, .59)
    else:
        a += change(19)
    if step == 3:
        a += change(20)
    return panel(41, 1558, a, 'patches', WHITE, bottom=447, skew=15)


def console(step):
    t = Terminal(3, 92, 922, 34, 29)
    if step < 3:
        a = t.run(556, '8ก', 'git revert '+REVERT_ID, mark=REVERT_ID)
        if step == 1:
            goal = path(slant(108, 585, 772, 71, 13), base)
            goal += txt(494, 633, 'ต้องการปรับแนวคิดของ commit 14 ให้เหมาะสม', 34)
            a += part('goal', goal)
        else:
            a += editor_result('reapply', '8ข', 134, 637, 32)
    else:
        a = t.run(506, '8ค', READER, (0, 1), colors=(OK, OK), fs=32, size=28, gap=34, leading=34)
        a += t.run(612, '8ง', 'git add clean.py', fs=32)
        a += t.run(648, '8ง', 'git commit -m "Drop only very light ink"', fs=32)
        a += t.run(684, '8จ', 'git push', fs=32)
    return panel(41, 1062, a, 'reapply-shell', top=470, bottom=705, skew=12)


def result(step):
    a = rayburst(1320, 606, 292, 170, 16, base, seed=15)
    a += speed(1320, 606, 155, 419, 35)
    a += cat(1420, 602, .76, 4, ('inspect', 'worry', 'wink')[step-1], key='test')
    if step == 3:
        a += sparkle(1317, 519, 17, hot, -7)
    a += rect(1113, 488, 186, 223, base, ink, 5, 5)
    a += part('address', postcode(1206, 540, (None, '4ง', '8ค')[step-1], 45))
    a += part('sample', handwriting(1206, 619, (0, 14, 2)[step-1], 15))
    a += use('paw', 1301, 651, .71, 36)
    return panel(1077, 1545, a, 'test-card', hot, top=470, bottom=705, skew=12)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 3, GUIDE, step, 44)
    return o + history(step) + console(step) + result(step) + takeaway(
        CAPTIONS[step-1], 1360, 36, .87, step == 1, 225)
