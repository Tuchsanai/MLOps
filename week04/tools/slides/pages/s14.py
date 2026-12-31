from art import *
from areas import AREAS, REPO, STAGE, WORK, copy_arrow, legend, symbol
from sources import output

TITLE = 'git restore นำไฟล์กลับมาจากที่ใด?'
QUESTION = 'บรรทัด 99999 Test ที่ถูกเขียนทับกู้คืนได้หรือไม่'
ANSWER = 'ไม่ได้ เพราะยังไม่เคยบันทึกใน Git จึงควรตรวจสอบด้วย git diff ก่อนใช้ git restore'
STEPS = 4
SECTION = 'git restore'  # starts here
CAPTIONS = [
    'ไฟล์ที่ลบแล้วจะนำกลับมาจากที่ใด',
    'git restore คัดลอกไฟล์จาก Staging Area มายัง Working Directory',
    'หลังใช้ git restore postcodes.txt บรรทัดใดจะคงอยู่',
    'บรรทัดที่ stage แล้วคงอยู่ ส่วนบรรทัดที่ยังไม่ได้ stage ถูกเขียนทับ',
]

ORIGINAL = output('restore', 'cat postcodes.txt')
EDITED = output('restore index', 'cat postcodes.txt')
STAGED = output('restore index', 'cat postcodes.txt', 2)


def commands(step):
    first = 'rm postcodes.txt' if step <= 2 else 'git add postcodes.txt'
    a = part('prepare', band(155, 161, 516, 70, first, 35, NAVY))
    a += chevron(705, 196)
    if step == 1:
        a += cover_panel(slant(779, 161, 666, 70), 1112, 196, .24)
    else:
        cmd = f"echo '{EDITED[-1]}' >> postcodes.txt" if step == 3 else 'git restore postcodes.txt'
        a += part('action', band(779, 161, 666, 70, cmd, 30 if step == 3 else 36))
    return a


def heading(area, step):
    a = rect(-260, 249, 520, 150, light)
    a += rect(-260, 249, 520, 150, 'url(#white)')
    if area == REPO:
        a += symbol(area, -140, 333, .81)
        a += legend(area, 66, 329, 31)+code(66, 371, 'commit 6', 31, MAIN)
    elif area == STAGE:
        a += symbol(area, -126, 333, .83)
        a += legend(area, 76, 346, 34)
    else:
        pose = ['shock', 'wink', 'curious', 'teach'][step-1]
        a += cat(-138, 342, .46, 3, pose, key='editor')
        a += symbol(area, -141, 386, .80)+use('paw', -77, 382, .43, -8)
        a += legend(area, 84, 346, 30)
    a += rect(-260, 399, 520, 300, WHITE)
    a += path('M-252 399H252', stroke=ink, w=5)
    return a


def listing(area, rows):
    a = code(0, 449, 'postcodes.txt', 32, NAVY)
    a += path('M-181 466H181', stroke=ink, w=3)
    if area == WORK:
        a = part('file-back', a, 120)
    for i, row in enumerate(rows):
        y = 505+i*39
        line = ''
        if i >= 3:
            line = path(f'M-196 {y-29}l390 -4l-6 37l-389 3Z', hilite if i == 3 else '#ffda83')
            line += path(f'M-185 {y-10}h18m-9 -9v18', stroke=ink, w=4)
        line += code(-153, y, row, 29, anchor='start')
        a += part(f'file-{AREAS.index(area)}-{i}', line, 130 if area == WORK else 0)
    return a


def panel(area, rows, step):
    frame = 'M-215 265H247L215 700H-247Z'
    a = heading(area, step)
    if rows:
        a += listing(area, rows)
    else:
        # Only the working copy was removed.
        mark = path('M-103 433H52L103 484V663H-103Z', 'none', ink, 4, 'stroke-dasharray="10 9"')
        mark += path('M52 433V484H103', stroke=ink, w=4)
        mark += circle(0, 557, 55, hot, ink, 6)
        mark += path('M-22 535L22 579M22 535L-22 579', stroke=ink, w=11)
        a += part('missing', mark)
    return boxdraw(frame, a, 'area'+str(AREAS.index(area)), WHITE)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1146, 62, f'{step}/{STEPS}')+commands(step)
    rows = [ORIGINAL, ORIGINAL if step <= 2 else STAGED, [[], ORIGINAL, EDITED, STAGED][step-1]]
    for x, area, lines in zip([285, 800, 1315], AREAS, rows):
        o += group(panel(area, lines, step), x)
    if step in (2, 4):
        o += part('copy', copy_arrow(986, 1127, 438))
    return o+takeaway(CAPTIONS[step-1], 1360, 35, .86, step in (1, 3))
