from art import *
from graph import Commit, HALO, arrow, fork
from lab4 import STABLE
from story import envelope
from people import person
from release import GOLD, tag

TITLE = 'สรุป Git ทั้งสามสัปดาห์'
QUESTION = 'เหตุใด Git เพียงอย่างเดียวจึงไม่เพียงพอสำหรับโครงการ Machine Learning'
ANSWER = 'ผลลัพธ์ขึ้นอยู่กับข้อมูลและโมเดลด้วย ซึ่งมีขนาดใหญ่และต้องบันทึกผลการทดลองแยกต่างหาก'
HINT_ABOUT = 'สรุปบทบาทของ Git จากการศึกษาทั้งสามสัปดาห์ และความเชื่อมโยงกับเครื่องมือในสัปดาห์ถัดไป'
HINT_STEPS = [
    'แต่ละช่องแสดงหัวข้อและคำสั่งหลักของสัปดาห์นั้น ข้อความด้านล่างระบุว่า Git ดูแล version ของ code ส่วนข้อมูลและโมเดลใช้เครื่องมืออื่น',
]
STEPS = 1
WEEKS = [
    ('Week 02', 'บันทึกและแบ่งปันงาน', 'git commit', 'git push'),
    ('Week 03', 'พัฒนาแบบแยก branch', 'git switch', 'git merge'),
    ('Week 04', 'แก้ไขและกำหนด version', 'git revert', 'git tag'),
]
CLOSING = 'Git บันทึก version ของ code ส่วนข้อมูลและโมเดลใช้ DVC และ MLflow ในสัปดาห์ถัดไป'


def finale():
    palette = theme(int(__name__[-2:]))
    a = rect(0, 0, 1600, 900, palette.accent)
    a += path('M0 0H352L96 340H0ZM761 0H1600V370H513Z', 'url(#dot)', extra='opacity=".46"')
    a += rayburst(1123, 263, 568, 405, 24, base, seed=84, inner=.71)
    a += speed(1116, 264, 288, 600, 42, start=205, end=365, seed=11, width=1.4)
    a += path('M-5 431L1605 311V910H-5Z', base, ink, 7)
    a += path('M0 421L1600 340V776H0Z', f'url(#{palette.screen})', extra='opacity=".37"')
    # Echo the hand-lettered cover and the letter in the opening case study.
    title = ''
    for x, y, size, line in [(0, 0, 111, 'สรุป Git'), (0, 145, 89, 'ทั้งสามสัปดาห์')]:
        title += txt(x+5, y+12, line, size, 1, ink, 'start', ink, 18)
        title += txt(x, y, line, size, 1, ink, 'start', base, 16)
    a += group(title, 47, 161, 1, -4)
    a += group(envelope(), 565, 92, .54, -15)
    a += path('M497 160l-20 25M516 166l-8 19M535 164l-2 10', stroke=ink, w=6)
    team = person('min', 'thumbs_up', 742, 205, 1.20, 6)
    team += person('kong', 'thumbs_up', 1453, 235, 1.11, -6)
    team += cat(1106, 191, 1.05, 3, 'wink')
    a += clip('portraits', 'M580 0H1600V338H580Z', team)
    a += sparkle(912, 104, 47, GOLD, 9) + sparkle(951, 51, 20, base, -10)
    a += sparkle(1295, 91, 38, hot, -6) + sparkle(1337, 67, 16, GOLD)
    a += badge(int(__name__[-2:]))
    return a


def dot(x, y, r=32, color=MAIN, symbol=''):
    a = circle(0, 0, r+5, HALO[color]) + circle(0, 0, r, color)
    a += circle(0, 0, r-4, 'none', WHITE, 2, 'stroke-opacity=".5"')
    if symbol:
        a += path(symbol, stroke=WHITE, w=6)
    return group(a, x, y)


def share():
    a = dot(-171, 0) + dot(-45, 0)
    a += arrow(-139, 0, -77, 0, MAIN, 5, 18)
    a += path('M-13 0H36', stroke=NAVY, w=5, extra='stroke-dasharray="6 10"')
    a += arrow(37, 0, 63, 0, NAVY, 5)
    cloud = path('M-45 39C-97 39 -99 -25 -54 -30C-33 -90 45 -73 48 -29'
                 'C101 -28 98 39 48 39Z', '#def4fc', ink, 5)
    cloud += path('M-10 26V-7H-32L0 -40L32 -7H10V26Z', hot, ink, 4)
    a += group(cloud, 144, 5, .89) + sparkle(197, -47, 18, GOLD, 9)
    return a


def merge():
    # Use the same rim-to-rim Bézier curves and lane colours as the hotfix graph.
    left, branch, right = Commit('6', -167, -23, 30), Commit('F', 0, 42, 28), Commit('M', 167, -23, 30)
    a = dot(left.x, left.y, 30) + dot(0, -23, 28) + dot(right.x, right.y, 30)
    a += dot(branch.x, branch.y, 28, SIDE)
    a += arrow(-137, -23, -28, -23, MAIN, 5) + arrow(28, -23, 137, -23, MAIN, 5)
    return a + fork(left, branch, SIDE) + fork(branch, right, SIDE)


def release():
    latest = Commit('20@lab', 15, 0, 32)
    a = dot(-186, 0, symbol='M-13 0H13M0 -13V13') + dot(-86, 0, symbol='M-13 0H13')
    a += arrow(-154, 0, -118, 0, MAIN, 5) + arrow(-54, 0, -17, 0, MAIN, 5)
    a += dot(15, 0, symbol='M-13 0L-3 10L14 -10')
    a += tag('final', STABLE, latest, 149, 15, w=152, h=68, fs=34)
    return a + sparkle(96, -40, 23, GOLD, -8)


def stage(i, x):
    _, title, first, second = WEEKS[i]
    bg = 'M-227 372H253L230 704H-250Z'
    a = path('M-266 413H-123L-261 541ZM103 655L258 545V705H97Z', 'url(#aqua)', extra='opacity=".2"')
    a += txt(0, 472, title, 36, 1)
    a += group((share, merge, release)[i](), -5, 553)
    a += rect(-266, 642, 542, 76, NAVY)
    size = 32
    middle = -11+(len(first)-len(second))*size*.612/2
    a += code(middle-24, 683, first, size, base, anchor='end')
    a += circle(middle, 673, 6, hot) + code(middle+24, 683, second, size, base, anchor='start')
    return group(boxdraw(bg, a, 'week-'+str(i), WHITE), x)


def route():
    # An uninterrupted, three-colour arrow runs across the three miniatures.
    a = ''
    for i, x in enumerate((286, 798, 1310)):
        a += stage(i, x)
    for i, x in enumerate((286, 798, 1310)):
        body = ('M-278 338H223L271 378L223 418H-278L-230 378Z' if i else
                'M-232 338H223L271 378L223 418H-248Z')
        if i:
            a += group(path('M-296 338h26l48 40-48 40h-26l48-40Z', ink), x)
        strip = path(body, [NAVY, MAIN, hot][i], ink, 6)
        strip += txt(9, 395, WEEKS[i][0], 47, 1, base if i < 2 else ink)
        a += group(strip, x)
    a += use('paw', 1007, 328, .95, -13) + use('paw', 1205, 328, .95, 15)
    return a


def render(step):
    return finale() + route() + takeaway(CLOSING, 1392, 32, .75)
