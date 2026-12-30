"""The opening repository again: merge and conflict (called from content.py, before any LAB) and the LAB 2 theory."""
from functools import partial
import html

import story as s
from deck import clean, frames, free, group, img, lab_page, rich
from gd import NAVY, MUT, MONO, CTEAL, CBLUE, CPUR, CBRN, CUR, CURB
from labs9 import rec

# Leave room for the prompt and the widest embedded monospace glyphs.
_chip = partial(s.chip, pad=68)


def _cmd(run, step, index):
    return rec(run)[step]['cmds'][index]['cmd']


def _output(run, step, index, contains=''):
    cmd = rec(run)[step]['cmds'][index]
    body = clean(cmd['raw'])[len(cmd['cmd'].splitlines()):-1]
    lines = [line for line in body if contains in line]
    assert lines, (run, step, index, contains)
    return lines


def _slide(title, lab, draw, steps, q, a, seen='ในกราฟ'):
    items = [(label, None, draw(k), s.xp(k, head, graph, result).replace('ในกราฟ', seen, 1))
             for k, (label, head, graph, result) in enumerate(steps, 1)]
    frames(title, lab, items, q=q, a=a)


def _move(x, y, art):
    return f'<g transform="translate({x} {y})">{art}</g>'


def _box(x, y, w, h, fill='#fff', stroke='#dedad0'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def _text(x, y, text, color=NAVY, fs=23, mono=False, anchor='middle'):
    font = MONO if mono else s.FONT
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" '
            f'font-size="{fs}" font-weight="700" fill="{color}" xml:space="preserve">{html.escape(text)}</text>')


def _result(x, y, lines, fs=21, colors=()):
    """Display selected lines from _output, preserving status columns and file contents."""
    w = max(map(len, lines))*fs*.63 + 38
    art = _box(x, y, w, len(lines)*(fs+11)+15, '#102642', '#102642')
    for i, line in enumerate(lines):
        c = colors[i] if colors else ('#ff8b82' if line.startswith(('error','CONFLICT')) else '#e8edf4')
        art += _text(x+18, y+fs+7+i*(fs+11), line, c, fs, True, 'start')
    return art


def _right(at, name, head=False, fs=23, gap=81):
    x,y = at
    tag,w = s.tag(0, 0, name, fs=fs, cur=head)
    art = s.arr(x+gap, y, x+48, y, CURB if head else s.LANE[name])
    art += _move(x+gap+w/2, y, tag)
    if head:
        end = x+gap+w
        art += s.arr(end+46, y, end+4, y, s.RED) + s.tag(end+90,y,'HEAD',fs=fs)[0]
    return art


# Same columns, lanes, names and parents as the HEAD example, including S3.
_N = {**s.N, 'e':('add-scaling',5,['b']), '6':('main',7,['M'])}
_NAMES = {**s.NAME, 'e':'S3'}


def _at(key):
    lane,col,_ = _N[key]
    return s.x(col),s.YL[lane]


def _history(keys, new=(), fade=(), trace=()):
    links = nodes = ''
    for key in keys:
        lane,_,parents = _N[key]
        for p in parents:
            if p not in keys:
                continue
            lit = (p,key) in trace
            color = CUR if lit else s.LANE[_N[p][0] if key == 'M' else lane]
            line = s.edge(_at(p),_at(key),key in new,corner=True,c=color,w=8 if lit else 5)
            links += s.G_(line,key in fade)
        mark = s.node(*_at(key),_NAMES.get(key,key),lane,key in new,merge=key=='M')
        nodes += s.G_(mark,key in fade,.23)
    return links+nodes


def _deleted(at, name):
    """Keep the old tag in place for one step, using the LAB deletion mark."""
    x,y = at
    left = x+81
    right = left + 26 + 23*.6*len(name)
    return (s.G_(_right(at,name),True,.35)
            + f'<path class="nw" d="M{left-6} {y-24}L{right+6} {y+24}M{left-6} {y+24}L{right+6} {y-24}" '
              f'stroke="{s.RED}" stroke-width="5" stroke-linecap="round"/>')


