"""LAB 3 and LAB 4 pages, in the order of the LAB guides."""
import html
import re

import labs9
import story
from deck import clean, group, img, lab_page, mark
from lab12 import act as small_graph, story_acts, win
from labs9 import folder, nano, opener, out, qa, rec, route


def files(at, changes=None, *, branch='main', **options):
    return folder(at, f'อยู่ที่ <code>{branch}</code>', changes or {}, **options)


def commands(lab, step, start=0, stop=None):
    """Use the same recording for the command panel and terminal, including repeated runs."""
    rows = rec(lab)[step]['cmds'][start:stop]
    return [c['cmd'].split(' <<')[0] + ' …' if '\n' in c['cmd'] else c['cmd'] for c in rows]


def graph(state):
    """Clear M1's long caption and give the two parents distinct arrowheads."""
    svg = labs9.graph(state)
    nodes = state['n']
    for parent, child in [('M1', 'K1'), ('D2', 'M1'), ('K2', 'M2')]:
        if parent not in nodes or child not in nodes:
            continue
        start, end = nodes[parent], nodes[child]
        new = child in state.get('new', ())
        merge = len(labs9.C[child][3]) == 2
        color = story.LANE[labs9.C[parent if merge else child][2]]
        original = story.edge(start, end, new, corner=True, c=color)
        target = (end[0] + 6, end[1] + 24) if merge else end
        svg = svg.replace(original, story.edge(start, target, new, corner=merge, c=color))
    return svg


def panel(state, lines, *, act=None, prev=None, chipat=(0, 0), extra='', y=28):
    """Anchor graph changes to their targets and keep read-only commands above the graph."""
    w, h = 1000, 555
    if act:
        state = dict(state, act=(lines, *act))
    elif prev:
        state = dict(state, prev=prev, cmd=lines, chipat=chipat)
        # Leave room for the turn around the old HEAD. share() applies it to the whole page.
        w = max(w, labs9.layout(prev)[1][0] + 80)
    elif state.get('gone'):
        # A vertical arrow to a deleted branch would cross the commit caption above it.
        branch = state['gone'][0]
        x, y, width = labs9.layout(state)[0][branch]
        end = x - width / 2 - 20
        _, cw, ch = labs9.chip(0, 0, lines)
        state = dict(state, act=(lines, branch, end - x - 70 - cw, -24))
        h = max(h, y - 24 + ch + 12)
        extra += story._dash(f'M{end-70} {y} H{end}', labs9.CURB)
    else:
        width = max(map(len, lines)) * 21 * .6 + 48
        extra += labs9.chip((w - width) / 2, y, lines)[0]
    drawing = re.sub(r'viewBox="[^"]+"', f'viewBox="0 0 {w} {h}"', graph(state), count=1)
    return drawing.replace('>', '>' + extra, 1)


def scene(title, lab, items, **notes):
    # The standalone B build has the original fixed-width step circles.
    style = '''<style class="lab34">
    .slide:has(.lab34) .chip i {width:auto;min-width:32px;padding:0 8px;border-radius:99px}
    .slide:has(.lab34) .fold.many .ff:not(.edit) {grid-template-columns:170px 1fr auto}
    </style>'''
    n, title1, g, right, caption = items[0]
    items[0] = (n, title1, g, style + right, caption)
    return labs9.scene(title, lab, items, **notes)


# ==================== LAB 3 ====================
group('03 LAB 3 · รวมงานด้วย git merge')
lab_page(3)
line = {'3': (70, 300), 'S1': (230, 300), 'S2': (390, 300)}
one = dict(n=line, b={'main': ('3', 'u'), 'add-scaling': ('S2', 'd')}, head='main')
two = dict(n=line, b={'main': ('S2', 'u'), 'add-scaling': ('S2', 'd')}, head='main')
three = dict(n={'S2': (60, 250), '4': (185, 250), '5': (310, 250), 'M1': (445, 250), 'D1': (185, 400), 'D2': (310, 400)},
             b={'main': ('M1', 'u'), 'check-data': ('D2', 'd')}, head='main')
tale = story_acts('ลงมือ merge จริงสองครั้ง: ครั้งแรก main ยังไม่มีงานใหม่ ครั้งที่สองมีงานใหม่ทั้งสองฝั่ง', [
    ('', 'ก่อนเริ่ม', small_graph(one), '`main` 0.722 · `add-scaling` **0.944**'),
    ('good', 'รวมครั้งแรก: Fast-forward', small_graph(two), 'เลื่อนป้าย `main` ไป S2 ได้ **0.944**'),
    ('good', 'รวมครั้งที่สอง: Merge commit', small_graph(three), 'งานของมินและก้องรวมกันที่ **M1**')])
