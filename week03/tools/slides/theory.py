"""The opening repository revisited before LABs 2–5."""
from functools import partial
import html
import json
import re

import story as s
from deck import clean, frames, free, group, img, lab_page, rich
from gd import NAVY, MUT, INK, MONO, CTEAL, CBLUE, CPUR, CBRN, CUR, CURB, PALE
from labs9 import rec, clean_hash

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


def _slide(title, lab, draw, steps, q, a):
    items = [(label, None, draw(k), s.xp(k, head, graph, result))
             for k, (label, head, graph, result) in enumerate(steps, 1)]
    frames(title, lab, items, q=q, a=a)


def _picture(title, lab, name, alt, points, say, q, a):
    body = '<div class="by"><div class="pane">' + img(name, alt) + '</div><div class="pts">'
    body += ''.join(f'<div><b>{rich(h)}</b><span>{rich(t)}</span></div>' for h,t in points)
    free(title, lab, body + '</div></div>', say, q=q, a=a)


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
    heads = ('เกิดเมื่อ','Git ทำอะไร','commit ใหม่','ตอนรัน')
    ff = _output('t_ff',1,1,'Fast-forward')[0].strip(); made = _output('t_mc',1,2,'Merge made')[0].strip(); assert made.startswith('Merge made by')
    cards = [('fw','Fast-forward','เลื่อนป้ายไปข้างหน้า',
              ('`main` **ไม่มี** commit ใหม่ หลังแยก branch','เลื่อนป้าย `main` ไปที่ commit ล่าสุดของอีก branch','**ไม่มี** ประวัติเป็นเส้นเดียว',f'ขึ้น `{ff}` แล้วจบเลย')),
             ('mg','Merge commit','สร้างจุดรวมสองเส้น',
              ('**ทั้งสองฝั่ง** มี commit ใหม่ของตัวเอง','สร้าง commit M มารวมงานของทั้งสองเส้น','**มี 1 ตัว** คือ M ซึ่งมี Parent สองตัว','nano เปิด กด `Ctrl+X` แล้วขึ้น `Merge made by …`'))]
    body = ''
    for i,(cls,name,what,rows) in enumerate(cards):
        lines = ''.join(f'<div{" class=key" if h=="commit ใหม่" else ""}><b>{h}</b><span>{rich(v)}</span></div>' for h,v in zip(heads,rows))
        body += f'<div class="dc {cls}"><h3><code>{name}</code>{what}</h3><div class="pane">{_before_after(i)}</div>{lines}</div>'
    free('สรุป: Fast-forward กับ Merge commit ต่างกันอย่างไร','LAB 3 ขั้น 2, 6',f'<div class="dcs four">{body}</div>',
         'ใช้ `git merge` เหมือนกัน Git ดูจากกราฟแล้วเลือกแบบให้เอง · ทั้งสองแบบ งานของสองฝั่งอยู่ครบ',
         q='ก่อนสั่ง git merge จะรู้ได้อย่างไรว่าจะได้แบบไหน',
         a='ดูด้วย git log --oneline --graph --all ว่าหลังจุดที่แยกกัน main มี commit ใหม่หรือยัง ถ้ายังไม่มีจะได้ Fast-forward ถ้ามีแล้วและอีก branch ก็มี จะได้ merge commit นี่คือการตั้งค่าปกติของ Git')


def _nano():
    """the editor Git opens before it makes the merge commit; every line comes from the recorded screen"""
    screen = rec('t_mc')[1]['cmds'][1]['screen']
    title = ' '.join(screen[0].split()[:3])
    message = next(l for l in screen if l.startswith('Merge branch'))
    asks = next(l for l in screen if 'enter a commit message' in l)
    assert title.startswith('GNU nano') and any('^X Exit' in l for l in screen)
    art = _chip(20,0,[_cmd('t_mc',1,1)],21)
    art += f'<g transform="translate(-8 92) scale(.62)">{_history("123a4")}{s.pointer(False,58,_at("a"),"add-scaling")[0]}{s.pointer(True,375,_at("4"),"main",below=True,head=True)[0]}</g>'
    art += s.note(20,374,'ยังไม่มี M จนกว่าจะออกจาก nano',CTEAL,22)
    art += _box(560,0,620,300,'#0b1220','#0b1220') + '<rect x="560" y="0" width="620" height="34" rx="12" fill="#dfe5ec"/>'
    art += _text(870,24,title,NAVY,18,True) + _text(582,76,message,'#ffd866',21,True,'start')
    art += s.note(930,76,'← ข้อความที่ Git เขียนให้','#ffc58a',18)
    art += _text(582,112,asks[:44].rsplit(' ',1)[0]+' …','#8fa3bf',17,True,'start')
    art += '<rect x="576" y="252" width="118" height="34" rx="8" fill="#e87f1c"/>' + _text(588,276,'^X Exit','#0b1220',19,True,'start')
    art += s.note(710,276,'^X คือกด Ctrl ค้างไว้ แล้วกด X','#ffc58a',20)
    art += s.note(560,346,'ไม่ต้องแก้อะไร กด Ctrl+X เพื่อออก',CBRN,25)
    return s.svg(1200,400,_move(0,10,art))


