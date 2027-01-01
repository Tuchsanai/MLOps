"""Full-page introductions to the two parts of the course."""
from art import (LAB, NAVY, THEORY, WHITE, badge, base, cat, circle, code, group,
                 ink, path, rayburst, rect, slant, sparkle, speed, theme, txt, use)
from graph import Branch, Commit, Head, graph
from lab import Terminal
from people import person
from release import GOLD


def _title(number, title):
    # A tilted numeral with a paper outline and a solid offset shadow.
    def lettering(x, y, text, size, width=0, color=ink):
        sw = max(14, round(size * .09))
        a = txt(7, 12, text, size, 1, ink, 'start', ink, sw+4, width=width)
        a += txt(0, 0, text, size, 1, color, 'start', base, sw, width=width)
        return group(a, x, y, rot=-5)

    a = lettering(56, 308, str(number), 249, 188)
    a += group(path(slant(-103, -34, 206, 65), ink) + txt(0, 13, 'ส่วนที่', 42, 1, base),
               144, 67, rot=-5)
    if number == 1:
        a += lettering(297, 271, title, 193)
    else:
        main, lab = title.split()
        a += lettering(277, 193, main, 116)
        a += lettering(414, 307, lab, 95, color=NAVY)
    return a


def _commands(topics):
    a = ''
    for i, topic in enumerate(topics, 1):
        git, verb, description = topic.split(' ', 2)
        y = 493 + 60*(i-1)
        a += path(slant(82, y-25, 323, 50, 10), ink)
        a += circle(86, y, 25, GOLD, ink, 4)
        a += code(86, y+12, str(i), 35)
        a += code(128, y+13, f'{git} {verb}', 37, base, anchor='start')
        a += txt(422, y+12, description, 33, anchor='start', stroke=THEORY.accent, sw=6, maxw=479)
    return a


def _syllabus(number, question, topics):
    bubble = ('M105 347H773Q832 347 891 309L856 364C891 402 866 453 805 453H105'
              'C29 453 29 347 105 347Z')
    a = group(path(bubble, ink), 6, 7) + path(bubble, base, ink, 6)
    a += txt(460, 414, question, 37)
    if number == 1:
        return a + _commands(topics)
    for i, topic in enumerate(topics):
        y = 515 + 73*i
        a += group(path('M-26 -10H-5V-25L26 0L-5 25V10H-26Z', base, ink, 5), 91, y)
        a += txt(144, y+15, topic, 43, anchor='start')
    return a


def _teacher():
    # Reading glasses, a pointer and a small whiteboard on the easel.
    glasses = path('M-14 -5Q-6 -13 3 -5M-99 -13L-119 -23M88 -13L113 -22',
                   stroke=GOLD, w=5)
    for x in (-58, 46):
        glasses += circle(x, -3, 44, 'none', GOLD, 5)
    a = group(cat(0, 0, 1, 0, 'idea') + glasses, 1195, 287, 1.33, 5)
    a += path('M1147 543Q1013 577 960 425', stroke=ink, w=82)
    a += rect(953, 434, 585, 270, ink, ink, 8, 18)
    a += rect(944, 425, 585, 270, GOLD, ink, 8, 18)
    a += rect(960, 441, 553, 238, WHITE, ink, 5, 6)
    nodes = [Commit(str(i), x, 596, 38, 24) for i, x in enumerate((1052, 1236, 1420), 4)]
    a += graph('example', nodes, [Branch('main', '6', 1420, 500, 138, 55, 31)],
               Head('main', 1225, 500, 143, 59, 35))
    stick = 'M905 383L1196 573'
    a += path(stick, stroke=ink, w=19) + path(stick, stroke=base, w=7)
    a += circle(1196, 573, 11, ink)
    a += use('paw', 972, 427, 1.28, -51) + use('paw', 1442, 422, 1.13, 8)
    a += sparkle(958, 193, 46, GOLD, 9) + sparkle(917, 235, 23, base, -11)
    return a


def _workshop():
    a = person('min', 'smile', 1014, 257, 1.13, 6)
    a += person('kong', 'neutral', 1460, 262, 1.10, -6)
    a += cat(1228, 334, 1.03, -4, 'teach')
    # The terminal and the keyboard share a single perspective.
    a += rect(965, 449, 531, 141, ink, ink, 9, 16)
    a += rect(965, 449, 531, 39, base, ink, 7, 12)
    for i, color in enumerate((THEORY.accent, GOLD, LAB.accent)):
        a += circle(993+29*i, 468, 9, color, ink, 3)
    a += Terminal(1, 1020, 442).run(547, '2ข', 'git status', fs=49)
    a += rect(1383, 510, 22, 43, LAB.accent)
    a += path('M964 579H1496L1556 686V703H906V686Z', NAVY, ink, 8)
    a += path('M964 579H1496L1556 686H906Z', base, ink, 7)
    for row in range(3):
        y = 595 + row*27
        for col in range(12):
            if row == 2 and 4 <= col <= 7:
                continue
            x = 970 - row*14 + col*(44 + row*2.5)
            a += rect(x, y, 34+row*2, 17, NAVY, ink, 3, 4)
    a += rect(1138, 649, 185, 17, LAB.accent, ink, 3, 4)
    a += use('paw', 1094, 620, 1.34, -11) + use('paw', 1376, 610, 1.35, 13)
    a += path('M1031 613l-22 -19M1027 633l-28 -1M1442 608l19 -19M1444 629l31 -4',
              stroke=ink, w=8)
    a += sparkle(1163, 103, 50, GOLD, 8) + sparkle(1219, 122, 22, base, -12)
    return a


def _parts(current):
    a = path('M-5 727L1605 709V904H-5Z', base, ink, 8)
    for i, (x, palette) in enumerate(((375, THEORY), (1130, LAB)), 1):
        active = i == current
        d = slant(-315, -59, 630, 118, 23) if active else slant(-315, -49, 630, 98, 19)
        tab = group(path(d, ink), 7, 8) if active else ''
        tab += path(d, palette.accent if active else WHITE, ink, 6 if active else 4)
        if active:
            tab += path('M-288 44L-271 -44H-162L-221 44ZM287 -44H246L187 44H271Z',
                        'url(#white)', extra='opacity=".7"')
        size = 59 if active else 48
        tab += txt(0, size*.35, f'ส่วนที่ {i} {palette.label}', size, 1, ink if active else '#605e68')
        a += group(tab, x, 799)
    a += group(path('M-44 -15H-5V-35L41 0L-5 35V15H-44Z', GOLD, ink, 6), 752, 799)
    return a


def introduction(page, number, title, question, topics):
    palette = theme(page)
    a = rect(0, 0, 1600, 900, palette.accent)
    a += path('M925 -8H1608V745H778Z', 'url(#dot)', extra='opacity=".43"')
    a += path('M0 0H766L0 170ZM0 545L568 735H0Z', 'url(#white)', extra='opacity=".7"')
    a += rayburst(1253, 373, 465, 537, 21, base, seed=47, inner=.72, rot=-.1)
    a += speed(1245, 361, 366, 859, 62, ink, 231, 408, width=1.48)
    a += _teacher() if number == 1 else _workshop()
    a += _title(number, title) + _syllabus(number, question, topics)
    return a + _parts(number) + badge(page)
