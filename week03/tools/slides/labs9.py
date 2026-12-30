"""Walk-through scenes for the LABs: commit graph + the wine-lab folder as it is now + short real output."""
import html,json,os,re
from gd import MONO,CTEAL,CBLUE,CPUR,CBRN,CGOLD,CUR,CURB,PALE
import story
from story import FONT,node,edge,tag,arr,note,svg,LANE,RED,_dash,_ghost
HERE=os.path.dirname(os.path.abspath(__file__))
LANE.update({'idea':CPUR,'experiment':CBRN,'k101':CBRN,'k101-bad':CBRN,'k101-back':CBRN,'min-k15':CBLUE,'add-report':CBLUE,'origin/main':CTEAL,'origin/add-report':CBLUE,'feat':CBLUE,'try-k':CBRN,'fix-readme':CPUR,'min-k':CBLUE,'kong-k':CPUR,'try-a':CPUR,'try-c':CPUR,'try-b':CBRN})
# every commit of the LABs: hash, message, branch colour, parents
C={'1':('1c940b2','Load wine data','main',[]),'2':('dcda060','Add KNN baseline','main',['1']),'3':('c1a07d4','Add README','main',['2']),
   'S1':('609d509','Scale features','add-scaling',['3']),'S2':('1e4d36b','Explain scaling','add-scaling',['S1']),
   'X1':('2d2c4eb','Try k=31','k101',['3']),'X2':('68d0fdb','Try k=51','k101',['X1']),'X3':('fbb6884','Try k=101','k101',['X2']),
   'D1':('eef02e3','Check missing values','check-data',['S2']),'D2':('dae8c15','Check class balance','check-data',['D1']),
   '4':('9fcdcc9','Add requirements','main',['S2']),'5':('6d1d3f2','Record accuracy 0.944','main',['4']),'M1':('1c4f5b7',"Merge branch 'check-data'",'main',['5','D2']),
   'K1':('5115ab0','Try k=11','min-k15',['M1']),'K2':('b4d2507','Set k to 15','min-k15',['K1']),'6':('f5fa487','Set k to 75','main',['M1']),'M2':('9f42869','Merge min-k15, keep k=15','main',['6','K2'])}
KNN,SC='KNN','StandardScaler + KNN'
# files at every commit = tools/labs/backbone.py: {file: what it says}; 'acc' = score of python train.py
def _f(base,acc=None,**k): d=dict(F.get(base,{})); d.update({n.replace('__','.'):v for n,v in k.items()}); d['acc']=acc or d.get('acc'); return d
F={}
F['1']=_f('',load_data__py='อ่านข้อมูล Wine')
F['2']=_f('1','0.722',params__json='{"k": 5}',train__py=KNN); F['3']=_f('2',README__md='# Wine KNN')
F['S1']=_f('3','0.944',train__py=SC); F['S2']=_f('S1',README__md='เพิ่มวิธีปรับสเกล')
F['X1']=_f('3','0.685',params__json='{"k": 31}'); F['X2']=_f('X1','0.685',params__json='{"k": 51}'); F['X3']=_f('X2','0.667',params__json='{"k": 101}')
F['D1']=_f('S2',check_data__py='ตรวจค่าว่าง'); F['D2']=_f('D1',check_data__py='ค่าว่าง + จำนวนแต่ละชนิด')
F['4']=_f('S2',requirements__txt='scikit-learn'); F['5']=_f('4',README__md='เพิ่มผล 0.944 (k=5)')
F['M1']=_f('5',check_data__py=F['D2']['check_data.py'])
F['K1']=_f('M1','0.963',params__json='{"k": 11}'); F['K2']=_f('K1','0.981',params__json='{"k": 15}'); F['6']=_f('M1','0.870',params__json='{"k": 75}'); F['M2']=_f('6','0.981',params__json='{"k": 15}')
_R={}
def rec(lab):
    if lab not in _R: _R[lab]={s['n']:s for s in json.load(open(os.path.join(HERE,'rec',lab+'.rec.json'),encoding='utf-8'))}
    return _R[lab]
def clean_hash(lab,n,i,msg=None):
    """commit hash printed by a recorded command"""
    t=rec(lab)[n]['cmds']; t=t[i]['raw'] if msg is None else ''.join(c['raw'] for c in t)
    return re.search(r'([0-9a-f]{7})\]'+(' '+re.escape(msg) if msg else ''),t)[1]
