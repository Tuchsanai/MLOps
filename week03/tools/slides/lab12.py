"""LAB 1 and LAB 2 pages, in the order of the LAB guides."""
import html
import re
import theory
from deck import free, group, img, lab_page, mark, rich, table
from labs9 import F, chip, clean_hash, folder, graph, layout, opener, out, qa, rec, route, scene
from story import FONT, MONO, LANE, _dash, _ghost, arr, edge, node, note, svg, tag


def win(name,tag_,body):
    return f'<div class="win"><h4>{name}<span>{tag_}</span></h4><pre>{body}</pre></div>'


def B(st, **k):
    return {**st, 'b': {**st['b'], **k.pop('b', {})}, **k}


def commands(lab, step, start=0, stop=None):
    """Keep the command box in the same order as the recorded terminal."""
    lines = []
    for entry in rec(lab)[step]['cmds'][start:stop]:
        cmd = entry['cmd']
        lines.append(cmd.split(' <<', 1)[0] + ' …' if '\n' in cmd else cmd)
    return lines


def on(branch):
    return f'อยู่ที่ <code>{branch}</code>'


def head_move(old, new):
    """Show the previous HEAD and route the arrow around the branch names."""
    x, y = layout(old)[1]
    u, v = layout(new)[1]
    if new['head'].startswith('@'):
        path = f'M{x+48} {y} H890 V48 H{u} V{v-30}'
    elif old['head'] == 'add-scaling':
        path = f'M{x} {y+28} Q{x} {v} {u+54} {v}'
    elif new['head'] == 'add-scaling':
        path = f'M{x+48} {y} Q{u} {y} {u} {v+30}'
    else:
        right = max(x, u) + 96
        path = f'M{x+48} {y} C{right} {y} {right} {v} {u+56} {v}'
    return _ghost(x, y) + _dash(path)


def deleted_mark(x, y, width):
    """Keep the branch name readable under a deletion mark at its corner."""
    return (f'<g transform="translate({x+width/2-4} {y-20})"><g class="nw">'
            '<circle r="15" fill="#d62828" stroke="white" stroke-width="3"/>'
            '<path d="M-6 -6L6 6M6 -6L-6 6" stroke="white" stroke-width="4" stroke-linecap="round"/></g></g>')


def side_act(lines, pos, target, size=21):
    """Horizontal counterpart of graph's vertical act, ending just outside the target."""
    x, y = pos
    box, w, h = chip(x, y, lines, fs=size)
    tx, ty = target
    sx, sy = x+w, min(max(ty, y+16), y+h-16)
    return _dash(f'M{sx} {sy} Q{sx+12} {ty} {tx} {ty}', '#d8741a') + box


def panel(state, lines=(), *, pos=(24, 30), size=21, bounds=(990, 530), previous=None, extra='', act=None):
    """Use graph's act above commits and connect side boxes to the edge of a branch."""
    labels, _ = layout(state)
    if act in state['n'] and state['b'].get(state['head']) == (act, 'u'):
        x, y = state['n'][act]
        extra += side_act(lines, pos, (x-50, y-24), size)
    elif act in state['n']:
        x, y = state['n'][act]
        state = B(state, act=(lines, act, pos[0]-x, pos[1]-y))
    elif act:
        x, y, width = labels[act]
        extra += side_act(lines, pos, (x-width/2-10, y), size)
    elif lines:
        extra += chip(*pos, lines, fs=size)[0]
    for name in state.get('gone', ()):
        extra += deleted_mark(*labels[name])
    drawing = graph(B(state, gone=[]))
    if previous:
        extra += head_move(previous, state)
    drawing = re.sub(r'viewBox="[^"]+"', f'viewBox="0 0 {bounds[0]} {bounds[1]}" data-wine=""', drawing)
    return drawing.replace('</svg>', extra + '</svg>')


# ==================== LAB 1 ====================
group('01 LAB 1 · สร้างและสลับ branch')
lab_page(1)
opener('LAB 1: มินอยากทดลองโมเดล โดยไม่ให้งานของก้องพัง','LAB 1','lab1','ก้องใช้ main ได้ 0.722 ส่วนมินทดลองบน add-scaling ได้ 0.944',
 ['**3 commit แรก** คือโนด 1–3 ในหน้า 2–3 คราวนี้เราสร้างเอง รหัสจึงต่างจากตัวอย่าง',
  'ก้องใช้ `main` ได้ 0.722 มินจะลองปรับสเกลบน `add-scaling`',
  'เข้า devtools แล้วพิมพ์ `ls /workspace` ถ้ามี `wine-lab` ให้เปลี่ยนชื่อเก็บไว้ก่อน'],
 [('เข้า devtools','ssh'),('สร้าง + commit 1','`load_data.py`'),('ครบ 3 commit','โมเดล + README'),('ดู HEAD','`git branch`'),('สร้าง branch','`git branch ชื่อ`'),('ย้าย HEAD','`git switch`'),('ทดลอง','S1 และ S2'),('กลับ main','`git checkout`')],
 'เปิดคู่มือตามเลขขั้นและตัวอักษร เช่น 2ข–ค คือขั้น 2 ช่วง ข และ ค',
 q='ถ้ารหัส commit ต่างจากในสไลด์ จะตรวจอย่างไรว่าทำถูก',a='เทียบข้อความและลำดับใน `git log --oneline` ก่อนเริ่มให้ตั้ง `user.name` และ `user.email` ถ้ายังไม่เคยตั้ง')