def _merge(k):
    """k=1,2 fast-forward before/after; k=3 both sides moved on; k=4 the editor; k=5 the merge commit"""
    if k==4:
        return _nano()
    art = _history('123a' if k<3 else '123a4',new='4' if k==3 else ())
    art += s.pointer(False,58,_at('a'),'add-scaling')[0]
    art += _text(454,142,s.story_hashes()['Scale features'],CBLUE,21,True)
    m=(s.x(4),s.YL['main'])
    if k==5:
        art += s.edge(_at('4'),m,True)+s.edge(_at('a'),m,True,corner=True,c=CBLUE)
        art += s.node(*m,'M','main',True,merge=True) + _right(m,'main',True)
        art += _text(595,331,s.story_hashes()['Add requirements'],CTEAL,21,True)
        art += _chip(742,14,[_cmd('t_mc',1,2)],22) + _result(742,68,_output('t_mc',1,2,'Merge made'),18)
        art += s._dash('M770 114 L770 211',CURB)
        art += _result(680,358,_output('t_mc',1,4))
    elif k==2:
        art += _right(_at('a'),'main',True)
        art += s.G_(s.pointer(False,375,_at('3'),'main',below=True,head=True)[0],True,.25)
        art += _chip(733,275,[_cmd('t_ff',1,1)],22)
        art += s._dash('M780 274 Q780 226 733 192',CURB)
        art += _result(733,336,_output('t_ff',1,1,'Fast-forward'))
    else:
        key = '3' if k==1 else '4'
        art += s.pointer(k==3,375,_at(key),'main',below=True,head=True)[0]
        art += s.note(754,150,'มินปรับสเกลที่ S1',CBLUE,26)
        art += s.note(754,276,'main ยังอยู่ที่ 3' if k==1 else 'ก้องเพิ่ม requirements.txt ที่ 4',CTEAL,25)
    return s.svg(1200,430,art)


def t_merge():
    group('03 ทฤษฎี · git merge')
    lab_page(3)
    _slide('git merge แบบที่ 1 · Fast-forward: แค่เลื่อนป้าย main','LAB 3 ขั้น 2',_merge,[
        ('อยู่ที่ปลายทาง','เริ่มที่ main','`main` ชี้ 3 ส่วนมินมีงานใหม่ที่ S1 บน `add-scaling`',
         'จะรวมงานเข้า `main` ต้องให้ HEAD อยู่ที่ `main` ก่อน เพราะชื่อที่ HEAD ชี้คือชื่อที่จะขยับ'),
        ('สั่ง git merge','เลื่อนป้าย main','S1 ต่อจาก 3 โดยตรง Git จึงเลื่อน `main` จาก 3 ไป S1',
         'ผลรันขึ้น `Fast-forward` ไม่มี commit ใหม่ ประวัติยังเป็นเส้นเดียว')],
        q='ถ้า HEAD อยู่ที่ add-scaling แล้วสั่ง git merge main จะเกิดอะไร',
        a='ชื่อที่ขยับคือชื่อที่ HEAD ชี้ คือ add-scaling แต่ main ไม่มีอะไรใหม่ให้รวม Git จะตอบว่า Already up to date ส่วน main ยังไม่ได้งานของมิน')
    parents = _output('t_mc',1,4)[0].split()
    _slide('git merge แบบที่ 2 · Merge commit: สร้างจุดรวมสองเส้น','LAB 3 ขั้น 5–6',lambda k:_merge(k+2),[
        ('สองฝั่งมีงานใหม่','main ขยับแล้ว','หลังแยกจาก 3 ก้องเพิ่ม 4 บน `main` ส่วนมินเพิ่ม S1 บน `add-scaling`',
         'เลื่อนป้ายอย่างเดียวไม่พอ ถ้าเลื่อน `main` ไป S1 จะย้อนกลับไปหา 4 ไม่ได้'),
        ('สั่ง git merge','หน้าจอ nano เปิดขึ้น','Git กำลังจะสร้าง commit ใหม่ จึงเปิด nano ให้ดูข้อความของ commit นั้น',
         'ข้อความ `Merge branch \'add-scaling\'` Git เขียนไว้ให้แล้ว ไม่ต้องแก้อะไร'),
        ('กด Ctrl+X','ได้ M รวมสองเส้น','Git สร้าง M แล้วเลื่อน `main` มาชี้ M ส่วน `add-scaling` ยังชี้ S1',
         f'M รหัส `{parents[0]}` มี Parent สองตัว คือ 4 (`{parents[2]}`) และ S1 (`{parents[3]}`)')],
        q='ทำไมแบบที่ 1 ไม่มีหน้าจอ nano แต่แบบที่ 2 มี',
        a='แบบที่ 1 แค่เลื่อนป้าย ไม่ได้สร้าง commit จึงไม่ต้องมีข้อความ แบบที่ 2 สร้าง commit ใหม่ Git จึงเปิดโปรแกรมแก้ข้อความให้ตรวจก่อน ถ้าเผลอพิมพ์อะไรลงไป ให้กด Ctrl+X แล้วกด N เพื่อไม่เก็บ เครื่องอื่นอาจเปิดโปรแกรมอื่นแทน nano')
    _merge_summary()


