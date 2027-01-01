from art import *
from graph import Branch, Commit, Head, graph, line
from sources import output

TITLE = 'เมื่อ git revert เกิด conflict ควรดำเนินการอย่างไร?'
QUESTION = 'ขั้นตอนนี้ต่างจาก conflict ของ git merge ใน Week 03 อย่างไร'
ANSWER = 'การแก้ไขไฟล์เหมือนกัน แต่ git merge จบด้วย git commit ส่วน git revert จบด้วย git revert --continue'
HINT_ABOUT = 'ศึกษาสาเหตุของ conflict ระหว่างใช้ `git revert` และทางเลือกสองทาง คือแก้ไขต่อหรือยกเลิก'
HINT_STEPS = [
    'ส่วนเหนือ `=======` คือเนื้อหาปัจจุบัน ส่วนใต้คือเนื้อหาก่อนมี commit 5 จึงว่าง ต้องเลือกว่าจะคงบรรทัดใดไว้',
    'ลบ `10500 Bang Rak` และเครื่องหมาย conflict ออก คงบรรทัดจาก commit 7 และ 9 ไว้ จากนั้นใช้สองคำสั่งเพื่อสร้าง commit ใหม่',
    'ไฟล์และ `main` กลับสู่สถานะก่อนใช้ `git revert` เหมาะกับกรณีที่ยังไม่พร้อมแก้ไข',
]
CAPTIONS = [
    'บรรทัดที่ต้องลบอยู่ติดกับบรรทัดที่เพิ่มภายหลัง ผู้ใช้จึงต้องเลือกเอง',
    'แก้ไฟล์ แล้วใช้ git add และ git revert --continue เพื่อสิ้นสุด conflict',
    'หากยังไม่พร้อมแก้ไข ใช้ git revert --abort เพื่อกลับสู่สถานะเดิม',
]
STEPS = 3
REVERT = 'git revert 5687d52'
READ = 'cat postcodes.txt'
MARKED = output('case conflict', READ)
FIXED = output('case continue', READ)
# --abort restores the HEAD side of the conflicted hunk, without its markers.
BEFORE = MARKED[:2] + MARKED[3:6]
ORIGINS = dict(zip(BEFORE[2:], ('5', '7', '9')))
ADD = 'git add postcodes.txt'
CONTINUE = 'git revert --continue'
ABORT = 'git revert --abort'


def terminal(step):
    a = rect(35, 163, 770, 231, ink)
    # Both decisions start from the same failed revert, not from one another.
    error = output('case conflict', REVERT)[1]
    prefix, message = error.split(': ', 1)
    a += band(91, 190, 416, 53, REVERT, 32, base, ink)
    if step == 1:
        a += code(99, 306, prefix+':', 32, '#ffda83', anchor='start')
        a += code(99, 357, message, 30, base, anchor='start')
    else:
        a += code(539, 226, prefix.split()[0], 29, '#ffda83', anchor='start')
        if step == 2:
            first, second = ADD, CONTINUE
            result = output('case continue', CONTINUE)[0]
        else:
            first, second = ABORT, 'git log --oneline -1'
            result = output('case conflict', second)[0]
        a += code(99, 282, first, 31, base, anchor='start')
        a += code(99, 326, second, 31, '#97f6d2', anchor='start')
        a += code(99, 371, result, 28, '#ffda83', anchor='start')
    return part('terminal', a)


def history(step):
    frame = 'M66 175H794L767 696H39Z'
    a = terminal(step)
    a += path('M38 571L221 702H32ZM601 394H801V444Z', 'url(#aqua)', extra='opacity=".2"')
    commits = line([131, 244, 357, 470, 583], 570, 34, first=5, fs=22)
    if step == 2:
        commits.append(Commit('C', 696, 570, 34, 22, True))
    tip = commits[-1]
    a += rect(78, 614, 106, 34, '#ffda83', ink, 3, 7)
    a += graph('resolve', commits, [Branch('main', tip.name, tip.x, 461, 132, 54, 30)],
               Head('main', 246, 461, 151, 60, 36))
    return boxdraw(frame, a, 'resolve-box', WHITE)


def file_row(row, index):
    y = 386 + 39*index
    marker = row in (MARKED[2], MARKED[6], MARKED[7])
    origin = ORIGINS.get(row)
    a = ''
    if origin:
        tint = light if origin == '5' else '#c4f4e1'
        a += path(slant(853, -29, 448, 36, 9), tint)
        a += circle(1265, -11, 16, MAIN) + code(1265, -3, origin, 24, WHITE)
    a += code(865, 0, row, 26 if marker else 29, HEAD if marker else ink, anchor='start')
    key = 'marker-'+str(index) if marker else 'place-'+row.split()[0]
    return part(key, group(a, 0, y, extra=f'data-x="0" data-y="{y}"'), 50, 'move')


def document(step):
    frame = 'M824 175H1558L1531 696H797Z'
    a = rect(797, 161, 772, 208, 'url(#white)', extra='opacity=".68"')
    a += rayburst(1361, 287, 216, 142, 18, base, seed=18)
    a += cat(1361, 266, .73, 6, ('shock', 'check', 'relief')[step-1], key='editor')
    a += rect(790, 337, 800, 365, base, ink, 5)
    a += use('paw', 1271, 337, .69, -15)
    if step == 2:
        a += use('lens', 1361, 266, .73, 6)
    else:
        a += use('paw', 1447, 337, .7, 16)
    if step == 1:
        a += part('alarm', exclaim(1228, 237, .53, -17))
    elif step == 2:
        a += part('cleared', sparkle(1227, 251, 25, hot, 9) + sparkle(1240, 212, 16, base))
    a += band(854, 224, 345, 70, 'postcodes.txt', 35)
    rows = (MARKED, FIXED, BEFORE)[step-1]
    a += ''.join(file_row(row, i) for i, row in enumerate(rows))
    return boxdraw(frame, a, 'postcode-conflict', light)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1223, 52, f'{step}/{STEPS}', width=1145)
    return o + history(step) + document(step) + takeaway(CAPTIONS[step-1], 1380, 34, .82)