def _after_delete():
    """Real output after deleting check-data (left) next to the graph without that name (right)."""
    names = _output('t_label',6,3)
    log = _output('t_label',6,4)[:6]
    art = _chip(0,-30,[_cmd('t_label',6,3)],20) + _result(0,22,names,20)
    art += s.note(300,60,'ไม่มีชื่อ check-data แล้ว',s.RED,23)
    top = 208
    art += _chip(0,top-52,[_cmd('t_label',6,4)],20)
    hashes = {s.story_hashes()[m]:n for m,n in (('Check class balance','D2'),('Check missing values','D1'))}
    found = [next((n for h,n in hashes.items() if h in line),None) for line in log]
    assert found.count('D1')==1 and found.count('D2')==1
    art += _result(0,top,log+['⋮'],20,['#ffc58a' if n else '#e8edf4' for n in found]+['#8fa3bf'])
    for i,n in enumerate(found):
        if n:
            art += s.G_(f'<circle cx="500" cy="{top+20+i*31}" r="14" fill="{CPUR}"/>'+_text(500,top+26+i*31,n,'#fff',15),False)
            art += _text(526,top+27+i*31,'ยังอยู่',"#ffc58a",19,anchor='start')
    right = _history('345abcdteM',trace=[('c','d'),('d','M')])
    right += _text(s.x(2)-64,s.YL['main']+6,'⋯',CTEAL,34)
    right += _right(_at('M'),'main',True)+_right(_at('e'),'add-scaling')+_right(_at('t'),'tune-k')
    art += f'<g transform="translate(520 72) scale(.68)">{right}</g>'
    art += s.note(745,20,'ป้ายหายไปแล้ว แต่ D1 และ D2 ยังอยู่',CPUR,27)
    art += s.note(745,430,'main ชี้ M ไล่ย้อนได้ถึง D2 และ D1',CURB,25)
    art += s.note(0,482,'check-data ในบรรทัดแรกคือข้อความของ merge commit ไม่ใช่ป้าย branch',MUT,20)
    return s.svg(1580,570,_move(20,60,art))


def _labels(k):
    if k==3:
        return _after_delete()
    if k>3:
        k -= 1        # drawings 3 and 4 below are steps 4 and 5 of the slide
    art = _history('12345abcdteM', fade='t' if k==4 else (),
                   trace=[('c','d'),('d','M')] if k==2 else ())
    art += _right(_at('M'),'main',True) + _right(_at('e'),'add-scaling')
    if k<4:
        art += _right(_at('t'),'tune-k')
    if k==1:
        art += _right(_at('d'),'check-data')
        art += s.note(45,48,'สี่เหลี่ยม = ป้ายชื่อ branch',NAVY,28)
        art += s.note(45,94,'วงกลม = commit งานที่บันทึกไว้',CTEAL,28)
        art += s.note(1212,392,'ป้ายนี้ชี้ D2 อันเดียว',CPUR,24)
    elif k==2:
        art += _chip(40,339,[_cmd('t_label',1,0)])
        art += _deleted(_at('d'),'check-data')
        art += s._dash('M463 362 C680 362 640 482 845 482 H1050 Q1108 482 1108 418',CURB)
        art += _result(40,405,_output('t_label',1,0))
        art += s.note(1212,392,'D1 และ D2 ยังอยู่',CPUR,24)
        art += s.note(45,66,'ลบแค่ป้าย ไม่ได้ลบ commit',CTEAL,28)
    else:
        art += _chip(40,4,[_cmd('t_label',k-1,0)])
        art += s._dash('M402 29 C550 -37 1080 -59 1080 22',CURB)
        art += _result(40,62,_output('t_label',k-1,0)[:1])
        if k==4:
            art += s.note(40,378,'ถ้าลบผิด ให้ใช้รหัสหลัง was เพื่อกู้ชื่อคืน',NAVY,23)
            art += _chip(40,400,[_cmd('t_label',4,0)],22)
            art += _deleted(_at('t'),'tune-k')
            art += s.note(1180,66,'K1 ไม่มีชื่อชี้ถึงแล้ว',CBRN,23)
        else:
            art += s.note(42,388,'K1 แยกจาก S2 และยังไม่เคย merge เข้า main',CBRN,25)
    return s.svg(1580,570,_move(5,57,art))