def _conflict_graph(k):
    if k>=3:
        return _files(k)
    art = _history('12345abcdteM6',new='6' if k==1 else '3')
    art += _right(_at('6'),'main',True,22) + _right(_at('t'),'tune-k')
    art += _right(_at('e'),'add-scaling') + _right(_at('d'),'check-data')
    art += _text(1295,337,clean_hash('t_conf',1,2),CTEAL,23,True)
    art += _text(1295,382,_output('t_conf',1,2)[0].split('] ')[1],CTEAL,23,True)
    art += _text(1340,67,'มินตั้ง k = 15',CBRN,26)
    if k==1:
        art += s.note(45,51,'กลับมาที่กราฟหน้า 7',NAVY,30)
        art += s.note(45,101,'ก้องเพิ่ม 6 ต่อจาก M',CTEAL,26)
        art += _chip(1214,122,[_cmd('t_conf',1,2)],20)
        art += s._dash('M1295 167 L1295 216',CURB)
    else:
        base = _output('t_conf',2,0)[0][:7]
        art += _chip(91,391,[_cmd('t_conf',2,0)],23)
        art += s._dash('M420 386 L420 321',CURB)
        art += _text(253,363,'merge base · '+base,CURB,24)
    svg = s.svg(1650,576,_move(10,58,art))
    if k==2:
        svg += '<div style="position:absolute;left:16px;top:-10px;width:380px;height:253px;line-height:0">' + img(
            'th_base','จาก k=5 ที่จุดแยก ก้องเปลี่ยนเป็น 9 ส่วนมินเปลี่ยนเป็น 15')+'</div>'
    return svg


def _files(k):
    # Zoom in on the history between the merge base and both tips. Keep the table and graph fixed as rows appear.
    points = {'3':(80,136),'a':(252,48),'b':(424,48),'t':(596,48),
              '4':(252,136),'5':(424,136),'c':(424,222),'d':(596,222),'M':(768,136),'6':(940,136)}
    art = ''
    for key,p in points.items():
        lane,_,parents = _N[key]
        for parent in parents:
            if parent in points:
                art += s.edge(points[parent],p,corner=True,c=s.LANE[_N[parent][0] if key=='M' else lane],r=29)
        art += s.node(*p,_NAMES.get(key,key),lane,key=='3',r=29,merge=key=='M')
    art += _right(points['t'],'tune-k')+_right(points['6'],'main',True)
    art += _text(80,68,'จุดแยก',CURB,21)
    art += _text(1112,57,'เทียบกับจุดแยกเดียวกันที่ 3',MUT,21)
    vals = [json.loads(_output('t_conf',3,i)[0])['k'] for i in range(3)]
    rows = [('ไฟล์','จุดแยก 3','main 6','tune-k K1','Git ทำอะไร'),
            ('requirements.txt','ไม่มีไฟล์','เพิ่ม scikit-learn','ไม่มีไฟล์','ใช้ไฟล์จาก main'),
            ('README.md','ชื่อโปรเจกต์','เหมือนจุดแยก','เพิ่มคำอธิบายการปรับสเกล','ใช้รุ่นของ tune-k'),
            ('train.py','KNN','เพิ่ม confusion matrix','เพิ่ม StandardScaler','รวมทั้งสองส่วน'),
            ('params.json',*(f'k = {v}' for v in vals),'CONFLICT · รอเราเลือก')]
    columns = (20,300,492,790,1115,1420)
    for i,row in enumerate(rows[:k]):
        y = 268+i*48
        fill = NAVY if i==0 else ('#fff0f0' if i==4 else PALE[CTEAL] if i==k-1 else '#fff')
        art += f'<rect x="20" y="{y}" width="1400" height="48" fill="{fill}" stroke="#dedad0"/>'
        for j,t in enumerate(row):
            c = '#fff' if not i else (INK,NAVY,CTEAL,CBRN,s.RED if i==4 else CTEAL)[j]
            art += _text(columns[j]+16,y+32,t,c,21 if i else 23,bool(i and j==0),'start')
    return s.svg(1440,518,art)