plan = route([
    ('เริ่มแล็บ', '#1f6fb5', 'ดูกราฟและคะแนนก่อนรวม', [(1, '`git log --oneline --graph --all`', '`add-scaling` นำหน้า `main` 2 commit', ''), (1, '`python train.py`', 'ได้ 0.722', '')]),
    ('Fast-forward', '#16794a', '`main` ยังไม่มีงานใหม่', [(2, '`git merge add-scaling`', 'แค่เลื่อนป้าย ได้ 0.944', 'ok'), (3, '`git branch -d add-scaling`', 'รวมแล้วจึงลบได้', '')]),
    ('ทำงานพร้อมกัน', '#713f97', 'คนละ branch คนละไฟล์', [(4, 'ก้องเพิ่ม check_data.py', 'D1 และ D2 บน `check-data`', ''), (5, 'มินเพิ่ม requirements.txt และผลใน README', '4 และ 5 บน `main`', '')]),
    ('Merge commit', '#946200', 'ทั้งสองฝั่งมีงานใหม่', [(6, '`git merge check-data`', 'หน้าจอ nano เปิดขึ้น', ''), (6, 'กด Ctrl+X', 'ออกจาก nano', ''), (6, 'ได้ M1', 'มี Parent สองตัว', 'ok')]),
    ('ตรวจผล', '#16794a', 'รันให้ผ่านก่อนลบ branch', [(7, '`python check_data.py`', 'ไม่มีค่าว่าง', ''), (7, '`python train.py`', 'ยังได้ 0.944', 'ok'), (7, '`git branch -d check-data`', 'ลบได้', '')]),
], 'ใช้ `git merge` คำสั่งเดียวกันทั้งสองครั้ง ลองสังเกตว่ากราฟก่อนรวมต่างกันอย่างไร')
opener('LAB 3 · รวมงานเข้า main ด้วย git merge', 'LAB 3', 'lab3',
       'มินส่ง README.md ก้องส่ง check_data.py รวมลงโฟลเดอร์ main',
       ['มินปรับสเกลบน `add-scaling` ได้ 0.944 ส่วน `main` ยังได้ 0.722',
        'ครั้งแรก `main` อยู่ที่ 3 ส่วน `add-scaling` นำไปสอง commit คือ S1 และ S2 ลองดูว่า **fast-forward** เลื่อนป้ายไหน',
        'ครั้งต่อมา ก้องตรวจข้อมูลบน `check-data` มินบันทึกงานบน `main` คนละสอง commit แล้วรวมกันที่ **M1**'],
       [('ตรวจจุดเริ่ม', '3 → S1 → S2'), ('รวมครั้งแรก', 'fast-forward'), ('ลบ branch', '`add-scaling`'),
        ('ก้องตรวจข้อมูล', 'D1 → D2'), ('มินทำต่อบน main', '4 → 5'), ('รวมครั้งที่สอง', 'ได้ M1'),
        ('ตรวจแล้วลบ branch', '6 ไฟล์ · 0.944')],
       'ก่อนรวมงาน ตรวจด้วย `git status` ว่าอยู่บน `main` และขึ้น working tree clean',
       q='ถ้าจะรวมงานของมินเข้า `main` ต้องอยู่ที่ branch ไหน',
       a='อยู่ที่ `main` แล้วสั่ง `git merge add-scaling` เพราะ Git นำงานเข้าที่ branch ที่ HEAD ชี้อยู่',
       views=[('เรื่องของ LAB นี้', tale), ('ทำอะไรบ้าง 7 ขั้น', plan)])

history = {n: (80 + 180*i, 295) for i, n in enumerate(('1', '2', '3', 'S1', 'S2'))}
before = dict(n=history, b={'main': ('3', 'u'), 'add-scaling': ('S2', 'd')}, head='main')
after = dict(before, b={'main': ('S2', 'u'), 'add-scaling': ('S2', 'd')})


def ff(state, step, start=0, stop=None):
    lines = commands('lab3', step, start, stop)
    if step == 2 and start == 0:
        tags, (hx, hy) = labs9.layout(before)
        x, y, _ = tags['main']
        nx, _, width = labs9.layout(after)[0]['main']
        old = story.tag(x, y, 'main', fs=21, cur=True)[0]
        old += story.arr(x, y + 22, x, history['3'][1] - 41, labs9.CURB)
        old += story.arr(hx - 42, hy, hx - 82, hy, story.RED)
        move = f'<g opacity=".28">{old}</g>' + story._ghost(hx, hy)
        move += story._dash(f'M{hx+48} {hy} H{nx-width/2-10}', labs9.CURB)
        return panel(state, lines, act=('main', -235, -134), extra=move)
    return panel(state, lines, y=52)


