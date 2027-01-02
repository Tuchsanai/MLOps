"""Full-bleed chapter covers for Week 04, in 1600 × 900 SVG units."""
from art import (ACTIVE, MAIN, LAB, base, hot, ink, light, badge, cat,
                 circle, clip, code, group, path, rayburst, rect, slant, sparkle,
                 speed, theme, txt, use)
from areas import paper
from graph import Branch, arrow, tag as branch_label
from lab import check
from people import person
from release import GOLD, label
from sources import output


ROUTE = ('restore', 'reset', 'revert', 'tag')
LAB_ROUTE = tuple((name, 248) for name in ('LAB 1', 'LAB 2', 'LAB 3', 'LAB 4', 'ปิดบท'))
VERSION = output('tag', 'git tag')[0]


def _route(current, palette):
    a = path('M-5 743L1605 716V906H-5Z', base, ink, 7)
    if palette == LAB:
        return a + _lab_route(palette)
    for i, name in enumerate(ROUTE, 1):
        x, y = 34+375*(i-1), 809
        active, done = i == current, i < current
        color = ink if active else MAIN if done else '#595765'
        fill = palette.accent if active else palette.tint if done else '#fffdf7'
        h = 108 if active else 90
        d = slant(x, y-h/2, 325, h, 15)
        if active:
            a += group(path(d, ink), 6, 7)
        a += path(d, fill, ink if active else color, 5 if active else 3.5)
        a += circle(x+52, y, 29, GOLD if active else base, color, 4)
        a += code(x+52, y+13, str(i), 37, color)
        size = 55 if active else 49
        a += txt(x+197, y+size*.34, name, size, 1, color)
        if i < len(ROUTE):
            a += arrow(x+332, y, x+369, y, MAIN if done else '#797682', 6, 21)
    return a


def _lab_route(palette):
    stops, gap = LAB_ROUTE, 46
    current = len(stops)
    a = ''
    x, y = 28, 810
    for i, (name, width) in enumerate(stops, 1):
        active, done = i == current, i < current
        h = 100 if active else 76
        d = slant(x, y-h/2, width, h, 11)
        if active:
            a += group(path(d, ink), 5, 6) + path(d, palette.accent, ink, 5)
        elif done:
            a += path(d, palette.tint, ink, 3.5)
            a += check(x+18, y-36, 17)
        else:
            a += path(d, '#fffdf7', '#b9b6b9', 2.5)
        size = 49 if active else 43
        color = ink if active else MAIN if done else '#666372'
        a += txt(x+width/2, y+size*.34, name, size, 1, color)
        x += width
        if i < len(stops):
            a += arrow(x+3, y, x+gap-3, y, MAIN if done else '#797682', 5, 16)
        x += gap
    return a


def _background(color):
    a = rect(0, 0, 1600, 900, color)
    a += path('M1002 0H1600V753H614Z', 'url(#dot)', extra='opacity=".34"')
    a += path('M0 102V0H694ZM0 663L575 750H0Z', 'url(#white)', extra='opacity=".58"')
    a += rayburst(1260, 393, 495, 515, 21, base, seed=37, inner=.63, rot=-.08)
    a += speed(1254, 397, 360, 980, 55, ink, 235, 408, width=1.4)
    return a


def _lettering(page, title, size, baseline, question, end, topics):
    # One outline of the actual title also supplies the offset black shadow.
    uid = f'chapter-title-{page}'
    shadow = f'<use href="#{uid}" x="6" y="12" color="{ink}"/>'
    outline = max(17, round(size*.15))
    face = txt(0, 0, title, size, 1, ink, 'start', 'currentColor', outline, extra=f'id="{uid}"')
    a = group(shadow + face, 59, baseline, rot=-4, extra=f'color="{base}"')
    bubble = (f'M112 307H{end-45}q58 0 122 -37l-35 51c40 27 17 94 -42 94H112'
              'C37 415 37 307 112 307Z')
    a += group(path(bubble, ink), 5, 7) + path(bubble, base, ink, 6)
    a += txt((end+115)/2, 376, question, 39)
    bullet = path('M-24 -10H-5V-23L25 0L-5 23V10H-24Z', base, ink, 5)
    rows = (505, 583, 661) if len(topics) == 3 else (527, 627)
    for y, text in zip(rows, topics):
        a += group(bullet, 92, y-14)
        a += txt(148, y, text, 45, anchor='start')
    return a


