from art import *
from graph import HALO, HISTORY, arrow, graph, line
from sources import DIGITS
from story import CENTRES, RUN, changed_files, handwriting, pixels, revision

TITLE = 'แต่ละ commit เปลี่ยนแปลงสิ่งใด?'
QUESTION = 'จาก 9 commit นี้ รายการใดมีโอกาสทำให้การอ่านตัวเลขเปลี่ยนไป เพราะเหตุใด'
ANSWER = 'commit 3 และ 8 เพราะแก้ไข clean.py ซึ่งเตรียมภาพก่อนอ่าน จึงต้องทดสอบทีละ commit'
CAPTIONS = [
    'commit 1–3 สร้างโปรแกรมให้อ่านรหัสบนซองได้',
    'commit 4–6 เพิ่มเอกสารและพื้นที่ปลายทาง',
    'commit 7–9 เป็นงานของมิน และ commit 9 รวมงานของทุก commit ก่อนหน้า',
]
STEPS = len(CAPTIONS)
DESCRIPTIONS = (
    'สร้างโปรแกรมอ่านตัวเลข', 'อ่านรหัสบนซองและระบุพื้นที่', 'ปรับค่าความเข้มของภาพ',
    'เพิ่มเอกสารของโครงการ', 'เพิ่มพื้นที่ 10500 Bang Rak', 'เพิ่มวิธีใช้งานโปรแกรม',
    'เพิ่มพื้นที่ 10110 Khlong Toei', 'เก็บเฉพาะหมึกเข้มก่อนอ่าน', 'เพิ่มพื้นที่ 10400 Phaya Thai',
)
MAP = 'M65 158H1556L1549 276H58Z'
CARD = 'M-230 314H249L230 700H-249Z'


def overview(first):
    # Expand just the selected third of the map into three cards.
    left = CENTRES[first-1]-81 if first > 1 else 54
    right = CENTRES[first+1]+81 if first < 7 else 1565
    cone = f'M{left-5} 276H{right-5}L1553 318H57Z'
    a = part('zoom', path(cone, light) + path(cone, 'url(#screen)', extra='opacity=".31"'))
    strip = f'M{left+6} 152H{right+6}L{right-5} 282H{left-5}Z'
    b = part('range', path(strip, hilite, ink, 5))
    b += graph('history', line(CENTRES, 202, 29, fs=21), [])
    return a + boxdraw(MAP, b, 'map', WHITE, 6)


def sample(digit, x, threshold=1):
    tile = rect(-54, -54, 108, 108, WHITE, ink, 5, 7)
    return group(tile + pixels(digit, -48, -48, 12, threshold), x)


def pin(x, y, s=1):
    sign = path('M0 41C-7 29 -33 5 -33 -14A33 33 0 1 1 33 -14C33 5 7 29 0 41Z', hot, ink, 5)
    return group(sign + circle(0, -14, 13, base, ink, 4), x, y, s)


def area(n):
    # Each new area adds one destination to the same folded street map.
    number = DESCRIPTIONS[n-1].split()[1]
    paper = 'M-119 -44L-42 -64L43 -44L119 -66V40L43 62L-42 42L-119 64Z'
    a = path(paper, '#b9ede3', ink, 5)
    roads = path('M-42 -64L43 -44V62L-42 42Z', '#94d8d1')
    roads += path('M-124 -19L-42 -1L46 -22L132 -7M-78 -67L-49 69M65 -73L95 58',
                  stroke=base, w=12)
    roads += path('M-42 -64V42M43 -44V62', stroke=NAVY, w=2, extra='opacity=".4"')
    a += clip(f'area-{n}', paper, roads)
    px = {5: -65, 7: 0, 9: 65}[n]
    a += pin(px, -24, 1.08)
    a += rect(-76, 18, 152, 58, base, ink, 4, 5) + code(0, 61, number, 38, NAVY)
    add = circle(0, 0, 24, MAIN, ink, 4) + path('M-12 0H12M0 -12V12', stroke=WHITE, w=6)
    return a + group(add, 114 if n != 9 else -114, -43)


def scale_pixels():
    a = ''
    for x, shade, value in ((-88, WHITE, 0), (0, '#88868f', 8), (88, ink, 16)):
        for y, label in ((-49, str(value)), (49, f'{value/16:g}')):
            a += rect(x-37, y-26, 74, 52, shade, ink, 4, 6)
            a += code(x, y+10, label, 30, base if value == 16 else ink)
        a += arrow(x, -19, x, 20, NAVY, 5, 17)
    return a