mark('ff')
scene('Fast-forward เมื่อ main ยังอยู่ที่จุดแยก', 'LAB 3 ขั้น 1–3', [
    ('1ก', 'ตรวจสถานะ', ff(before, 1, 0, 2),
     files('3') + out('lab3', 1, [0, 1]),
     ('เริ่มบน main', 'HEAD ชี้ `main` ที่โนด 3', '`working tree clean` แปลว่าไม่มีงานค้าง')),
    ('1ข', 'ดูก่อนรวม', ff(before, 1, 2, 3),
     files('3') + out('lab3', 1, 2),
     ('อ่านจากล่างขึ้นบน', 'จาก 3 ไป S1 แล้วถึง S2 เป็นเส้นเดียวกัน', '`add-scaling` นำหน้า `main` สอง commit')),
    ('1ค', 'รันก่อนรวม', ff(before, 1, 3),
     files('3', acc=True) + out('lab3', 1, 3),
     ('จดคะแนนเดิม', '`main` ยังอยู่ที่ 3', 'โมเดลยังไม่ได้ปรับสเกล ใช้ k=5 ได้ 0.722')),
    ('2ก', 'รวมงาน', ff(after, 2, 0, 1),
     files('S2', {'train.py': 'mod', 'README.md': 'mod'}) + out('lab3', 2, 0),
     ('เลื่อนป้าย main', '`main` เลื่อนจาก 3 ผ่าน S1 ไปที่ S2 โดยไม่มี commit เพิ่ม',
      'เห็น `Fast-forward` และไฟล์ที่เปลี่ยนสองไฟล์ คือ `train.py` กับ `README.md`')),
    ('2ข', 'ดูหลังรวม', ff(after, 2, 1, 2),
     files('S2') + out('lab3', 2, 1),
     ('สองชื่อที่ S2', 'ทั้ง `main` และ `add-scaling` ชี้ S2', 'ดูบรรทัดบนสุด ทั้งสองชื่ออยู่ที่รหัสเดียวกันคือ `1e4d36b`')),
    ('2ค', 'รันหลังรวม', ff(after, 2, 2),
     files('S2', acc=True) + out('lab3', 2, [2, 3]),
     ('ตรวจไฟล์และคะแนน', 'HEAD อยู่ที่ `main` ซึ่งชี้ S2', '`README.md` มีสองบรรทัดแล้ว คะแนนเพิ่มจาก 0.722 เป็น 0.944')),
    ('3', 'ลบ branch', ff(dict(after, gone=['add-scaling']), 3),
     files('S2') + out('lab3', 3, [0, 1]),
     ('ลบชื่อ add-scaling', 'S1 และ S2 ยังอยู่ในประวัติของ `main`', 'ใช้ `-d` ได้เพราะรวมงานครบแล้ว เหลือชื่อ `main` ชื่อเดียว')),
], q='ทำไมการรวมครั้งนี้จึงไม่มี commit ใหม่',
   a='จาก S2 ไล่ตาม Parent ผ่าน S1 กลับถึง 3 ได้เลย และ `main` ยังอยู่ที่ 3 จึงเลื่อนไป S2 ได้ทันที')

# Zoom in from the branch point S2. Each lane keeps its coordinates through M1.
data_xy = {'S2': (107, 220), '4': (333, 220), '5': (558, 220), 'M1': (793, 220),
           'D1': (333, 390), 'D2': (604, 390)}


def data_state(tip, check='D2', head='main', **options):
    nodes = ['S2', 'D1'] + (['D2'] if check == 'D2' else [])
    nodes += ['4', '5', 'M1'][:['S2', '4', '5', 'M1'].index(tip)]
    branches = {'main': (tip, 'u' if tip == 'M1' else 'r'),
                'check-data': (check, 'd' if tip == 'M1' else 'r')}
    return dict(n={n: data_xy[n] for n in nodes}, b=branches, head=head, gap=16, **options)


def data_panel(state, step, start=0, stop=None, **layout):
    return panel(state, commands('lab3', step, start, stop), **layout)


d1 = data_state('S2', 'D1', 'check-data', new=['D1'])
d2 = data_state('S2', head='check-data', new=['D2'])
split = data_state('5')
scene('แยกจาก S2 แล้วทำงานคนละสอง commit', 'LAB 3 ขั้น 4–5', [
    ('4ก–ค', 'ตรวจค่าว่าง', data_panel(d1, 4, 0, 5, act=('D1', -46, -286)),
     files('D1', {'check_data.py': 'new'}, branch='check-data') + out('lab3', 4, [2, 4]),
     ('ก้องเพิ่มไฟล์', 'ก้องสร้าง `check-data` จาก S2 แล้วบันทึก D1 ส่วน `main` ยังอยู่ที่ S2',
      '`check_data.py` รายงาน Missing values เท่ากับ 0 ข้อมูลไม่มีค่าว่าง')),
    ('4ง–จ', 'นับแถว', data_panel(d2, 4, 6, act=('D2', -154, -224),
                               extra=labs9.chip(27, 48, commands('lab3', 4, 5, 6), fs=17)[0]),
     files('D2', {'check_data.py': 'mod'}, branch='check-data') + out('lab3', 4, [6, 8]),
     ('ก้องเพิ่มการนับแถว', '`check-data` เลื่อนจาก D1 ไป D2', '`>>` เขียนต่อท้ายไฟล์เดิม ไวน์สามชนิดมี 59, 71 และ 48 แถว')),
    ('5ก', 'กลับ main', data_panel(data_state('S2'), 5, 0, 2, prev=d2, chipat=(-435, -160)),
     files('S2', {'check_data.py': 'gone'}) + out('lab3', 5, [0, 1]),
     ('ไฟล์หายไปไหน', 'HEAD กลับมาที่ `main` ซึ่งยังชี้ S2', '`ls` ไม่เห็น `check_data.py` เพราะไฟล์นี้อยู่บน `check-data`')),
    ('5ข', 'เพิ่มรายชื่อ', data_panel(data_state('4', new=['4']), 5, 2, 5, act=('4', -225, -208)),
     files('4', {'requirements.txt': 'new'}) + out('lab3', 5, 4),
     ('มินบันทึกไลบรารี', '`main` เลื่อนจาก S2 ไปที่ 4 กราฟจึงแยกเป็นสองทาง', '`requirements.txt` ระบุว่าต้องใช้ scikit-learn')),
    ('5ค', 'จดคะแนน', data_panel(dict(split, new=['5']), 5, 5, 8, act=('5', -276, -208)),
     files('5', {'README.md': 'mod'}) + out('lab3', 5, 7),
     ('มินต่อท้าย README', '`main` เลื่อนจาก 4 ไปที่ 5', '`README.md` มีบรรทัดที่สาม บันทึกคะแนน 0.944 ที่ k=5')),
    ('5ง', 'ดูสองเส้น', data_panel(split, 5, 8),
     files('5') + out('lab3', 5, 8, cut=6),
     ('หาจุดแยก', 'จาก S2 มินมี 4 และ 5 ส่วนก้องมี D1 และ D2', 'ทั้งสองฝั่งมีงานใหม่ จึงรวมด้วย fast-forward ไม่ได้แล้ว')),
], q='ทำไมก้องเพิ่มไฟล์แล้วมินยังมองไม่เห็น',
   a='ไฟล์อยู่ใน D1 และ D2 บน `check-data` ส่วน 4 และ 5 บน `main` สืบมาจาก S2 ซึ่งยังไม่มีไฟล์นี้')