def _restored_file():
    a = paper(-115, -149, 230, 298, 68, stroke=9)
    a += path('M-75 -98H6M-75 -59H31', stroke=ink, w=12)
    a += check(0, 45, 69)
    return a


def _restore():
    a = cat(1295, 370, 1.77, 6, 'relief')
    a += group(_restored_file(), 1087, 538, rot=-12)
    a += path('M1413 627Q1369 693 1202 645', stroke=ink, w=101)
    a += use('paw', 966, 594, 1.31, -61) + use('paw', 1227, 634, 1.47, 31)
    # A broad returning arrow curls towards the clean sheet.
    turn = ('M1085 169Q971 155 964 296L932 291L970 399L1045 308L1008 301'
            'Q1000 210 1085 169Z')
    a += path(turn, hot, ink, 7)
    a += sparkle(932, 475, 40, GOLD, 10) + sparkle(890, 507, 21, base, -5)
    return a


def _reset():
    a = use('body', 1169, 303, 1.89, -10)
    a += cat(1166, 317, 1.56, -14, 'focus', body=False)
    # Pull the branch to the left. The commits still run from left to right.
    a += path('M1121 571Q998 600 956 519M1213 555L1088 520', stroke=ink, w=84)
    rope = 'M862 567Q885 513 943 513L1188 516'
    a += path(rope, stroke=ink, w=23) + path(rope, stroke=GOLD, w=10)
    a += use('paw', 945, 512, 1.11, -10) + use('paw', 1076, 515, 1.15, 4)
    a += rect(1159, 459, 257, 114, base, ink, 6, 18)
    a += branch_label(Branch('main', '5', 1288, 516, 225, 82, 49), True)
    a += path('M1552 500H1490V469L1428 516L1490 563V532H1552Z', hot, ink, 7)
    a += path('M1448 442H1528M1422 421H1567M1398 400H1479', stroke=ink, w=7)
    a += path('M1071 657H1505', stroke=base, w=38)
    for x in (1071, 1288, 1505):
        a += circle(x, 657, 52, base)
        node = circle(x, 657, 45, MAIN, ink, 5)
        node += circle(x, 657, 35, 'none', base, 4)
        if x != 1071:
            node += arrow(x-170, 657, x-47, 657, MAIN, 10, 32)
        a += group(node, extra='opacity=".48"') if x == 1505 else node
    a += arrow(1288, 575, 1288, 610, ACTIVE, 9, 25)
    return a


def _change(added):
    # Opposite changes on two separate snapshots.
    a = rect(-106, -128, 212, 256, base, ink, 8)
    a += rect(-83, -104, 166, 155, '#95f3d2' if added else light, ink, 7)
    a += path('M-48 -26H48'+('M0 -74V22' if added else ''), stroke=ink, w=22)
    a += path('M-50 90H50', stroke=ink, w=9)
    return a + circle(0, 90, 22, MAIN, ink, 6)


def _revert():
    a = use('body', 1198, 300, 1.68, -1)
    a += cat(1198, 305, 1.56, -5, 'teach', body=False)
    for added, x, angle in ((True, 1035, -10), (False, 1407, 10)):
        a += group(_change(added), x, 545, rot=angle)
        a += use('paw', x+(-82 if added else 82), 620, 1.25, -32 if added else 32)
    a += path('M1179 569H1220V544L1265 584L1220 624V599H1179Z', base)
    a += sparkle(1511, 429, 50, GOLD, 8) + sparkle(1557, 387, 23, base, -3)
    return a


def _tag():
    a = cat(1114, 357, 1.72, -10, 'wink')
    a += path('M1277 629Q1421 631 1459 350', stroke=ink, w=96)
    # The cord passes through the gold label and loops over the raised paw.
    cord = 'M1459 540Q1340 346 1459 325'
    a += path(cord, stroke=ink, w=16) + path(cord, stroke=base, w=6)
    a += label(VERSION, 1305, 573, w=449, h=190, fs=105, right=True, angle=-12)
    cord = 'M1459 541Q1525 386 1459 325'
    a += path(cord, stroke=ink, w=16) + path(cord, stroke=base, w=6)
    a += use('paw', 1459, 325, 1.46, 21)
    a += use('paw', 1057, 609, 1.41, -24)
    a += sparkle(1514, 504, 44, base, 8) + sparkle(1550, 461, 22, GOLD, -8)
    a += sparkle(1397, 207, 40, GOLD, 6)
    return a


