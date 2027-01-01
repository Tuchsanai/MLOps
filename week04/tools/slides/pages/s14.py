from html import escape

from art import (MAIN, WHITE, band, base, boxdraw, cat, circle, code, group,
                 header, hilite, hot, ink, light, part, path, rayburst, rect,
                 sparkle, takeaway, txt, use)
from graph import Branch, Head, graph, line
from sources import output

TITLE = 'หากถอยเกินไป จะกู้คืน commit ได้อย่างไร?'
QUESTION = 'git reflog ช่วยกู้คืนการแก้ไขที่ยังไม่ได้ commit ได้หรือไม่'
ANSWER = 'ไม่ได้ เพราะบันทึกเฉพาะ commit ที่ HEAD เคยชี้ และข้อมูลนี้อยู่ในเครื่องเท่านั้น ไม่ถูกส่งไปยัง GitHub'
HINT_ABOUT = 'ศึกษาวิธีกู้คืน commit ที่ไม่อยู่ใน history หลังใช้ `git reset --hard`'
HINT_STEPS = [
    '`git log` ไม่แสดง commit 6 แล้ว แต่ `HEAD@{1}` คือตำแหน่งของ HEAD ก่อนการย้ายครั้งล่าสุด จึงระบุรหัส `e39464d` ของ commit 6',
    'เมื่อระบุรหัสจาก `git reflog` ให้กับ `git reset --hard` แล้ว commit 6 กลับมาปรากฏใน `git log` ด้วยรหัสเดิม',
]
CAPTIONS = [
    'git reflog บันทึกตำแหน่งที่ HEAD เคยชี้',
    'ย้าย main กลับไปยังรหัสเดิม commit 6 จึงกลับสู่ history',
]
STEPS = 2
REFLOG = output('reflog', 'git reflog -2')
SHA = REFLOG[1].split()[0]


def terminal(step):
    frame = 'M720 171H1557L1528 700H691Z'
    a = band(757, 189, 435, 55, 'git log --oneline', 33, base, ink)
    move = 'main ย้ายจาก 6 ไป 5' if step == 1 else 'main ย้ายจาก 5 ไป 6'
    a += txt(1214, 227, move, 29, 1, light, 'start')
    rows = output('reflog', 'git log --oneline', step)
    # Anchor the log at its last line, so the restored entry can appear above it.
    for i, row in enumerate(reversed(rows)):
        fg = '#ffda83' if row.startswith(SHA) else base
        a += part('log-'+row[:7], code(763, 455-i*34, row, 28, fg, anchor='start'), 170)
    a += path('M680 480H1550', stroke=hot, w=5)
    a += band(753, 499, 344, 53, 'git reflog -2', 32, base, ink)
    a += txt(1122, 537, 'ก่อนกู้คืน commit 6', 29, 1, light, 'start')
    a += code(765, 596, REFLOG[0], 27, base, anchor='start')
    return boxdraw(frame, a, 'log', ink)


def search(step):
    a = rect(27, 161, 684, 105, 'url(#aqua)', extra='opacity=".23"')
    recovered = step == 2
    cmd = 'git reset --hard ' + (SHA if recovered else 'HEAD~1')
    a += part('reset', band(95, 195, 554, 68, cmd, 33))
    nodes = line([142, 351, 560][:3 if recovered else 2], 424, 37, first=4, fs=23)
    main = Branch('main', '6', 560, 323) if recovered else Branch('main', '5', 351, 323)
    head = Head('main', 351 if recovered else 142, 323, 136, 58, 33)
    if recovered:
        a += part('found', rayburst(560, 424, 71, 57, 14, hilite, var=.07, inner=.71))
    else:
        gap = circle(560, 424, 37, WHITE, MAIN, 4, 'stroke-dasharray="8 8"')
        a += group(gap+code(560, 436, '6', 35, MAIN), extra='opacity=".53"')
    a += graph('recover', nodes, [main], head)
    d = 'M26 517L685 509V713H18Z'
    a += path(d, light)+path(d, 'url(#white)')+path('M26 517L685 509', stroke=ink, w=5)
    a += cat(387, 632, .73, -6, 'wink' if recovered else 'teach', key='detective')
    a += use('paw', 282, 696, .72, 14)
    a += sparkle(212, 588, 29, hot, -6) + sparkle(181, 627, 15, base, 6)
    return boxdraw('M69 171H688L659 700H40Z', a, 'search', WHITE)


def magnifier():
    # Extend the lens across the gutter, leaving the rest of the line readable.
    a = path('M494 687L750 650', stroke=ink, w=28)
    a += path('M494 687L750 650', stroke=hot, w=15)
    a += use('paw', 540, 676, .81, 13)
    for rx, ry, fill, edge, w in [(84, 46, hot, ink, 6), (73, 36, '#ffda83', ink, 4)]:
        a += f'<ellipse cx="818" cy="650" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{edge}" stroke-width="{w}"/>'
    # Keep the full transcript line selectable, including the enlarged hash.
    a += (f'<text y="660" font-family="SpaceMono" font-weight="600" font-size="27" fill="{base}">'
          f'<tspan x="818" text-anchor="middle" font-size="30" fill="{ink}">{escape(SHA)}</tspan>'
          f'<tspan x="903">{escape(REFLOG[1][len(SHA):])}</tspan></text>')
    return part('magnify', a, 115)


def render(step):
    a = header(TITLE, int(__name__[-2:]), 1229, 51, f'{step}/{STEPS}', width=1162)
    a += search(step) + terminal(step) + magnifier()
    return a + takeaway(CAPTIONS[step-1], 1320, 36, .78)