def lab1(step, start=0, stop=None):
    return commands('lab1', step, start, stop)


def load_data():
    source = rec('lab1')[2]['cmds'][4]['cmd'].splitlines()[1:-1]
    code = ''.join(f'<text x="78" y="{284+34*i}" font-family="{MONO}" font-size="22">{html.escape(line)}</text>'
                   for i, line in enumerate(source))
    return svg(860, 470, chip(56, 40, lab1(2, 4, 7), fs=23)[0]
               + '<rect x="56" y="190" width="748" height="232" rx="12" fill="#fbfcfd" stroke="#cfd8e3" stroke-width="2"/>'
               + note(78, 235, 'load_data.py', '#12305e', 25) + code)


start = svg(860, 470, chip(285, 70, lab1(2, 0, 4), fs=24)[0]
            + note(198, 302, 'Git เก็บประวัติไว้ในโฟลเดอร์ซ่อน .git', '#12305e', 28)
            + note(216, 352, 'ตอนนี้ยังไม่มีไฟล์งานและยังไม่มี commit', '#4b5d73', 23))
empty = '<div class="fold"><div class="fh"><b>wine-lab</b><span>ยังไม่มีไฟล์งาน</span></div><div class="ff"><b>.git</b><span>โฟลเดอร์ซ่อนของ Git</span></div></div>'
base = {'1': (94, 290), '2': (269, 290), '3': (444, 290)}


def history(n, lines, commit=True):
    tip = str(n)
    state = {'n': dict(list(base.items())[:n]), 'b': {'main': (tip, 'r')}, 'head': 'main', 'gap': 16}
    if not commit:
        return graph(state).replace('</svg>', chip(30, 56, lines)[0] + '</svg>')
    return graph(B(state, new=[tip], act=(lines, tip, -64 if n == 1 else -170, -234)))


scene('สร้างโปรเจกต์ทีละช่วง จนมี 3 commit','LAB 1 ขั้น 2–3',[
 ('2ก','เริ่มใช้ Git',start,empty+out('lab1',2,3),
  ('สร้างโฟลเดอร์','ยังไม่มีโนด เพราะ `git init` แค่เริ่มเก็บประวัติ','ได้โฟลเดอร์ `wine-lab` และตั้งชื่อ branch แรกว่า `main`')),
 ('2ข–ค','อ่านข้อมูล',load_data(),folder('1','ยังไม่ commit',{'load_data.py':'new'})+out('lab1',2,[5,6]),
  ('รันไฟล์แรก','ยังไม่มีโนด การรันไฟล์ไม่ได้สร้าง commit','`load_data.py` อ่านข้อมูลไวน์ได้ 178 แถว 13 คอลัมน์ที่ใช้ทำนาย')),
 ('2ง','commit 1',history(1,lab1(2,7)),folder('1',on('main'))+out('lab1',2,7,keep=['Untracked files','load_data.py'])+out('lab1',2,[9,10]),
  ('เก็บไฟล์แรก','ได้โนด 1 ชื่อ `Load wine data` และ `main` ชี้มาที่นี่','ก่อนบันทึก Git แสดงไฟล์ในกลุ่ม Untracked files หลังบันทึก `git log` มี 1 บรรทัด')),
 ('3ก–ข','ฝึกโมเดล',history(1,lab1(3,0,4),False),folder('2','ไฟล์ใหม่ยังไม่ commit',{'params.json':'new','train.py':'new'},acc=True)+out('lab1',3,[2,3]),
  ('ลองใช้ KNN','ยังมีแค่โนด 1 ไฟล์ใหม่ทั้งสองยังอยู่ในโฟลเดอร์เท่านั้น','`train.py` อ่าน k=5 จาก `params.json` แล้วฝึกโมเดล ได้คะแนน 0.722')),
 ('3ค','commit 2',history(2,lab1(3,4,7)),folder('2',on('main'))+out('lab1',3,[5,6]),
  ('เก็บโมเดล','โนด 2 ต่อจาก 1 และ `main` เลื่อนมาชี้ 2','ประวัติมี 2 บรรทัด ตัวล่าสุดอยู่บนสุด เก็บทั้ง `params.json` และ `train.py`')),
 ('3ง','commit 3',history(3,lab1(3,7)),folder('3',on('main'),{'README.md':'new'})+out('lab1',3,10),
  ('เพิ่ม README','โนด 3 ต่อจาก 2 ตอนนี้ `main` ชี้ 3','อ่านประวัติจากล่างขึ้นบน เราเก็บไฟล์อ่านข้อมูล โมเดล และ README ทีละเรื่อง')),
],q='ทำไมตอนฝึกโมเดลได้ 0.722 ครั้งแรกจึงยังมีแค่โนด 1',a='ตอนนั้นเพิ่งรันไฟล์ ต้องเลือกไฟล์ด้วย `git add` แล้วบันทึกด้วย `git commit` จึงจะได้โนด 2 จากนั้นเพิ่ม README เป็นโนด 3')

