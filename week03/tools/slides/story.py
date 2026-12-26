"""Step-by-step branch drawings (one new thing per frame). Idea from the course PDF, drawn in this deck's style."""
import html
from gd import MONO,dot,label,PALE,CTEAL,CBLUE,CPUR,CBRN,CGOLD,CUR,CURB
FONT="NotoSansThaiEmbed,'Leelawadee UI',sans-serif"
LANE={'main':CTEAL,'dev':CBLUE,'add-scaling':CBLUE,'check-data':CPUR,'tune-k':CBRN}
NEW='#e87f1c'
def W(name,new): return f'<g class="nw">{name}</g>' if new else name
def node(x,y,t,b,new=False,r=34,merge=False): return W(dot(x,y,r,t,CGOLD if merge else LANE[b],new,27),new)
def edge(a,b,new=False,r=34,corner=False,c=CTEAL,w=5):
    (x1,y1),(x2,y2)=a,b; m=(x1+x2)/2; e=x2-r-(15 if new else 8); r=r+5
    if y1==y2: d=f'M{x1+r} {y1}L{e} {y2}'
    elif corner: k=1 if y2>y1 else -1; d=f'M{x1+r*.93:.0f} {y1+k*r*.36:.0f}C{x1+r+32} {y1+k*34},{x1+r+16} {y2},{e} {y2}'
    else: d=f'M{x1+r} {y1}C{m+14} {y1},{m-14} {y2},{e} {y2}'
    return W(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#e{c[1:]})"/>',new)
def tag(x,y,t,b=None,new=False,fs=24,cur=False):
    if t=='HEAD':
        w=len(t)*fs*.6+30; h=fs+18
        return W(f'<rect x="{x-w/2:.0f}" y="{y-h/2:.0f}" width="{w:.0f}" height="{h}" rx="{h/2}" fill="#d62828" stroke="{NEW if new else "#8f1414"}" stroke-width="{5 if new else 2.5}"/><text x="{x}" y="{y+fs*.34:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="#fff">HEAD</text>',new),w
    o,w=label(x,y,t,LANE[b or t],cur,new and not cur,fs,fs+20); return W(o,new),w+(10 if cur or new else 0)
def arr(x1,y1,x2,y2,c,new=False): return W(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="4" marker-end="url(#s{c[1:]})"/>',new)
def note(x,y,t,c,fs=23,new=False): return W(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{fs}" font-weight="700" fill="{c}">{html.escape(t)}</text>',new)
MARK=''.join(f'<marker id="s{c}" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" refX="15" refY="8" orient="auto"><path d="M0 0L16 8L0 16Z" fill="#{c}"/></marker>' for c in ('006b61','1d5c86','713f97','b04f0d','d8741a','d62828'))
def svg(w,h,b,y0=0): return f'<svg viewBox="0 {y0} {w} {h}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
def pointer(nodes,lab_y,node_at,name,below=False,head=False,new=False,headnew=False,fs=24,r=34,dx=0):
    """branch tag above/below a commit, optional HEAD on its left"""
    x,y=node_at; s,w=tag(x,lab_y,name,new=new,fs=fs,cur=head); h=(fs+20)/2+(5 if head or new else 0)
    o=arr(x,lab_y+(-h if below else h),x,y+(r+7 if below else -r-7)+((10 if below else -10) if nodes else 0),CURB if head else LANE[name],new)+s
    if head:
        t,hw=tag(x-w/2-46-(fs*2.4+34)/2,lab_y,'HEAD',new=headnew,fs=fs); o+=arr(x-w/2-46,lab_y,x-w/2-6,lab_y,'#d62828',headnew)+t
    return o,w
# ---- the big picture: a repository growing one step at a time
YL={'tune-k':58,'add-scaling':158,'main':268,'check-data':384}; x=lambda i:70+i*175
N={'1':('main',0,[]),'2':('main',1,['1']),'3':('main',2,['2']),'a':('add-scaling',3,['3']),'4':('main',3,['3']),'c':('check-data',4,['4']),
   'b':('add-scaling',4,['a']),'t':('tune-k',5,['b']),'5':('main',4,['4']),'d':('check-data',5,['c']),'M':('main',6,['5','d'])}
NAME={'a':'S1','b':'S2','c':'D1','d':'D2','t':'K1'}   # commits on the side branches
ORDER=[['1'],['2','3'],['a'],['4'],['c'],['b','5','d','t'],['M'],[]]
def grow(k):
    """k = 1..8"""
    have=[n for s in ORDER[:k] for n in s]; new=set(ORDER[k-1]) if k<=len(ORDER) else set(); at=lambda n:(x(N[n][1]),YL[N[n][0]])
    o=''
    if k==8: o+='<rect x="14" y="214" width="1318" height="108" rx="26" fill="#eaf6f3" stroke="#e87f1c" stroke-width="5" class="nw"/>'
    for n in have:
        for p in N[n][2]: o+=edge(at(p),at(n),n in new,corner=True,c=LANE[N[p][0]] if n=='M' else LANE[N[n][0]])
    for n in have: o+=node(*at(n),NAME.get(n,n),N[n][0],n in new,merge=n=='M')
    for b in YL:
        L=[n for n in have if N[n][0]==b]
        if L:
            e=at(L[-1]); w=len(b)*24*.6+34; tx=e[0]+92+w/2; o+=arr(tx-w/2,e[1],e[0]+(48 if L[-1] in new else 41),e[1],LANE[b])+tag(tx,e[1],b)[0]
    return svg(1345,430,o,9)
# ---- scenes that sit next to a real terminal: same hashes as the output
import json,os,re
from functools import cache
def _rec(name,n,i):
    from deck import clean
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rec',name+'.rec.json'),encoding='utf-8')); return '\n'.join(clean(next(s for s in d if s['n']==n)['cmds'][i]['raw']))
def lab(x,y,h,msg='',c=CTEAL,parent=None,fs=19):
    o=f'<text x="{x}" y="{y+20}" text-anchor="middle" font-family="{MONO}" font-size="{fs+2}" font-weight="700" fill="{c}">{h}</text>'
    if msg: o+=f'<text x="{x}" y="{y+44}" text-anchor="middle" font-family="{FONT}" font-size="{fs-3}" font-weight="700" fill="#1b2636">{html.escape(msg)}</text>'
    if parent is not None: o+=f'<text x="{x}" y="{y+72}" text-anchor="middle" font-family="{FONT}" font-size="{fs-1}" fill="#52667b">Parent · {parent}</text>'
    return o
def G_(b,ghost,op=.17): return f'<g opacity="{op}">{b}</g>' if ghost else b
def side(x,y,name,head=False,new=False,headnew=False,color=None):
    """branch tag on the right of a commit, HEAD above it"""
    w=len(name)*21*.6+(66 if head else 36); tx=x+39+44+w/2; c=CURB if head else LANE[name]
    o=arr(tx-w/2,y,x+46,y,c)+tag(tx,y,name,new=new,fs=21,cur=head)[0]
    if head: o+=arr(tx,y-46,tx,y-29,'#d62828')+tag(tx,y-68,'HEAD',new=headnew,fs=21)[0]
    return o
LOGH={}
MSG=[('1','Add KNN baseline','main'),('2','Scale features','main'),('3','Add README','main'),('4','Set k to 15','main'),('5','Add confusion matrix','main'),('d1','Add data check','dev'),('d2','Check classes','dev'),('t1','Try k=101','tune-k')]
def hashes():
    """hash of every commit in the example project, read from the recorded git log"""
    if not LOGH:
        for l in _rec('s1',10,3).split('\n'):
            m=re.match(r'([0-9a-f]{7}) (?:\([^)]*\) )?(.*)',l)
            if m: LOGH[m[2]]=m[1]
    return LOGH
def commit(p,k,new=False):
    n,m,b=next(x for x in MSG if x[0]==k); return node(*p,n,b,new)+lab(p[0],p[1]+(50 if new else 42),hashes()[m],m,LANE[b])
def s1(mode):
    """the example project while `dev` (and `tune-k`) are created. One picture per step."""
    Y=240; P=[(75,Y),(225,Y),(375,Y)]; d,t=(570,385),(570,105); has_d=mode in('commit','ondev','back','c','c2'); on_dev=mode in('switch','commit','ondev')
    o=''.join(edge(P[i],P[i+1]) for i in(0,1))+''.join(commit(p,str(i+1)) for i,p in enumerate(P))
    if has_d: o+=edge(P[2],d,mode=='commit',corner=True,c=CBLUE)+commit(d,'d1',mode=='commit')+side(*d,'dev',head=mode in('commit','ondev'))
    if mode=='c2': o+=edge(P[2],t,True,corner=True,c=CBRN)+commit(t,'t1',True)
    o+=side(*P[2],'main',head=mode in('one','two','new','file','back'),headnew=mode=='back')
    if mode in('two','new','file','switch'):
        w=(66 if on_dev else 36)+3*12.6; o+=arr(375,418,375,340,CURB if on_dev else CBLUE,mode=='new')+tag(375,443,'dev',new=mode=='new',fs=21,cur=on_dev)[0]
        if on_dev: o+=arr(375-w/2-42,443,375-w/2-7,443,'#d62828',True)+tag(375-w/2-86,443,'HEAD',new=True,fs=21)[0]
    if mode=='c':
        o+=arr(375,140,375,197,CURB,True)+tag(375,115,'tune-k',fs=21,cur=True,new=True)[0]+arr(268,115,300,115,'#d62828',True)+tag(224,115,'HEAD',new=True,fs=21)[0]
    if mode=='c2': o+=side(*t,'tune-k',head=True)
    N={'one':[(20,40,'มี branch เดียว คือ main','#006b61')],'two':[(20,40,'มี 2 branch เราอยู่ที่ main','#d62828'),(440,450,'dev ชี้ commit 3 เหมือนกัน','#1d5c86')],
       'new':[(20,40,'HEAD ยังอยู่ที่ main ไม่ขยับ','#d62828'),(440,450,'dev เกิดใหม่ ชี้ commit 3','#006b61')],'file':[(20,40,'สองป้ายเก็บรหัสเดียวกัน','#1d5c86')],
       'switch':[(20,40,'HEAD ย้ายไป dev อย่างอื่นอยู่ที่เดิม','#d62828')],'commit':[(20,40,'dev เลื่อนตาม main อยู่ที่เดิม','#1d5c86')],'ondev':[(20,40,'ตอนนี้เราอยู่ที่ dev','#d62828')],'back':[(20,40,'HEAD กลับมาที่ main','#d62828')],
       'c':[(20,40,'สร้างและย้ายในคำสั่งเดียว','#d62828')],'c2':[(20,40,'commit ใหม่ไปอยู่บน tune-k','#b04f0d')]}[mode]
    return svg(860,500,o+''.join(note(x,y,q,c,21) for x,y,q,c in N))
def log_scene(show_all,lines,detached=False):
    """8 commits, 3 branches. show_all=False: only what plain git log prints is in colour; lines='main'|'none'|'all'"""
    X=lambda i:75+i*152; Y={'main':262,'dev':418,'tune-k':96}; at={'1':0,'2':1,'3':2,'4':3,'5':4,'d1':3,'d2':4,'t1':3}; par={'2':'1','3':'2','4':'3','5':'4','d1':'3','d2':'d1','t1':'3'}
    B={k:b for k,_,b in MSG}; P={k:(X(at[k]),Y[B[k]]) for k in at}; o=''
    for k,p in par.items(): o+=G_(edge(P[p],P[k],c=CUR if lines=='all' else LANE[B[k]],w=7 if lines=='all' else 5),lines=='none' or (lines=='main' and B[k]!='main'))
    for k in at: o+=G_(commit(P[k],k),not show_all and B[k]!='main')
    o+=side(*P['5'],'main',head=not detached)+G_(side(*P['d2'],'dev'),not show_all)+G_(side(*P['t1'],'tune-k'),not show_all)
    if detached: o+=arr(X(1),176,X(1),219,'#d62828')+tag(X(1),153,'HEAD',new=True,fs=21)[0]+note(20,34,'HEAD ชี้ commit โดยตรง ไม่ได้ชี้ branch ไหน','#d62828',20)
    elif not show_all: o+=note(20,34,'สีจาง = มีอยู่จริง แต่คำสั่งนี้ไม่แสดง','#4b5d73',20)
    elif lines=='none': o+=note(20,34,'เห็นครบทุก commit แต่ output ไม่บอกเส้นเชื่อม','#4b5d73',20)
    elif lines=='main2': o+=note(20,34,'HEAD กลับมาชี้ main','#006b61',20)
    else: o+=note(20,34,'เส้นสีส้มคือเส้นที่ --graph วาดให้','#c2410c',20)
    return svg(900,510,o)
def s2(mode):
    """wine-lab in LAB 2: create, rename, delete"""
    A,X,B=(255,262),(480,130),(480,410); a,b=[re.search(p,_rec('lab1',8,3))[1] for p in (r'([0-9a-f]{7}) \(HEAD -> main',r'([0-9a-f]{7}) \(add-scaling')]; x_=re.search(r'experiment ([0-9a-f]{7})',_rec('s2',2,5))[1]
    LANE['idea']=CPUR; 
    for q in ('experiment','k101','k101-bad','k101-back'): LANE[q]=CBRN
    n={'start':2,'gone':2}.get(mode,4 if mode=='idea' else 3); hx=mode!='start' and mode!='c'; nm={'x':'experiment','m1':'k101','back':'k101-back'}.get(mode,'k101-bad')
    on=mode in('x','m1','stand'); o=f'<rect x="18" y="16" width="232" height="44" rx="22" fill="#12305e"/><text x="134" y="46" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="#fff">ตอนนี้มี {n} branch</text>'
    o+=edge(A,B,c=CBLUE)+node(*A,'A','main')+lab(A[0],A[1]+42,a)+node(*B,'B','add-scaling')+lab(B[0],B[1]+42,b,c=CBLUE)+side(*B,'add-scaling')
    s_,_=pointer(0,150,A,'main',head=not on and mode!='c',headnew=mode=='m2',fs=21); o+=s_
    if mode=='c': o+=arr(A[0],402,A[0],336,CURB,True)+tag(A[0],427,'experiment',fs=21,cur=True)[0]+arr(A[0]-134,427,A[0]-104,427,'#d62828',True)+tag(A[0]-176,427,'HEAD',new=True,fs=21)[0]
    if mode in('idea','ideax'):
        q=arr(A[0],402,A[0],336,CPUR)+tag(A[0],425,'idea',new=mode=='idea',fs=21)[0]; o+=G_(q,mode=='ideax',.45)
        if mode=='ideax': o+=f'<path d="M205 403L305 447M305 403L205 447" stroke="#d62828" stroke-width="5" opacity=".85" stroke-linecap="round" class="nw"/>'+note(20,490,'หายแค่ชื่อ commit A ยังอยู่','#c92a2a',20)
    if hx:
        g=mode=='gone'; o+=G_(edge(A,X,mode=='x',c=CBRN)+node(*X,'X','tune-k',mode=='x')+lab(X[0],X[1]+(50 if mode=='x' else 42),x_,c=CBRN)+side(*X,nm,head=on,new=mode in('m1','m2','back')),g,.4)
        if mode=='stand': o+=note(578,190,'ลบไม่ได้ เรายืนอยู่ตรงนี้','#c92a2a',21)
        if mode=='refuse': o+=note(578,190,'Git ไม่ยอมลบ','#c92a2a',23)+note(578,218,'X ยังไม่ได้ merge','#c92a2a',20)
        if g: o+=f'<path d="M555 104L725 156M725 104L555 156" stroke="#d62828" stroke-width="5" opacity=".85" stroke-linecap="round" class="nw"/>'+note(578,205,'ไม่มีชื่อไหนชี้ถึง X แล้ว','#c92a2a',20)
        if mode=='back': o+=note(578,190,'ได้งานกลับมาครบ','#006b61',21)
    return svg(860,510,o)
def panel(st,msg=''):
    """a before/after state from gd.py as one drawing"""
    import gd
    h=gd.height(st)+10; w=min(680,max(480,max(st.get('x0',gd.X0)+max(c[1] for c in st['c'])*st.get('dx',gd.DX)+150 for c in [0])))
    return f'<svg viewBox="0 0 {w:.0f} {h}" xmlns="http://www.w3.org/2000/svg">{gd.panel(st)}'+(f'<text x="20" y="40" font-family="{FONT}" font-size="21" font-weight="700" fill="#d62828">{html.escape(msg)}</text>' if msg else '')+'</svg>'
STORY=['Load wine data','Add KNN baseline','Add README','Add requirements','Print confusion matrix']
def story_hashes():
    """hash of every commit in the opening story, from the recorded run"""
    return {m[2]:m[1] for m in re.finditer(r'\[[^\]]*?([0-9a-f]{7})\] (.*)','\n'.join('\n'.join(c['raw'] for c in t['cmds']) for t in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rec','story.rec.json'),encoding='utf-8'))).replace('\r',''))}
def chain_scene():
    """the five commits on main of the opening story, drawn like Week 02 page 35"""
    H=story_hashes(); M=STORY; P=[(130+i*285,60) for i in range(5)]; o=''.join(edge(P[i],P[i+1],r=36) for i in range(4))
    for i,p in enumerate(P): o+=node(*p,str(i+1),'main',r=36)+lab(p[0],p[1]+52,H[M[i]],M[i],CTEAL,'ไม่มี' if i==0 else H[M[i-1]],22)
    for i in range(1,5):                      # dashed: from "Parent" back to the hash it names; commit 3 is the worked example
        a,b=P[i][0],P[i-1][0]; hi=i==2; q=f'<path d="M{a-104} 178C{a-165} 178,{a-150} 126,{b+66} 126" fill="none" stroke="#d8741a" stroke-width="{4 if hi else 3}" stroke-dasharray="8 6" marker-end="url(#sd8741a)"/>'
        o+=q if hi else f'<g opacity=".4">{q}</g>'
        if hi: o+=''.join(f'<rect x="{X}" y="{Y}" width="{w}" height="{h}" rx="8" fill="none" stroke="#d8741a" stroke-width="3"/>' for X,Y,w,h in ((a-99,163,198,32),(b-59,109,118,28)))
    return svg(1400,205,o,4)
ROLE={'main':('ทีม','เก็บโค้ดรุ่นที่ทีมใช้งานจริง','ต้องรันได้เสมอ ใช้เทียบผลการทดลอง'),'add-scaling':('มิน','ทดลองปรับสเกล feature','ให้ทุก feature อยู่ในช่วงใกล้กัน'),
 'check-data':('ก้อง','ตรวจคุณภาพข้อมูลไวน์','หาค่าที่หายไป และนับแถวต่อ class'),'tune-k':('มิน','ทดลองค่า k ของ KNN','ใช้โค้ดปรับสเกลจาก add-scaling ต่อ')}
CMSG={**{str(i+1):m for i,m in enumerate(STORY)},'a':'Scale features','b':'Explain scaling','c':'Check missing values','d':'Check class balance','t':'Set k to 15','M':"Merge branch 'check-data'"}
def xp(k,head,what,res):
    """explanation strip: step title + what happens in the graph + what the team gets"""
    from deck import rich
    return f'<div class="xp"><div><small>ขั้นที่ {k}</small><strong>{rich(head)}</strong></div><dl><dt>ในกราฟ</dt><dd>{rich(what)}</dd><dt>ผลที่ได้</dt><dd>{rich(res)}</dd></dl></div>'
def why(k,text,status,now=()):
    """one card per branch (owner, goal, detail, latest commit, status) + explanation strip"""
    o=''; H=story_hashes(); have=[n for t in ORDER[:k] for n in t]; bad=[m for q,m in CMSG.items() if q!='M' and m not in H]; assert not bad,bad   # every message was really committed
    for b,(who,goal,det) in ROLE.items():
        last=next((n for n in reversed(have) if N[n][0]==b),None)
        o+=f'<div class="role{" now" if b in now else ""}" style="--c:{LANE[b]}"><div><code>{b}</code><i>{who}</i></div><b class="g">{goal}</b><small>{det}</small><small>ล่าสุด <u>{NAME.get(last,last)}</u> {CMSG[last]}</small><em>{status[b]}</em></div>' if b in status else '<div class="role none"></div>'
    return f'<div class="why" style="order:9"><div class="roles">{o}</div>{xp(k,*text)}</div>'

HEADS=['main','tune-k','add-scaling','add-scaling','main']
RED='#d62828'
@cache
def _ran():
    """every command that was really typed in the recorded runs"""
    H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rec')
    return {c['cmd'] for f in ('head','head2','lab5','t_label','t_ff','t_mc','t_conf','t_m3a','t_m3b','t_m3c') for t in json.load(open(os.path.join(H,f+'.rec.json'),encoding='utf-8')) for c in t['cmds']}
def chip(x0,y,lines,fs=24,center=False,pad=52):
    """commands drawn next to the arrow they cause; a hash is orange like the label under its commit"""
    # The fetch diagram teaches plain fetch. The recorded cleanup uses --prune.
    assert lines == ['git fetch'] or all(l in _ran() for l in lines),lines
    w=max(map(len,lines))*fs*.6+pad; h=len(lines)*(fs+11)+12; x0=x0-w/2 if center else x0
    o=f'<rect x="{x0:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="10" fill="#102642" stroke="#e87f1c" stroke-width="2.5"/>'
    for k,l in enumerate(lines):
        t=re.sub(r'\b([0-9a-f]{7})\b',r'<tspan fill="#ffb35c">\1</tspan>',html.escape(l,quote=False))
        o+=f'<text x="{x0+14:.0f}" y="{y+fs+7+k*(fs+11)}" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="#7ee3dc" xml:space="preserve"><tspan fill="#8fa3bf">{"กด" if l=="Ctrl+X" else "$"} </tspan>{t}</text>'
    return f'<g class="nw">{o}</g>'
def _dash(d,c=RED): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="9 8" marker-end="url(#s{c[1:]})" class="nw"/>'
def _ghost(X,Y): return f'<g opacity=".28">{tag(X,Y,"HEAD")[0]}</g>'
def _base(s3,cur,new=False,hashes_=None):
    """graph of the opening project. cur = branch HEAD is on (None = detached). Returns svg, {branch: HEAD position}, node position function"""
    NN=dict(N)
    if s3: NN['e']=('add-scaling',5,['b'])
    nm={**NAME,'e':'S3'}; at=lambda n:(x(NN[n][1]),YL[NN[n][0]]); o=''; P={}; tip={b:[n for n in NN if NN[n][0]==b][-1] for b in YL}
    for n in NN:
        for q in NN[n][2]: o+=edge(at(q),at(n),new and n=='e',corner=True,c=LANE[NN[q][0]] if n=='M' else LANE[NN[n][0]])
    for n in NN: o+=node(*at(n),nm.get(n,n),NN[n][0],new and n=='e',merge=n=='M')
    for b in YL:
        e=at(tip[b]); w=len(b)*24*.6+34; on=b==cur; w2=w+(38 if on else 0); tx=e[0]+92+w2/2; nw=new and on
        o+=arr(tx-w2/2,e[1],e[0]+(48 if nw else 41),e[1],CURB if on else LANE[b],nw)+tag(tx,e[1],b,cur=on,new=nw)[0]; P[b]=(tx+w2/2+90,e[1])
    if hashes_ is not None:                    # the two commits HEAD visits, with their hash
        for n,m in (('a','Scale features'),('b','Explain scaling')):
            X,Y=at(n); hi=n==hashes_; o+=f'<rect x="{X-56}" y="{Y+38}" width="112" height="29" rx="8" fill="{"#fff1e0" if hi else "#fff"}" stroke="{"#e87f1c" if hi else "#b9cad8"}" stroke-width="{3 if hi else 1.5}"/><text x="{X}" y="{Y+60}" text-anchor="middle" font-family="{MONO}" font-size="21" font-weight="700" fill="{"#b04f0d" if hi else LANE["add-scaling"]}">{story_hashes()[m]}</text>'
    return o,P,at
def _onb(P,b,new): X,Y=P[b]; return arr(X-46,Y,X-84,Y,RED,new)+tag(X,Y,'HEAD',new=new)[0]
def _swing(P,old,new,cmd):
    """HEAD moves from one branch to another: ghost, dashed arrow, command to the right of the arrow"""
    (ox,oy),(hx,hy)=P[old],P[new]; r=max(ox,hx)+70
    return _ghost(ox,oy)+_dash(f'M{ox+50:.0f} {oy}C{r+35:.0f} {oy},{r+35:.0f} {hy},{hx+62:.0f} {hy}')+chip(r+32,(oy+hy)/2-24,[cmd])
def head_scene(k):
    """the finished graph of the growth slide; HEAD moves between branches. k = 1..5"""
    cur=HEADS[k-1]; o,P,at=_base(k>=4,cur,k==4); o+=_onb(P,cur,k in(2,3,5))
    if k in(2,3,5): o+=_swing(P,HEADS[k-2],cur,'git switch '+cur)
    if k==4: X,Y=at('e'); o+=chip(1238,6,['git add README.md','git commit -m "Record accuracy 0.944"'],22)+_dash(f'M1230 74C1150 104,1070 112,{X+46} {Y-24}','#d8741a')
    return svg(1815,440,o,0).replace('viewBox="0 0','viewBox="25 0',1)
def head2_scene(k):
    """same project after S3: HEAD at the branch tip, at S1, at S2, back at the tip, summary. k = 1..5"""
    spot=[None,None,'a','b',None,None][k]; o,P,at=_base(True,None if spot else 'add-scaling',hashes_=spot or ''); top=lambda n:(at(n)[0],62)
    over=lambda x1,y1,x2,y2:(lambda s:f'M{x1:.0f} {y1}L{x1:.0f} 8Q{x1:.0f} -16 {x1+24*s:.0f} -16L{x2-24*s:.0f} -16Q{x2:.0f} -16 {x2:.0f} 8L{x2:.0f} {y2}')(1 if x2>x1 else -1)
    if spot:
        X,Y=top(spot); o+=arr(X,Y+22,X,at(spot)[1]-41,RED,True)+tag(X,Y,'HEAD',new=True)[0]+note(45,60,'HEAD ชี้ commit '+NAME[spot]+' โดยตรง',RED,25)+note(45,94,'add-scaling ยังชี้ S3','#1d5c86',22)
        if k==2: g=P['add-scaling']; o+=_ghost(*g)+_dash(over(g[0],130,X,32))+chip((g[0]+X)/2,-73,['git switch --detach '+story_hashes()['Scale features']],center=True)
        else: g=top('a'); o+=_ghost(*g)+_dash(f'M{g[0]+50} 62L{X-54} 62')+chip((g[0]+X)/2,-22,['git switch --detach '+story_hashes()['Explain scaling']],center=True)
    else:
        o+=_onb(P,'add-scaling',k in(1,4))+note(45,60,'HEAD ชี้ชื่อ branch',RED,25)+note(45,94,'ชื่อ branch ชี้ commit ล่าสุด','#1d5c86',22)
        if k==1: o+=_swing(P,'main','add-scaling','git switch add-scaling')
        if k==4: g,h=top('b'),P['add-scaling']; o+=_ghost(*g)+_dash(over(g[0],32,h[0],126))+chip((g[0]+h[0])/2,-73,['git switch add-scaling'],center=True)
    return svg(1870,510,o,-80).replace('viewBox="0 ','viewBox="25 ',1)
def hinfo(k,cards,text):
    """three cards (HEAD, branch, files) + explanation. cards=[(value, changed?)]*3"""
    from deck import rich
    o=''
    for (nm,sub,c),(v,ch) in zip((('HEAD','ตอนนี้เราอยู่ที่ไหน',RED),('branch','แต่ละชื่อชี้ commit ไหน','#d8741a'),('ไฟล์ในโฟลเดอร์','ตรงกับ commit ไหน','#12305e')),cards):
        o+=f'<div class="role{" now" if ch else ""}" style="--c:{c}"><div><code>{nm}</code><i>{"เปลี่ยน" if ch else "คงเดิม" if ch is False else ""}</i></div><small>{sub}</small><p class="hv">{rich(v)}</p></div>'
    return f'<div class="why" style="order:9"><div class="roles hd3">{o}</div>{xp(k,*text)}</div>'

# ---- git log next to the same graph: every output line carries the node it stands for
def _log(n,i): return _rec('log',n,i).split('\n')
def log_nodes():
    """{hash: (node name, branch)} for all 12 commits, matched by commit message"""
    M={**{m:(NAME.get(k,k),N[k][0]) for k,m in CMSG.items()},'Record accuracy 0.944':('S3','add-scaling')}; o={}
    for l in _log('l6',0):
        m=re.match(r'([0-9a-f]{7}) (?:\([^)]*\) )?(.*)',l)
        if m: o[m[1]]=M[m[2]]
    assert len(o)==12; return o
def log_term(n,cmds,cut=None):
    """recorded output with the node at the end of each commit line"""
    L=log_nodes(); o=[]
    for i in cmds:
        ls=[l for l in _log(n,i)]
        if ls and not ls[-1].strip() or ls[-1].startswith('root@'): ls=ls[:-1]
        if cut and i==cmds[-1]: ls=ls[:cut]+['⋮']
        for k,l in enumerate(ls):
            t=html.escape(l,quote=False); b=''
            if k==0: t='<i>$</i> <em>'+t+'</em>'
            else:
                m=re.search(r'(?<![0-9a-f])([0-9a-f]{40}|[0-9a-f]{7})(?= )',l+' ') if not l.startswith('Merge:') else None
                if m and m[1][:7] in L:
                    nm,br=L[m[1][:7]]; c={'main':'#7ee3cf','add-scaling':'#8ecbf2','check-data':'#d3b3ff','tune-k':'#ffb98a'}[br]
                    t=t.replace(m[1],f'<span style="color:{c};font-weight:700">{m[1]}</span>',1); b=f'<b class="nd" style="background:{CGOLD if nm=="M" else LANE[br]}">{nm}</b>'
                t=re.sub(r'(HEAD -&gt; )([\w-]+)',r'<b class="hb">\1\2</b>',t)
            o.append(f'<span class="ln"><span>{t or " "}</span>{b}</span>')
    return f'<pre class="term lg{" lgf" if n=="l1" else ""}">'+''.join(o)+'</pre>'
def log_graph(show,lines,cur='main',msg=''):
    """compact version of the project graph with a hash under every node. show = 'main' | 'all' | 'add-scaling'"""
    X=lambda i:58+i*106; Y={'tune-k':78,'add-scaling':196,'main':330,'check-data':455}; NN={**N,'e':('add-scaling',5,['b'])}; at=lambda n:(X(NN[n][1]),Y[NN[n][0]])
    nm={**NAME,'e':'S3'}; hs={v[0]:k for k,v in log_nodes().items()}; R={'main':set('12345cdM'),'add-scaling':set('123abe'),'all':set(NN)}[show]; o=''
    for n in NN:
        for q in NN[n][2]:
            on=n in R and lines; o+=G_(edge(at(q),at(n),r=25,corner=True,c=CUR if on else (LANE[NN[q][0]] if n=='M' else LANE[NN[n][0]]),w=6 if on else 4),not on,.2)
    for n in NN:
        a,b=at(n); c=LANE[NN[n][0]]; o+=G_(node(a,b,nm.get(n,n),NN[n][0],r=25,merge=n=='M')+f'<text x="{a}" y="{b+47}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{c}">{hs[nm.get(n,n)]}</text>',n not in R,.2)
    T={'tune-k':('t',0),'add-scaling':('e',0),'main':('M',0),'check-data':('d',0)}
    for b,(n,_) in T.items():
        a,y=at(n); on=b==cur; w=len(b)*20*.6+34+(24 if on else 0); tx=a+62+w/2; vis=n in R
        o+=G_(arr(tx-w/2,y,a+31,y,CURB if on else LANE[b])+tag(tx,y,b,fs=20,cur=on)[0],not vis,.25)
        if on: o+=arr(tx,y+58,tx,y+27,RED)+tag(tx,y+78,'HEAD',fs=20)[0]
    return svg(870,556,o+note(20,30,msg,'#c2410c' if lines else '#12305e',21)+note(20,542,'ใน terminal ตัวใหม่สุดอยู่บนสุด ในกราฟตัวใหม่สุดอยู่ขวาสุด','#4b5d73',18))