def t_label():
    group('02 ทฤษฎี · ชื่อ branch กับ commit')
    lab_page(2)
    _slide('ลบ branch คือลบชื่อ: แล้ว commit ยังอยู่ไหม','LAB 2 ขั้น 2, 5, 8–9',_labels,[
        ('ชื่อกับ commit','branch คือป้ายชื่อ','`check-data` เป็นป้ายที่ชี้ D2 ไม่ใช่กล่องที่เก็บ D1 กับ D2 ไว้ข้างใน',
         '`-m` เปลี่ยนชื่อบนป้าย ส่วน `-d` ลบป้าย ทั้งสองคำสั่งไม่ได้แก้หรือลบ commit'),
        ('ลบ check-data','หายแค่ป้าย','ป้าย `check-data` หายไป ส่วน D1 และ D2 ถูก merge เข้า `main` ที่ M แล้ว (เส้นสีส้ม)',
         'Git ยอมให้ลบด้วย `-d` เพราะงานทั้งสอง commit อยู่ในประวัติของ `main` ครบแล้ว'),
        ('ตรวจหลังลบ','D1 D2 ยังอยู่จริงไหม','`git log` เริ่มจาก `main` ที่ M แล้วไล่ย้อนตามเส้นสีส้มไปเจอ D2 และ D1',
         '`git branch` ไม่มีชื่อ `check-data` แล้ว แต่ `git log` ยังเห็นงานทั้งสอง commit รหัสเดิม'),
        ('-d ไม่ลบ tune-k','ไล่ไม่ถึง K1','จาก M ย้อนถึง 3 ได้ แต่ไปต่อถึง K1 ไม่ได้ เพราะ K1 อยู่บนอีกเส้นหนึ่ง',
         'Git เตือนว่า `not fully merged` และเก็บชื่อ `tune-k` ไว้'),
        ('-D ลบทันที','ไม่มีชื่อพาไป K1','หลังบังคับลบ `tune-k` ไม่มี branch ไหนไล่ถึง K1 แม้ดูประวัติด้วย `git log --all` ก็ไม่เห็น',
         'K1 หายจากประวัติเพราะยังไม่เคย merge ต่างจาก D1 กับ D2 ที่ `main` ไล่ไปถึงได้')],
        q='ลบ check-data แล้ว ทำไม D1 กับ D2 ไม่หายไปด้วย แต่ลบ tune-k ด้วย -D แล้วหา K1 ไม่เจอ',
        a='branch เป็นแค่ป้ายชื่อ ลบป้ายแล้ว commit ยังอยู่ เราจะเห็น commit ก็ต่อเมื่อมีชื่อสักชื่อไล่ไปถึง ลองชี้เส้นย้อนหลังจาก M ผ่าน Parent ตัวที่สองไป D2 แล้ว D1 ส่วน K1 แยกจาก S2 เมื่อไล่จาก S3 จะผ่าน S2 โดยไม่ผ่าน K1 ในตัวอย่างนี้ไม่มี upstream จึงตรวจเทียบกับ HEAD ถ้าตั้ง upstream ไว้ -d จะตรวจเทียบกับ upstream ของ branch นั้น ควรกู้ชื่อทันทีเพราะ Git อาจเก็บกวาด commit ที่ไม่มีชื่ออ้างถึงภายหลัง')

    _delete_summary()