RUN=set()
def ran(l):
    if l.endswith(' …'): return any(c.startswith(l[:-2]) for c in RUN) if ran('git branch') else 0
    if not RUN:
        for f in os.listdir(os.path.join(HERE,'rec')):
            for s in json.load(open(os.path.join(HERE,'rec',f),encoding='utf-8')): RUN.update(c['cmd'].split('\n')[0] for c in s['cmds'])
    return l in RUN
def chip(x,y,lines,fs=21,ex=False):
    if not ex: assert all(ran(l) for l in lines),[l for l in lines if not ran(l)]
    w=max(map(len,lines))*fs*.6+48+(24 if 'Ctrl+X' in lines else 0); h=len(lines)*(fs+10)+12; o=f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}" rx="10" fill="#102642" stroke="#e87f1c" stroke-width="2.5"/>'
    for i,l in enumerate(lines):
        t=re.sub(r'\b([0-9a-f]{7})\b',r'<tspan fill="#ffb35c">\1</tspan>',html.escape(l,quote=False)); o+=f'<text x="{x+13:.0f}" y="{y+fs+6+i*(fs+10):.0f}" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="#7ee3dc" xml:space="preserve"><tspan fill="#8fa3bf">{"กด" if l=="Ctrl+X" else "$"} </tspan>{t}</text>'
    return f'<g class="nw">{o}</g>',w,h
def layout(st):
    """positions of tags and HEAD. st: n={node:(x,y)}, b={branch:(node,'r'|'u'|'d'|'dd')}, head=branch or '@node'"""
    P={}
    for b,(n,pl) in st['b'].items():
        x,y=st['n'][n]; on=b==st.get('head'); w=len(b)*21*.6+34+(26 if on else 0)
        P[b]=(x+52+w/2+(st.get('gap',0) if pl=='r' else 0),y,w) if pl=='r' else (x,y-84,w) if pl=='u' else (x,y-134,w) if pl=='uu' else (x,y+(122 if pl=='d' else 172),w)
    h=st.get('head')
    if h and h[0]=='@': x,y=st['n'][h[1:]]; H=(x,y-92)
    elif h: x,y,w=P[h]; H=(x+w/2+88,y)
    else: H=None
    return P,H
