from art import *
from graph import Branch, Commit, Head, graph, line
from sources import output

TITLE = 'เมื่อ git revert เกิด conflict ควรดำเนินการอย่างไร?'
QUESTION = 'หากยังไม่พร้อมแก้ไข ควรใช้คำสั่งใด'
ANSWER = 'git revert --abort เพื่อกลับสู่สถานะก่อนใช้ git revert ส่วน conflict ของ git merge ใน Week 03 จบด้วย git commit'
STEPS = 3
CAPTIONS = ['เหตุใด Git จึงยกเลิก commit 5 โดยอัตโนมัติไม่ได้',
            'บรรทัดที่ต้องลบอยู่ติดกับบรรทัดที่เพิ่มภายหลัง ผู้ใช้จึงต้องเลือกเอง',
            'แก้ไฟล์ แล้วใช้ git add และ git revert --continue เพื่อสิ้นสุด conflict']
REVERT = 'git revert 5687d52'
READ = 'cat postcodes.txt'
BEFORE = output('restore index', READ, 2)
MARKED = output('conflict', READ)
FIXED = output('conflict', READ, 2)


def history(step):
    frame = 'M66 175H794L767 696H39Z'
    a = rect(35, 163, 770, 222, ink)
    if step < 3:
        error = output('conflict', REVERT)[1]
        # Split the error only at the space following its diagnostic prefix.
        split = error.index(': ') + 1
        prefix, message = error[:split], error[split+1:]
        terminal = band(99, 198, 456, 61, REVERT, 36, base, ink)
        terminal += code(102, 309, prefix, 32, '#ffda83', anchor='start')
        terminal += code(102, 353, message, 31, base, anchor='start')
    else:
        terminal = band(99, 207, 533, 66, 'git add postcodes.txt', 35, base, ink)
        terminal += band(99, 296, 533, 66, 'git revert --continue', 35, '#97f6d2', ink)
    a += part('terminal', terminal)
    a += path('M38 571L221 702H32ZM601 385H801V444Z', 'url(#aqua)', extra='opacity=".2"')
    commits = line([144, 323, 502], 576, 39, first=5, fs=24)
    if step == 3:
        commits.append(Commit('R@7', 681, 576, 39, 24, True))
    tip = commits[-1]
    a += graph('resolve', commits, [Branch('main', tip.name, tip.x, 458, 142, 56, 31)],
               Head('main', 204, 458, 158, 65, 38))
    return boxdraw(frame, a, 'resolve-box', WHITE)


def file_row(row, index):
    # The two edits keep their identities when conflict markers shift them down.
    y = 415 + 39*index
    marked = row in (MARKED[2], MARKED[5], MARKED[6])
    origin = {BEFORE[2]: '5', BEFORE[3]: '7'}.get(row)
    a = ''
    if origin:
        tint = light if origin == '5' else '#c4f4e1'
        a += path(slant(866, -29, 482, 37, 9), tint)
        a += circle(1304, -11, 17, MAIN) + code(1304, -4, origin, 22, WHITE)
    a += code(880, 0, row, 26 if marked else 29, HEAD if marked else ink, anchor='start')
    key = 'marker-'+str(index) if marked else 'place-'+row.split()[0]
    return part(key, group(a, 0, y, extra=f'data-x="0" data-y="{y}"'), 50, 'move')


def document(step):
    frame = 'M824 175H1558L1531 696H797Z'
    a = rect(797, 161, 772, 208, 'url(#white)', extra='opacity=".68"')
    a += rayburst(1359, 291, 223, 143, 18, base, seed=18)
    a += cat(1361, 273, .76, 6, ['shock', 'inspect', 'relief'][step-1], key='editor')
    a += rect(790, 346, 800, 365, base, ink, 5)
    a += use('paw', 1271, 346, .69, -15)
    if step == 2:
        a += use('lens', 1361, 273, .76, 6)
    else:
        a += use('paw', 1447, 346, .7, 16)
    if step == 1:
        a += part('alarm', exclaim(1228, 237, .53, -17))
    elif step == 3:
        a += part('cleared', sparkle(1227, 251, 25, hot, 9) + sparkle(1240, 212, 16, base))
    title = band(852, 228, 355, 72, READ if step == 2 else 'postcodes.txt', 30 if step == 2 else 35)
    a += part('read', title)
    rows = (BEFORE, MARKED, FIXED)[step-1]
    for i, row in enumerate(rows):
        a += file_row(row, i)
    if step == 1:
        a += cover_panel(slant(862, 572, 624, 95), 1174, 620, .3)
    return boxdraw(frame, a, 'postcode-conflict', light)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1223, 52, f'{step}/{STEPS}', width=1145)
    return o + history(step) + document(step) + takeaway(CAPTIONS[step-1], 1380, 34, .82, step == 1, 245)