def _pause(k):
    # The fork never moves. Only the active path and its evidence change.
    art = _box(20,57,235,110,PALE[CTEAL],CTEAL)
    art += _text(138,102,'ก่อน merge',CTEAL,25)+_text(138,142,'main ชี้ 6 · k = 9',INK,21)
    art += s.arr(255,112,555,112,CTEAL)+_chip(285,52,[_cmd('t_conf',4,0)],20)
    art += _box(562,57,285,110,'#fff0f0',s.RED)
    art += _text(705,102,'หยุดรอ',s.RED,26)+_text(705,142,_output('t_conf',4,2,'UU')[0],INK,21,True)
    for i,(title,color,y) in enumerate([('ถอยกลับ · main ยังชี้ 6',CBRN,60),('แก้ให้จบ · ได้ merge commit',CTEAL,164)]):
        branch = s._dash(f'M847 112 H900 Q940 112 940 {y} H1015',color)
        branch += _box(1024,y-38,392,76,PALE[color],color)+_text(1220,y+9,title,color,23)
        art += s.G_(branch,k!=3+i,.7 if k<3 else .4)
    art += '<path d="M20 225H1416" stroke="#dedad0" stroke-width="2"/>'
    if k in (1,2):
        i=2 if k==1 else 3
        lines = _output('t_conf',4,i)
        art += _chip(95,339,[_cmd('t_conf',4,i)],23)
        art += s.arr(380,362,467,362,CTEAL)
        colors = ['#7ee3cf','#ff8b82','#7ee3cf'] if k==1 else ['#7ee3cf']*2+['#ffd866']+['#ffb98a']*2
        y = 362-(len(lines)*38+15)/2
        art += _result(480,y,lines,27,colors)
        explanations = (['รวมคำอธิบายแล้ว','ยังต้องเลือกค่า k','รวมโค้ดแล้ว'] if k==1 else
                        ['เริ่มฝั่งเรา · main','ก้องตั้งไว้ 9','เส้นแบ่งสองฝั่ง','มินตั้งไว้ 15','จบฝั่งที่ดึงเข้ามา · tune-k'])
        for j,desc in enumerate(explanations):
            color = [CTEAL,s.RED,CTEAL][j] if k==1 else [CTEAL,CTEAL,MUT,CBRN,CBRN][j]
            art += s.note(815,y+34+j*38,desc,color,23)
    elif k==3:
        art += _chip(65,337,[_cmd('t_conf',5,0)])
        art += s.arr(394,362,521,362,CBRN)
        art += _result(540,270,_output('t_conf',5,1),23)
        art += _result(540,378,_output('t_conf',5,2),23)
        art += s.note(746,412,'ค่าเดิมของก้องบน main',CTEAL,23)
    else:
        art += s.note(42,269,'ลบเครื่องหมาย เลือกค่า แล้วรันตรวจให้ผ่าน',NAVY,23)
        art += _chip(42,288,[_cmd('t_conf',6,i) for i in (3,4,5,7)],21)
        art += s.arr(636,362,727,362,CTEAL)
        p,a,m=(800,418),(800,292),(1010,418)
        art += s.edge(p,m,True)+s.edge(a,m,True,c=CBRN,corner=True)
        art += s.node(*a,'K1','tune-k')+s.node(*p,'6','main')+s.node(*m,'M2','main',True,merge=True)
        art += _right(m,'main',True)+_text(1010,497,clean_hash('t_conf',6,7),CTEAL,21,True)
        art += _text(1110,300,'Parent สองตัว คือ 6 กับ K1',NAVY,23)
    return s.svg(1440,518,art)