def graph(st,W=None,Hh=520,txt=True,ex=False):
    """st may also have: new=[nodes/branches just created], fade=[...], gone=[branches crossed out], prev=state before (HEAD move), act=(lines,target,dx,dy), chipat=(dx,dy), notes=[(x,y,text,colour)]"""
    P,H=layout(st); N=st['n']; new=set(st.get('new',())); fade=set(st.get('fade',())); gone=set(st.get('gone',())); E=[]; o=''; G=lambda b,f:f'<g opacity=".2">{b}</g>' if f else b
    for n,p in N.items():
        for q in C[n][3]:
            if q in N: col=LANE[C[q][2]] if len(C[n][3])>1 else LANE[C[n][2]]; o+=G(edge(N[q],p,n in new,corner=True,c=col),n in fade)
    for n,(x,y) in N.items():
        h,m,b,ps=C[n]; o+=G(node(x,y,n,b,n in new,merge=len(ps)>1),n in fade)
        if txt: k=54 if n in new else 48; o+=G(f'<text x="{x}" y="{y+k+10}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{LANE[b]}">{h}</text><text x="{x}" y="{y+k+32}" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#1b2636" paint-order="stroke" stroke="#fff" stroke-width="7" stroke-linejoin="round">{html.escape(m)}</text>',n in fade)
    for b,(n,pl) in st['b'].items():
        x,y,w=P[b]; nx,ny=N[n]; on=b==st.get('head'); c=CURB if on else LANE[b]; nw=b in new
        if pl=='r': a=arr(x-w/2,y,nx+(48 if n in new else 41),ny,c,nw)
        elif pl=='u': a=arr(x,y+22,x,ny-(48 if n in new else 41),c,nw)
        elif pl=='uu': a=''
        else: a=arr(x,y-22,x,ny+92 if txt else ny+42,c,nw) if pl=='d' else ''
        t=G(a+tag(x,y,b,new=nw,fs=21,cur=on)[0],b in gone and False)
        if b in gone: t=f'<g opacity=".35">{t}</g><path d="M{x-w/2-8:.0f} {y-22}L{x+w/2+8:.0f} {y+22}M{x+w/2+8:.0f} {y-22}L{x-w/2-8:.0f} {y+22}" stroke="{RED}" stroke-width="5" stroke-linecap="round" class="nw"/>'
        o+=t
    for n,(x,y) in N.items(): t=C[n][1]; w=max(44,len(t)*4.5 if txt else 0); E+=[(x-w,y-48),(x+w,y+(90 if txt else 48))]
    for x,y,w in P.values(): E+=[(x-w/2-10,y-30),(x+w/2+10,y+30)]
    if H:
        hx,hy=H; mv='prev' in st
        if st['head'][0]=='@': o+=arr(hx,hy+21,hx,N[st['head'][1:]][1]-41,RED,mv)+tag(hx,hy,'HEAD',new=mv,fs=21)[0]
        else: o+=arr(hx-42,hy,hx-82,hy,RED,mv)+tag(hx,hy,'HEAD',new=mv,fs=21)[0]
        E+=[(hx-46,hy-30),(hx+46,hy+30)]
        if mv:
            _,(ox,oy)=layout(st['prev']); r=max(ox,hx)+64; mid=(oy+hy)/2; o+=_ghost(ox,oy)
            if st['head'][0]=='@' or st['prev']['head'][0]=='@':
                top=min(oy,hy)-46; far=max([ox+48]+[p[0]+p[2]/2 for p in P.values()])+40
                o+=_dash(f'M{ox+48:.0f} {oy}L{far-22:.0f} {oy}Q{far:.0f} {oy} {far:.0f} {oy-22}L{far:.0f} {top+22}Q{far:.0f} {top} {far-22:.0f} {top}L{hx+22:.0f} {top}Q{hx:.0f} {top} {hx:.0f} {top+18}L{hx:.0f} {hy-26}'); cx,cy=(far+hx)/2-190,top-52; E+=[(far+8,top)]
            else: o+=_dash(f'M{ox+48:.0f} {oy}C{r+30:.0f} {oy},{r+30:.0f} {hy},{hx+58:.0f} {hy}'); cx,cy=r+28,mid-22
            dx,dy=st.get('chipat',(0,0)); t,w,h=chip(cx+dx,cy+dy,st['cmd']); o+=t; E+=[(cx+dx,cy+dy),(cx+dx+w,cy+dy+h),(ox-46,oy-26),(ox+46,oy+26)]
    if 'act' in st:
        lines,tg,dx,dy=st['act']; tx,ty=(N[tg] if tg in N else P[tg][:2]); t,w,h=chip(tx+dx,ty+dy,lines,ex=ex); E+=[(tx+dx,ty+dy),(tx+dx+w,ty+dy+h)]
        rad=(98 if txt and dy>0 else 52) if tg in N else 30; sx=min(max(tx,tx+dx+24),tx+dx+w-24); up=ty+dy>ty
        if abs(dy)>30: sy=ty+dy if up else ty+dy+h; ex,ey=tx+(0 if tg in N else 0),ty+(rad if up else -rad); o+=_dash(f'M{sx:.0f} {sy:.0f}C{sx:.0f} {(sy+ey)/2:.0f},{ex:.0f} {(sy+ey)/2:.0f},{ex:.0f} {ey+(6 if up else -6):.0f}','#d8741a')
        o+=t
    for x,y,t,c in st.get('notes',()): o+=note(x,y,t,c,22); E+=[(x,y-24),(x+len(t)*10,y+8)]
    a,b=min(e[0] for e in E)-22,min(e[1] for e in E)-18; c,d=max(e[0] for e in E)+22,max(e[1] for e in E)+18
    return f'<svg class="gx" viewBox="{a:.0f} {b:.0f} {c-a:.0f} {d-b:.0f}" xmlns="http://www.w3.org/2000/svg">{o}</svg>'
def share(items,k):
    """give all graphs of one slide the same viewBox, so nodes stay put from step to step"""
    V=[[float(v) for v in re.search(r'class="gx" viewBox="([^"]+)"',x[k])[1].split()] for x in items if 'class="gx"' in x[k]]
    if not V: return items
    a,b=min(v[0] for v in V),min(v[1] for v in V); c,d=max(v[0]+v[2] for v in V),max(v[1]+v[3] for v in V)
    if c-a<760: m=(760-(c-a))/2; a-=m; c+=m
    return [tuple(re.sub(r'class="gx" viewBox="[^"]+"',f'class="gx" viewBox="{a:.0f} {b:.0f} {c-a:.0f} {d-b:.0f}"',v) if i==k else v for i,v in enumerate(x)) for x in items]