m1 = data_state('M1')
mark('mc')
scene('Merge commit รวมสองเส้นที่ M1', 'LAB 3 ขั้น 6–7', [
    ('6ก', 'รวม check-data', data_panel(split, 6, 0, 1), nano('lab3', 6, 0),
     ('nano เปิดขึ้นมา', 'ยังไม่มี M1 เพราะ Git รอให้ดูข้อความของ commit ก่อน', 'ข้อความ `Merge branch \'check-data\'` Git เขียนไว้ให้แล้ว ไม่ต้องแก้อะไร')),
    ('6ข', 'กด Ctrl+X', data_panel(dict(m1, new=['M1']), 6, 1, 2, act=('main', -290, -122)),
     files('M1', {'check_data.py': 'new'}) + out('lab3', 6, 1),
     ('ได้โนด M1', 'M1 มี Parent สองตัว คือ 5 ของมิน และ D2 ของก้อง', 'Git รวมให้เองเพราะแก้คนละไฟล์ ได้ `check_data.py` ของก้องมาอยู่บน `main`')),
    ('6ค', 'ดู Parent', data_panel(m1, 6, 2),
     files('M1') + out('lab3', 6, 2, cut=5),
     ('ตามเส้นจาก M1', 'จาก M1 ย้อนลงไป เส้นหนึ่งถึง 5 อีกเส้นถึง D2', 'เทียบรหัส `6d1d3f2` กับ `dae8c15` ในกราฟและผลของ `git log`')),
    ('7ก', 'นับไฟล์', data_panel(m1, 7, 0, 1),
     files('M1') + out('lab3', 7, 0),
     ('ครบ 6 ไฟล์', '`main` ชี้ M1 แล้ว', 'มีทั้ง `check_data.py` ของก้อง และ `requirements.txt` ของมิน')),
    ('7ข', 'รันสองโปรแกรม', data_panel(m1, 7, 1, 3),
     files('M1', acc=True) + out('lab3', 7, [1, 2]),
     ('ตรวจผลหลังรวม', 'การรันโปรแกรมไม่เพิ่ม commit', 'ไม่มีค่าว่าง จำนวนแถวตรงกับ D2 และคะแนนยังได้ 0.944 ที่ k=5')),
    ('7ค', 'ลบ check-data', data_panel(dict(m1, gone=['check-data']), 7, 3),
     files('M1') + out('lab3', 7, [3, 4]),
     ('เหลือแค่ main', 'ลบชื่อ `check-data` แล้ว ยังย้อนจาก M1 ไปถึง D2 และ D1 ได้', 'จบ LAB 3 บน `main` มีครบ 6 ไฟล์ ได้ 0.944')),
], q='ทำไมต้องรันทั้งสองโปรแกรมก่อนลบ branch',
   a='Git รวมไฟล์ให้ ส่วนเราต้องตรวจว่าโปรแกรมยังทำงานและได้ผลเดิมทั้งสองฝั่ง')

# The same fork is used for the prediction and for both attempts in LAB 4.
k_xy = {'M1': (145, 240), 'K1': (415, 398), 'K2': (605, 398),
        '6': (463, 240), 'M2': (794, 240)}


