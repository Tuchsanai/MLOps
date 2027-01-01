from art import *
from lab import check, cross, divider

TITLE = 'LAB 1: การกู้คืนไฟล์ด้วย git restore'
QUESTION = 'ข้อผิดพลาดใน LAB นี้เกิดขึ้นในสถานะใด'
ANSWER = 'ก่อน commit ทั้งหมด จึงแก้ไขได้ด้วย git restore'
HINT_ABOUT = 'แนะนำ LAB 1 ซึ่งฝึกแก้ไขข้อผิดพลาดที่เกิดขึ้นก่อนการสร้าง commit'
HINT_STEPS = [
    'แถบด้านล่างแสดงลำดับของ LAB ทั้งสี่ โดยสีชมพูเข้มคือ LAB ปัจจุบัน ภาพด้านบนแสดงการคืนไฟล์ที่สูญหาย',
]
STEPS = 1
SECTION = 'LAB 1'  # starts here


def document(missing):
    outline = 'M-161 -104H111L161 -54V104H-161Z'
    a = path(outline, base, ink, 6, 'stroke-dasharray="13 11"' if missing else '')
    if not missing:
        a += path('M111 -104V-54H161Z', light, ink, 5)
        a += path('M-128 -65H41M-128 38H53M-128 68H9', stroke=ink, w=7)
    a += code(0, 1, 'postcodes.txt', 33)
    a += cross(0, 57, 30) if missing else check(106, 53, 34)
    return a


def render(step):
    a = path('M0 165H798L693 560H0Z', light)
    a += path('M0 165H798L693 560H0Z', 'url(#white)')
    a += path('M798 165L693 560', stroke=ink, w=8)
    a += use('min', 220, 339, 1.36, 8) + use('laptop', 243, 530, 1.09, -4)
    a += exclaim(375, 232, .58, 15, hot)
    a += group(document(True), 535, 376, 1, -4)
    a += clip('burst', 'M798 165H1590V560H693Z',
              rayburst(1160, 410, 493, 341, 20, base, inner=.69) +
              speed(1160, 400, 292, 718, 66, width=1.6))
    a += use('kong', 1435, 315, 1.12, -10)
    a += cat(943, 339, .99, -6, 'teach')
    a += group(document(False), 1203, 428, 1, 3)
    a += use('paw', 1044, 466, .91, -37) + use('paw', 915, 518, 1, 10)
    # Kong supports the far edge of the recovered sheet.
    a += path('M1446 507Q1422 533 1386 517L1367 500L1387 456L1426 469',
              '#ff9c3f', ink, 5)
    a += path('M1389 460Q1381 435 1362 442L1347 449Q1334 455 1343 468'
              'Q1334 479 1344 488Q1343 501 1356 502L1382 498L1395 478Z',
              '#ffd7b1', ink, 5)
    a += path('M1343 468L1361 462M1344 488L1362 481', stroke=ink, w=4)
    a += sparkle(1189, 250, 45, hot, 6) + sparkle(1237, 282, 21, base, -4)
    a += group(path('M-68 -23H4V-58L79 0L4 58V23H-68Z', hot, ink, 7), 752, 355, .78, -9)
    return divider(TITLE, int(__name__[-2:]), 1, 'คืนไฟล์ที่ลบหรือเขียนทับ และนำไฟล์ออกจาก Staging Area',
                   a, fs=64, length=1228)