def t_conflict():
    group('04 ทฤษฎี · conflict')
    lab_page(4)
    auto = _output('t_conf',4,0,'Auto-merging train.py')[0]
    same = json.loads(_output('t_same',1,3)[0])['k']
    merged = clean_hash('t_conf',6,7)
    _slide('Git รวมไฟล์อย่างไร: เทียบสามรุ่น','LAB 3 ขั้น 6, LAB 4 ขั้น 3',_conflict_graph,[
        ('สองฝั่ง','ก้องกับมิน','ก้องเพิ่ม commit 6 บน `main` ตั้ง k เป็น 9 ส่วนมินตั้ง k เป็น 15 ที่ K1 บน `tune-k`',
         'ก้องอยู่ที่ `main` และจะดึงงานจาก `tune-k` เข้ามา Git จะรู้ได้อย่างไรว่าใครแก้ส่วนไหน'),
        ('หาจุดแยก','หา merge base','จาก 6 และ K1 ไล่ย้อนตาม Parent จุดร่วมล่าสุดคือ 3 เรียกว่า **merge base**',
         'Git เทียบไฟล์สามรุ่น คือจุดแยก (3) ฝั่งเรา (6) และฝั่งที่ดึงเข้ามา (K1)'),
        ('แก้ฝั่งเดียว','ดูทีละไฟล์','เทียบกับ 3 แล้ว มีแค่ก้องที่เพิ่ม `requirements.txt` และมีแค่มินที่แก้ `README.md`',
         'แต่ละไฟล์เปลี่ยนเพียงฝั่งเดียว Git จึงใช้รุ่นจากฝั่งที่แก้'),
        ('แก้คนละบรรทัด','รวมได้ทั้งคู่','ก้องเพิ่มตาราง confusion matrix มินเพิ่ม StandardScaler ทั้งคู่แก้ `train.py` คนละส่วน',
         f'Git แสดง `{auto}` และรวมการแก้ทั้งสองส่วนให้'),
        ('บรรทัดเดียวกัน คนละค่า','ใครเลือกค่า k','จาก k=5 ใน `params.json` ก้องเปลี่ยนเป็น 9 มินเปลี่ยนเป็น 15 ที่บรรทัดเดียวกัน',
         'เกิด **conflict** Git หยุดรอให้เราเลือกค่าเอง งานส่วนอื่นที่รวมได้ยังอยู่ครบ')],
        q='ถ้าทั้งสองคนแก้บรรทัดเดียวกันจาก 5 เป็น 15 เหมือนกัน จะเกิด conflict ไหม',
        a=f'ทดลองให้ทั้งสองฝั่งตั้ง k={same} เหมือนกันแล้ว Git รวมได้และไฟล์เหลือค่า {same} แค่ค่าเดียว ย้ำว่า Git เทียบการเปลี่ยนแปลงกับจุดแยก ตารางเลือกเฉพาะสี่ไฟล์ ส่วน check_data.py เพิ่มบน main ฝั่งเดียวเช่นกัน')
    _slide('conflict คือ Git หยุดรอ: ถอยกลับ หรือแก้ให้จบ','LAB 4 ขั้น 3–6',_pause,[
        ('หยุดตรงไหน','ยังไม่มีโนดใหม่','`main` ยังชี้ 6 ในผลสถานะ M คือไฟล์ที่รวมและเตรียมไว้แล้ว ส่วน UU คือไฟล์ที่ยังชนกัน',
         'README.md กับ train.py รวมแล้ว เหลือ `params.json` ที่ต้องตัดสินใจ'),
        ('อ่านเครื่องหมาย','เปิด params.json','เหนือเส้นแบ่งเป็นค่าของ HEAD ที่ `main` ใต้เส้นเป็นค่าจาก `tune-k`',
         'ไฟล์มีเครื่องหมายแทรกอยู่ จึงยังอ่านเป็น JSON ไม่ได้'),
        ('ทางถอย','ยกเลิก merge','`main` ยังชี้ 6 ไม่มีโนดใหม่',
         'k กลับเป็น 9 เหมือนก่อนสั่ง merge งานของมินยังอยู่ที่ K1'),
        ('ทางแก้','สร้าง merge commit','หลังเริ่ม merge อีกครั้ง ให้แก้ไฟล์ รันตรวจ แล้วใช้ `git add` บอกว่าแก้แล้ว',
         f'เมื่อ `git commit` จะได้ merge commit M2 รหัส `{merged}` ที่มี Parent คือ 6 กับ K1')],
        q='หลัง git add แล้ว main ขยับหรือยัง ถ้าเพิ่งถอยกลับต้องทำอะไรก่อนแก้',
        a='ยังไม่ขยับ git add แค่เตรียมไฟล์ที่แก้แล้ว ต้อง commit ให้จบ ถ้าเพิ่งยกเลิก ให้สั่ง git merge tune-k ใหม่ก่อน มิฉะนั้นจะได้ commit ธรรมดาที่มี Parent ตัวเดียว คำสั่ง echo ในตัวอย่างใช้ได้เพราะไฟล์นี้มีบรรทัดเดียว')
    scores = [re.search(r'Accuracy: ([0-9.]+)',_output('t_conf',6,i)[0])[1] for i in (2,4)]
    error = _output('t_sem',3,3,'KeyError:')[0]
    _picture('ตัดสิน conflict ด้วยผลรัน ไม่ใช่เดาว่าใครถูก','LAB 4 ขั้น 6–7','th_score',
        'ผลทดสอบบนโค้ดที่รวมแล้ว เมื่อเปลี่ยนเฉพาะค่า k',[
        ('รันทั้งสองค่าบนโค้ดที่รวมแล้ว',f'k=9 ได้ {scores[0]} ส่วน k=15 ได้ {scores[1]} เปลี่ยนแค่ k จึงเทียบคะแนนกันได้ ทีมเลือก 15'),
        ('merge ผ่าน ไม่ได้แปลว่าโค้ดถูก',f'ฝั่งหนึ่งเปลี่ยนชื่อ key `k` อีกฝั่งเพิ่มไฟล์ที่ยังอ่าน `k` แม้รวมได้ พอรันกลับพบ `{error}`'),
        ('ทำให้ชนน้อยลง','แยกงานเล็ก ๆ ใช้ branch อายุสั้น และตกลงกันก่อนแก้ไฟล์เดียวกัน')],
        'รันตรวจทุกครั้งหลัง merge ทั้งโค้ดเดิมและไฟล์ที่เพิ่งเพิ่ม แม้ Git จะรวมให้ได้ทุกไฟล์',
        q='ทำไมไม่เอาคะแนน k=9 ที่ก้องวัดก่อน merge มาเทียบกับคะแนนของมินเลย',
        a='ก่อนรวม โค้ดก้องยังไม่ปรับสเกล ส่วนโค้ดมินปรับแล้ว จึงต้องทดสอบใหม่บนโค้ดชุดเดียวกัน อีกการทดลองเปลี่ยน k เป็น n_neighbors แล้ว train.py ยังรันผ่าน แต่ show_k.py อ่านชื่อเดิมจึงพัง')


