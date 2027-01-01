from art import header
TITLE = 'สอง version ต่างกันอย่างไร?'
QUESTION = 'เหตุใดผลของ git log จึงไม่มี commit 3'
ANSWER = 'commit 3 คือ v0.1 ซึ่งเป็นจุดเริ่มต้นของช่วง จึงไม่รวมอยู่ในผล'
HINT_ABOUT = 'ศึกษาการเปรียบเทียบสอง version ด้วยชื่อ tag ทั้งในระดับ commit และระดับไฟล์'
HINT_STEPS = [
    'เครื่องหมาย `..` กำหนดช่วงจาก version ก่อนหน้าไปยัง version ใหม่ ผลลัพธ์เรียงจาก commit ล่าสุด',
    'จำนวนหลังชื่อไฟล์คือบรรทัดที่เปลี่ยน เครื่องหมาย `+` คือบรรทัดที่เพิ่ม ใช้สรุปความแตกต่างโดยไม่ต้องระบุรหัส commit',
]
CAPTIONS = [
    'v0.1..v1.0 คือ commit ที่อยู่ใน v1.0 แต่ไม่อยู่ใน v0.1',
    'git diff --stat แสดงไฟล์ที่ต่างกันระหว่างสอง version',
]
STEPS = 2


def render(step):
    from areas import REPO, symbol
    from art import (MAIN, NAVY, WHITE, band, base, boxdraw, cat, circle, clip,
                     code, hot, ink, part, path, rayburst, rect,
                     slant, speed, takeaway, use)
    from graph import Branch, Head, graph, line
    from release import GOLD, tag
    from sources import output

    a = header(TITLE, int(__name__[-2:]), 988, 68, f'{step}/{STEPS}')
    frame = slant(40, 163, 1517, 536, 27)
    nodes = line([143, 280, 417, 566, 704, 842], 321, 39, fs=24)
    b = path('M1101 148H1571V261ZM35 149H222L35 251Z', 'url(#aqua)',
             extra='opacity=".22"')
    b += graph('versions', nodes, [Branch('main', '6', 1085, 321, 175, 66, 37)],
               Head('main', 1370, 321, 172, 72, 41))
    b += tag('first', 'v0.1', nodes[2], 291, 224, w=186, h=75, fs=40)
    b += tag('last', 'v1.0', nodes[5], 716, 224, w=186, h=75, fs=40)

    cut = 'M31 432H377L346 716H31Z'
    portrait = rayburst(209, 581, 243, 207, 17, base) + speed(209, 581, 138, 558, 46)
    portrait += cat(206, 586, .91, -5, ('check', 'wink')[step-1], key='reader')
    b += path(cut, hot) + clip('compare-cat', cut, portrait) + path(cut, stroke=ink, w=6)
    b += use('paw', 109, 689, .76, -10)
    log = step == 1
    command = 'git log --oneline v0.1..v1.0' if log else 'git diff --stat v0.1 v1.0'
    rows = output('compare versions', command)
    b += path('M919 432H1560V718H892Z', ink, ink, 5)
    b += part('command', band(942, 451, 574, 57, command, 30, base, ink))
    if log:
        # Newest first. Shorter leaders sit above the longer ones.
        for i, (node, row) in enumerate(zip(reversed(nodes[3:]), rows)):
            x, y = node.x, 552+i*57
            link = rect(x-52, 405, 104, 7, MAIN, r=3)
            link += path(f'M{x} 411V{y-31}Q{x} {y-10} {x+21} {y-10}H931',
                         stroke=MAIN, w=5)
            link += circle(932, y-10, 9, GOLD, ink, 2)
            link += code(962, y, row, 30, '#97f6d2', anchor='start')
            b += part('log-'+node.name, link, 85*i)
    else:
        # A stat compares the two tagged snapshots, including the starting point.
        first, last = nodes[2].x, nodes[5].x
        pair = path(f'M{first} 416Q417 467 481 507M{last} 416Q842 467 779 507',
                    stroke=NAVY, w=5,
                    extra='stroke-dasharray="9 10"')
        for x, photo in ((first, 481), (last, 779)):
            pair += circle(x, 416, 8, GOLD, ink, 3)
            pair += symbol(REPO, photo, 561, 1.1)
        pair += circle(630, 561, 43, GOLD, ink, 5)
        pair += path('M611 553H649M611 569H649M615 582L645 540', stroke=ink, w=7)
        b += part('snapshots', pair)
        for i, row in enumerate(rows):
            b += part('stat-'+str(i), code(930, 552+i*57, row, 28,
                                          GOLD if i == 2 else base, anchor='start',
                                          extra='xml:space="preserve"'), i*75)
    a += boxdraw(frame, b, 'comparison', WHITE)
    return a + takeaway(CAPTIONS[step-1], 1370, 36, .17)
