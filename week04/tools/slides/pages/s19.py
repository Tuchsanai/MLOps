from art import *
from graph import Branch, Head, graph, line
from sources import output

TITLE = 'commit ที่ไม่อยู่ใน history แล้วกู้คืนได้หรือไม่?'
QUESTION = 'git reflog ช่วยกู้คืนการแก้ไขที่ยังไม่ได้ commit ได้หรือไม่'
ANSWER = 'ไม่ได้ เพราะบันทึกเฉพาะ commit ที่ HEAD เคยชี้ และข้อมูลนี้อยู่ในเครื่องเท่านั้น ไม่ถูกส่งไปยัง GitHub'
STEPS = 3
CAPTIONS = [
    'จะทราบรหัสของ commit 6 ได้จากที่ใด',
    'git reflog บันทึกตำแหน่งที่ HEAD เคยชี้',
    'ย้าย main กลับไปยังรหัสเดิม commit 6 จึงกลับสู่ history',
]
REFLOG = output('reflog', 'git reflog -2')
SHA = REFLOG[1].split()[0]


def terminal(step):
    frame = 'M720 171H1557L1528 700H691Z'
    a = band(757, 189, 435, 55, 'git log --oneline', 33, base, ink)
    rows = output('reflog', 'git log --oneline', 2 if step == 3 else 1)
    # Anchor the log at its last line, so the restored entry can appear above it.
    for i, row in enumerate(reversed(rows)):
        fg = '#ffda83' if row.startswith(SHA) else base
        a += part('log-'+row[:7], code(763, 455-i*34, row, 28, fg, anchor='start'), 170)
    if step == 1:
        a += cover_panel('M673 480H1562V712H673Z', 1123, 589, .7)
    else:
        a += path('M680 480H1550', stroke=hot, w=5)
        entry = band(753, 499, 344, 53, 'git reflog -2', 32, base, ink)
        entry += code(765, 596, REFLOG[0], 27, base, anchor='start')
        a += part('reflog', entry)
    return boxdraw(frame, a, 'log', ink)


def search(step):
    a = rect(27, 161, 684, 105, 'url(#aqua)', extra='opacity=".23"')
    cmd = 'git reset --hard '+(SHA if step == 3 else 'HEAD~1')
    a += part('reset', band(95, 195, 554, 68, cmd, 33))
    recovered = step == 3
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
    a += cat(387, 632, .73, -6, ['curious', 'teach', 'wink'][step-1], key='detective')
    a += use('paw', 282, 696, .72, 14)
    if step == 1:
        a += use('lens', 387, 632, .73, -6)
        a += exclaim(576, 606, .64, 12, hot)
    else:
        a += sparkle(212, 588, 29, hot, -6)+sparkle(181, 627, 15, base, 6)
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
    o = header(TITLE, int(__name__[-2:]), 1229, 51, f'{step}/{STEPS}', width=1162)
    o += search(step)+terminal(step)
    if step >= 2:
        o += magnifier()
    return o+takeaway(CAPTIONS[step-1], 1320, 36, .78, step == 1)