def _delete_summary():
    """-d and -D side by side, row by row, right after the examples check-data and tune-k."""
    heads = ('งาน merge แล้ว','งานยังไม่ merge','ใช้เมื่อ')
    cards = [('ok','-d','ตรวจก่อน แล้วค่อยลบ','del-safe','หุ่นยนต์ตรวจว่างานต่อเข้ากับ main แล้ว ก่อนให้ก้องลบป้าย branch',
              ('ลบได้ commit ยังอยู่ใน `main`','**ไม่ลบ** ขึ้น `not fully merged`','ลบตามปกติ ใช้ตัวนี้ก่อนเสมอ')),
             ('no','-D','ลบทันที ไม่ตรวจ','del-force','ก้องทิ้งป้าย branch ลงถังทันที งานที่ไม่ได้ต่อกับเส้นไหนจางหายไป',
              ('ลบได้ commit ยังอยู่ใน `main`','**ลบทันที** แล้วหาใน `git log` ไม่เจอ','แน่ใจแล้วว่าจะทิ้งงานนั้น'))]
    body = ''
    for cls,flag,what,pic,alt,rows in cards:
        lines = ''.join(f'<div{" class=key" if i==1 else ""}><b>{h}</b><span>{rich(v)}</span></div>' for i,(h,v) in enumerate(zip(heads,rows)))
        body += (f'<div class="dc {cls}"><h3><code>git branch {flag}</code>{what}</h3>'
                 f'<div class="pane">{img(pic,alt)}</div>{lines}</div>')
    free('สรุป: git branch -d กับ -D ต่างกันอย่างไร','LAB 2 ขั้น 2, 8–9',f'<div class="dcs">{body}</div>',
         'ทั้งสองแบบลบแค่ป้ายชื่อ และลบ branch ที่กำลังใช้อยู่ไม่ได้ · เริ่มจาก `-d` ถ้า Git เตือน ค่อยคิดว่าจะใช้ `-D`',
         q='check-data กับ tune-k ในหน้าที่แล้ว ควรลบด้วยตัวไหน เพราะอะไร',
         a='check-data ใช้ -d ได้เพราะ merge เข้า main ที่ M แล้ว ส่วน tune-k ยังไม่ merge ถ้าอยากเก็บงานให้ merge ก่อน ถ้าแน่ใจว่าจะทิ้งจึงใช้ -D ถ้าใช้ -D ผิด ให้สร้างชื่อกลับมาด้วยรหัสหลัง was ทันที ถ้ายังมี branch อื่นไล่ไปถึง commit นั้น จะยังเห็นใน git log --all')


def _before_after(i):
    """the graph before and after a merge: i=0 fast-forward, i=1 merge commit"""
    side = ''
    for j in (0,1):
        p,a,b,m = (90,137),(248,54),(248,137),(369,137)
        row = s.note(24,44,'หลัง' if j else 'ก่อน',MUT,21)
        row += s.edge(p,a,c=CBLUE,corner=True)+s.node(*p,'3','main')+s.node(*a,'S1','add-scaling')
        if i:
            row += s.edge(p,b)+s.node(*b,'4','main')
            if j:
                row += s.edge(a,m,True,corner=True,c=CBLUE)+s.edge(b,m,True)+s.node(*m,'M','main',True,merge=True)
        row += _right(a,"add-scaling",fs=20,gap=125 if i and j else 75)
        if i or not j:
            row += _right((m if j else b) if i else p,'main',True,20,72)
        else:
            row += s.arr(248,122,248,96,CURB)+s.tag(248,146,"main",cur=True,fs=20)[0]+s.arr(350,146,310,146,s.RED)+s.tag(393,146,"HEAD",fs=20)[0]
        side += _move(0,j*190,row)
    side += '<path d="M14 188H690" stroke="#dedad0" stroke-width="2"/>'
    return s.svg(704,374,side)