def inspect_head(state, lines):
    x, y = layout(state)[1]
    box, _, h = chip(x-110, 140, lines)
    arrow = _dash(f'M{x} {140+h} V{y-32}', '#d8741a')
    return graph(state).replace('</svg>', arrow + box + '</svg>')


g1 = {'n':base,'b':{'main':('3','r')},'head':'main','gap':18}
g2 = B(g1,b={'add-scaling':('3','d')})
g3 = B(g2,head='add-scaling')
# graph reserves space for a side-by-side act but only draws vertical arrows.
create_scaling = graph(B(g2,new=['add-scaling'],act=(lab1(5,0,2),'add-scaling',122,-26)))
bx, by, bw = layout(g2)[0]['add-scaling']
create_scaling = create_scaling.replace('</svg>', _dash(f'M{bx+122} {by} H{bx+bw/2+6}', '#d8741a') + '</svg>')
main_files = folder('3',on('main'))
# what every part of the first `git log --oneline` line says, in the colours of the graph
read_line = '<div class="rd"><h4>อ่านบรรทัดบนสุดทีละส่วน</h4>' + ''.join(
    f'<div><code style="--c:{c}">{html.escape(part)}</code><span>{rich(says)}</span></div>' for part, c, says in [
        (clean_hash('lab1',3,9), '#006b61', 'รหัสของ commit (โนด 3)'),
        ('HEAD -> main', '#c2410c', 'HEAD ชี้ `main` คือเราอยู่ที่นี่'),
        ('add-scaling', '#1d5c86', 'อีก branch ที่ชี้โนด 3 ด้วย แต่เราไม่ได้อยู่'),
        ('Add README', '#1b2636', 'ข้อความของ commit')]) + '</div>'
scale_files = folder('3',on('add-scaling'))
mark('list'); mark('new'); mark('switch'); mark('listv')
scene('สร้าง add-scaling แล้วย้าย HEAD ไปหา','LAB 1 ขั้น 4–6',[
 ('4ก','ดู branch',graph(B(g1,act=(lab1(4,0,1),'main',-100,-140))),main_files+out('lab1',4,0),
  ('เราอยู่ที่ไหน','ตอนนี้มีแค่ `main` ชี้โนด 3','เครื่องหมาย `*` หน้า `main` บอกว่ากำลังใช้ branch นี้')),
 ('4ข','ดู HEAD',inspect_head(g1,lab1(4,1)),main_files+out('lab1',4,1),
  ('HEAD ชี้ที่ไหน','HEAD ชี้ชื่อ `main` แล้ว `main` ชี้โนด 3','`HEAD -> main` ในวงเล็บบอกว่า HEAD ชี้ `main` และอยู่ที่ commit `Add README`')),
 ('5ก','สร้างชื่อ',create_scaling,main_files+out('lab1',5,[0,1]),
  ('สร้าง add-scaling','ป้าย `add-scaling` ชี้โนด 3 เหมือน `main`','มีชื่อใหม่ แต่ `*` ยังอยู่หน้า `main` เพราะยังไม่ได้สลับ branch')),
 ('5ข','ดูประวัติ',graph(B(g2,act=(lab1(5,2,3),'3',-140,-140))),out('lab1',5,2)+read_line,
  ('สองชื่อที่โนด 3','`main` และ `add-scaling` ชี้โนด 3 เหมือนกัน','ในวงเล็บคือชื่อทั้งหมดที่ชี้ commit นี้ ประวัติยังมี 3 บรรทัด การสร้าง branch ไม่ได้เพิ่ม commit')),
 ('5ค','เทียบรหัส',graph(B(g2,act=(lab1(5,3),'3',-140,-140))),main_files+out('lab1',5,3),
  ('แต่ละชื่อชี้รหัสไหน','ทั้งสองชื่อมีรหัสเดียวกัน จึงชี้โนดเดียวกัน','`-v` แสดงรหัสที่แต่ละ branch ชี้อยู่ branch เป็นแค่ป้ายชี้ commit ไม่ได้คัดลอกไฟล์ทั้งโฟลเดอร์')),
 ('6ก','ย้าย HEAD',graph(B(g3,prev=g2,cmd=lab1(6,0,1),chipat=(-455,-192))),scale_files+out('lab1',6,0),
  ('สลับ branch','HEAD ย้ายจาก `main` ไปชี้ `add-scaling`','ไฟล์ยังเหมือนเดิม เพราะทั้งสองชื่อชี้โนด 3')),
 ('6ข','ตรวจอีกครั้ง',inspect_head(g3,lab1(6,1)),scale_files+out('lab1',6,[1,2]),
  ('ตรวจว่าอยู่ถูกที่','HEAD ชี้ `add-scaling` ซึ่งยังชี้โนด 3','`*` และ `HEAD -> add-scaling` บอกตรงกันว่าเราย้ายมาแล้ว ส่วน `main` ยังชี้ commit เดิม')),
],q='ถ้าสร้าง branch แล้วลืมสลับไป งานที่ commit จะไปอยู่ที่ไหน',a='บน `main` เพราะ commit ใหม่เลื่อนเฉพาะ branch ที่ HEAD ชี้ ก่อนบันทึกให้ดู `*` ใน `git branch`')

