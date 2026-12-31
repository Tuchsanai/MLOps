from art import *
from graph import Branch, Commit, HISTORY, Head, arrow, graph, line
from release import tag
from sources import output
from story import ADDRESS, CENTRES, RUN, handwriting, main_pointer, mark, reading

TITLE = 'แต่ละคำสั่งทำสิ่งใดกับ commit ชุดนี้?'
QUESTION = 'git reset และ git revert ให้ผลการอ่านถูกต้องเหมือนกัน ควรเลือกใช้คำสั่งใด'
ANSWER = ('ควรใช้ git revert เพราะรักษางานใน commit 9 และใช้ได้แม้ push แล้ว '
          'ส่วน git reset เหมาะเมื่อยังไม่ได้ push และไม่ต้องการ commit ที่อยู่หลังจุดนั้น')
CAPTIONS = [
    'หากต้องการแก้ไขปัญหาที่ commit 8 แต่ละคำสั่งจะทำสิ่งใด',
    'git switch ย้าย HEAD ไปตรวจสอบ commit 7 โดย main ยังชี้ commit 9',
    'git restore คืนไฟล์ที่ยังไม่ได้ commit โดย history ไม่เปลี่ยน',
    'git reset ถอย main ไปที่ commit 7 งานใน commit 9 จึงหายไปด้วย',
    'git revert เพิ่ม commit ที่ยกเลิกเฉพาะ commit 8 งานใน commit 9 ยังอยู่',
    'git tag กำหนดชื่อ v1.0 ให้ version ที่ทดสอบแล้วว่าถูกต้อง',
]
STEPS = len(CAPTIONS)
VERSION = output('story tag', 'git log --oneline --decorate -1')[0].split('tag: ')[1].split(')')[0]
FILENAME = output('story restore', 'git status --short')[0].split()[-1]
COMMANDS = (
    ('git switch', 'ตรวจสอบ version เดิม', '--detach '+HISTORY['7'][0]),
    ('git restore', 'คืนไฟล์ที่ยังไม่ได้ commit', FILENAME),
    ('git reset', 'ถอย main กลับ', '--hard '+HISTORY['7'][0]),
    ('git revert', 'ยกเลิกเฉพาะ commit', HISTORY['8'][0]),
    ('git tag', 'กำหนดชื่อ version', f'-a {VERSION} -m "First version"'),
)
LIST = 'M65 159H686L659 699H38Z'
PANEL = 'M716 159H1556L1529 699H689Z'
# One extra space at the right of the four-commit window is reserved for the revert.
COMMITS = line(CENTRES[4:8], 311, 46, first=6, fs=27)
REVERT = Commit('R@9', CENTRES[8], 311, 46, 27)
PHAYA = output('story revert', 'tail -1 postcodes.txt')[0]


def commands(step):
    a = ''
    for i, (command, purpose, _) in enumerate(COMMANDS):
        active = step == i+2
        y = 159+108*i
        x = 65-5.4*i
        if step < i+2:
            row = rect(0, 0, 630, 108, light)
            row += rect(0, 0, 630, 108, 'url(#screen)', extra='opacity=".18"')
            row += rayburst(435, 54, 74, 48, 12, base, seed=24)
            row += txt(435, 74, '?', 55, 1)
        else:
            row = rect(0, 0, 630, 108, light if active else WHITE)
            row += part(f'purpose-{i}', txt(435, 64, purpose, 29, fill=ink), effect='reveal')
        tab = path('M-14 0H231L260 54L226 108H-14Z', hot if active else NAVY, ink, 5)
        tab += code(117, 65, command, 31, ink if active else base)
        row += part(f'command-{i}', tab)
        a += group(row, x, y)
        if i:
            a += path(f'M30 {y}H690', stroke=ink, w=5)
    return boxdraw(LIST, a, 'commands', WHITE)


def history(step):
    # switch is detached. On the following example the transcript is back on main.
    commits = COMMITS + ([REVERT] if step >= 5 else [])
    seven, bad, nine = COMMITS[1:]
    a = path('M704 151H930L746 265H704Z', 'url(#aqua)', extra='opacity=".21"')
    a += rect(bad.x-73, 232, 146, 179, light, ink, 4, 14)
    a += mark(bad.x, 232, False, 22)
    if step == 2:
        branch = Branch('main', '9', nine.x, 205, 144, 52, 31)
        a += graph('example', commits, [branch], Head('7', seven.x, 205, 139, 55, 34))
    else:
        target = seven if step == 4 else commits[-1]
        a += graph('example', commits, [])
        a += main_pointer('example', target, target.x, 205, 144, 52, 31)
    if step == 4:
        # The old commits still exist, but main no longer reaches them.
        # Start at the rim of 7 only along the edge, leaving its hash and label clear.
        fade = 'M1039 205H1362V417H1021V351H1003V268H1039Z'
        a += part('unreachable', path(fade, WHITE, extra='opacity=".59"'))
        old = path(f'M{nine.x} 196V265', stroke=EDGE, w=4, extra='stroke-dasharray="4 7"')
        old += circle(nine.x, 196, 7, EDGE)
        a += part('back', old + arrow(nine.x, 196, seven.x+79, 196, EDGE, 5, 22))
    if step >= 5:
        a += part('reverted', mark(REVERT.x+38, 273, True, 22), 105, 'pop')
    if step == 6:
        a += tag('version', VERSION, REVERT, 1276, 206, w=146, h=60, fs=34)
    return a