def _finale():
    # A last snapshot of the team. The two paws reach over the photo border.
    a = rect(-337, -248, 692, 520, ink)
    a += rect(-347, -259, 694, 520, base, ink, 9)
    a += rect(-323, -235, 646, 410, '#88e6d7', ink, 7)
    a += rect(-319, -231, 638, 402, 'url(#white)', extra='opacity=".68"')
    team = person('min', 'smile', -191, -141, 1.40, 5)
    team += person('kong', 'smile', 191, -141, 1.43, -5)
    team += cat(0, 73, 1.09, -8, 'wink')
    a += clip('portrait', 'M-320 -335H320V172H-320Z', team)
    a += use('paw', -126, 176, 1.09, -12) + use('paw', 139, 177, 1.1, 14)
    a += path('M-68 218H68', stroke=ink, w=9)
    a += circle(0, 218, 25, MAIN, ink, 5) + circle(0, 218, 16, 'none', base, 3)
    a += sparkle(-5, -226, 54, GOLD, -5) + sparkle(35, -267, 23, base, 9)
    a += sparkle(-311, 43, 40, GOLD, 8) + sparkle(312, 25, 37, hot, -12)
    return group(a, 1236, 421, .94, 3.5)


# Illustration, paper colour, title size, baseline and right end of the
# speech line. Allow for Thai marks and keep the tail clear of the whiskers.
COVERS = {
    3: (_restore, '#ffcf54', 146, 232, 848),
    4: (_reset, '#b6a2ff', 158, 235, 793),
    5: (_revert, '#ff83b2', 156, 236, 815),
    6: (_tag, '#8fbaff', 166, 235, 752),
    8: (_finale, LAB.accent, 102, 220, 777),
}


def divider(number, page, title, question, topics):
    # The page modules still pass the original illustration IDs.
    scene, paper_color, size, baseline, end = COVERS[number]
    a = _background(paper_color)
    a += scene()
    a += _lettering(page, title, size, baseline, question, end, topics)
    current = None if theme(page) == LAB else ROUTE.index(title.removeprefix('git ')) + 1
    if current:
        label = path(slant(-176, -31, 352, 62, 12), ink)
        label += txt(0, 14, f'หัวข้อที่ {current} จาก {len(ROUTE)}', 40, 1, base)
        a += group(label, 236, 58, rot=-4)
    a += _route(current, theme(page))
    return a + badge(page)


# The subjects inside a command, each opening its own page: 6-8 and 11-14.
RESTORE = (
    ('ไฟล์ในโฟลเดอร์', 'ยกเลิกการแก้ไขไฟล์', 92, 'แก้ไฟล์ผิด จะให้กลับเป็นเหมือนเดิมได้อย่างไร',
     ('git restore <file>', 'git restore .'), 'file-oops'),
    ('Staging Area', 'นำออกจาก Staging Area', 70, 'git add ผิดไฟล์ จะนำออกได้อย่างไร',
     ('git restore --staged <file>',), 'staged-oops'),
    ('commit เก่า', 'นำไฟล์จาก commit เก่า', 78, 'จะนำไฟล์จาก commit เก่ากลับมาได้อย่างไร',
     ('git restore --source=HEAD~N <file>', 'git restore --source=HEAD~N .'), 'source-look'),
)