ICON='<svg viewBox="0 0 26 22" width="26" height="22"><path d="M1 4q0-3 3-3h6l3 3h9q3 0 3 3v11q0 3-3 3H4q-3 0-3-3z" fill="#f0b429" stroke="#a86f00" stroke-width="1.6"/></svg>'
def folder(at,where,chg={},acc=False,raw=None,note_=''):
    """the folder at commit `at`. chg={file:'new'|'mod'|'edit'|'gone'}; raw={file:text} overrides the line shown"""
    f=F[at]; order=['load_data.py','params.json','train.py','README.md','check_data.py','requirements.txt']; rows=[(n,f.get(n,'')) for n in order if n in f or n in chg]
    lb={'new':'ไฟล์ใหม่','mod':'เปลี่ยน','edit':'แก้แล้ว ยังไม่ commit','gone':'ไม่มีใน branch นี้','conf':'ชนกัน'}; o=''
    for n,v in rows:
        k=chg.get(n,''); v=(raw or {}).get(n,v); o+=f'<div class="ff {k}"><b>{n}</b><span>{html.escape(v,quote=False) if k!="gone" else "—"}</span>'+(f'<i>{lb[k]}</i>' if k else '')+'</div>'
    a=f'<div class="fa"><code>python train.py</code><strong>{f["acc"] if acc is True else acc}</strong></div>' if acc else ''
    return f'<div class="fold{" many" if len(rows)>4 else ""}"><div class="fh">{ICON}<b>wine-lab</b><span>{where}</span></div>{o}{a}{note_}</div>'
def out(lab,n,idx,keep=None,cut=None):
    """real recorded output"""
    from deck import clean
    o=[]
    for i in ([idx] if isinstance(idx,(int,str)) else idx):
        if isinstance(i,str): i=[k for k,c in enumerate(rec(lab)[n]['cmds']) if c['cmd'].split('\n')[0]==i][0]
        c=rec(lab)[n]['cmds'][i]; ls=clean(c['raw']); k=len(c['cmd'].split('\n')); body=[l for l in ls[k:-1]]; o.append(('<i>กด</i> <em>' if c.get('key') else '<i>$</i> <em>')+html.escape(c['cmd'].split('\n')[0],quote=False)+'</em>'+(' …' if k>1 else ''))
        a_=z_=False
        if keep is not None:
            K=[i for i,l in enumerate(body) if any(q in l for q in keep)]; a_,z_=K[0]>0,K[-1]<len(body)-1; body=[body[i] for i in K]
        if a_: o.append('<i>⋮</i>')
        for l in body[:cut]:
            t=html.escape(l,quote=False); t=re.sub(r'^((?:error|CONFLICT|json\.decoder).*)$',r'<s>\1</s>',t); t=re.sub(r'(Accuracy: )([\d.]+)',r'\1<u>\2</u>',t); t=re.sub(r'(HEAD -&gt; )([\w-]+)',r'<b>\1\2</b>',t); t=re.sub(r'^(\* [\w-]+)$',r'<b>\1</b>',t); o.append(t)
        if (cut and len(body)>cut) or z_: o.append('<i>⋮</i>')
    return '<pre class="term lo">'+'\n'.join(o)+'</pre>'
def nano(lab,n,i):
    """the recorded editor screen: title, the message Git wrote, and the key that leaves it"""
    c=rec(lab)[n]['cmds'][i]; L=c['screen']; msg=next(l for l in L if l.startswith('Merge branch')); assert any('^X Exit' in l for l in L)
    ask=next(l for l in L if 'enter a commit message' in l)
    return (f'<pre class="term lo"><i>$</i> <em>{html.escape(c["cmd"],quote=False)}</em></pre><div class="nano"><h4>{" ".join(L[0].split()[:3])}</h4>'
            f'<p><b>{html.escape(msg,quote=False)}</b></p><p>{html.escape(ask[:42].rsplit(" ",1)[0])} …</p><footer><kbd>^X Exit</kbd>กด Ctrl ค้างไว้ แล้วกด X</footer></div>')
def xp(n,head,what,res): return story.xp(n,head,what,res).replace('ขั้นที่ ','ทำใน LAB ขั้น ')
def route(rows,say,plain=False):
    """the whole LAB on one page: one row per part of the guide, with its steps. rows=[(part,colour,why,[(step,command or text,result,'ok'|'no'|'')])]
    plain: what happens comes first and the command under it; no part numbers, so the only numbers are the steps of the guide"""
    from deck import rich
    o=''
    for i,(name,col,why,steps) in enumerate(rows,1):
        for _,c,r,_ in steps:
            if plain: assert all(ran(x) for x in re.findall('`([^`]+)`',r)),r
            elif c[0]=='`': assert ran(c.strip('`')),c
        st='<u>→</u>'.join(f'<div class="rs {k}"><i>{n}</i><b>{rich(c)}</b><span>{rich(r)}</span></div>' for n,c,r,k in steps)
        o+=f'<div class="rr" style="--c:{col}"><div class="rn">{"" if plain else f"<i>{i}</i>"}<b>{rich(name)}</b><span>{rich(why)}</span></div><div class="rt">{st}</div></div>'
    return f'<div class="route{" plain" if plain else ""}">{o}</div><p class="say">{rich(say)}</p>'