def _merge_summary():
    """fast-forward and merge commit side by side, row by row"""
    heads = ('เกิดเมื่อ','Git ทำอะไร','commit ใหม่','หลังรวม')
    cards = [('fw','Fast-forward','เลื่อนป้ายไปข้างหน้า',
              ('`main` **ไม่มี** commit ใหม่ หลังแยก branch','เลื่อนป้าย `main` ไปที่ commit ล่าสุดของอีก branch','**ไม่มี** ประวัติเป็นเส้นเดียว','`main` อยู่ที่ S1 ที่เดียวกับ `add-scaling`')),
             ('mg','Merge commit','สร้างจุดรวมสองเส้น',
              ('**ทั้งสองฝั่ง** มี commit ใหม่ของตัวเอง','สร้าง commit M มารวมงานของทั้งสองเส้น','**มี 1 ตัว** คือ M ซึ่งมี Parent สองตัว','`main` อยู่ที่ M ส่วน `add-scaling` ยังอยู่ที่ S1'))]
    body = ''
    for i,(cls,name,what,rows) in enumerate(cards):
        lines = ''.join(f'<div{" class=key" if h=="commit ใหม่" else ""}><b>{h}</b><span>{rich(v)}</span></div>' for h,v in zip(heads,rows))
        body += f'<div class="dc {cls}"><h3><code>{name}</code>{what}</h3><div class="pane">{_before_after(i)}</div>{lines}</div>'
    free('สรุป: Fast-forward กับ Merge commit ต่างกันอย่างไร','LAB 3 ขั้น 2, 6',f'<div class="dcs four">{body}</div>',
         'ใช้ `git merge` เหมือนกัน Git ดูจากกราฟแล้วเลือกแบบให้เอง · M ในกราฟหน้า 7 เป็นแบบ Merge commit',
         q='ก่อนสั่ง git merge จะรู้ได้อย่างไรว่าจะได้แบบไหน',
         a='ดูด้วย git log --oneline --graph --all ว่าหลังจุดที่แยกกัน main มี commit ใหม่หรือยัง ถ้ายังไม่มีจะได้ Fast-forward ถ้ามีแล้วและอีก branch ก็มี จะได้ merge commit นี่คือการตั้งค่าปกติของ Git')


def _merge(k):
    """k=1,2 fast-forward before/after; k=3,4 merge commit before/after"""
    art = _history('123a' if k<3 else '123a4',new='4' if k==3 else ())
    art += s.pointer(False,58,_at('a'),'add-scaling')[0]
    if k<3:
        art += _text(454,142,s.story_hashes()['Scale features'],CBLUE,21,True)
    m=(s.x(4),s.YL['main'])
    if k==4:
        art += s.edge(_at('4'),m,True)+s.edge(_at('a'),m,True,corner=True,c=CBLUE)
        art += s.node(*m,'M','main',True,merge=True) + _right(m,'main',True)
        art += s.G_(s.pointer(False,375,_at('4'),'main',below=True,head=True)[0],True,.25)
        art += s.note(28,48,'สองเส้นมารวมกันที่ M',NAVY,27) + s.note(28,88,'M คือ commit ใหม่ที่ Git สร้างให้','#946200',23)
        art += _chip(742,66,[_cmd('t_mc',1,1)],22) + s._dash('M770 114 L770 213',CURB)
        # what M holds, in the colours of the two lines it joins
        art += _box(836,312,350,112,'#fffaf0','#c98a00') + s.note(856,341,'ใน M มีงานครบทั้งสองฝั่ง','#946200',22)
        for y,n,text,c in ((368,'S1','ปรับสเกล ของมิน',CBLUE),(402,'4','requirements.txt ของก้อง',CTEAL)):
            art += f'<circle cx="872" cy="{y}" r="15" fill="{c}"/>'+_text(872,y+6,n,'#fff',16)+s.note(898,y+8,text,c,21)
    elif k==2:
        art += _right(_at('a'),'main',True)
        art += s.G_(s.pointer(False,375,_at('3'),'main',below=True,head=True)[0],True,.25)
        art += _chip(733,275,[_cmd('t_ff',1,1)],22)
        art += s._dash('M780 274 Q780 226 733 192',CURB)
        art += _result(733,336,_output('t_ff',1,1,'Fast-forward'))
    else:
        key = '3' if k==1 else '4'
        art += s.pointer(k==3,375,_at(key),'main',below=True,head=True)[0]
        art += s.note(28,48,'กลับไปที่หน้า 3 ขั้น 3' if k==1 else 'ถ้ารอถึงหน้า 3 ขั้น 4',NAVY,27)
        art += s.note(28,88,'S1 เสร็จแล้ว จะรวมเข้า main' if k==1 else 'main มี 4 เพิ่มมาแล้ว',CBLUE if k==1 else CTEAL,23)
        art += s.note(754,150,'มินปรับสเกลที่ S1',CBLUE,26)
        art += s.note(754,276,'main ยังอยู่ที่ 3' if k==1 else 'ก้องเพิ่ม requirements.txt ที่ 4',CTEAL,25)
    return s.svg(1200,430,art)