scaled = {'n':{'1':(85,366),'2':(245,366),'3':(405,366),'S1':(575,206),'S2':(739,206)},
          'b':{'main':('3','r'),'add-scaling':('S2','u')},'head':'add-scaling','gap':45}
before = B(scaled,n={k:v for k,v in scaled['n'].items() if k in base},b={'add-scaling':('3','d')})
first = B(scaled,n={k:v for k,v in scaled['n'].items() if k!='S2'},b={'add-scaling':('S1','u')},new=['S1'])
back = B(scaled,head='main')
mark('checkout')
scene('ทดลองบน add-scaling แล้วกลับ main มาดูว่าอะไรเปลี่ยน','LAB 1 ขั้น 7–8',[
 ('7ก–ข','ปรับสเกล',panel(before,lab1(7,0,3)),folder('S1',on('add-scaling'),{'train.py':'edit'},acc=True)+out('lab1',7,[1,2]),
  ('ปรับแล้วลองรัน','ยังไม่มีโนดใหม่ มินเพิ่งแก้ `train.py` ในโฟลเดอร์','StandardScaler ปรับแต่ละคอลัมน์ให้มีสเกลใกล้กัน คะแนนเพิ่มจาก 0.722 เป็น 0.944')),
 ('7ค','เก็บ S1',panel(first,lab1(7,3,5),act='S1',pos=(34,140)),folder('S1',on('add-scaling'),acc=True)+out('lab1',7,4),
  ('เก็บโมเดลที่ดีขึ้น','S1 ต่อจาก 3 และ `add-scaling` เลื่อนมาชี้ S1 ส่วน `main` ยังชี้ 3','เมื่อ commit จะเลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่')),
 ('7ง','เก็บ S2',panel(B(scaled,new=['S2']),lab1(7,5,9),act='S2',size=18,pos=(16,12)),folder('S2',on('add-scaling'),{'README.md':'mod'})+out('lab1',7,[6,8]),
  ('จดวิธีปรับสเกล','S2 ต่อจาก S1 ตอนนี้ `add-scaling` ชี้ S2','`>>` เขียนต่อท้าย README จึงมี 2 บรรทัด คะแนนยังเป็น 0.944')),
 ('7จ','ดู 5 โนด',panel(scaled,lab1(7,9)),folder('S2',on('add-scaling'))+out('lab1',7,9),
  ('ไล่จาก S2','จาก S2 ย้อนผ่าน S1 ไปถึง 3 แล้วต่อไปถึง 2 และ 1','ประวัติมี 5 บรรทัด สองบรรทัดบนเป็นงานของมิน ส่วน `main` ยังชี้ 3')),
 ('8ก','กลับ main',panel(back,lab1(8,0,2),previous=scaled,pos=(687,403)),folder('3',on('main'),{'train.py':'mod','README.md':'mod'})+out('lab1',8,[0,1]),
  ('กลับไปดู README','HEAD กลับมาชี้ `main` ที่โนด 3 ส่วน `add-scaling` ยังชี้ S2','README เหลือบรรทัดเดียว เพราะมินเพิ่มบรรทัดที่สองไว้ที่ S2')),
 ('8ข','รันอีกครั้ง',panel(back,lab1(8,2,3)),folder('3',on('main'),acc=True)+out('lab1',8,2),
  ('ตรวจโมเดลของก้อง','HEAD ยังชี้ `main` ที่โนด 3','`train.py` กลับเป็นรุ่นที่ยังไม่ปรับสเกล จึงได้ 0.722 เท่าเดิม')),
 ('8ค','ดู main',panel(back,lab1(8,3,4)),main_files+out('lab1',8,3),
  ('ไล่จาก main','จากโนด 3 ย้อนตาม Parent ได้แค่ 2 และ 1','`git log` เริ่มจาก HEAD จึงแสดง 3 บรรทัด')),
 ('8ง','ดูทั้งหมด',panel(back,lab1(8,4)),main_files+out('lab1',8,4),
  ('งานมินยังอยู่','`add-scaling` ชี้ S2 ซึ่งมี S1 เป็น Parent','เติม `--all` เพื่อดูทุก branch จึงเห็นครบ 5 commit')),
],q='ทำไมกลับ main แล้วคะแนนและ README เปลี่ยนพร้อมกัน',a='Git เปลี่ยนไฟล์ทั้งโฟลเดอร์ให้ตรงกับโนด 3 ส่วนโมเดลที่ได้ 0.944 อยู่ที่ S1 และมินเพิ่มคำอธิบายลง README ที่ S2')

# ==================== LAB 2 ====================
theory.t_label()
group('02 LAB 2 · เปลี่ยนชื่อและลบ branch')

def lab2(step, start=0, stop=None):
    return commands('lab2', step, start, stop)


# Leave the bottom row free for the experiment. All the other nodes stay put.
initial = {'n':{'1':(82,240),'2':(242,240),'3':(422,240),'S1':(583,70),'S2':(747,70)},
           'b':{'main':('3','r'),'add-scaling':('S2','r')},'head':'main','gap':40}
experiments = {'X1':(574,406),'X2':(688,406),'X3':(802,406)}
idea = B(initial,b={'idea':('3','d')})
experiment = B(initial,b={'experiment':('3','d')},head='experiment')


