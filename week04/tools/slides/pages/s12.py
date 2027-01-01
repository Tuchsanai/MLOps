from areas import paper
from art import (MAIN, NAVY, WHITE, base, boxdraw, cat, code, group, header, hot,
                 ink, light, part, path, rayburst, rect, slant, speed, takeaway,
                 txt, use)
from graph import Branch, Commit, Head, graph
from sources import AREAS, output
from zones import GOLD, MINT

TITLE = 'จะรวมหรือแยก commit ได้อย่างไร?'
QUESTION = 'เหตุใดการรวม commit จึงใช้ --soft แต่การแยก commit ไม่ใช้'
ANSWER = '--soft คงทุกไฟล์ไว้ใน Staging Area จึง commit รวมได้ทันที ส่วนการแยกต้องให้ Staging Area ว่าง เพื่อเลือก stage ทีละเรื่อง'
HINT_ABOUT = 'ศึกษาการนำ `git reset` มาจัดระเบียบ commit ที่ยังไม่ได้ push ทั้งการรวมหลาย commit และการแยก commit ที่มีหลายเรื่อง'
HINT_STEPS = [
    'A1, A2 และ A3 เป็นงานเรื่องเดียวกัน เมื่อถอยสามลำดับ งานทั้งหมดรออยู่ใน Staging Area จึงสร้าง commit S เพียงครั้งเดียว',
    'commit U ชื่อ `Update` มีสองเรื่อง เมื่อไม่ระบุตัวเลือก งานกลับไปอยู่ใน Working Directory จึงใช้ `git add` ทีละไฟล์ได้',
]
CAPTIONS = [
    'รวม: ถอยสาม commit ด้วย --soft แล้ว commit ครั้งเดียว',
    'แยก: ถอยโดยไม่ระบุตัวเลือก แล้ว git add และ commit ทีละเรื่อง',
]
STEPS = 2


def history(branch, names, messages, *, after):
    top = 439 if after else 161
    x = 39 if after else 53
    key = 'after' if after else 'before'
    # Keep the common parent and the tip in the same columns.
    xs = [round(176+550*j/(len(names)-1)) for j in range(len(names))]
    nodes = [Commit(name, cx, top+139, 36, 23) for name, cx in zip(names, xs)]
    ref = Branch(branch, names[-1], xs[-1], top+43, 206 if branch == 'add-area' else 147, 51, 30)
    head = Head(branch, 488, ref.y, 140, 56, 33)
    b = path(f'M29 {top}h386L29 {top+124}Z', 'url(#aqua)', extra='opacity=".22"')
    b += graph(key, nodes, [ref], head)
    for node in nodes:
        if node.name in messages:
            b += txt(node.x, node.y+102, messages[node.name], 28, 1, NAVY)
    a = boxdraw(slant(x, top, 836, 259, 14), b, key+'-frame', WHITE, shadow=6)
    tab = path('M-67 -27H65L51 27H-70Z', MINT if after else light, ink, 4)
    return a + group(tab+txt(-6, 11, 'หลัง' if after else 'ก่อน', 31, 1), x+82, top+45)


def join_example():
    branch = 'add-area'
    message = output('join commits', 'git log --oneline -2')[0].split(' ', 1)[1]
    commands = ('git reset --soft HEAD~3', f'git commit -m "{message}"')
    a = history(branch, ('4', 'A1', 'A2', 'A3'), {}, after=False)
    a += history(branch, ('4', 'S'), {'S': message}, after=True)

    filename = output('join commits', 'git diff --staged --stat')[0].split()[0]
    files = paper(1177, 186, 342, 211, 35)
    files += code(1341, 235, filename, 30, NAVY)
    for j, line in enumerate(AREAS[-3:]):
        files += rect(1191, 252+j*43, 314, 37, MINT, r=3)
        files += code(1348, 280+j*43, '+ '+line, 26, MAIN)
    return a, files, commands


def split_example():
    stat = output('split commit', 'git show --stat --oneline HEAD')
    log = output('split commit', 'git log --oneline -3')
    messages = {name: row.split(' ', 1)[1] for name, row in
                zip(('U@6', '7@split', '8@split'), (stat[0], log[1], log[0]))}
    commands = ('git reset HEAD~1',
                'git add postcodes.txt', f'git commit -m "{messages["7@split"]}"',
                'git add README.md', f'git commit -m "{messages["8@split"]}"')
    a = history('main', ('6', 'U@6'), messages, after=False)
    a += history('main', ('6', '7@split', '8@split'), messages, after=True)

    files = ''
    # Match the git add order and keep postcodes.txt in the upper slot.
    for j, row in enumerate(reversed(stat[1:3])):
        files += paper(1177, 186+j*120, 342, 91, 35)
        files += code(1341, 235+j*120, row.split()[0], 30, NAVY)
    return a, files, commands


def render(step):
    a = header(TITLE, int(__name__[-2:]), 1114, 65, f'{step}/{STEPS}')
    graphs, files, commands = join_example() if step == 1 else split_example()
    a += graphs
    b = rayburst(1059, 304, 251, 190, 18, base) + speed(1059, 304, 150, 555, 47)
    b += cat(1056, 309, .86, -5, 'teach' if step == 1 else 'wink', key='organizer')
    b += part('files', files) + use('paw', 1168, 377, .75, -22)
    a += boxdraw(slant(904, 161, 654, 259, 14), b, 'revision-files', hot, shadow=6)

    lines = ''
    for j, command in enumerate(commands):
        y = 548+67*j if step == 1 else 482+48*j
        color = GOLD if not j else MINT if command.startswith('git add') else base
        lines += code(926, y, command, 31, color, anchor='start', maxw=595)
    a += boxdraw(slant(890, 439, 654, 259, 14), part('commands', lines),
                 'revision-commands', ink, shadow=6)
    return a + takeaway(CAPTIONS[step-1], 1380, 36, .78)