def _panel(x, title, body, color):
    art = _box(1,2,688,397,'#fff',color)
    art += f'<path d="M2 48V16Q2 3 16 3H674Q688 3 688 16V48Z" fill="{color}"/>'
    art += s.note(20,35,title,'#fff',23)
    return _move(x,10,art+body)


def _tail(merged=False):
    """End of main and the two check-data commits, omitting the earlier history."""
    p,b,d,e,m = (61,203),(235,203),(235,320),(403,320),(552,203)
    art = s.edge(p,b)+s.node(*p,'4','main')+s.node(*b,'5','main')
    if merged:
        art += s.edge(p,d,c=CPUR,corner=True)+s.edge(d,e,c=CPUR)
        art += s.node(*d,'D1','check-data')+s.node(*e,'D2','check-data')
        art += s.edge(b,m)+s.edge(e,m,corner=True,c=CPUR)+s.node(*m,'M','main',merge=True)
    return art,b,m


def _remote(k):
    left,b,m = _tail(k>=4)
    current = m if k==5 else b
    left += s.pointer(False,88,current,'main',head=True,fs=21)[0]
    if k>=2:
        # Keep the remote-tracking label clear of the local branch, even when both point at 5.
        x = 418
        dest = m if k>=4 else b
        left += s.tag(x,145,'origin/main',fs=20,new=k in (2,4))[0]
        dx = 1 if k>=4 else -1
        left += s.arr(x+dx*60,168,dest[0]-dx*36,183,CTEAL)
    if k<4:
        left += _text(345,324,'ไฟล์ในเครื่องยังเป็นรุ่น 5',MUT,24)
    if k==1:
        right = _text(345,230,'ยังไม่มี commit',MUT,26)
    else:
        right,_,_ = _tail(k>=3)
        right += s.pointer(False,88,m if k>=3 else b,'main',fs=21)[0]
    art = _panel(15,'เครื่องเรา',left,NAVY)+_panel(735,'GitHub',right,'#5b3f94')
    if k==1:
        art += _text(720,478,'พร้อมส่งประวัติของ main ขึ้น GitHub ครั้งแรก',NAVY,26)
    elif k==3:
        art += _text(720,478,'เพื่อนรวม check-data บน GitHub ได้ M ส่วนเครื่องเรายังจำตำแหน่งเดิม',CPUR,25)
    else:
        cmd = {2:_cmd('lab5',2,2),4:'git fetch',5:_cmd('lab5',8,2)}[k]
        if k==2:
            art += _chip(272,440,[cmd],22)+s.arr(661,461,1170,461,CTEAL)
        elif k==4:
            art += s.arr(1170,461,571,461,CPUR)+_chip(334,440,[cmd],22)
        else:
            art += s.arr(1170,461,570,461,CPUR)+_chip(334,440,[cmd],22)
    return s.svg(1440,518,art)