def lab2_graph(state, lines, **opts):
    drawing = panel(state, lines, bounds=(1050,565), **opts)
    # Give the curve down to X1 or T3 room beside the caption of commit 3.
    x, y = state['n']['3']
    return drawing.replace(f'x="{x}" y="{y+80}"', f'x="{x-13}" y="{y+80}"')


def trial_state(n, name='experiment'):
    subset = dict(list(experiments.items())[:n])
    return B(initial,n={**initial['n'],**subset},b={name:(f'X{n}','d')},head=name)


# ---- opening page of LAB 2: the story in three pictures, then the nine steps grouped like the guide
def act(state, notes=(), view='4 36 636 560', centred=False):
    """small graph with large names; only the end of the history that matters here"""
    drawing = graph(state, txt=False)
    extra = ''.join(note(x, y, words, colour, 23) for x, y, words, colour in notes)
    if centred:
        extra = extra.replace('<text ', '<text text-anchor="middle" ')
    return re.sub(r'viewBox="[^"]+"', f'viewBox="{view}"', drawing).replace('</svg>', extra + '</svg>')


# Only the trial is drawn: LAB 2 never touches add-scaling, so it would be one more thing to explain.
small = {'n':{'3':(46,170)},'b':{'main':('3','r')},'head':'main','gap':14}
tries = {'X1':(172,390),'X2':(268,390),'X3':(364,390)}
trying = B(small,n={**small['n'],**tries},b={'experiment':('X3','d')},head='experiment')
gone = B(small,n={**small['n'],**tries},fade=['X1','X2','X3'])


def score(node, k, accuracy, colour):
    """the value of k and what it scored, written above its commit"""
    x, y = {**small['n'],**tries}[node]
    return [(x,y-dy,t,colour) for t,dy in ((f'k={k}',80),(accuracy,52))]


main_score = score('3',5,'0.722',LANE['main'])
ks = [line for node,k,acc in (('X1',31,'0.685'),('X2',51,'0.685'),('X3',101,'0.667')) for line in score(node,k,acc,'#c92a2a')]
story_view = dict(view='0 60 602 500',centred=True)
def story_acts(question, acts):
    """one question and three pictures: before, during, after. acts=[(class, heading, graph, caption)]"""
    return (f'<p class="tale">{question}</p><div class="acts">'
            + '<u>→</u>'.join(f'<div class="act {cls}"><h3>{head}</h3><div class="pane">{g}</div><p>{rich(cap)}</p></div>' for cls,head,g,cap in acts) + '</div>')


acts = [('','1. ก่อนเริ่ม',act(small,main_score,**story_view),'`main` ได้ **0.722**'),
        ('bad','2. ลอง 3 ค่าบน branch ใหม่',act(trying,main_score+ks,**story_view),'คะแนน**แย่ลงทุกค่า**'),
        ('good','3. ลบ branch ทดลอง',act(gone,main_score+[(268,480,'ลบ branch นี้แล้ว','#c92a2a')],**story_view),'`main` ยังได้ **0.722** เท่าเดิม')]
tale = story_acts('ก้องลองเปลี่ยนค่า k แล้วคะแนนแย่ลง จะลบงานทดลองนี้อย่างไร', acts)
plan = route([
 ('เริ่มแล็บ','#1f6fb5','ดูว่าพร้อมเริ่มไหม',[(1,'อยู่ที่ main ไม่มีงานค้าง','`git status`','')]),
 ('ลบแบบง่าย','#16794a','branch ที่ยังไม่มีงานใหม่',[(2,'ลบ idea ได้เลย','`git branch -d idea`','ok')]),
 ('ทดลองค่า k','#713f97','ลองบน branch ใหม่',[(3,'สร้าง branch แล้วย้ายไป','`git switch -c experiment`',''),(4,'ลอง 3 ค่า แย่ลงทุกค่า','k = 31, 51, 101',''),(5,'เปลี่ยนชื่อเป็น k101','`git branch -m k101`','')]),
 ('ลบให้ถูกวิธี','#c92a2a','เจอ error 2 แบบก่อนลบได้',[(6,'ลบไม่ได้ ยังใช้อยู่','`git branch -d k101`','no'),(7,'กลับ main ตั้งชื่อ k101-bad','`git switch main` · `git branch -m …`',''),(8,'ลบไม่ได้ ยังไม่ merge','`git branch -d k101-bad`','no'),(9,'ยืนยันลบด้วย -D','`git branch -D k101-bad`','ok')]),
 ('ตรวจผล','#16794a','งานจริงต้องไม่เปลี่ยน',[(9,'main ยังได้ 0.722','`python train.py`','ok')]),
],'กล่องแดงคือ error ที่ตั้งใจให้เจอ ไม่ได้แปลว่าคุณทำผิด',plain=True)
opener('LAB 2: ทดลองแล้วไม่ดีขึ้น จะลบ branch อย่างไร','LAB 2','lab2-delete','Git เตือนเมื่อใช้ -d ส่วน -D ยืนยันลบ',
 ['เริ่มที่ `main` ของก้อง ค่าตั้งต้น k=5 ได้ **0.722**',
  'ก้องลอง k=31, 51 และ 101 บน `experiment` เก็บครั้งละ commit ได้ X1, X2 และ X3',
  'ทั้งสามครั้งได้คะแนนต่ำกว่าเดิม ก่อนลบลองดูว่าจาก `main` ย้อนตาม Parent ไปถึง X3 ไหม'],
 [('ตรวจจุดเริ่ม','`git status`'),('ลบ idea','`git branch -d`'),('สร้างแล้วย้าย','`switch -c`'),('ลอง k 3 ค่า','31 · 51 · 101'),('เปลี่ยนชื่อ','`git branch -m`'),('ลบไม่ได้','ยังใช้อยู่'),('ย้ายออก','`git switch`'),('-d เตือน','ยังไม่รวมงาน'),('ยืนยันลบ','`git branch -D`')],
 'ขั้น 6 และ 8 จะขึ้น error ลองอ่านดูว่า Git ห้ามลบด้วยเหตุผลเดียวกันไหม',
 q='ก่อนเริ่ม LAB 2 ต้องเห็นอะไร',a='`git status` บอก On branch main และ working tree clean ส่วน `git branch` แสดง `add-scaling` กับ `* main` ภาพในขั้นแรกไม่ได้วาด `add-scaling` เพราะ LAB นี้ไม่ได้แก้ branch นั้น',
 views=[('เรื่องของ LAB นี้',tale),('ทำอะไรบ้าง 9 ขั้น',plan)])


