from art import *
from people import person
from story import COMMITS, SCENE, postmaster, revision, test_scene, timeline

TITLE = 'โครงการนี้มีทั้งหมดกี่ commit?'
QUESTION = 'commit ที่ผิดพลาดต้องเป็น commit ล่าสุดเสมอหรือไม่'
ANSWER = 'ไม่จำเป็น ข้อผิดพลาดอาจเกิดก่อนหน้านั้นและส่งผลต่อเนื่องมาถึง commit ล่าสุด'
CAPTIONS = [
    'โครงการนี้มีทั้งหมด 9 commit: ก้อง 6 รายการ และมิน 3 รายการ',
    'เมื่อรัน code ของ commit 9 โปรแกรมอ่าน 10520 เป็น 10530 จดหมายจึงไปผิดพื้นที่',
    'บทนี้เริ่มจากทำความรู้จักแต่ละ commit แล้วเลือกคำสั่งเพื่อแก้ไข',
]
STEPS = len(CAPTIONS)


def owners():
    # Each bracket spans just the commits made by the author below it.
    a = path(SCENE, light)
    a += path('M945 411H1560V710H918Z', hilite)
    a += path(SCENE, 'url(#white)', extra='opacity=".74"')
    for first, last, x, portrait in ((1, 6, 338, 654), (7, 9, 1354, 1079)):
        kong = first == 1
        left, right = COMMITS[first-1].x, COMMITS[last-1].x
        a += path(f'M{left} 382V396H{right}V382', stroke=NAVY, w=5)
        a += rayburst(portrait, 598, 174 if kong else 134, 172, 17, base, seed=first)
        a += person('kong' if kong else 'min', 'neutral' if kong else 'smile',
                    portrait, 568, 1.15, -6 if kong else 5)
        d = slant(-145, -48, 290, 96, 14)
        label = group(path(d, ink), 6, 7) + path(d, base, ink, 5)
        label += txt(0, 17, f'{last-first+1} commit', 49, 1, NAVY)
        a += txt(x, 523, revision(first)[0], 65, 1)
        a += group(label, x, 608, 1, -3 if kong else 3)
    return a + path('M35 411H1555M945 411L918 710', stroke=ink, w=5)


def questions():
    a = postmaster('inspect')
    for i, (x, w, label) in enumerate(((388, 577, 'commit ใดผิดพลาด'), (943, 440, 'แก้ไขอย่างไร'))):
        d = slant(-w/2, -62, w, 124, 22)
        panel = group(path(d, ink), 8, 9) + path(d, base if i == 0 else hot, ink, 6)
        panel += txt(-30, 15, label, 41, 1)
        panel += group(txt(0, 24, '?', 78, 1, hot if not i else base, stroke=ink, sw=6),
                       w/2-66, -7, 1, 9)
        a += part(f'goal-{i}', group(panel, x, 553, 1, -3 if not i else 3), i*140, 'pop')
    return a


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1010, 68, f'{step}/{STEPS}')
    if step == 1:
        o += timeline(owners())
    elif step == 2:
        o += timeline(test_scene(9), selected=9, tested=(9,))
    else:
        o += timeline(questions())
    return o + takeaway(CAPTIONS[step-1], 1450, 35, .85)
