from art import *
from areas import paper
from graph import Branch, Commit, Head, graph
from lab import OK, WARN, Terminal, check, lab_header, panel
from lab4 import CORRECTED, GREP, MISSPELT, PATCH, STABLE
from release import GOLD, tag
from sources import output

TITLE = 'การออก version แก้ไขและนำกลับเข้า main'
QUESTION = 'หลัง merge แล้วเหตุใดจึงลบ branch fix-v1.0 ได้'
ANSWER = 'commit F อยู่ใน history ของ main และมี tag v1.0.1 อ้างอิงแล้ว'
HINT_ABOUT = 'ฝึกแก้ไข `v1.0` ใน branch แยก กำหนดเป็น `v1.0.1` แล้วนำการแก้ไขกลับเข้าสู่ `main`'
HINT_STEPS = [
    'commit F พัฒนาต่อจาก commit 20 ซึ่งเป็น `v1.0` โดยตรง จึงแตกต่างจาก `v1.0` เฉพาะชื่อพื้นที่ที่แก้ไข',
    'ผลของ `grep` ใน `main` ยังเป็นชื่อเดิม ให้พิจารณาจากกราฟว่า commit F อยู่ใน history ของ `main` หรือไม่',
    'M มี parent สองรายการ คือ commit 21 และ F ไฟล์ใน `main` จึงได้รับการแก้ไข โดยงานเดิมยังอยู่ครบ',
    'นำการแก้ไขจาก stash กลับมาสร้างเป็น commit 22 แล้ว push ทั้ง `main` และ `v1.0.1` ในคำสั่งเดียว',
]
GUIDE = ['6', '7ก', '7ข–7ค', '7ง–7ช']
STEPS = len(GUIDE)
CAPTIONS = ['v1.0.1 มีเฉพาะการแก้ไข ไม่รวม commit 21',
            'เหตุใด main จึงยังสะกดผิด',
            'merge นำการแก้ไขจาก fix-v1.0 เข้าสู่ main',
            'งานที่พักไว้กลับมา และ GitHub มีครบทั้ง main และ v1.0.1']


def command(y, section, first, second):
    # Wrap at an argument boundary and keep the full command selectable.
    output('lab4 ' + section, first + ' ' + second)
    prompt = code(82, y, '$', 32, hot, anchor='start')
    line = (f'<text x="124" y="{y}" font-family="SpaceMono" font-size="32" font-weight="600" '
            f'fill="{base}">{escape(first)}<tspan x="142" dy="48"> {escape(second)}</tspan></text>')
    return part('line-' + str(y), prompt + line)


def console(step):
    t = Terminal(4, 82, 692, 34, 29)
    if step == 1:
        a = t.run(421, '6ก', 'git switch -c fix-v1.0', fs=32, mark='fix-v1.0')
        a += t.run(469, '6ข', 'git add postcodes.txt', fs=32)
        a += command(517, '6ข', 'git commit -m', '"Fix name of Thung Khru"')
        a += command(615, '6ค', 'git tag -a v1.0.1', '-m "Fix name of Thung Khru"')
    elif step == 2:
        a = t.run(440, '7ก', 'git switch main', mark='main')
        a += t.run(535, '7ก', GREP, (0,), colors=(WARN,), size=34, gap=85)
    elif step == 3:
        a = t.run(447, '7ข', 'git merge fix-v1.0', mark='fix-v1.0')
        for i, row in enumerate(output('lab4 7ค', 'Ctrl+X')[:2]):
            a += part('merge-'+str(i), code(101, 539+i*64, row, 30, OK if i else base, anchor='start'), 85)
    else:
        a = t.run(421, '7ง', 'git stash pop', fs=32)
        a += t.run(469, '7จ', 'git add postcodes.txt', fs=32)
        a += t.run(517, '7จ', 'git commit -m "Add Bang Khun Thian"', fs=30)
        a += t.run(573, '7ฉ', 'git push origin main v1.0.1', (-2, -1), colors=(OK, OK),
                   fs=32, size=27, gap=48, leading=42)
    return rect(19, 364, 800, 355, ink) + a


def change(step):
    a = rect(38, 147, 790, 236, 'url(#white)', extra='opacity=".7"')
    a += rayburst(202, 298, 197, 180, 17, base, seed=32)
    a += cat(202, 294, .70, -6, ['teach', 'curious', 'relief', 'wink'][step-1], key='proofreader')
    a += paper(326, 204, 419, 182, 28, stroke=5)
    if step == 1:
        rows = output('lab4 6ข', 'git diff')[8:10]
        for i, row in enumerate(rows):
            y = 260+i*65
            a += path(slant(347, y-35, 373, 49, 7), '#c7f5df' if i else light)
            a += code(531, y, row, 32, MAIN if i else HEAD)
    elif step == 2:
        a += code(532, 259, MISSPELT, 33, HEAD)
        a += cover_panel(slant(359, 279, 352, 63, 9), 535, 310, .23)
        a += exclaim(303, 238, .45, 12, hot)
    elif step == 3:
        a += code(531, 258, 'postcodes.txt', 32)
        a += path(slant(346, 284, 381, 54, 7), '#c7f5df')
        a += check(381, 311, 19) + code(418, 322, CORRECTED, 29, MAIN, anchor='start')
    else:
        a += code(531, 258, 'postcodes.txt', 32)
        a += path(slant(340, 284, 392, 54, 7), hilite)
        a += code(535, 322, output('lab4 7ง', 'git diff')[-1], 27)
    if step in (1, 3, 4):
        a += sparkle(304, 230, 20, GOLD, 5)
    return a


def history(step):
    a = path('M807 160H1202L793 250ZM1566 533V711H1268Z', 'url(#aqua)', extra='opacity=".21"')
    old = Commit('20@lab', 1055, 359, 38, 23)
    fix = Commit('F@lab', 1221, 561, 38, 23)
    commits = [old, fix, Commit('21@lab', 1196, 359, 38, 23)]
    if step >= 3:
        commits.append(Commit('M@lab', 1335, 359, 38, 23, True))
    if step == 4:
        commits.append(Commit('22@lab', 1461, 359, 38, 23, True))
    tip = commits[-1]
    branches = [Branch('main', tip.name, tip.x, 245, 133, 54, 30)]
    if step < 4:
        branches.append(Branch('fix-v1.0', fix.name, 1063, 561, 182, 52, 27))
    head = Head('fix-v1.0', 886, 561, 118, 55, 32) if step == 1 else Head('main', 903, 245, 134, 57, 34)
    a += graph('hotfix', commits, branches, head)
    a += tag('stable', STABLE, old, 912, 382, w=155, h=70, fs=35)
    a += tag('patch', PATCH, fix, 1408, 597, w=201, h=78, fs=34)
    return panel(795, 1558, a, 'history', WHITE)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 4, GUIDE, step, 45)
    a = change(step) + console(step)
    a += use('paw', 129, 363, .72, -13) + use('paw', 285, 363, .73, 16)
    o += panel(41, 795, a, 'transcript', light)
    return o + history(step) + takeaway(CAPTIONS[step-1], 1330, 36, .24, step == 2, 230)