def t_merge():
    group('ทฤษฎี 4 · git merge')
    _slide('git merge แบบที่ 1 · Fast-forward: แค่เลื่อนป้าย main','LAB 3 ขั้น 2',_merge,[
        ('อยู่ที่ปลายทาง','เริ่มที่ main','มินเพิ่งทำ S1 เสร็จบน `add-scaling` ส่วน `main` ยังชี้ 3 และ HEAD อยู่ที่ `main`',
         '`git merge` ดึงงานจาก branch อื่นเข้ามาใน branch ที่ HEAD อยู่ จะรวมเข้า `main` จึงต้องอยู่ที่ `main` ก่อน'),
        ('สั่ง git merge','เลื่อนป้าย main','S1 ต่อจาก 3 โดยตรง Git จึงเลื่อน `main` จาก 3 ไป S1',
         'ผลรันขึ้น `Fast-forward` ไม่มี commit ใหม่ ประวัติยังเป็นเส้นเดียว')],
        q='ถ้า HEAD อยู่ที่ add-scaling แล้วสั่ง git merge main จะเกิดอะไร',
        a='ชื่อที่ขยับคือชื่อที่ HEAD ชี้ คือ add-scaling แต่ main ไม่มีอะไรใหม่ให้รวม Git จะตอบว่า Already up to date ส่วน main ยังไม่ได้งานของมิน')
    parents = _output('t_mc',1,4)[0].split()
    assert parents[2:]==[s.story_hashes()[m] for m in ('Add requirements','Scale features')]      # M really has 4 and S1 as parents
    _slide('git merge แบบที่ 2 · Merge commit: สร้างจุดรวมสองเส้น','LAB 3 ขั้น 5–6',lambda k:_merge(k+2),[
        ('สองฝั่งมีงานใหม่','main ขยับแล้ว','หลังแยกจาก 3 ก้องเพิ่ม 4 บน `main` ส่วนมินเพิ่ม S1 บน `add-scaling`',
         'เลื่อนป้ายอย่างเดียวไม่พอ ถ้าเลื่อน `main` ไป S1 จะย้อนกลับไปหา 4 ไม่ได้'),
        ('สั่ง git merge','รวมกันที่ M','S1 กับ 4 อยู่คนละเส้น Git จึงสร้าง commit ใหม่ชื่อ M มาต่อจากทั้งสองตัว แล้วเลื่อน `main` ไปที่ M',
         '`main` มีงานของทั้งสองคนครบ และ M มี Parent สองตัว คือ 4 กับ S1')],
        q='พิมพ์จริงใน LAB 3 จะเห็นอะไรเพิ่มจากภาพนี้',
        a='Git เปิดหน้าจอ nano ให้ดูข้อความของ commit M ก่อน เพราะ commit ทุกตัวต้องมีข้อความ ไม่ต้องแก้อะไร กด Ctrl+X เพื่อปิด แบบที่ 1 ไม่มีหน้าจอนี้เพราะไม่ได้สร้าง commit จากนั้นจะขึ้น Merge made by the ort strategy ซึ่ง ort เป็นแค่ชื่อวิธีรวมไฟล์ของ Git ไม่ต้องจำ')
    _merge_summary()