def _methods(k):
    # The left-hand reference is identical in all three frames.
    p,b,d,e,m = (62,198),(226,198),(226,313),(392,313),(556,198)
    start = s.edge(p,b)+s.edge(p,d,corner=True,c=CPUR)+s.edge(d,e,c=CPUR)
    start += s.node(*p,'4','main')+s.node(*b,'5','main')
    start += s.node(*d,'D1','check-data')+s.node(*e,'D2','check-data')
    before = start+s.pointer(False,99,b,'main',fs=21)[0]+_right(e,'check-data',fs=20)
    run = ('t_m3a','t_m3b','t_m3c')[k-1]
    if k<3:
        after = start+s.edge(b,m,True)
        if k==1:
            after += s.edge(e,m,True,c=CPUR,corner=True)
        after += s.node(*m,'M' if k==1 else 'S','main',True,merge=k==1)
        after += s.note(45,104,'D1 และ D2 อยู่ในประวัติ main' if k==1 else 'S รวมการแก้ทั้งหมดไว้ครั้งเดียว',CTEAL,22)
        if k==2:
            after += _right(e,'check-data',fs=20)
        i = 2 if k==1 else 4
        test = _chip(80,442,[_cmd(run,1,i)],21)+s.arr(478,464,563,464,CTEAL)
        test += _result(580,441,_output(run,1,i)[:1],22)
    else:
        for pos,term in [(d,'Check missing values'),(e,'Check class balance')]:
            before += _text(pos[0],379,s.story_hashes()[term],CPUR,22,True)
        r = (391,198)
        after = s.edge(p,b)+s.node(*p,'4','main')+s.node(*b,'5','main')
        after += s.edge(b,r,True,c=CPUR)+s.edge(r,m,True,c=CPUR)
        log = _output(run,1,4)
        for pos,name,line in [(r,'D1′',log[1]),(m,'D2′',log[0])]:
            after += s.node(*pos,name,'check-data',True)
            after += _text(pos[0],276,re.search('[0-9a-f]{7}',line)[0],CPUR,22,True)
        after += _text(345,351,'D1′ และ D2′ เป็น commit ใหม่ทั้งคู่',CPUR,22)
        test = _text(720,473,'เทียบรหัสใต้ D1 กับ D1′ และ D2 กับ D2′ งานเดิมได้รหัสใหม่ทั้งสองตัว',NAVY,25)
    after += s.pointer(True,99,m,'main',fs=21)[0]
    title = ('Create a merge commit · ใช้ใน LAB 5','Squash and merge','Rebase and merge')[k-1]
    return s.svg(1440,518,_panel(15,'ก่อนรวม · เริ่มเหมือนกันทั้งสามแบบ',before,NAVY)+
                 _panel(735,'หลังรวม · '+title,after,'#5b3f94')+test)