def k_state(main, tip='K2', head='main', **options):
    nodes = ['M1', 'K1'] + (['K2'] if tip == 'K2' else [])
    if main in ('6', 'M2'):
        nodes.append('6')
    if main == 'M2':
        nodes.append('M2')
    return dict(n={n: k_xy[n] for n in nodes},
                b={'main': (main, 'r' if main == '6' else 'u'), 'min-k15': (tip, 'd')}, head=head, gap=16, **options)


k_start = k_state('M1')
fork = k_state('6')
m2 = k_state('M2')
reverse = data_state('5', head='check-data')
qa('ลองทายว่า merge แล้วจะเกิดอะไรขึ้น', 'LAB 3 ขั้น 7', [
    ('โจทย์ 1', graph(k_start),
     ['สมมติว่ามินทำ K1 และ K2 ต่อจาก M1 ส่วน `main` ยังอยู่ที่ M1',
      'ถ้าสั่ง `git merge min-k15` จะมี commit ใหม่ไหม'], 'ลองไล่ Parent จาก K2 ย้อนกลับมา'),
    ('เฉลย 1', panel(k_state('K2'), commands('lab4', 3, 0, 1), act=('main', -116, -134)),
     ['**Fast-forward** จาก M1 ผ่าน K1 ไป K2', '`main` ไม่มีงานใหม่ จึงเลื่อนไปที่ K2 ได้เลย'],
     'ตอนนี้ทั้งสองชื่อชี้ K2 จำนวน commit เท่าเดิม'),
    ('โจทย์ 2', graph(fork),
     ['ถ้าก่อนรวมงาน ก้องบันทึก k=75 ที่โนด 6 ส่วนมินใช้ k=15 ที่ K2',
      'คำสั่งเดิมจะได้ fast-forward ไหม'], 'ทั้งคู่แก้บรรทัดเดียวกันใน params.json'),
    ('เฉลย 2', graph(fork),
     ['สองเส้นแยกกัน ต้องใช้ **merge commit**', 'Git เลือกค่า k ให้ไม่ได้ จึงหยุดรอให้คนแก้ **conflict**'],
     '`main` ยังชี้ 6 จนกว่าจะแก้แล้ว commit ลองทำต่อใน LAB 4'),
    ('โจทย์ 3', graph(reverse),
     ['ย้อนกลับไปก่อนสร้าง M1 ถ้าอยู่ที่ `check-data` แล้วสั่ง `git merge main`',
      'งานจะเข้า branch ไหน ถ้าอยากได้ M1 ต้องสั่งอย่างไร'], 'ดูว่า HEAD ชี้ชื่อไหนตอนสั่ง merge'),
    ('เฉลย 3', graph(dict(m1, new=['M1'], act=(commands('lab3', 5, 0, 1) + commands('lab3', 6, 0, 1),
                                             'main', -290, -160))),
     ['คำสั่งในโจทย์จะรวมงานเข้า **check-data** ส่วน `main` ยังชี้ 5',
      'ถ้าอยากได้ **M1 ตามภาพ** ให้สลับไป `main` ก่อน แล้วรวม `check-data` เข้ามา'],
     'ก่อน merge ให้ดูว่า HEAD อยู่ที่ branch ปลายทางแล้วหรือยัง'),
], q='ทุกครั้งที่ประวัติแยกเป็นสองเส้นจะเกิด conflict ไหม',
   a='ดูที่ M1 ได้เลย มินกับก้องแก้คนละไฟล์ Git จึงรวมงานของ 5 และ D2 ได้เอง')

# ==================== LAB 4 ====================
group('04 LAB 4 · แก้ conflict')
lab_page(4)
opener('LAB 4 · สองคนแก้บรรทัดเดียวกันเป็นคนละค่า', 'LAB 4', 'lab4-conflict',
       'มินถือ k = 15 ก้องถือ k = 75 ทั้งคู่ชี้ที่ params.json',
       ['เรื่องแบบเดียวกับหน้า 11 แต่คราวนี้ทำเองใน `wine-lab` เริ่มจาก M1 ใน LAB 3 ที่ `k=5` ได้ 0.944',
        'มินลอง `k=11` ที่ K1 แล้วใช้ `k=15` ที่ K2 ส่วนก้องตั้ง `k=75` ที่โนด 6 ทั้งคู่แก้บรรทัดเดียวกันใน `params.json`',
        'เมื่อเกิด **conflict** รอบแรกลองถอยด้วย `--abort` รอบสองใช้คะแนนตัดสินใจ แล้วรันตรวจก่อนบันทึก M2'],
       [('มินลอง k=11 → 15', '0.963 → 0.981'), ('ก้องตั้ง k=75', '0.870'), ('รวมงาน', 'CONFLICT'),
        ('อ่านไฟล์', '`<<< === >>>`'), ('ถอยกลับ', '`--abort`'), ('แก้แล้วรวม', '`add` แล้ว `commit`'),
        ('ตรวจแล้วลบ branch', '0.981')],
       'เมื่อ Git หยุดรอ งานของทั้งคู่ยังอยู่ครบใน commit ของตัวเอง',
       q='ทำไมจึงเลือกค่า k จากเวลาที่ commit ไม่ได้',
       a='ก้องบันทึกทีหลัง แต่ k=75 ได้ 0.870 ต่ำกว่า 0.981 ของมิน จึงต้องดูผลการทดลองด้วย')