def _file(x, y, name, body, color, w=270, h=128, fs=34, mono=True):
    """One file as a card: its name on top, the line that matters below."""
    art = _box(x,y,w,h,'#fff',color)
    art += f'<path d="M{x} {y+42}V{y+14}Q{x} {y} {x+14} {y}H{x+w-14}Q{x+w} {y} {x+w} {y+14}V{y+42}Z" fill="{color}"/>'
    return art + _text(x+w/2,y+29,name,'#fff',19,True) + _text(x+w/2,y+42+(h-42)/2+fs*.35,body,color,fs,mono)


def _flow(x1, y1, x2, y2, color):
    """Curved arrow between two cards."""
    m = (x1+x2)/2
    return (f'<path d="M{x1} {y1}C{m} {y1} {m} {y2} {x2} {y2}" fill="none" stroke="{color}" '
            f'stroke-width="4" marker-end="url(#s{color[1:]})"/>')


def _what(k):
    """The same file on two branches: before, both changed, merged. Earlier cards never move."""
    was,ours,theirs = (_output('t_conf',3,i)[0] for i in range(3))
    art = _file(24,190,'params.json',was,NAVY) + _text(159,166,'ก่อนแยก branch',NAVY,25)
    if k==1:
        art += s.note(330,250,'k คือจำนวนเพื่อนบ้านที่โมเดลใช้โหวต',NAVY,28) + s.note(330,294,'train.py อ่านค่านี้จากไฟล์ทุกครั้งที่ฝึก',MUT,25)
    if k>1:
        for y,who,name,value,color in ((62,'มิน','tune-k',theirs,CBRN),(330,'ก้อง','main',ours,CTEAL)):
            step = _flow(300,254,438,y+64,color) + _file(446,y,'params.json',value,color)
            tag,w = s.tag(0,0,name,fs=21,cur=name=='main')
            step += _text(446,y-18,who,color,26,anchor='start') + _move(520+w/2,y-27,tag)
            art += f'<g class="nw">{step}</g>' if k==2 else step
    if k==3:
        step = _flow(722,126,898,240,CBRN) + _flow(722,394,898,268,CTEAL)
        step += _file(906,190,'params.json','9 หรือ 15 ?',s.RED,300,mono=False) + _chip(906,122,[_cmd('t_conf',4,0)],23)
        art += f'<g class="nw">{step}</g>' + _result(778,408,_output('t_conf',4,0,'CONFLICT'),19)
    return s.svg(1440,500,_move(4,10,art))


def t_conflict():
    group('ทฤษฎี 5 · conflict')
    _slide('conflict คืออะไร: สองคนแก้บรรทัดเดียวกันเป็นคนละค่า','LAB 4 ขั้น 1–3',_what,[
        ('เริ่มจากไฟล์เดียวกัน','ทั้งคู่มี k = 5','ก่อนแยก branch ไฟล์ `params.json` มีบรรทัดเดียว คือ k = 5',
         'ตอน merge หน้า 9 สองคนแก้คนละไฟล์ Git จึงรวมให้เอง คราวนี้ทั้งคู่จะแก้**ไฟล์เดียวกัน**'),
        ('ต่างคนต่างแก้','คนละค่า','มินแก้เป็น 15 บน `tune-k` ส่วนก้องแก้เป็น 9 บน `main`',
         'ทั้งคู่แก้**บรรทัดเดียวกัน** ตอนนี้ยังไม่ชน เพราะอยู่คนละ branch'),
        ('สั่ง git merge','Git หยุดรอ','ก้องอยู่ที่ `main` แล้วดึง `tune-k` เข้ามา ไฟล์เก็บได้ค่าเดียว แต่มีสองค่าให้เลือก',
         'Git ไม่รู้ว่าใครถูก จึงขึ้น `CONFLICT` แล้วรอให้เราเลือก แบบนี้เรียกว่า **conflict** วิธีแก้จะลงมือทำใน LAB 4')],
        q='เกิด conflict แล้วงานของใครหายไหม',
        a='ไม่หาย งานของมินยังอยู่ใน commit บน tune-k งานของก้องยังอยู่ใน commit บน main Git แค่ยังไม่สร้าง merge commit จนกว่าเราจะเลือก',seen='ในภาพ')
