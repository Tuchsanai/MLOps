from art import *
from areas import STAGE, WORK, legend, paper, symbol, tray
from sources import output

TITLE = 'จะนำไฟล์ออกจาก Staging Area ได้อย่างไร?'
QUESTION = 'หากไม่ระบุ --staged ผลจะต่างกันอย่างไร'
ANSWER = 'Git จะคืนไฟล์ใน Working Directory จาก Staging Area ส่วน memo.txt ยังคง stage อยู่และจะเข้าไปใน commit ถัดไป'
STEPS = 2
CAPTIONS = [
    'จะนำ memo.txt ออกจาก commit ถัดไปโดยไม่ลบไฟล์ได้อย่างไร',
    '--staged นำไฟล์ออกจาก Staging Area โดยไม่เปลี่ยน Working Directory',
]


def status(step):
    frame = 'M68 179H688L660 697H40Z'
    a = rect(30, 167, 670, 265, light)+rect(30, 167, 670, 265, 'url(#white)')
    a += band(221, 204, 297, 66, 'git add .', 36, NAVY)
    a += group(chevron(0, 0, ink), 367, 282, .76, 90)
    if step == 1:
        a += cover_panel(slant(78, 329, 573, 69), 364, 363, .24)
    else:
        a += part('unstage', band(78, 329, 573, 69, 'git restore --staged memo.txt', 30))
    a += rect(28, 428, 672, 275, ink)
    a += band(101, 461, 284, 61, 'git status', 34, base, ink)
    lines = output('restore staged', 'git status', step)
    status = code(94, 582, lines[1], 32, base, anchor='start')
    status += code(140, 643, lines[3].lstrip(), 33, '#ffda83', anchor='start')
    return boxdraw(frame, a+part('status', status, 145), 'status', ink)


def memo(x, y, height=189):
    a = paper(-177, 0, 354, height, 34)
    a += code(0, 66, 'memo.txt', 35, NAVY)
    a += path('M-150 88H150', stroke=ink, w=3)
    a += code(0, 137, output('restore staged', 'cat memo.txt')[0], 26)
    return group(a, x, y)


def staging(step):
    frame = 'M-187 253H210L186 697H-211Z'
    a = rect(-228, 244, 456, 478, 'url(#screen)', extra='opacity=".29"')
    if step == 1:
        contents = part('staged-memo', memo(-9, 360, 240))
        a += path('M-86 292v62m-12 -13l12 13l12 -13M68 292v62m-12 -13l12 13l12 -13', stroke=ink, w=6)
    else:
        contents = ''
        a += part('empty', rayburst(-2, 529, 231, 172, 17, WHITE, inner=.66)
                  +sparkle(-9, 440, 48, hot, -6)+sparkle(57, 402, 27, base, 7))
    a += tray(-11, 584, 1.52, contents)
    return legend(STAGE, 6, 218, 36)+boxdraw(frame, a, 'staged', base)


def working(step):
    frame = 'M-186 253H210L186 697H-210Z'
    a = rayburst(-18, 452, 350, 261, 18, base, seed=2)+speed(0, 446, 191, 498, 54)
    a += cat(0, 380, .79, -6, 'worry' if step == 1 else 'wink', key='keeper')
    a += memo(0, 461)
    a += use('paw', -114, 461, .7, -9)+use('paw', 111, 460, .7, 12)
    a += symbol(WORK, -17, 675, 1.27)
    return legend(WORK, 7, 218, 36)+boxdraw(frame, a, 'kept', hot)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1226, 56, f'{step}/{STEPS}')
    o += status(step)+group(staging(step), 910)+group(working(step), 1344)
    return o+takeaway(CAPTIONS[step-1], 1380, 35, .87, step == 1)
