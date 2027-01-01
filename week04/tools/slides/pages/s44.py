from art import *
from graph import Branch, Commit, Head, HISTORY, graph, node
from lab import WARN, Terminal, lab_header, panel
from lab3 import editor_result
from sources import output

TITLE = 'การแก้ conflict ขณะใช้ git revert'
QUESTION = 'หากต้องการยกเลิกการ revert ครั้งนี้ ควรใช้คำสั่งใด'
ANSWER = 'git revert --abort ซึ่งฝึกในขั้น 7ข'
HINT_ABOUT = 'ฝึกแก้ไข conflict ที่เกิดขึ้นเมื่อยกเลิก commit 8 ใน `README.md`'
HINT_STEPS = [
    'เส้นประเชื่อม commit 8 กับบรรทัดที่ commit นี้เพิ่ม ให้พิจารณาว่าการยกเลิกเฉพาะ commit 8 ควรมีผลต่อบรรทัดใด',
    'หลังแก้ไขไฟล์ ใช้ `git add` เพื่อระบุว่าแก้ไข conflict เสร็จสิ้น จากนั้น `git revert --continue` จึงสร้าง commit 18',
]
GUIDE = ['7ก, 7ค', '7ง–7จ']
STEPS = len(GUIDE)
CAPTIONS = ['ควรเก็บบรรทัดใด และลบบรรทัดใด',
            'ลบเครื่องหมาย conflict และบรรทัด Area names แล้วดำเนินการต่อ']
READ = 'cat README.md'
MARKED = output('lab3 7ค', READ)
CLEAN = output('lab3 7ง', "cat > README.md <<'EOF'")[:-1]


def resolve(step):
    t = Terminal(3, 91, 498, 32, 27, indent=0)
    a = rect(21, 162, 607, 274, ink)
    if step == 1:
        a += t.run(247, '7ก', 'git revert '+HISTORY['8@lab'][0], (1,),
                   colors=(WARN,), columns=28, gap=77, leading=51)
    else:
        a += t.run(235, '7ง', 'git add README.md')
        a += t.run(295, '7ง', 'git revert --continue')
        a += editor_result('continued', '7จ', 95, 354, 26, leading=43)
    a += path('M23 513L271 436H23ZM393 704L618 598V711Z',
              'url(#aqua)', extra='opacity=".23"')
    nodes = [Commit('16@lab', 141, 591, 35, 22), Commit('17@lab', 310, 591, 35, 22)]
    if step == 1:
        a += cover_panel(slant(403, 531, 160, 133, 10), 483, 598, .42)
    else:
        nodes.append(Commit('18@lab', 483, 591, 35, 22, True))
    tip = nodes[-1]
    a += graph('resolve', nodes, [Branch('main', tip.name, tip.x, 493, 129, 48, 28)],
               Head('main', 143, 493, 126, 53, 32))
    return panel(41, 612, a, 'conflict-history', WHITE)


def row(line, i, solved):
    # Two lines survive unchanged. Only the retained third line moves up.
    marker = line in (MARKED[2], MARKED[5], MARKED[6])
    y = 374+46*i
    a = ''
    if line in MARKED[3:5]:
        hue = '#c5f5de' if solved else light
        a += path(slant(661, -33, 566, 44, 8), hue)
    a += code(680, 0, line, 26 if marker else 31, HEAD if marker else ink, anchor='start')
    key = 'readme-'+str(MARKED.index(line))
    return part(key, group(a, 0, y, extra=f'data-x="0" data-y="{y}"'), 60, 'move')


def pencil(done):
    # The cat holds a wood pencil above the two candidate lines.
    a = path('M-21 -154H21V105L0 162L-21 105Z', '#ffcb58', ink, 5)
    a += path('M8 -113H20V104H8Z', ACTIVE)
    a += path('M-21 105L-11 99L0 105L11 99L21 105L0 162Z', '#ffdbb1', ink, 4)
    a += path('M-9 139H9L0 162Z', ink)
    a += rect(-21, -170, 42, 58, hot, ink, 5, 8) + rect(-22, -133, 44, 22, base, ink, 4)
    a += use('paw', -3, -35, .9, -24)
    x, y, angle = (1380, 365, 40) if not done else (1395, 354, 47)
    return part('pencil', group(a, x, y, 1, angle, f'data-x="{x}" data-y="{y}" data-angle="{angle}"'),
                0, 'move')


def document(step):
    done = step == 2
    a = rect(602, 165, 978, 202, 'url(#white)')
    a += rayburst(1280, 302, 269, 151, 16, base, seed=11)
    a += cat(1289, 278, .598, -4, 'relief' if done else 'worry', key='edit')
    a += part('read', band(692, 217, 402, 77, 'README.md' if done else READ, 36))
    a += rect(600, 330, 994, 412, base, ink, 5)
    a += use('paw', 1205, 332, .7, -12)
    for i, line in enumerate(CLEAN if done else MARKED):
        a += row(line, i, done)
    if not done:
        # The SHA on the added line matches the argument to git revert.
        origin = Commit('8@lab', 1441, 495, 31, 21)
        a += ''.join(node(origin))
        a += path('M1237 500H1407', stroke=MAIN, w=4, extra='stroke-dasharray="5 9"')
    else:
        a += part('tick', path('M1244 460l18 17 16 -13', stroke=MAIN, w=12), 225)
        a += sparkle(1158, 246, 27, hot, -6)
    a += pencil(done)
    return panel(612, 1558, a, 'readme', light)


def render(step):
    o = lab_header(TITLE, int(__name__[-2:]), 3, GUIDE, step, 54)
    return o + resolve(step) + document(step) + takeaway(CAPTIONS[step-1], 1370, 35, .82, step == 1, 235)
