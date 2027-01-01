from art import *
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, check, lab_header, panel
from sources import output

TITLE = 'การเลือก version ที่ใช้คืนไฟล์'
QUESTION = 'HEAD~3 หมายถึง commit ใด'
ANSWER = 'นับย้อนจาก commit 9 ไปสาม commit คือ commit 6 ซึ่งเป็นงานล่าสุดของก้อง'
HINT_ABOUT = 'ฝึกกำหนดต้นทางของการคืนไฟล์ ระหว่าง Staging Area กับ commit ที่ระบุ'
HINT_STEPS = [
    'ไฟล์เดียวกันปรากฏในสองกลุ่มสถานะ เนื่องจาก `99999 Test` เพิ่มหลังใช้ `git add` จึงยังไม่อยู่ใน Staging Area',
    '`10400 Phaya Thai` ยังคงอยู่แม้ยังไม่ได้ commit ผลนี้ยืนยันว่าต้นทางของการคืนไฟล์คือ Staging Area',
    'commit 6 ที่มีวงสีชมพูคือต้นทางที่ `HEAD~3` อ้างอิง เนื้อหาของไฟล์เปลี่ยน แต่ HEAD และ `main` ยังอยู่ที่ commit 9',
    'ข้อความ `working tree clean` แสดงว่าไฟล์ตรงกับ commit ล่าสุด จึงทดสอบโปรแกรมซ้ำเพื่อยืนยันผล',
]
GUIDE = ['5ก', '5ข', '6ก', '6ค']
STEPS = len(GUIDE)
CAPTIONS = ['หลังใช้ git restore บรรทัดใดจะคงอยู่',
            'git restore คืนไฟล์จาก Staging Area ไม่ใช่จาก commit ล่าสุด',
            '--source เลือก commit ต้นทางได้ โดย history ไม่เปลี่ยน',
            'คืนไฟล์กลับสู่ version ล่าสุดแล้วทดสอบอีกครั้ง']
PHAYA = output('lab1 5ข', 'cat postcodes.txt')[-1]


def console(step):
    t = Terminal(1, 97, 820, 34, 30)
    if step == 1:
        a = t.run(242, '5ก', "echo '10400 Phaya Thai' >> postcodes.txt", fs=31)
        a += t.run(311, '5ก', 'git add postcodes.txt', mark='add')
        a += t.run(380, '5ก', "echo '99999 Test' >> postcodes.txt")
        a += t.run(469, '5ก', 'git status', (1, 3, 5, 8),
                   colors=(base, OK, base, WARN), gap=50, leading=44, size=28)
    elif step in (2, 3):
        section = GUIDE[step-1]
        if step == 2:
            a = t.run(273, section, 'git restore postcodes.txt')
        else:
            a = t.run(273, section, 'git restore --source=HEAD~3 postcodes.txt', fs=30, mark='HEAD~3')
        rows = range(5 if step == 2 else 3)
        a += t.run(373, section, 'cat postcodes.txt', rows, gap=60, leading=49,
                   colors=(base, base, base, base, OK), size=32)
    else:
        a = t.run(273, '6ค', 'git restore postcodes.txt')
        a += t.run(373, '6ค', 'git status', (1,), colors=(OK,))
        a += t.run(534, '6ค', 'python reader.py', (0, 1), leading=48, colors=(OK, base))
    return panel(41, 969, a, 'source-shell')


def files(step):
    # Compare the trailing lines of the index and the file on disk.
    a = rect(941, 407, 657, 312, WHITE, ink, 5)
    a += rect(1018, 235, 313, 126, base, ink, 5)
    a += txt(1174, 282, 'Staging Area', 33, 1)
    a += code(1174, 334, PHAYA, 29, MAIN)
    a += txt(1247, 465, 'Working Directory', 35, 1)
    a += path(slant(1050, 494, 396, 54), '#cff4df')
    a += code(1247, 533, PHAYA, 34, MAIN)
    if step == 1:
        a += path(slant(1050, 564, 396, 54), hilite)
        a += code(1247, 603, '99999 Test', 34)
        a += cover_panel(slant(1073, 625, 345, 58), 1247, 654, .235)
    else:
        a += part('copied-line', check(1247, 612, 40))
    return a


def history(step):
    # Only the source changes. All nodes and both pointers stay put.
    nodes = [Commit(n, x, 563, 36, 23) for n, x in zip(
        ['6', '7@lab', '8@lab', '9@lab'], [1043, 1176, 1309, 1442])]
    a = rect(942, 407, 657, 300, WHITE, ink, 5)
    x = nodes[0 if step == 3 else -1].x
    a += part('source-ring', circle(x, 563, 49, 'none', hot, 7))
    a += graph('from', nodes, [Branch('main', '9@lab', 1442, 464, 138, 49, 30)],
               Head('main', 1204, 464, 147, 58))
    # The cat holds a miniature of the chosen file. Rows align between versions.
    a += rect(1023, 203, 309, 181, base, ink, 5)
    a += code(1177, 249, 'postcodes.txt', 31)
    for i, w in enumerate([224, 191, 161, 217, 195][:3 if step == 3 else 5]):
        a += part('paper-'+str(i), path(f'M1062 {274+22*i}h{w}', stroke=ink if i < 3 else MAIN, w=8))
    return a


def illustration(step):
    a = rect(955, 175, 645, 260, 'url(#white)')
    a += cat(1421, 325, .82, 6, ['inspect', 'check', 'look', 'wink'][step-1], key='choose')
    a += files(step) if step <= 2 else history(step)
    a += use('paw', 1330, 376, .75, -21)
    if step >= 3:
        a += use('paw', 1484, 402, .79, 21)
    return panel(970, 1558, a, 'versions', light)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 1, GUIDE, step, 63)
    return o + console(step) + illustration(step) + takeaway(
        CAPTIONS[step-1], 1360, 36, .82, step == 1)
