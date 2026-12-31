from art import *
from graph import Branch, Commit, Head, graph
from release import tag
from sources import output

TITLE = 'git tag ต่างจาก branch อย่างไร?'
QUESTION = 'git push ส่ง tag ไปยัง GitHub ด้วยหรือไม่'
ANSWER = 'ไม่ส่ง ต้องระบุ git push origin v1.0 หรือส่งทั้งหมดด้วย git push origin --tags'
STEPS = 2
SECTION = 'git tag'  # starts here
CAPTIONS = ['เมื่อเพิ่ม commit 7 แล้ว main และ v1.0 จะชี้ commit ใด',
            'branch pointer เลื่อนตาม commit ใหม่ แต่ tag คงอยู่ที่ commit เดิม']
COMMANDS = ['git tag -a v1.0 -m "First version"', 'git commit -m "Add Khlong Toei"']


def render(step):
    o = header(TITLE, int(__name__[-2:]), 1098, 63, f'{step}/{STEPS}')
    frame = 'M68 175H1555L1529 699H42Z'
    cut = 'M33 166H534L411 703H33Z'
    bg = rayburst(248, 492, 334, 390, 20, base, seed=66) + speed(243, 492, 226, 656, 52)
    a = path(cut, hot) + clip('release-rays', cut, bg) + path('M534 166L411 703', stroke=ink, w=6)
    a += cat(274, 440, 1.44, -7, 'curious' if step == 1 else 'teach', key='keeper')
    a += sparkle(434, 280, 36, base, 9) + sparkle(473, 252, 19, hot)
    a += use('paw', 145, 663, 1.35, -12)
    a += path('M989 170H1571V311ZM1267 705L1565 600V710Z', 'url(#aqua)', extra='opacity=".21"')
    a += part('action', band(566, 198, 922, 72, COMMANDS[step-1], 39))
    commits = [Commit('5', 618, 455, 44, 25), Commit('6', 1028, 455, 44, 25)]
    if step == 2:
        commits.append(Commit('7', 1392, 455, 44, 25, True))
    else:
        a += cover_panel(slant(1272, 371, 247, 181), 1395, 463, .59)
    tip = commits[-1]
    a += graph('tags', commits, [Branch('main', tip.name, tip.x, 339, 177, 66, 38)],
               Head('main', 691, 339, 172, 72, 42))
    a += tag('v1', output('tag', 'git tag')[0], commits[1], 638, 614, w=321, h=108, fs=69, angle=-7)
    a += use('paw', 480, 612, 1.13, -29)
    return o + boxdraw(frame, a, 'tags-box', WHITE) + takeaway(CAPTIONS[step-1], 1340, 36, .28, step == 1, 210)