def k_panel(state, step, start=0, stop=None, **layout):
    return panel(state, commands('lab4', step, start, stop), **layout)


params = 'params.json'
changed = {params: 'mod'}
two = ('<div class="v2">' + win(params, 'main', '<mark>{"k": 75}</mark>')
       + win(params, 'min-k15', '<mark>{"k": 15}</mark>') + '</div>')
scene('จาก k=5 ที่ M1 มินกับก้องลองค่าไหนกันบ้าง', 'LAB 4 ขั้น 1–2', [
    ('1ก–ข', 'มินลอง k=11', k_panel(k_state('M1', 'K1', 'min-k15', new=['K1']), 1, 0, 7, act=('K1', -45, -360)),
     files('K1', changed, branch='min-k15', acc=True) + out('lab4', 1, [4, 6], cut=1),
     ('มินเริ่มทดลอง', 'สร้าง `min-k15` จาก M1 แล้วบันทึก K1 ส่วน `main` ยังชี้ M1', 'k=11 ได้ 0.963 สูงกว่าเดิมที่ได้ 0.944')),
    ('1ค', 'มินลอง k=15', k_panel(k_state('M1', head='min-k15', new=['K2']), 1, 7, act=('K2', -196, -254)),
     files('K2', changed, branch='min-k15', acc=True) + out('lab4', 1, [8, 10], cut=1),
     ('มินบันทึกอีกครั้ง', '`min-k15` เลื่อนจาก K1 ไปที่ K2', 'k=15 ได้ 0.981 สูงกว่า 0.963 ที่ K1 จดคะแนนนี้ไว้เทียบกับก้อง')),
    ('2ก', 'กลับ main', k_panel(k_start, 2, 0, 2, prev=k_state('M1', head='min-k15'), chipat=(-378, -251)),
     files('M1', changed) + out('lab4', 2, [0, 1]),
     ('กลับไปดูค่าเดิม', 'HEAD กลับมาที่ `main` ซึ่งยังชี้ M1', '`params.json` ยังเป็น k=5 เพราะ K1 และ K2 อยู่บน `min-k15`')),
    ('2ข–ค', 'ก้องตั้ง k=75', k_panel(dict(fork, new=['6']), 2, 2, 6, act=('6', -213, -224)),
     files('6', changed, acc=True) + out('lab4', 2, [3, 5], cut=1),
     ('ก้องแก้บน main', '`main` เลื่อนจาก M1 ไปที่ 6', 'k=75 ได้ 0.870 คะแนนบน `main` ลดลงจาก 0.944')),
    ('2ง', 'เทียบสองฝั่ง', k_panel(fork, 2, 6),
     two + out('lab4', 2, 6, cut=5),
     ('เทียบกับจุดแยก', 'ทั้งสองฝั่งเริ่มจาก k=5 ที่ M1 แล้วแก้บรรทัดเดียวกันใน `params.json`',
      'ก้องใช้ k=75 ได้ 0.870 ที่โนด 6 ส่วนมินใช้ k=15 ได้ 0.981 ที่ K2')),
], q='ถ้าทั้งคู่แก้บรรทัดนี้เป็น k=15 เหมือนกัน จะเกิด conflict ไหม',
   a='ถ้าข้อความที่แก้ตรงกันทั้งบรรทัด Git รวมให้ได้เลย')

# Read the file from cat so the markers, order and values match the recording.
markers = clean(rec('lab4')[4]['cmds'][0]['raw'])[1:-1]
explanations = ['เริ่มส่วนของ HEAD ซึ่งอยู่บน main', 'ก้องตั้ง k=75 บน main', 'เส้นแบ่งสองฝั่ง',
                'มินตั้ง k=15 บน min-k15', 'จบส่วนของ min-k15']
rows = ''.join(f'<div class="ml {cls}"><code>{html.escape(line, quote=False)}</code><span>{desc}</span></div>'
               for line, cls, desc in zip(markers, 'hahbh', explanations))
read_file = ('<div class="mk"><div class="win"><h4>params.json<span>ระหว่าง merge</span></h4>'
             + rows + '</div><p class="cfn">Git เขียนทั้งสองค่าและเครื่องหมายลงในไฟล์จริง '
             'ก่อนรันโมเดลต้องลบเครื่องหมายและเก็บเฉพาะค่าที่ตกลงกัน</p></div>')


def conflict_files():
    return files('6', {params: 'conf'}, raw={params: 'มีทั้ง 75 และ 15'})