def trial(n, letter, k):
    tip = f'X{n}'
    start = 4*(n-1)
    state = B(trial_state(n),new=[tip])
    files = folder(tip,on('experiment'),{'params.json':'mod'},acc=True)
    result = out('lab2',4,[start+1,start+3])
    parent = '3' if n==1 else f'X{n-1}'
    return ('4'+letter, f'k={k}',lab2_graph(state,lab2(4,start,start+4),act=tip,pos=(605,166)),files+result,
            (f'ลอง k={k}',f'{tip} ต่อจาก {parent} และ `experiment` เลื่อนมาชี้ {tip} ส่วน `main` ยังชี้ 3',
             f'k={k} ได้ {F[tip]["acc"]} ต่ำกว่า 0.722 บน `main`'))


k101 = trial_state(3,'k101')
mark('rename'); mark('switchc')
scene('สร้าง branch ลองค่า k สามครั้ง แล้วเปลี่ยนชื่อ','LAB 2 ขั้น 2–5',[
 ('2ก','สร้าง idea',lab2_graph(B(idea,new=['idea']),lab2(2,0,2),act='idea',pos=(64,353)),main_files+out('lab2',2,[0,1]),
  ('เพิ่มชื่อ idea','`idea` กับ `main` ชี้โนด 3 เหมือนกัน','ยังไม่มีงานใหม่บน `idea` และ `*` ยังอยู่หน้า `main`')),
 ('2ข','ลบ idea',lab2_graph(B(idea,gone=['idea']),lab2(2,2),act='idea',pos=(32,353)),main_files+out('lab2',2,[2,3]),
  ('ลบด้วย -d','ป้าย `idea` หายไป แต่ `main` ยังชี้โนด 3','ลบได้ทันที เพราะ `idea` ยังไม่มี commit ที่ต่างจาก `main`')),
 ('3','สร้างแล้วย้าย',lab2_graph(experiment,lab2(3),previous=initial,pos=(678,389)),folder('3',on('experiment'))+out('lab2',3,[0,1]),
  ('คำสั่งเดียวทำสองอย่าง','สร้าง `experiment` ที่โนด 3 แล้ว HEAD ย้ายไปชี้ชื่อนี้','`-c` ย่อจาก create เท่ากับสั่ง `git branch` แล้วตามด้วย `git switch`')),
 trial(1,'ก',31),
 trial(2,'ข',51),
 trial(3,'ค',101),
 ('4ง','ดูประวัติ',lab2_graph(trial_state(3),lab2(4,12)),folder('X3',on('experiment'))+out('lab2',4,12),
  ('ทดลองครบ 3 ค่า','จาก X3 ย้อนไป X2 และ X1 แล้วถึงโนด 3 ที่ `main` ชี้อยู่','มี 6 บรรทัด สามบรรทัดบนเป็นงานทดลอง ไม่มีค่าไหนดีกว่า k=5')),
 ('5ก–ข','เปลี่ยนชื่อ',lab2_graph(k101,lab2(5),act='k101',pos=(216,444)),folder('X3',on('k101'))+out('lab2',5,[1,2]),
  ('ตั้งชื่อให้รู้ว่าลองอะไร','`experiment` เปลี่ยนชื่อเป็น `k101` ยังชี้ X3 เหมือนเดิม','ใส่ชื่อใหม่ชื่อเดียวหลัง `-m` เพื่อเปลี่ยนชื่อ branch ที่กำลังใช้ รหัสทั้ง 3 ตัวคงเดิม')),
],q='รู้ได้อย่างไรว่าเปลี่ยนชื่อแล้ว commit ยังอยู่ครบ',a='เทียบสามบรรทัดบนในขั้น 4ง กับขั้น 5ข รหัสและข้อความของ X3, X2, X1 เหมือนเดิมทุกตัว')