def command_band(step):
    a = rect(680, 424, 875, 66, ink)
    if step == 1:
        s = path(slant(826, 432, 194, 50), light) + txt(923, 468, 'commit 9', 31, 1)
        s += code(1210, 469, RUN, 34, base)
    else:
        command, _, args = COMMANDS[step-2]
        s = code(1114, 469, command+' '+args, 35, base)
    return a + part('full-command', s)


def delivery(step):
    section = {2: 'story switch', 4: 'story reset', 5: 'story revert', 6: 'story revert'}
    result_line = reading(9) if step == 1 else output(section[step], RUN)[0]
    _, number, area = result_line.split(' ', 2)
    ok = number == ADDRESS
    a = group(handwriting(), 807, 601, .56, -6)
    a += arrow(902, 602, 933, 602, ink, 6, 17)
    result = mark(1011, 548, ok, 24)
    result += code(1011, 619, number, 45, MAIN if ok else ink)
    result += txt(1011, 665, area, 28, 1, NAVY)
    return a + part('reading', group(result, extra=f'data-reading="{number}"'))


def postcodes(kept):
    a = rect(-184, 0, 368, 138, base, ink, 5, 6)
    a += code(0, 39, FILENAME, 29, NAVY)
    a += path('M-165 53H165', stroke=ink, w=3)
    state = mark(-144, 86, kept, 20)
    state += code(21, 96, PHAYA, 28, MAIN if kept else ink)
    if not kept:
        state += path('M-115 90L158 80', stroke=HEAD, w=4)
    return a + part('phaya', state, 90)


def witness(step):
    d = 'M1142 490H1555V710H1107Z'
    a = path(d, light) + path(d, 'url(#white)')
    a += rayburst(1326, 631, 247, 153, 19, base, seed=41)
    if step <= 2:
        a += cat(1323, 610, .68, -7, 'worry' if step == 1 else 'check', key='witness')
        a += use('paw', 1246, 692, .72, -18)
        if step == 1:
            a += part('error', exclaim(1203, 577, .62, -14, hot))
        else:
            a += part('success', sparkle(1192, 575, 32, hot, -8) + sparkle(1218, 548, 16, base, 12))
    else:
        a += cat(1327, 545, .33, -4, ('worry', 'idea', 'wink')[step-4], key='keeper')
        a += group(postcodes(step >= 5), 1325, 578)
        a += use('paw', 1259, 575, .51, 8) + use('paw', 1391, 575, .51, -12)
    return clip('witness', d, a) + path('M1142 490L1107 710', stroke=ink, w=5)


def restore():
    # The appended line is input in story restore. The matching file listing
    # in restore index provides its verbatim text before it is discarded.
    extra = output('restore index', 'cat postcodes.txt')[-1]
    a = rect(682, 490, 870, 220, 'url(#aqua)', extra='opacity=".15"')
    a += txt(1113, 534, 'Working Directory', 31, 1)
    for x, before in ((899, True), (1324, False)):
        sheet = path('M-168 0H138L168 30V149H-168Z', base, ink, 4)
        sheet += path('M138 0V30H168Z', light, ink, 4)
        sheet += code(0, 35, FILENAME, 27, NAVY)
        sheet += path('M-150 46H150', stroke=ink, w=2.5)
        sheet += code(0, 79, PHAYA, 26)
        if before:
            sheet += rect(-144, 88, 288, 40, hilite)
            sheet += path('M-122 108h20M-112 98v20', stroke=ink, w=4)
            sheet += code(-78, 118, extra, 27, anchor='start')
        else:
            sheet += mark(162, 4, True, 22)
        a += group(sheet, x, 556)
    a += arrow(1076, 627, 1146, 627, ink, 16, 38)
    a += arrow(1076, 627, 1139, 627, hot, 7, 24)
    return part('restore', a, 90, 'reveal')


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1165, 66, f'{step}/{STEPS}')
    a = history(step) + command_band(step)
    a += restore() if step == 3 else delivery(step) + witness(step)
    o += commands(step) + boxdraw(PANEL, a, 'example', WHITE)
    return o + takeaway(CAPTIONS[step-1], 1380, 36, .77, question=step == 1)