pending = dict(fork, notes=[(60, 480, 'ยังไม่มี M2', '#d62828')])
mark('conflict')
mark('abort')
scene('รอบแรก อ่าน conflict แล้วลองถอยกลับ', 'LAB 4 ขั้น 3–5', [
    ('3ก', 'รวมแล้วชน', k_panel(pending, 3, 0, 1),
     conflict_files() + out('lab4', 3, 0),
     ('Git หยุดรอ', '`main` ยังชี้ 6 ส่วน `min-k15` ยังชี้ K2', 'บรรทัด `CONFLICT` บอกว่า Git รวม `params.json` เองไม่ได้')),
    ('3ข', 'ดูสถานะ', k_panel(pending, 3, 1),
     out('lab4', 3, 1),
     ('หาไฟล์ที่ต้องแก้', 'การรวมงานยังค้างอยู่', 'ดูชื่อไฟล์หลัง `both modified` แล้วเลือกว่าจะแก้ให้จบหรือยกเลิกการรวม')),
    ('4ก', 'อ่านเครื่องหมาย', read_file,
     conflict_files() + out('lab4', 4, 0),
     ('อ่านจากบนลงล่าง', 'HEAD อยู่ที่ `main` จึงเห็นค่าของก้องก่อน', 'เหนือ `=======` คือ k=75 ใต้เส้นคือ k=15 จาก `min-k15`')),
    ('4ข', 'ลองรัน', k_panel(pending, 4, 1),
     conflict_files() + out('lab4', 4, 1, keep=['json.decoder']),
     ('อ่านบรรทัดสุดท้าย', 'ยังไม่มี commit ใหม่', '`JSONDecodeError` เกิดเพราะเครื่องหมาย conflict ทำให้ไฟล์ผิดรูปแบบ JSON')),
    ('5ก', 'ยกเลิก', k_panel(fork, 5, 0, 2),
     files('6', changed) + out('lab4', 5, [0, 1]),
     ('ถอยกลับก่อน', 'ทั้งสอง branch อยู่ที่เดิม งานใน commit ยังอยู่ครบ', '`git merge --abort` ยกเลิกการรวมที่ค้างอยู่ สถานะกลับเป็น working tree clean')),
    ('5ข', 'ตรวจไฟล์', k_panel(fork, 5, 2),
     files('6') + out('lab4', 5, 2),
     ('เช็กค่าบน main', 'HEAD อยู่ที่ `main` ซึ่งชี้ 6', '`params.json` กลับเป็น k=75 เหมือนก่อนรวม เครื่องหมายหายแล้ว')),
], q='ใช้ `git merge --abort` ได้ถึงเมื่อไร',
   a='ใช้ได้ระหว่างที่ merge ยังค้างอยู่ ก่อนบันทึก merge commit สิ่งที่แก้ระหว่างจัดการ conflict จะหายไป')

mark('fix')
scene('รอบสอง เลือก k=15 แล้วแก้ conflict ให้จบ', 'LAB 4 ขั้น 6–7', [
    ('6ก', 'รวมอีกครั้ง', k_panel(pending, 6, 0, 1),
     conflict_files() + out('lab4', 6, 0),
     ('เริ่มรวมอีกครั้ง', 'หลังถอยกลับ ต้องสั่ง merge ใหม่เพื่อรวม 6 กับ K2', 'เกิด conflict ที่ `params.json` เหมือนรอบแรก')),
    ('6ข', 'แก้ไฟล์', k_panel(pending, 6, 1, 3),
     files('6', {params: 'edit'}, raw={params: '{"k": 15}'}) + out('lab4', 6, [1, 2]),
     ('เลือกจากคะแนน', 'แก้ไฟล์ในโฟลเดอร์แล้ว แต่ `main` ยังอยู่ที่ 6', 'เลือก k=15 เพราะได้ 0.981 สูงกว่า 0.870 ใช้ `echo` เขียนทับได้เพราะไฟล์นี้มีบรรทัดเดียว')),
    ('6ค', 'รันตรวจ', k_panel(pending, 6, 3, 4),
     files('6', {params: 'edit'}, raw={params: '{"k": 15}'}, acc='0.981') + out('lab4', 6, 3),
     ('รันก่อนบันทึก', 'ยังไม่มี commit ใหม่', 'Python อ่านไฟล์ได้แล้ว k=15 ได้ 0.981 ตรงกับผลที่มินจดไว้')),
    ('6ง', 'บอก Git', k_panel(dict(fork, notes=[(60, 480, 'รอ commit', '#b45309')]), 6, 4, 6),
     out('lab4', 6, [4, 5]),
     ('ยืนยันว่าแก้แล้ว', '`git add` บอก Git ว่าแก้ไฟล์แล้ว แต่ยังไม่มี M2', 'อ่าน `All conflicts fixed` ต่อให้จบ คำว่า `still merging` บอกว่ายังต้อง commit')),
    ('6จ', 'commit', k_panel(dict(m2, new=['M2']), 6, 6, y=36,
                           extra=story._dash('M650 79 Q650 148 752 204', labs9.CURB)),
     files('M2', changed) + out('lab4', 6, 6),
     ('ได้โนด M2', 'M2 มี Parent สองตัว คือ 6 ของก้อง และ K2 ของมิน', '`main` เลื่อนไป M2 ทั้งสองฝั่งยังอยู่ในประวัติครบ')),
    ('7ก', 'ตรวจ main', k_panel(m2, 7, 0, 2),
     files('M2', acc=True) + out('lab4', 7, [0, 1]),
     ('ตรวจผลบน main', 'HEAD อยู่บน `main` ที่ M2', '`params.json` มีแค่ k=15 รันซ้ำได้ 0.981')),
    ('7ข', 'ดูกราฟ', k_panel(m2, 7, 2, 3),
     files('M2') + out('lab4', 7, 2, cut=5),
     ('ตามเส้นจาก M2', 'ย้อนจาก M2 เส้นหนึ่งถึง 6 อีกเส้นถึง K2 แล้วต่อไป K1', 'ทั้งสองเส้นเริ่มที่ M1 และกลับมารวมที่ M2')),
    ('7ค', 'ลบ branch', k_panel(dict(m2, gone=['min-k15']), 7, 3),
     files('M2') + out('lab4', 7, [3, 4]),
     ('จบ LAB 4', 'ลบชื่อ `min-k15` แล้ว ยังย้อนจาก M2 ไป K2 และ K1 ได้', 'เหลือ `main` ชื่อเดียว ใช้ k=15 ได้ 0.981')),
], q='เวลาแก้ conflict ต้องเลือกคำตอบของฝั่งใดฝั่งหนึ่งเสมอไหม',
   a='ทีมอาจตกลงเขียนใหม่ได้ ลบเครื่องหมายให้ครบแล้วรันตรวจ ในงานจริงอย่าลืมแก้ README ที่ยังบันทึก 0.944 ตอน k=5 ด้วย')