def opener(title,lab,pic,alt,lines,steps,say,q='',a='',views=None):
    """first page of a LAB: picture + what we start from + the steps of the LAB guide"""
    from deck import _add,rich,img
    li=''.join(f'<li>{rich(x)}</li>' for x in lines); st=''.join(f'<div><i>{i+1}</i><b>{rich(t)}</b><span>{rich(c)}</span></div>' for i,(t,c) in enumerate(steps))
    cd='cd /workspace' if lab=='LAB 1' else 'cd /workspace/wine-lab'
    assert ran(cd)
    start=f'<div class="lab-start"><b>เริ่มแล็บ</b> ใน PowerShell <code>ssh -p 2222 root@localhost</code> → ใน devtools <code>{cd}</code></div>'
    # views=[(chip,html)] replaces the picture-and-bullets page
    brief='' if views else f'<div class="op"><div class="pane">{img(pic,alt)}</div><div class="opr"><ul>{li}</ul></div></div>{start}<div class="ops n{len(steps)}">{st}</div><p class="say">{rich(say)}</p>'
    location=f'`{cd}`'
    if lab=='LAB 1':
        location+=' แล้วตรวจว่ายังไม่มีโฟลเดอร์ `wine-lab`'
    else:
        location+=' แล้วตรวจด้วย `git status` และ `git branch` ต้องอยู่ที่ `main` และไม่มีงานค้าง'
        location+=(' มี `add-scaling` ด้วย' if lab in ('LAB 2','LAB 3') else ' มีแค่ `main`')
    points=[('ใน PowerShell','`ssh -p 2222 root@localhost` แล้วใส่รหัสผ่าน `passwd` ขณะพิมพ์จะไม่เห็นรหัสบนจอ'),
            ('ตรวจว่าเข้าได้แล้ว','เมื่อเห็น `root@devtools` ให้พิมพ์คำสั่งต่อไปใน devtools'),
            ('เข้าโฟลเดอร์ของแล็บ',location)]
    guide=''.join(f'<div><b>{h}</b><span>{rich(t)}</span></div>' for h,t in points)
    tip=rich('ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน')
    name='ssh-lab'+lab[-1]
    if os.path.isfile(os.path.join(HERE,'img',name+'.png')):
        screen='<div class="pane">'+img(name,'หน้าต่าง PowerShell เมื่อล็อกอินเข้า devtools ก่อนเริ่ม '+lab)+'</div>'
    else:
        # If the capture is unavailable, show only instructions and recorded devtools output.
        from deck import clean,real
        if lab=='LAB 1':
            prompt=clean(rec('lab1')[2]['cmds'][0]['raw'])[-1]
            evidence=f'<pre class="term"><em>{cd}</em>\n{html.escape(prompt)}</pre>'
        else:
            step,indices={'LAB 2':(1,[0,1,2]),'LAB 3':(1,[0,1,2]),'LAB 4':(1,[0,1])}[lab]
            evidence=real('lab'+lab[-1],step,indices)
        screen=('<div class="login-record"><h3>คำสั่งใน PowerShell</h3>'
                '<pre class="term"><em>ssh -p 2222 root@localhost</em></pre>'
                '<h3>ผลรันใน devtools หลังล็อกอิน</h3>'+evidence+'</div>')
    login=f'<div class="login">{screen}<div class="login-guide"><div class="pts">{guide}</div><p class="say">{tip}</p></div></div>'
    body=''
    views=(views or [('โจทย์และขั้นตอน',brief)])+[('ล็อกอินเข้า devtools',login)]
    for k,(_,frame) in enumerate(views):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{i+1}</i>{name}</button>'
                      for i,(name,_) in enumerate(views))
        body+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div>{frame}</div>'
    return _add(title,lab,body,'',q,a)
def qa(title,lab,items,q='',a=''):
    """question, then answer on the next arrow press. items=[(chip,svg,[lines],bottom line)]"""
    from deck import _add,rich,_side
    o=''; items=share(items,1)
    for k,(ch,g,tx,cap) in enumerate(items):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{"?" if "โจทย์" in y[0] else "✓"}</i>{y[0]}</button>' for i,y in enumerate(items))
        o+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div><div class="split" style="flex:1"><div class="pane">{g}</div><div class="side">{_side(tx)}</div></div><p class="say">{rich(cap)}</p></div>'
    return _add(title,lab,o,'',q,a)
