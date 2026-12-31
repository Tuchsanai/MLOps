from art import *
from areas import WORK, copy_arrow, legend, paper, symbol
from graph import Branch, Head, graph, line
from sources import output

TITLE = 'หากต้องการเพียงไฟล์เดียวจาก commit เดิม ควรใช้คำสั่งใด?'
QUESTION = 'คำสั่งนี้ต่างจาก git switch --detach HEAD~2 อย่างไร'
ANSWER = '--detach ย้าย HEAD และเปลี่ยนไฟล์ทั้งโครงการ ส่วน --source เปลี่ยนเฉพาะไฟล์ที่ระบุ'
STEPS = 2
CAPTIONS = [
    'HEAD, postcodes.txt และ README.md สิ่งใดจะเปลี่ยน',
    'เปลี่ยนเฉพาะไฟล์ที่ระบุ ส่วน HEAD และ history คงเดิม',
]


def files(step):
    frame = 'M70 172H713L685 700H42Z'
    a = rect(32, 160, 703, 547, 'url(#white)')
    a += symbol(WORK, 177, 222, .72)+legend(WORK, 427, 236, 37)
    a += paper(114, 273, 506, 201, 32)+paper(114, 497, 506, 170, 32)
    for y, name in [(273, 'postcodes.txt'), (497, 'README.md')]:
        a += code(367, y+42, name, 31, NAVY)
        a += path(f'M141 {y+56}H592', stroke=ink, w=3)
    # Read both versions from the same exercise. The common lines never move.
    places = output('restore source', 'cat postcodes.txt', 2 if step == 1 else 1)
    if step == 2:
        a += part('restored', path('M140 342L590 338L583 419L135 423Z', light), 145)
    for i, row in enumerate(places):
        a += part('postcode-'+str(i), code(163, 368+39*i, row, 31, anchor='start'))
    for i, row in enumerate(output('restore source', 'cat README.md')):
        a += code(163, 594+41*i, row, 31, anchor='start')
    return boxdraw(frame, a, 'directory', light)


def source(step):
    frame = 'M743 172H1555L1527 700H715Z'
    a = rect(725, 166, 852, 84, NAVY)
    a += code(1145, 223, 'git restore --source=HEAD~2 postcodes.txt', 30, base)
    a += path('M702 256H943L719 365Z', 'url(#aqua)', extra='opacity=".21"')
    commits = line([873, 1150, 1427], 413, 38, first=4, fs=25)
    if step == 2:
        mark = rayburst(873, 413, 73, 65, 13, hilite, var=.07, inner=.7)
        mark += band(791, 289, 164, 53, 'HEAD~2', 31, hot, ink, outline=4)
        a += part('source', mark)
    a += graph('source', commits, [Branch('main', '6', 1427, 311, 147, 52, 31)],
               Head('main', 1150, 311, 143, 58))
    # The cat looks up from under the timeline and points out the chosen commit.
    d = 'M704 528L1546 507V712H696Z'
    burst = rayburst(1194, 679, 451, 226, 16, base, seed=91)+speed(1194, 676, 225, 640, 53)
    a += path(d, hot)+clip('rays', d, burst)+path('M704 528L1546 507', stroke=ink, w=5)
    a += cat(1206, 632, .76, 4, 'inspect' if step == 1 else 'idea', key='reader')
    if step == 1:
        a += part('unknown', group(txt(0, 40, '?', 123, 1, NAVY, stroke=base, sw=10), 946, 616, 1, -13))
    else:
        rod = path('M1095 711L873 510', stroke=ink, w=14)
        rod += path('M1095 711L873 510', stroke=base, w=5)+circle(873, 510, 12, '#ffda83', ink, 5)
        a += part('pointer', rod+sparkle(1389, 584, 28, hot, 7))
    a += use('paw', 1073, 686, .84, -12)
    return boxdraw(frame, a, 'history', WHITE)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1220, 48, f'{step}/{STEPS}', width=1159)
    o += files(step)+source(step)
    if step == 2:
        o += part('copy', copy_arrow(831, 622, 413), 95)
    return o+takeaway(CAPTIONS[step-1], 1300, 37, .82, step == 1)
