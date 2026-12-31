from art import *
from graph import Branch, Commit, Head, graph, line

TITLE = 'git reset ต่างจากการย้าย HEAD อย่างไร?'
QUESTION = 'เหตุใดจึงควรใช้ git reset เฉพาะกับ commit ที่ยังไม่ได้ push'
ANSWER = 'commit ที่ถอยไปแล้วยังอยู่ใน repository ของผู้ร่วมงาน history ของแต่ละคนจึงไม่ตรงกัน'
STEPS = 3
SECTION = 'git reset'  # starts here
CAPTIONS = [
    'หลังแต่ละคำสั่ง main จะชี้ commit ใด',
    'git switch --detach ย้ายเฉพาะ HEAD',
    'git reset ย้าย branch pointer ด้วย ทำให้ commit 6 ไม่อยู่ใน history ของ main',
]


def time_label(x, y, label, fill):
    # Tabs follow the slanted left edge, even when the answer is covered.
    tab = path('M-82 -28H51L38 28H-82Z', fill, ink, 4)
    return group(tab+txt(0, 11, label, 31, 1), x, y)


def start(key, revealed, reset):
    a = rect(27, 161, 777, 176, light)+rect(27, 161, 777, 176, 'url(#white)')
    pose = ('wink' if reset else 'teach') if revealed else ('worry' if reset else 'curious')
    a += cat(246, 277, .6, -6 if reset else 5, pose, body=False, key=key+'-teacher')
    a += time_label(116, 237, 'ก่อน', base)
    a += graph(key+'-start', [Commit('6', 707, 237, 34, 22)],
               [Branch('main', '6', 568, 237, 127, 50, 28)], Head('main', 402, 237, 125, 54, 31))
    cmd = 'git reset --hard HEAD~1' if reset else 'git switch --detach HEAD~1'
    a += rect(28, 333, 775, 79, NAVY)
    a += code(415, 385, cmd, 36, base)
    a += use('paw', 198, 331, .52, -5)+use('paw', 304, 331, .55, 8)
    return a


def result(key, reset):
    commits = line([255, 455, 655], 586, 38, first=4, fs=24)
    if reset:
        main = Branch('main', '5', 455, 480, 141, 54, 30)
        head = Head('main', 255, 480)
    else:
        main = Branch('main', '6', 655, 480, 141, 54, 30)
        head = Head('5', 455, 480)
    a = path('M24 411H220L20 520Z', 'url(#aqua)', extra='opacity=".20"')
    a += graph(key+'-result', commits, [main], head)
    if reset:
        # The link and node are still there, but main no longer reaches them.
        a += path('M493 533H734V681H521V633H493Z', WHITE, extra='opacity=".63"')
    return a


def panel(reset, revealed):
    key = 'reset' if reset else 'detach'
    frame = 'M69 177H790L762 698H41Z'
    a = start(key, revealed, reset)
    if revealed:
        a += part(key+'-answer', result(key, reset), effect='reveal')
    else:
        a += cover_panel('M29 412H788V704H29Z', 408, 553, .89)
    a += time_label(103, 480, 'หลัง', '#b4f6dc')
    return boxdraw(frame, a, key+'-frame', WHITE)


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1203, 58, f'{step}/{STEPS}')
    o += panel(False, step >= 2)+group(panel(True, step == 3), 764)
    return o+takeaway(CAPTIONS[step-1], 1398, 34, .8, step == 1)