def t_remote():
    group('05 ทฤษฎี · GitHub และ Pull Request')
    lab_page(5)
    _slide('โปรเจกต์เดียว อยู่สองที่: เครื่องเรากับ GitHub','LAB 5 ขั้น 2, 4, 8',_remote,[
        ('ก่อน push','เริ่มที่เครื่องเรา','ย้อนมาที่ commit 5 ในเครื่อง ส่วนที่เก็บโปรเจกต์บน GitHub ยังว่าง',
         'เราเรียกที่เก็บบน GitHub ว่า `origin` ต่อไปลองดูว่าชื่อไหนจะขยับ'),
        ('git push','ส่งขึ้น GitHub','ส่ง commit ไปที่ GitHub แล้ว ทั้งสองที่มี `main` ชี้ 5',
         '`origin/main` ในเครื่องบอกตำแหน่งล่าสุดของ `main` บน GitHub เท่าที่เครื่องเรารู้'),
        ('เพื่อน merge บน GitHub','เพื่อนรวมงาน','บน GitHub เพื่อนรวม D1 และ D2 เข้า `main` ได้ M ส่วนในเครื่องทั้งสองชื่อยังชี้ 5',
         'เครื่องเรายังไม่รู้ว่าเพื่อนรวมงานแล้ว แม้ `main` ตรงกับ `origin/main` ก็อาจตามหลัง GitHub อยู่'),
        ('git fetch','รับข้อมูลล่าสุด','fetch รับ commit ใหม่และเลื่อน `origin/main` ไป M ส่วน `main` กับไฟล์ในเครื่องยังอยู่รุ่น 5',
         'เห็นงานใหม่แล้ว แต่ยังไม่รวมเข้า `main` ของเรา'),
        ('git pull','รับแล้วรวม','ในตัวอย่างนี้ pull ทำ fetch แล้ว merge ต่อ ตอนนี้ `main` ในเครื่องจึงเลื่อนไป M',
         'เครื่องเราไม่มี commit ใหม่ จึงเป็น Fast-forward ไฟล์ในเครื่องเปลี่ยนเป็นรุ่น M')],
        q='ถ้าอยากดูก่อนว่าเพื่อนรวมอะไรไว้ โดยยังไม่เปลี่ยนไฟล์ที่กำลังใช้ ควรใช้ขั้นไหน',
        a='ใช้ fetch แล้วดูประวัติ origin/main ส่วน pull ใน LAB นี้รับแล้วรวมแบบ Fast-forward ได้เลย ไม่จำเป็นต้องสั่ง fetch แยกก่อน pull กราฟย่อแสดงเฉพาะช่วงท้ายประวัติ ไม่มีการจำลองผล terminal ของ GitHub')
    _picture('Pull Request: ขอให้เพื่อนตรวจก่อน merge','LAB 5 ขั้น 5–7','th_pr',
        'ส่ง branch เปิด Pull Request ให้เพื่อนตรวจ แก้บน branch เดิม แล้ว merge',[
        ('`base` ← `compare`','ปลายทาง ← branch ที่ส่ง เช่น `main` ← `check-data` เหมือนอยู่ที่ main แล้วดึงงานเข้ามา'),
        ('ตรวจก่อน main เปลี่ยน','ดูว่าแก้โค้ดตรงไหน ใช้ข้อมูลชุดไหน และคะแนนเปลี่ยนไปเท่าไร'),
        ('มีจุดต้องแก้','commit แล้ว push ไปที่ branch เดิม PR จะอัปเดตเอง ไม่ต้องเปิด PR ใหม่')],
        'ใน LAB นี้ผลสุดท้ายคือ merge แบบเดียวกับ LAB 3 ที่เพิ่มมาคือคนตรวจและบันทึกการคุย',
        q='ถ้าผู้ตรวจขอให้แก้โค้ด ต้องเปิด PR ใหม่ไหม แล้ว main เปลี่ยนเมื่อไร',
        a='แก้บน branch ที่ส่ง ทดสอบแล้ว commit และ push ซ้ำเข้า branch เดิม ไม่ต้องเปิด PR ใหม่ ส่วน main บน GitHub เปลี่ยนเมื่อ merge')
    _slide('ปุ่ม Merge บน GitHub มีสามแบบ กราฟที่ได้ไม่เหมือนกัน','LAB 5 ขั้น 7',_methods,[
        ('Create a merge commit','ได้ M · แบบที่ใช้','M มี Parent คือ 5 และ D2 จาก M จึงย้อนถึงทั้ง D2 และ D1 ได้',
         'เมื่อดึงผลกลับมาแล้ว `git branch -d` ลบชื่อได้ เพราะประวัติของ `main` มี commit เดิมครบ'),
        ('Squash and merge','ได้ S เพียงตัวเดียว','Git รวมการแก้จาก D1 และ D2 ไว้ใน S ซึ่งมี Parent แค่ 5 จึงย้อนจาก S ไปไม่ถึง D2',
         'ไฟล์มีงานที่แก้ครบ แต่ D1 และ D2 เดิมอยู่นอกประวัติ `main` ในการทดลองนี้ `-d` จึงเตือน'),
        ('Rebase and merge','ได้ D1′ กับ D2′','Git นำการแก้จาก D1 แล้ว D2 มาสร้าง commit ใหม่ทีละตัวต่อจาก 5',
         'ประวัติของ `main` เป็นเส้นเดียว รหัสทั้งสองเปลี่ยนไป และไม่มี merge commit')],
        q='ถ้าอยากตามจาก main ไปยัง commit เดิมของเพื่อนทั้งสองตัว ต้องเลือกแบบไหน',
        a='เลือก Create a merge commit ตาม LAB 5 พฤติกรรมของปุ่มอ้างอิง GitHub Docs กราฟและผลลบทดลองในเครื่องด้วย merge --no-ff, merge --squash แล้ว commit และ rebase แล้วรวมแบบ Fast-forward ตามลำดับ กราฟขวาเน้นประวัติ main ผล -d นี้ใช้ branch ที่ไม่มี upstream')