outside = B(k101,head='main')
bad = B(trial_state(3,'k101-bad'),head='main')
removed = B(initial,n=bad['n'],fade=list(experiments))
mark('delete')
scene('ลบ k101 ทำไม Git จึงเตือนสองครั้ง','LAB 2 ขั้น 6–9',[
 ('6','ลองลบ',lab2_graph(k101,lab2(6),act='k101',pos=(340,504)),'<div class="pane mini">'+img('sitting','ก้องกำลังเลื่อยกิ่ง k101 ที่ตัวเองนั่งอยู่')+'</div>'+out('lab2',6,0),
  ('ยังใช้ branch นี้อยู่','HEAD ชี้ `k101` อยู่ Git จึงไม่ให้ลบ','`used by worktree` บอกว่าโฟลเดอร์นี้กำลังใช้ branch นี้อยู่ ใช้ `-D` ก็ลบไม่ได้')),
 ('7ก','ย้ายออก',lab2_graph(outside,lab2(7,0,1),previous=k101,pos=(783,174)),folder('3',on('main'),{'params.json':'mod'})+out('lab2',7,0),
  ('สลับกลับ main','HEAD ย้ายกลับมาชี้ `main` ส่วน `k101` ยังชี้ X3','`params.json` กลับเป็น k=5 ตามไฟล์ที่โนด 3')),
 ('7ข','เปลี่ยนชื่อ',lab2_graph(B(bad,new=['k101-bad']),lab2(7,1),act='k101-bad',pos=(130,480)),main_files+out('lab2',7,[1,2]),
  ('เปลี่ยนชื่อจาก main','`k101` กลายเป็น `k101-bad` โดย HEAD ยังอยู่ที่ `main`','ใส่ชื่อเก่าแล้วตามด้วยชื่อใหม่ เพื่อเปลี่ยนชื่อ branch อื่น')),
 ('8ก','ดูก่อนลบ',lab2_graph(bad,lab2(8,0,1)),main_files+out('lab2',8,0,cut=7),
  ('ไล่ตาม Parent','จาก `main` ย้อนได้จาก 3 ไป 2 และ 1 แต่ไปไม่ถึง X1, X2 และ X3','งานทดลอง 3 commit อยู่บน `k101-bad` เท่านั้น')),
 ('8ข–ค','-d เตือน',lab2_graph(bad,lab2(8,1),act='k101-bad',pos=(195,480)),main_files+out('lab2',8,1,cut=1)+out('lab2',8,2),
  ('ยังไม่ได้รวมงาน','`k101-bad` ยังชี้ X3 ถ้าลบชื่อนี้จะไม่มี branch ไหนชี้ถึงงานทดลองทั้งสามครั้ง','`not fully merged` เตือนว่ายังไม่ได้รวมงาน Git จึงเก็บชื่อนี้ไว้')),
 ('9ก','ยืนยัน -D',lab2_graph(B(bad,gone=['k101-bad'],fade=list(experiments)),lab2(9,0,2),act='k101-bad',pos=(195,480)),main_files+out('lab2',9,[0,1]),
  ('ตั้งใจทิ้งผลทดลอง','ป้าย `k101-bad` ถูกลบ โนด X1, X2 และ X3 จางลงเพราะไม่มีชื่อไหนชี้ถึงแล้ว','เหลือ `main` และ `add-scaling` จดรหัสหลังคำว่า `was` ไว้เผื่อกู้คืน')),
 ('9ข','ดูทั้งหมด',lab2_graph(removed,lab2(9,2,3)),main_files+out('lab2',9,2),
  ('ดู 5 commit ที่เหลือ','จากสองชื่อที่เหลืออยู่ ไล่ถึงแค่ 1, 2, 3, S1 และ S2','แม้เติม `--all` ก็ไม่เห็น X1, X2 และ X3 ในประวัติแล้ว')),
 ('9ค','ตรวจ main',lab2_graph(removed,lab2(9,3)),folder('3',on('main'),acc=True)+out('lab2',9,3),
  ('ตรวจงานของก้อง','HEAD ชี้ `main` ที่โนด 3 ส่วน `add-scaling` ชี้ S2 รอใช้ใน LAB 3','k=5 ได้ 0.722 เท่าเดิม งานทดลองไม่ได้เปลี่ยนโมเดลบน `main`')),
],q='error ในขั้น 6 กับ 8 ต่างกันอย่างไร',a='ขั้น 6 กำลังใช้ branch นี้อยู่ ต้องย้ายออกก่อน ขั้น 8 ยังไม่ได้รวมงาน ถ้าต้องการเก็บไว้ให้รวมงานก่อน ใช้ `-D` เมื่อแน่ใจว่าจะทิ้งเท่านั้น')

rows = [('กำลังใช้ branch นั้นอยู่','ลบไม่ได้','ลบไม่ได้'),
        ('รวมงานแล้ว หรือไม่มี commit ใหม่','ลบได้','ลบได้'),
        ('ยังไม่ได้ merge และยังไม่ได้ push','**ไม่ลบ ขึ้น error**','**ลบทันที**')]