def illustration(n):
    if n == 1:
        a = cat(59, 6, .57, -4, 'check')
        return a + group(sample(DIGITS[2], 0), -82, 5, 1, -7)
    if n == 2:
        a = group(handwriting(), -52, 1, .55, -7)
        a += arrow(42, 0, 81, 0, NAVY, 5, 18)
        return a + pin(117, 0, .93)
    if n == 3:
        return scale_pixels()
    if n == 4:
        a = cat(60, 9, .54, 7, 'idea')
        paper = path('M-62 -72H26L62 -36V72H-62Z', base, ink, 5)
        paper += path('M26 -72V-36H62Z', hot, ink, 4)
        paper += path('M-42 -39H4', stroke=MAIN, w=12)
        paper += path('M-42 -9H40M-42 12H26M-42 33H37M-42 52H3', stroke=ink, w=5)
        return a + group(paper, -55, 0, .96, -9) + use('paw', 8, 39, .69, -16)
    if n == 6:
        a = rect(-115, -68, 230, 136, NAVY, ink, 6, 8)
        a += path('M-97 -45l12 10-12 10', stroke=hot, w=5)
        interpreter, script = RUN.split()
        a += code(-12, -23, interpreter, 30, base)
        a += code(0, 33, script, 30, base)
        a += circle(110, -40, 31, MAIN, ink, 5) + path('M101 -56L125 -40L101 -24Z', base)
        return a
    if n == 8:
        # The same handwritten 5 as in card 1, before and after clean.py's cutoff.
        return (sample(DIGITS[2], -86) + arrow(-22, 0, 22, 0, NAVY, 6, 20)
                + sample(DIGITS[2], 86, threshold=14))
    return area(n)


def clock(time):
    hour, minute = map(int, time.split(':'))
    a = circle(0, 0, 13, base, NAVY, 3)
    a += group(path('M0 0V-7', stroke=NAVY, w=3), rot=30*hour+.5*minute)
    a += group(path('M0 0V-10', stroke=NAVY, w=2.5), rot=6*minute)
    return group(a, -200, 452) + code(-138, 462, time, 28, NAVY)


def files(n):
    names = changed_files(n)
    a = rect(-260, 628, 520, 80, NAVY)
    fs = 26 if len(names) == 2 else 30
    widths = [len(name)*fs*.60 + 38 for name in names]
    x = -10-(sum(widths)+20*(len(names)-1))/2
    for name, width in zip(names, widths):
        icon = path('M0 -15H14L24 -5V16H0Z', base, base, 2)
        icon += path('M14 -15V-5H24M5 2H18M5 9H16', stroke=NAVY, w=2)
        a += group(icon, x, 663) + code(x+36, 663+fs*.35, name, fs, base, anchor='start')
        x += width+20
    return a


def card(n, x):
    _, when, message = revision(n)
    d = 'M-70 306H260V491H-80Z'
    pic = path(d, light) + path(d, 'url(#white)') + group(illustration(n), 82, 403)
    a = clip(f'picture-{n}', d, pic) + path('M-70 306L-80 491M-250 491H250', stroke=ink, w=5)
    # The hash is already visible on the map. Keep only the number and time here.
    color = HISTORY[str(n)][2]
    a += circle(-156, 377, 51, HALO[color]) + circle(-156, 377, 46, color)
    a += circle(-156, 377, 42, 'none', WHITE, 2, 'stroke-opacity=".42"')
    a += code(-156, 392, str(n), 43, WHITE) + clock(when.split()[-1])
    a += txt(-3, 551, DESCRIPTIONS[n-1], 33 if n in (7, 9) else 36, 1)
    a += code(-5, 600, message, 26 if n == 2 else 28, NAVY)
    a += files(n)
    return group(boxdraw(CARD, a, f'card-{n}', WHITE), x, extra=f'data-revision="{n}"')


def render(step):
    first = 3*step-2
    o = header(TITLE, int(__name__[-2:]), 1107, 67, f'{step}/{STEPS}')
    o += overview(first)
    for i, x in enumerate((288, 795, 1302)):
        n = first+i
        o += part(f'card-{n}', card(n, x), 65*i, 'reveal')
    return o + takeaway(CAPTIONS[step-1], 1390, 36, .81)
