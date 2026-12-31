from art import *
from graph import Branch, Commit, Head, graph, line
from panels import PAPER, graph_frame
from sources import output

TITLE = 'git revert ยกเลิก commit โดยรักษา history ได้อย่างไร?'
QUESTION = 'หากต้องการนำบรรทัดนั้นกลับมา ควรดำเนินการอย่างไร'
ANSWER = 'ใช้ git revert กับ commit R แล้ว Git จะสร้าง commit ชื่อ Reapply "Add Bang Rak"'
STEPS = 2
SECTION = 'git revert'  # starts here
CAPTIONS = ['หากยกเลิกเฉพาะ commit 5 แล้ว commit 6 จะยังคงอยู่หรือไม่',
            'git revert สร้าง commit ใหม่ที่ทำตรงข้ามกับ commit 5 โดย history เดิมอยู่ครบ']
REVERT = 'git revert 5687d52'
BEFORE = output('hotfix', 'cat postcodes.txt')
AFTER = output('revert', 'cat postcodes.txt')
ADDITION = output('revert', 'git show 5687d52')[-1]


def change(x, added):
    # Identical paper strips tie the inverse operations to the two commits.
    fill, color = ('#c5f5de', MAIN) if added else (light, HEAD)
    tip = (555 if added else 879) - x
    outline = f'M-177 -35H{tip-74}L{tip} -79L{tip-25} -35H185L173 35H-188Z'
    strip = group(path(outline, ink), 4, 5) + path(outline, fill, ink, 4)
    strip += circle(-146, 0, 23, color)
    cross = 'M-158 0h24' + ('M-146 -12v24' if added else '')
    strip += path(cross, stroke=WHITE, w=5)
    strip += code(22, 10, ADDITION[1:], 31)
    return group(strip, x, 610)


def paper(done):
    a = rayburst(1290, 367, 350, 283, 18, base, seed=33)
    a += speed(1290, 372, 174, 594, 52)
    a += cat(1292, 329, 1.03, 5, 'wink' if done else 'look', key='reader')
    a += rect(1074, 434, 412, 292, base, ink, 5)
    a += use('paw', 1119, 432, .93, -12) + use('paw', 1438, 432, .93, 11)
    a += code(1280, 484, 'postcodes.txt', 34)
    a += path('M1093 501H1466', stroke=ink, w=3)
    for i, row in enumerate(AFTER if done else BEFORE):
        stripe = ''
        if i == 2:
            stripe = path('M1094 604L1468 598L1462 648L1089 654Z', '#c5f5de')
        a += part('row-'+str(i), stripe + code(1117, 546+45*i, row, 31, anchor='start'))
    if done:
        a += part('success', sparkle(1467, 278, 34, hot, 6)+sparkle(1129, 260, 21, base))
    return boxdraw(PAPER, a, 'file', hot)


def render(step):
    done = step == 2
    o = header(TITLE, int(__name__[-2:]), 1223, 49, f'{step}/{STEPS}', width=1146)
    commits = line([119, 228, 337, 446, 555, 717], 438, r=34, fs=21)
    a = rayburst(555, 438, 62, 58, 14, '#ffda76', var=.06, inner=.7)
    a += change(363, True)
    if done:
        message = output('revert', REVERT)[0].split('] ', 1)[1]
        a += part('revert', band(100, 205, 389, 68, REVERT, 32) + chevron(512, 239)
                  + code(768, 250, message, 31, NAVY, stroke=WHITE, sw=7))
        commits.append(Commit('R', 879, 438, 36, 21, True))
        a += part('deletion', change(778, False), 175, 'pop')
    else:
        a += cover_panel(slant(591, 560, 372, 94), 777, 607, .29)
    target, x = ('R', 879) if done else ('6', 717)
    a += graph('revert', commits, [Branch('main', target, x, 333, 147, 57, 32)],
               Head('main', 327, 333, 152, 64, 37))
    return o + graph_frame(a) + paper(done) + takeaway(CAPTIONS[step-1], 1400, 32, .82, not done, 240)