RESET = (
    ('แก้และรวม', 'แก้ไขและรวม commit', 78, 'commit ไปแล้ว จะแก้ไขใหม่ได้อย่างไร',
     ('git reset --soft <commit>',), 'soft-oops'),
    ('แยก', 'แยก commit', 104, 'หนึ่ง commit มีสองเรื่อง จะแยกได้อย่างไร',
     ('git reset <commit>',), 'split-mixed'),
    ('ทิ้งและย้าย', 'ทิ้งและย้าย commit', 86, 'commit ผิด จะนำออกจาก main ได้อย่างไร',
     ('git reset --hard <commit>',), 'hard-oops'),
    ('กู้คืน', 'กู้คืน commit', 104, 'ถอยเกินไป จะนำ commit กลับมาได้อย่างไร',
     ('git reset --hard origin/main', 'git reflog'), 'lost'),
)
REVERT = (
    ('ยกเลิก', 'ยกเลิก commit ที่ผิด', 84, 'โปรแกรมอ่านผิด จะหาและยกเลิกได้อย่างไร',
     ('git revert <commit>',), 'letter-wrong'),
    ('เทียบ reset', 'เหตุใดไม่ใช้ git reset', 78, 'commit ที่ push แล้ว ใช้ git reset ได้หรือไม่',
     ('git reset --hard <commit>', 'git push'), 'push-denied'),
    ('นำกลับมา', 'นำกลับมาและตรวจสอบ', 76, 'ยกเลิกไปแล้ว จะนำกลับมาได้อย่างไร',
     ('git revert <commit R>', 'git revert --no-commit <commit>'), 'rev-plus'),
    ('conflict', 'แก้ไข conflict', 100, 'git revert แล้วเกิด conflict ทำอย่างไร',
     ('git revert --continue', 'git revert --abort'), 'conflict'),
)
TAG = (
    ('กำหนด', 'กำหนด version', 100, 'จะเรียกชื่องานที่พร้อมส่งมอบว่าอะไร',
     ('git tag -a v1.0 -m "..."', 'git tag -n'), 'tag-ready'),
    ('เทียบ', 'เปรียบเทียบ version', 84, 'version ใหม่ต่างจากเดิมอย่างไร',
     ('git log v0.1..v1.0', 'git diff v0.1 v1.0'), 'tag-compare'),
    ('ส่ง', 'ส่ง tag ไปยัง GitHub', 78, 'git push ส่ง tag ไปด้วยหรือไม่',
     ('git push origin <name>', 'git push origin --tags'), 'tag-sent'),
    ('พักงาน', 'พักงานที่ยังไม่เสร็จ', 84, 'มีงานค้าง แต่ต้องไปแก้ version เดิม',
     ('git stash', 'git stash pop'), 'stash-phone'),
    ('แก้ไข', 'แก้ไข version เดิม', 86, 'version ที่ส่งมอบแล้วมีข้อผิดพลาด',
     ('git switch -c fix-v1.0 v1.0', 'git merge fix-v1.0'), 'fix-old'),
)
SUBJECTS = {'restore': (RESTORE, '#ffcf54'), 'reset': (RESET, '#b6a2ff'), 'revert': (REVERT, '#ff83b2'),
            'tag': (TAG, '#8fbaff')}


def subject(number, page, topic='restore'):
    """A card before each subject, so the class sees that the topic changes."""
    subjects, paper_color = SUBJECTS[topic]
    _, title, size, question, commands, scene = subjects[number-1]
    a = _background(paper_color)
    photo = rect(-292, -268, 584, 546, ink) + rect(-302, -280, 604, 560, base, ink, 7)
    photo += clip(f'subject-{number}', 'M-284 -262H284V262H-284Z',
                  group(use('pic-'+scene), -284, -264, 1.2)) + rect(-284, -262, 568, 524, 'none', ink, 6)
    a += group(photo, 1222, 408, rot=3)
    a += _lettering(page, title, size, 226, question, 838, ())
    for i, command in enumerate(commands):
        y = 470 + 104*i
        a += path(slant(62, y, 800, 84, 14), ink)
        a += path(f'M100 {y+26}l16 16-16 16', stroke=hot, w=7)
        a += code(134, y+55, command, 34 if max(map(len, commands)) > 30 else 40, base, anchor='start')
    tab = path(slant(-262, -31, 524, 62, 12), ink)
    tab += txt(0, 14, f'git {topic} · เรื่องที่ {number} จาก {len(subjects)}', 38, 1, base)
    a += group(tab, 322, 58, rot=-4)
    a += path('M-5 743L1605 716V906H-5Z', base, ink, 7)
    stride = 1500//len(subjects)
    for i, (name, *_) in enumerate(subjects, 1):
        x, y, active, done = 34+stride*(i-1), 809, i == number, i < number
        color = ink if active else MAIN if done else '#595765'
        h = 108 if active else 90
        d = slant(x, y-h/2, stride-50, h, 15)
        if active:
            a += group(path(d, ink), 6, 7)
        a += path(d, hot if active else light if done else '#fffdf7', ink if active else color, 5 if active else 3.5)
        a += circle(x+54, y, 29, GOLD if active else base, color, 4) + code(x+54, y+13, str(i), 37, color)
        a += txt(x+(stride+24)/2, y+15, name, 36 if name == 'เทียบ reset' else 44 if active else 41, 1, color)
        if i < len(subjects):
            a += arrow(x+stride-43, y, x+stride-6, y, MAIN if done else '#797682', 6, 21)
    return a + badge(page)
