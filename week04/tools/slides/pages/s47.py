from art import *
from graph import HISTORY, Branch, Commit, Head, arrow, graph
from lab import OK, WARN, Terminal, lab_header, panel
from lab4 import PREVIEW, STABLE
from release import GOLD, label, tag
from sources import output

TITLE = 'การกำหนด version และส่ง tag ไปยัง GitHub'
QUESTION = 'คำสั่งใดแสดงความแตกต่างระหว่างสอง version'
ANSWER = 'git log --oneline v0.1..v1.0 และ git diff --stat v0.1 v1.0 ซึ่งฝึกในขั้น 2'
HINT_ABOUT = 'ฝึกกำหนด tag ให้ commit ปัจจุบันและ commit เดิม แล้วส่ง tag ไปยัง GitHub'
HINT_STEPS = [
    'คำสั่งแรกไม่ระบุรหัส commit จึงกำหนด `v1.0` ที่ commit 20 คำสั่งที่สองระบุ `e39464d` จึงกำหนด `v0.1` ที่ commit 6 จุดสามจุดแทน commit ที่ละไว้',
    'ข้อความ `Everything up-to-date` หมายถึง commit ใน `main` ตรงกับ GitHub แล้ว ให้พิจารณาว่าครอบคลุมถึง tag หรือไม่',
    'ข้อความ `[new tag]` สองบรรทัดยืนยันว่า GitHub ได้รับทั้ง `v0.1` และ `v1.0`',
]
GUIDE = ['1', '3ก', '3ก–3ข']
STEPS = len(GUIDE)
CAPTIONS = ['ระบุรหัส commit เพื่อกำหนด tag ให้ version เดิมได้',
            'GitHub ได้รับ tag แล้วหรือไม่',
            'ต้องระบุ --tags จึงจะส่ง tag ไปยัง GitHub']


def console(step):
    t = Terminal(4, 89, 1065, 35, 31)
    if step == 1:
        sha = HISTORY['6'][0]
        a = t.run(264, '1ข', 'git tag -a v1.0 -m "First version for the post office"', fs=30, mark=STABLE)
        a += t.run(355, '1ค', 'git tag -a v0.1 -m "Version from Kong" ' + sha, fs=30, mark=sha)
    elif step == 2:
        a = t.run(264, '3ก', 'git push', (0,), colors=(WARN,), gap=91, size=35)
    else:
        a = t.run(245, '3ก', 'git push origin --tags', (-2, -1), colors=(OK, OK),
                  gap=67, leading=56, mark='--tags', size=33)
    return rect(30, 165, 1180, 253, ink) + a


def history():
    old, latest = Commit('6', 411, 564, 42, 26), Commit('20@lab', 963, 564, 42, 26)
    a = path('M41 416H432L42 518ZM998 699L1175 610V702Z', 'url(#aqua)', extra='opacity=".22"')
    # Omit the intervening commits without making 6 appear to be 20's parent.
    a += path('M453 564H637', stroke=MAIN, w=5)
    a += ''.join(circle(x, 564, 6, MAIN) for x in (661, 685, 709))
    a += arrow(733, 564, latest.x-latest.r, 564, MAIN, 5, 20)
    a += graph('versions', [old, latest], [Branch('main', latest.name, 963, 470, 161, 57, 33)],
               Head('main', 633, 470, 164, 65, 39))
    a += tag('preview', PREVIEW, old, 213, 577, w=221, h=88, fs=46)
    a += tag('stable', STABLE, latest, 756, 625, w=220, h=83, fs=46)
    return a


def remote(step):
    a = rayburst(1361, 374, 303, 279, 18, base, seed=48)
    a += speed(1361, 372, 162, 496, 55, width=1.3)
    a += cat(1366, 350, .98, 4, ['look', 'shock', 'wink'][step-1], key='host')
    a += rect(1207, 449, 291, 271, base, ink, 5)
    a += txt(1353, 502, 'GitHub', 39, 1)
    a += use('paw', 1251, 449, .8, -15) + use('paw', 1456, 449, .8, 17)
    if step < 3:
        a += cover_panel(slant(1224, 526, 255, 143, 10), 1351, 597, .51)
        if step == 2:
            a += part('surprise', exclaim(1227, 268, .50, -18, hot))
    else:
        for i, name in enumerate(output('lab4 3ข', 'git tag')):
            item = label(name, 1348, 553+84*i, w=202, h=68, fs=38, angle=-4)
            a += part('published-'+name, item, 130+i*100, 'pop')
        a += part('delivered', sparkle(1224, 272, 26, GOLD, 9) + sparkle(1241, 232, 12, base))
    return panel(1169, 1558, a, 'github', hot)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 4, GUIDE, step, 42)
    o += panel(41, 1169, console(step) + history(), 'local', WHITE)
    return o + remote(step) + takeaway(CAPTIONS[step-1], 1340, 36, .85, step == 2, 240)