def scene(title,lab,items,q='',a=''):
    """items=[(LAB step,chip,graph svg,right column html,(head,what,result))]; the circle shows the LAB step number"""
    from deck import _add,rich
    o=''; items=share(items,2)
    for k,(n,ch,g,r,x) in enumerate(items):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{y[0]}</i>{rich(y[1])}</button>' for i,y in enumerate(items))
        o+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div><div class="lw"><div class="pane">{g}</div><div class="rc">{r}</div></div>{xp(n,*x)}</div>'
    return _add(title,lab,o,'',q,a)
CSS='''
.slide[data-group] .fr:has(>.lw) .chip i{width:auto;min-width:26px;padding:0 7px;border-radius:99px;font-family:var(--f)}
.split:has(.gx[data-wine]){grid-template-columns:906px 1fr}
.split:has(.gx[data-wine]) .side code{white-space:nowrap}
.gx[data-wine] text[paint-order]{font-size:18px}
.lw{display:grid;grid-template-columns:minmax(0,1fr) 500px;gap:14px;flex:1;min-height:0}.lw .pane{flex:none;height:auto}.rc{display:flex;flex-direction:column;gap:11px;min-height:0;min-width:0}
.fold{background:#fff;border:2px solid #e3c98a;border-radius:14px;padding:0 14px 10px;flex:none}.fh{display:flex;align-items:center;gap:10px;height:44px;border-bottom:2px solid #f0e2bd;margin-bottom:8px}.fh b{font:700 21px var(--m);color:#7a5200}.fh span{margin-left:auto;font-size:18px;font-weight:700;color:var(--muted)}.fh span code{font-size:17px}
.ff{display:grid;grid-template-columns:156px 1fr auto;align-items:center;gap:8px;height:46px;border:1.5px solid #e6e9ee;border-radius:9px;padding:0 11px;margin-bottom:6px;background:#fbfcfd}.ff b{font:700 17px var(--m);color:var(--navy);white-space:nowrap}.ff span{font-size:17.5px;white-space:nowrap;color:var(--ink);overflow:hidden}.ff i{font-style:normal;font-size:14.5px;font-weight:700;border-radius:99px;padding:1px 9px;white-space:nowrap}
.ff.edit{grid-template-columns:auto 1fr auto}.ff.edit i{font-size:16px}.ff.new{border-color:#2f9e63;background:#eefaf2}.ff.new i{background:#2f9e63;color:#fff}.ff.mod,.ff.edit{border-color:#e87f1c;background:#fff6ec}.ff.mod i{background:#e87f1c;color:#fff}.ff.edit i{background:#fff;color:#b45309;border:1.5px dashed #e87f1c}.ff.gone{border-style:dashed;background:none;opacity:.75}.ff.gone b{color:#9aa5b3;text-decoration:line-through}.ff.gone i{background:#eceff3;color:#5b6878}.ff.conf{border-color:#d62828;background:#fff0f0}.ff.conf i{background:#d62828;color:#fff}
.fold.many .ff{height:36px;margin-bottom:4px}.fold.many .fh{height:38px;margin-bottom:6px}.fold.many .fa{height:36px}
.rd{background:#fff;border:2px solid #b9cbe0;border-radius:14px;padding:0 14px 10px;flex:none}.rd h4{margin:0 0 8px;font-size:20px;line-height:44px;color:var(--navy);border-bottom:2px solid #dde6f0}.rd>div{display:grid;grid-template-columns:158px 1fr;gap:12px;align-items:center;min-height:52px;font-size:18px;line-height:1.45}.rd>div+div{border-top:1px solid #eef2f7}.rd>div>code{font-size:17px;font-weight:700;color:#fff;background:var(--c);text-align:center;padding:4px 6px;white-space:nowrap}
.fa{display:flex;align-items:center;justify-content:space-between;background:var(--navy);color:#fff;border-radius:9px;height:42px;padding:0 14px}.fa code{background:none;color:#7ee3dc;padding:0;font-size:17px}.fa strong{font:700 24px var(--m);color:#ffd866}
.term.lo{font-size:16px;line-height:1.46;padding:11px 15px;border-radius:12px;white-space:pre-wrap;overflow-wrap:anywhere;flex:0 1 auto;min-height:0;max-height:none}.lo b{color:#ffb35c}
.cf.one{display:flex;align-items:center;justify-content:center}.big{font-size:32px;line-height:1.7;text-align:center;color:var(--navy)}.big small{display:block;font-size:22px;color:var(--muted);margin-top:14px}.cfn{font-size:21px;line-height:1.65;margin:16px 4px 0}.cf.two{display:flex;flex-direction:column;gap:14px}.cf.two .win{width:100%}.cf.two pre{font-size:17px}.split .cf{align-self:center;height:auto}.split .cf.two pre{font-size:18px}.split .cf .lo{font-size:15.5px}.cf.two .cfn{margin:0 4px}.pane.mini{flex:none;height:262px}.dd{display:grid;grid-template-columns:560px 1fr;gap:26px;flex:1;min-height:0}.dd table{margin:0}.dd td,.dd th{font-size:22px;padding:9px 16px}.res{margin-top:16px;background:#fff;border:2px dashed #9fb3c8;border-radius:12px;padding:12px 18px}.res>b{display:block;font-size:21px;color:var(--navy)}.res>span{font-size:20px;line-height:1.6;display:block;margin-bottom:8px}
.lcp,.ghp{position:relative;width:100%;height:100%;display:flex;flex-direction:column}.lcp h4,.ghp h4{margin:0;font-size:19px;line-height:1.7;padding:3px 16px;color:#fff;background:var(--navy);flex:none}.ghp{height:246px;flex:none;background:#fff;border:2px solid #b9a5dc;border-radius:14px;overflow:hidden}.ghp h4{background:#5b3f94}.lcp svg,.ghp svg{flex:1;min-height:0;width:100%}.ghp p{margin:auto;font-size:22px;color:var(--muted)}.pane.chk{padding:0 14px;cursor:default}.pane.chk table{margin:0}.pane.chk td,.pane.chk th{font-size:20px;padding:12px 12px}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:26px;flex:1;min-height:0}.cmp>div{display:flex;flex-direction:column;gap:10px;min-height:0}.cmp h3{margin:0;font-size:27px;color:var(--navy);text-align:center}.cmp .pane{flex:1;min-height:0}.cmp p{margin:0;font-size:23px;line-height:1.6;text-align:center}.v2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.v2 .win pre{font-size:22px;text-align:center}.mk{width:100%;padding:18px 22px;align-self:center}.ml{display:grid;grid-template-columns:270px 1fr;align-items:center;padding:9px 20px;font-size:21px;border-top:1px solid #eef1f5}.ml code{background:none;padding:0;font:700 22px var(--m)}.ml.h code{color:#d62828}.ml.a{background:#e9f7f4}.ml.b{background:#e8f2f9}.mk .cfn{font-size:23px;margin:18px 4px 0}
.login-record{align-self:center}.login-record h3{font-size:26px;color:var(--navy);margin:18px 0 10px}.login-record .term{font-size:24px}
.login{display:grid;grid-template-columns:912px 1fr;gap:26px;flex:1;min-height:0}.login-guide{display:flex;flex-direction:column;justify-content:space-between;gap:12px}.login-guide .pts{gap:20px;margin:auto 0}.login-guide code{white-space:nowrap}.login-guide .say{font-size:22px;padding:14px 18px}.login .pane img{display:block}
.lab-start{display:flex;align-items:center;gap:22px;background:#102642;color:#fff;padding:10px 24px;border-radius:12px;font-size:21px;font-weight:700;flex:none}.lab-start b{color:#ffc58a;border-right:1px solid #8fa3bf;padding-right:24px}.lab-start code{font-size:21px;color:#7ee3dc;background:none;padding:0}
.route{display:flex;flex-direction:column;gap:9px;flex:1;min-height:0}.rr{flex:1;display:grid;grid-template-columns:318px 1fr;background:#fff;border:2px solid var(--c);border-radius:14px;overflow:hidden}.rn{background:var(--c);color:#fff;display:grid;grid-template-columns:42px 1fr;column-gap:14px;align-content:center;padding:0 16px}.rn i{grid-row:span 2;align-self:center;font:700 23px/42px var(--m);width:42px;height:42px;text-align:center;border-radius:50%;background:#fff;color:var(--c)}.rn b{font-size:24px;line-height:1.45}.rn span{font-size:18px;line-height:1.45;white-space:nowrap}
.rt{display:flex;align-items:center;gap:4px;padding:0 10px;min-width:0}.rt u{text-decoration:none;color:#8a97a8;font-size:18px;font-weight:700}.rs{display:grid;grid-template-columns:28px auto;column-gap:7px;align-items:center;border:1.5px solid #dbe2ea;border-radius:10px;padding:6px 9px;background:#fbfcfd}.rs i{grid-row:span 2;font:700 17px/28px var(--m);width:28px;height:28px;text-align:center;border-radius:50%;background:var(--navy);color:#fff}.rs b{font-size:18px;line-height:1.5;white-space:nowrap}.rs b code{font-size:16.3px;background:none;padding:0;color:#0b5e5c}.rs span{font-size:16.5px;line-height:1.5;color:var(--muted);white-space:nowrap}.rs.no{border-color:#e08a8a;background:#fdf0f0}.rs.no i{background:#c92a2a}.rs.no span{color:#b42323;font-weight:700}.rs.ok{border-color:#7cc4a6;background:#eefaf4}.rs.ok i{background:#0f8f6c}.rs.ok span{color:#0a6b50;font-weight:700}
.plain .rr{grid-template-columns:270px 1fr}.plain .rn{grid-template-columns:1fr;padding:0 20px}.plain .rs b{font-size:19.5px}.plain .rs span{font-size:16px;font-weight:400;color:var(--muted)}.plain .rs span code{font-size:15.5px;background:none;padding:0;color:#4b5d73}.plain .rs.no b{color:#b42323}.plain .rs.ok b{color:#0a6b50}
.tale{margin:0;text-align:center;font-size:27px;line-height:1.6;color:var(--navy);font-weight:700;flex:none}.acts{display:grid;grid-template-columns:1fr 40px 1fr 40px 1fr;flex:1;min-height:0;align-items:stretch}.acts>u{align-self:center;text-align:center;text-decoration:none;font-size:36px;font-weight:700;color:#e87f1c}.act{display:flex;flex-direction:column;background:#fff;border:2px solid var(--line);border-radius:16px;overflow:hidden}.act h3{margin:0;padding:6px 18px;background:#e9eff7;color:var(--navy);font-size:24px;line-height:1.6}.act .pane{border:0;border-radius:0;flex:1}.act p{margin:0;padding:9px 18px;border-top:2px solid #eef1f5;font-size:22px;line-height:1.55;text-align:center}.act.bad p{background:#fdf0f0}.act.good p{background:#eefaf4}
.nano{background:#0b1220;border-radius:12px;overflow:hidden;flex:none;color:#8fa3bf;font:16px/1.6 var(--m)}.nano h4{margin:0;background:#dfe5ec;color:var(--navy);text-align:center;font:700 16px/30px var(--m)}.nano p{margin:0;padding:8px 16px 0}.nano p b{color:#ffd866;font-size:18px}.nano footer{padding:34px 16px 14px;color:#ffc58a;font:700 18px/1.5 var(--f);display:flex;align-items:center;gap:14px}.nano kbd{background:#e87f1c;color:#0b1220;font:700 17px/1.7 var(--m);padding:1px 10px;border-radius:7px}
.op{display:grid;grid-template-columns:620px 1fr;gap:34px;flex:1;min-height:0}.opr{align-self:center;font-size:26px;line-height:1.6}.opr ul{margin:0;padding-left:28px}.opr li{margin:0 0 14px}.opr li::marker{color:var(--teal)}.ops{display:grid;gap:10px;flex:none}.n7{grid-template-columns:repeat(7,1fr)}.n8{grid-template-columns:repeat(8,1fr)}.n9{grid-template-columns:repeat(9,1fr)}.ops div{background:#fff;border:2px solid var(--line);border-top:6px solid var(--teal);border-radius:12px;padding:6px 6px 8px;text-align:center;min-width:0}.ops i{display:inline-block;font:700 19px/32px var(--m);width:32px;height:32px;border-radius:50%;background:var(--navy);color:#fff}.ops b{display:block;font-size:18.5px;line-height:1.45;color:var(--navy);margin-top:3px;white-space:nowrap}.ops span{display:block;font-size:16px;line-height:1.45;color:#0b6e6c;font-weight:700;white-space:nowrap}.ops code{background:none;padding:0;font-size:16px}
.cf{display:grid;grid-template-columns:262px 1fr;gap:18px;height:100%;padding:16px 18px;align-items:start;width:100%}.win{border:2px solid #cfd8e3;border-radius:12px;overflow:hidden;background:#fff}.win h4{margin:0;background:#eef2f7;padding:5px 16px;font:700 20px/1.6 var(--m);color:var(--navy);display:flex;justify-content:space-between;gap:12px}.win h4 span{font:700 16px/2 var(--f);color:var(--muted);white-space:nowrap}.win pre{margin:0;padding:12px 16px;font:14.6px/1.62 var(--m);color:#1b2636;white-space:pre}.win mark{background:#ffe9c9;border-radius:4px;padding:1px 3px}
'''
