from art import *
from areas import AREAS, legend, paper, symbol
from graph import Branch, Commit, connect, node, tag
from sources import output

TITLE = 'git reset ทั้งสามรูปแบบต่างกันอย่างไร?'
QUESTION = 'หากต้องการรวมหลาย commit ล่าสุดเป็น commit เดียว ควรใช้รูปแบบใด'
ANSWER = '--soft เพราะการเปลี่ยนแปลงทั้งหมดยังอยู่ใน Staging Area'
STEPS = 4
CAPTIONS = [
    'เมื่อ main ย้ายไปยัง commit 5 บรรทัดนี้จะคงอยู่ในส่วนใด',
    '--soft คงการเปลี่ยนแปลงไว้ใน Staging Area จึง commit ใหม่ได้ทันที',
    'เมื่อไม่ระบุตัวเลือก การเปลี่ยนแปลงคงอยู่เฉพาะใน Working Directory',
    '--hard นำการเปลี่ยนแปลงออกจากทั้ง Staging Area และ Working Directory',
]
COMMANDS = ['git reset --soft HEAD~1', 'git reset HEAD~1', 'git reset --hard HEAD~1']
RUN = output('reset --soft', 'cat README.md')[1]


def example(step):
    frame = 'M64 151H549L533 355H48Z'
    a = rect(36, 139, 520, 241, 'url(#white)')
    a += cat(144, 205, .325, -5, ['curious', 'teach', 'focus', 'shock'][step-1], key='author')
    a += paper(214, 166, 298, 102, 25)
    a += code(361, 209, 'README.md', 31, NAVY)
    a += use('paw', 205, 210, .5, -42)
    a += rect(40, 281, 510, 80, NAVY)
    a += path('M86 239L519 234L513 291L80 296Z', base, ink, 4)
    a += path('M95 247L509 242L504 283L90 288Z', hilite)
    a += path('M103 268h20m-10 -10v20', stroke=ink, w=5)
    a += code(137, 275, RUN, 28, anchor='start')
    a += txt(295, 338, 'ก่อนใช้คำสั่ง', 33, 1, base)
    a += use('paw', 105, 302, .47, 9)
    return boxdraw(frame, a, 'readme', light, shadow=6, w=5)


def marker(x, y, present):
    if present:
        mark = circle(0, 0, 33, MAIN, ink, 4)
        mark += path('M-16 0L-4 13L18 -13', stroke=WHITE, w=8)
    else:
        mark = circle(0, 0, 33, hot, ink, 4)
        mark += path('M-12 -12L12 12M-12 12L12 -12', stroke=ink, w=7)
    return group(mark, x, y)


def state(row):
    # In this comparison the branch is always current. Show only its target.
    target = '5' if row else '6'
    commit = Commit(target, 783, 36, 26, 20)
    main = Branch('main', target, 656, 36, 118, 45, 26)
    halo, body = node(commit)
    a = halo+connect(main, commit, EDGE, active=True)+tag(main, True)+body
    a += path('M942 11L936 94M1228 11L1222 94', stroke=ink, w=3)
    a += marker(878, 52, row == 0)
    a += marker(1082, 52, row <= 1)
    a += marker(1382, 52, row <= 2)
    return a


def comparison(row, revealed):
    frame = 'M63 0H1554L1540 104H49Z'
    command = path('M27 -5H564L550 110H27Z', NAVY)
    command += code(304, 64, COMMANDS[row-1], 32, base)
    if revealed:
        a = part('mode-'+str(row), state(row), effect='reveal')
    else:
        a = cover_panel('M532 -6H1578V110H532Z', 1057, 52, .33)
    return boxdraw(frame, a+command, 'comparison'+str(row), WHITE, shadow=6, w=5)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1180, 60, f'{step}/{STEPS}')
    o += example(step)
    for area, center, scale in zip(AREAS, [757, 1082, 1386], [.42, .40, .54]):
        o += symbol(area, center, 169, scale)+legend(area, center, 232, 29)
    start = 'M582 0H1554L1540 104H568Z'
    o += group(boxdraw(start, state(0), 'before', WHITE, shadow=6, w=5), 0, 251)
    for row in (1, 2, 3):
        o += group(comparison(row, step > row), 0, 251+row*117)
    return o+takeaway(CAPTIONS[step-1], 1388, 34, .84, step == 1)