def pair(first, second):
    return '<div class="cf two">' + first + second + '</div>'


different = pair(win('README.md', 'มินเพิ่มที่โนด 5', '# Wine KNN\nFeatures are scaled before KNN\n<mark>Accuracy 0.944 (k=5)</mark>'),
                 win('check_data.py', 'ก้องเพิ่มที่ D2', '…\n<mark>print("Rows per class:", y.value_counts().sort_index().tolist())</mark>'))
first_line = '<mark># Wine KNN</mark>\nimport json\n…'
last_line = '<mark>print(f"k={k} Test accuracy: {model.score(X_test, y_test):.3f}")</mark>'
qa('ลองทายว่าแก้แบบไหนแล้วจะชนกัน', 'LAB 4 ขั้น 7', [
    ('โจทย์ 1', different, ['มินกับก้องแก้**คนละไฟล์**', 'รวมงานแล้วจะชนกันไหม'], 'นึกถึงโนด 5 และ D2 ใน LAB 3'),
    ('เฉลย 1', different, ['**ไม่ชน** Git รวมให้เองที่ M1', 'ได้ทั้งผลใน README และโค้ดนับแถวของไวน์แต่ละชนิด'],
     'แต่ละไฟล์เปลี่ยนแค่ฝั่งเดียวเมื่อเทียบกับจุดแยก S2'),
    ('โจทย์ 2', pair(win('train.py บรรทัดแรก', 'เพิ่มบน add-title', first_line),
                     win('train.py บรรทัดสุดท้าย', 'แก้บน main', '…\n' + last_line)),
     ['แก้**ไฟล์เดียวกัน** แต่คนละส่วนที่อยู่ห่างกัน', 'รวมงานแล้วจะชนกันไหม'], 'ลองดูว่ามีบรรทัดไหนที่ทั้งสองฝั่งแก้พร้อมกัน'),
    ('เฉลย 2', pair(out('lab4q', 1, [6, 7, 8]), win('train.py หลังรวม', 'ได้ครบทั้งสองส่วน', first_line + '\n' + last_line)),
     ['**ไม่ชน** Git ขึ้น `Auto-merging train.py`', 'มีทั้งชื่อที่เพิ่มด้านบนและข้อความใหม่ตอนพิมพ์คะแนน'],
     'แม้ Git รวมให้เองได้ ก็ยังต้องรันตรวจ'),
    ('โจทย์ 3', pair(win(params, 'ก้องแก้บน main ที่โนด 6', '<mark>{"k": 75}</mark>'),
                     win(params, 'มินแก้บน min-k15 ที่ K2', '<mark>{"k": 15}</mark>')),
     ['แก้**บรรทัดเดียวกัน** เป็นคนละค่า', 'รวมงานแล้วจะชนกันไหม'], 'ทั้งคู่แก้จาก k=5 ที่ M1'),
    ('เฉลย 3', img('lab4-fixed', 'มินกับก้องเห็นผล k = 15 ได้ 0.981 ตรงกัน'),
     ['**ชน** ทีมเลือก k=15 เพราะได้ 0.981 สูงกว่า 0.870',
      'แก้ไฟล์ → รันตรวจ → `git add params.json` → `git commit`'], 'รวมงานสำเร็จที่ M2 ซึ่งมี Parent คือ 6 และ K2'),
], q='เลือก k จากคะแนนชุดทดสอบแบบนี้ในงานจริงได้ไหม',
   a='ใน LAB ใช้เทียบได้ แต่คะแนนมาจากชุดทดสอบ 54 แถวชุดเดียว งานจริงควรเลือก k ด้วยชุด validation หรือ cross-validation แล้วเก็บชุดทดสอบไว้วัดครั้งสุดท้าย')
