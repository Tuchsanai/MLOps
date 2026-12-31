from art import *
from sources import DIGITS
from story import flow, mark, pixels, postmaster, reading, revision, test_scene, timeline, zoom

TITLE = 'commit ใดทำให้ผลการอ่านเปลี่ยนไป?'
QUESTION = 'เหตุใด commit 9 จึงอ่านผิดด้วย ทั้งที่เพิ่มเพียงพื้นที่ Phaya Thai'
ANSWER = ('commit 9 พัฒนาต่อจาก commit 8 จึงมี code ที่ผิดพลาดรวมอยู่ด้วย '
          'ส่วนการถอยไปยัง commit เดิมใช้การย้าย HEAD ซึ่งอธิบายในหัวข้อ HEAD')
CAPTIONS = [
    'commit 9 อ่านผิด แต่ commit ใดเป็นสาเหตุ',
    'ถอยไปรัน code ของ commit 8 ผลยังผิด',
    'ถอยไปรัน code ของ commit 7 ผลถูกต้อง',
    'commit 7 ถูกแต่ commit 8 ผิด แสดงว่า commit 8 เป็นสาเหตุ',
]
STEPS = len(CAPTIONS)


def explanation():
    # Compare the fourth handwritten digit with what remains after clean.py.
    original = DIGITS[3]
    predicted = reading(8).split()[1][3]
    a = postmaster('inspect') + zoom(8, 430)
    a += rect(466, 430, 384, 51, hot, ink, 5, 8)
    a += code(658, 466, revision(8)[2], 30)
    for x, threshold in ((215, 1), (658, 14)):
        a += rect(x-71, 496, 142, 142, WHITE, ink, 5, 8)
        a += pixels(original, x-64, 503, 16, threshold)
    a += txt(215, 680, f'ลายมือเลข {original["digit"]}', 31, 1)
    a += txt(658, 680, 'หลังเก็บเฉพาะพิกเซลที่มีค่าตั้งแต่ 14', 30, 1)
    a += flow(334, 540, 567) + flow(777, 971, 567)
    a += rayburst(1080, 558, 118, 86, 13, hilite, seed=8)
    a += code(1080, 606, predicted, 139, ink, stroke=base, sw=8)
    a += mark(1147, 504, False, 27)
    a += txt(1080, 680, f'ถูกอ่านเป็น {predicted}', 31, 1)
    return a


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1148, 63, f'{step}/{STEPS}')
    if step < STEPS:
        n = 10-step
        o += timeline(test_scene(n), selected=n, tested=range(9, n-1, -1))
    else:
        o += timeline(explanation(), selected=8, tested=(9, 8, 7))
    return o + takeaway(CAPTIONS[step-1], 1350, 36, .83, question=step == 1)