rules = ''.join('<tr>'+''.join(f'<td>{rich(c)}</td>' for c in row)+'</tr>' for row in rows)
recovery = rich('สร้างชื่อใหม่ที่รหัสหลัง `was` ทันที จะได้คืนครบ **3 commit** เพราะแต่ละตัวจำ Parent จึงย้อนจาก X3 ไป X2 และ X1 ได้')
free('เลือก -d หรือ -D และถ้าลบผิดทำอย่างไร','LAB 2 ขั้น 9',
     '<div class="dd"><div class="pane">'+img('lab2-delete','-d เตือนเมื่อยังไม่รวมงาน ส่วน -D ยืนยันลบ')+
     '</div><div><table><tr><th>สถานการณ์</th><th><code>-d</code></th><th><code>-D</code></th></tr>'+rules+
     '</table><div class="res"><b>ถ้าลบผิด (อ่านไว้ ไม่ต้องรันใน LAB)</b><span>'+recovery+'</span>'+
     out('lab2b',1,[0,1,3])+'</div></div></div>',
     'เริ่มจาก `-d` ทุกครั้ง ถ้า Git เตือน ให้ตรวจงานก่อนใช้ `-D`',
     q='รหัส fbb6884 มาจากไหน กู้ได้ตลอดไปไหม',a='เป็นรหัส X3 ในตัวอย่าง ให้ใช้รหัสหลัง was ในเครื่องของตัวเองและกู้ทันที เพราะ Git อาจเก็บกวาด commit ที่ไม่มีชื่อชี้ถึงในภายหลัง')


# The practice commit belongs only to try-b, outside the shared LAB history.
def try_b(deleted=False):
    x, y = 590, 427
    colour = LANE['try-b']
    commit = clean_hash('p2',2,4)
    branch = edge(practice['n']['3'],(x,y),corner=True,c=colour) + node(x,y,'T3','try-b')
    branch += (f'<text x="{x}" y="{y+58}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{colour}">{commit}</text>'
               f'<text x="{x}" y="{y+80}" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700">Try k=3</text>')
    label, width = tag(x+115,y,'try-b',fs=21)
    if deleted:
        branch = f'<g opacity=".2">{branch}</g>'
        label += deleted_mark(x+115, y, width)
        action = chip(750, 175, commands('p2',2,6))[0] + _dash(f'M785 249 C785 350 705 320 705 {y-34}', '#d8741a')
    else:
        action = side_act(commands('p2',2,0,6), (56,378), (x-48,y+19), size=19)
    branch += arr(x+70,y,x+41,y,colour) + label
    return lab2_graph(practice,(),extra=branch+action)


practice = B(initial,n={k:(x,280 if k in base else y) for k,(x,y) in initial['n'].items()})
qa_a = B(practice,b={'try-a':('3','d')})
qa_c = B(practice,b={'try-c':('3','d')},head='try-c')
qa('ลองทาย: ลบ branch เหล่านี้ด้วยคำสั่งอะไร','LAB 2 ขั้น 9',[
 ('โจทย์ 1',lab2_graph(qa_a,commands('p2',1,0,2),act='try-a',pos=(14,387),size=19),['อยู่ที่ `main` เพิ่งสร้าง `try-a` แล้วเปลี่ยนใจ ยังไม่ได้ commit','จะลบ `try-a` ด้วยอะไร'],'ดูว่า branch นี้มี commit ที่ main ไม่มีหรือเปล่า'),
 ('เฉลย 1',lab2_graph(B(qa_a,gone=['try-a']),commands('p2',1,2),act='try-a',pos=(34,381)),['`git branch -d try-a`','ทั้งสองชื่อชี้โนด 3 ไม่มีงานใหม่ จึงลบได้เลย'],'หายแค่ชื่อ try-a ส่วน main ยังชี้โนด 3'),
 ('โจทย์ 2',try_b(),['ลอง k=3 บน `try-b` ได้ 0.685 แล้วบันทึกเป็น T3','กลับมาที่ `main` แล้ว ถ้าแน่ใจว่าจะทิ้งงานนี้ จะลบอย่างไร'],'T3 ยังไม่ได้รวมเข้า main'),
 ('เฉลย 2',try_b(True),['`-d` เตือนว่า `not fully merged` เพราะจาก `main` ย้อนไปไม่ถึง T3','เมื่อแน่ใจว่าไม่ใช้แล้วจึงสั่ง `git branch -D try-b`'],'ใช้ -D เฉพาะเมื่อตัดสินใจทิ้งงานแล้ว'),
 ('โจทย์ 3',lab2_graph(qa_c,commands('p2',3,0,2),act='try-c',pos=(22,387)),['เพิ่งสร้างและสลับมา `try-c` ยังไม่ได้ commit','ถ้าลบด้วย `-d` ทันที จะเกิดอะไรขึ้น'],'ดูว่า HEAD ชี้ชื่อไหน'),
 ('เฉลย 3',lab2_graph(B(qa_c,head='main',gone=['try-c']),commands('p2',3,2),previous=qa_c,act='try-c',pos=(34,387)),['กำลังใช้ `try-c` อยู่ ใช้ `-D` ก็ลบไม่ได้','สั่ง `git switch main` ก่อน แล้วจึงใช้ `git branch -d try-c` ได้'],'จบ LAB 2 อยู่ที่ main และเหลือ add-scaling ไว้รวมใน LAB 3'),
],q='ก่อนลบ branch ควรดูอะไรสองอย่าง',a='กำลังใช้ branch นั้นอยู่ไหม และมี commit ที่ยังไม่ได้รวมเข้ากับ main หรือเปล่า')

