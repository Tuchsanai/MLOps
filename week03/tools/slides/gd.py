"""Commit-graph diagrams. panel(state) -> SVG group; used for README PNGs and inline in slides."""
import html
NAVY,TEAL,RED,AMB,INK,MUT='#12305e','#0f8f8c','#d62828','#e87f1c','#1b2636','#4b5d73'
FONT="'Leelawadee UI','Noto Sans Thai',sans-serif"; MONO="Consolas,'NotoMonoEmbed',monospace"
BC={'main':('#fff1cf','#b7791f')}
def bcol(n):
    if n=='main': return '#fff1cf','#b7791f'
    if n.startswith('origin/'): return '#ede7fb','#6d4bb3'
    return '#dff5f3',TEAL
DX,DY,X0=170,120,86
# ---- symbols shared with Week 02: solid commit, pale branch tag, orange "* current" tag, solid green new tag
CTEAL,CBLUE,CPUR,CBRN,CGOLD='#006b61','#1d5c86','#713f97','#b04f0d','#c98a00'
PALE={CTEAL:'#eaf6f3',CBLUE:'#e8f2f9',CPUR:'#f3ecf9',CBRN:'#fdf0e6',CGOLD:'#fff4cf'}
CUR,CURB='#f0892b','#d8741a'
def dot(x,y,r,t,c,new=False,fs=23):
    o=f'<circle cx="{x}" cy="{y}" r="{r*1.3:.0f}" fill="none" stroke="{CUR}" stroke-width="4" stroke-dasharray="7 6"/>' if new else ''
    return o+f'<circle cx="{x}" cy="{y}" r="{r+5}" fill="{PALE[c]}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r-3.5}" fill="none" stroke="#ffffff" stroke-opacity=".28" stroke-width="2"/><text x="{x}" y="{y+fs*.35:.1f}" text-anchor="middle" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="#fff">{html.escape(t)}</text>'
def label(x,y,name,c,cur=False,new=False,fs=19,h=36):
    """branch tag; returns (svg,width)"""
    t='* '+name if cur else name; w=fs*.6*len(t)+26
    box=f'<rect x="{x-w/2:.1f}" y="{y-h/2}" width="{w:.1f}" height="{h}" rx="9" '
    dash=lambda k:f'<rect x="{x-w/2-5:.1f}" y="{y-h/2-5}" width="{w+10:.1f}" height="{h+10}" rx="13" fill="none" stroke="{k}" stroke-width="2.2" stroke-dasharray="5 4"/>'
    if cur: b,k=dash(CURB)+box+f'fill="{CUR}" stroke="{CURB}" stroke-width="2"/>','#1b2636'
    elif new: b,k=dash(CTEAL)+box+f'fill="{CTEAL}" stroke="{CTEAL}" stroke-width="2"/>','#fff'
    else: b,k=box+f'fill="{PALE[c]}" stroke="{c}" stroke-width="2.4"/>',c
    return b+f'<text x="{x:.1f}" y="{y+fs*.35:.1f}" text-anchor="middle" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="{k}">{html.escape(t)}</text>',w
def ccol(i,lane): return CBRN if i=='X' else CPUR if i=='C' else CBLUE if lane else CTEAL
def bname(n):
    n=n.replace('origin/','')
    return CTEAL if n in('main','merged','master') else CPUR if n in('check-data','idea') else CBRN if n.startswith(('k101','exp','tune','try')) else CBLUE
def tag(x,y,t,fill,stroke,color=INK,new=False,w=None):
    w=w or 11.2*len(t)+26
    s=f'<rect x="{x-w/2:.1f}" y="{y-18}" width="{w:.1f}" height="36" rx="18" fill="{fill}" stroke="{AMB if new else stroke}" stroke-width="{4 if new else 2}"/>'
    return s+f'<text x="{x:.1f}" y="{y+6.5}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{color}">{html.escape(t)}</text>',w
def arrow(x1,y1,x2,y2,c):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="3" marker-end="url(#ah{c[1:]})"/>'
DEFS='<defs>'+''.join(f'<marker id="ah{c}" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#{c}"/></marker>' for c in ('006b61','1d5c86','713f97','b04f0d','d8741a','d62828'))+''.join(f'<marker id="{k}" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" refX="18" refY="11" orient="auto"><path d="M0 0L20 11L0 22L5 11Z" fill="{c}"/></marker>' for k,c in [('eg','#c3cad3')]+[('e'+v[1:],v) for v in (CTEAL,CBLUE,CPUR,CBRN,CUR)])+'</defs>'
def panel(st,w=680,h=430):
    """st: c=[(id,col,lane,line1,line2,parents)], b={branch:(commit,'up'|'down')}, head=branch|('@',commit)|None, new=set, ghost=set"""
    o=[];pos={};new=set(st.get('new',()));gh=set(st.get('ghost',()));oy=st.get('oy',190);x0=st.get('x0',X0);dx=st.get('dx',DX)
    for c in st['c']: pos[c[0]]=(x0+c[1]*dx,oy+c[2]*DY)
    for i,col,lane,a,b,ps in st['c']:
        x,y=pos[i]
        for p in ps:
            px,py=pos[p]; g=i in gh
            ec=ccol(p,{c[0]:c[2] for c in st['c']}[p]) if len(ps)>1 else ccol(i,lane)
            ex=x-36                                  # arrows run old -> new, left to right
            path=f'M{px+33} {py}L{ex} {y}' if py==y else f'M{px+33} {py}C{px+dx*.55:.0f} {py},{x-dx*.55:.0f} {y},{ex} {y}'
            o.append(f'<path d="{path}" fill="none" stroke="{"#c3cad3" if g else ec}" stroke-width="5" {"stroke-dasharray=\"9 8\"" if g else ""} marker-end="url(#{"eg" if g else "e"+ec[1:]})"/>')
    for i,col,lane,a,b,ps in st['c']:
        x,y=pos[i];g=i in gh;n=i in new
        if g: o.append(f'<circle cx="{x}" cy="{y}" r="27" fill="#eef1f5" stroke="#b6bfca" stroke-width="4" stroke-dasharray="7 6"/><text x="{x}" y="{y+8}" text-anchor="middle" font-family="{MONO}" font-size="23" font-weight="700" fill="#9aa5b3">{i}</text>')
        else: o.append(dot(x,y,27,i,CGOLD if len(ps)>1 else ccol(i,lane),n))
        ty=y+53
        o.append(f'<text x="{x}" y="{ty}" text-anchor="middle" font-family="{FONT}" font-size="17" fill="{"#9aa5b3" if g else MUT}">{html.escape(a)}</text>')
        if b: o.append(f'<text x="{x}" y="{ty+22}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{"#9aa5b3" if g else TEAL}">{html.escape(b)}</text>')
    stack={}
    for name,(cid,side) in st['b'].items():
        x,y=pos[cid];k=(cid,side);n=stack.get(k,0);stack[k]=n+1;cur=st.get('head')==name;s=CURB if cur else bname(name)
        base=(y-78-n*50) if side=='up' else (y+122+n*50)
        t,tw=label(x,base,name,bname(name),cur,name in new and not cur)
        if n==0: o.append(arrow(x,base+(18 if side=='up' else -18),x,y+(-31 if side=='up' else 78),s))
        else:
            q=1 if side=='up' else -1; ex,ey=x+25,y-16*q
            if side=='down': ey=y+80; ex=x+20
            if tw/2-12>=46: sx,sy=x+tw/2-12,base+18*q
            else: sx,sy=x+tw/2,base
            if side=='up': o.append(f'<path d="M{sx:.0f} {sy:.0f}C{max(sx,x+52)+8:.0f} {sy+30:.0f},{x+60} {y-45},{ex} {ey}" fill="none" stroke="{s}" stroke-width="3" marker-end="url(#ah{s[1:]})"/>')
        o.append(t)
        if st.get('head')==name:
            left = x-tw/2-100<4
            hx = x+tw/2+66 if left else x-tw/2-66
            tt,hw=tag(hx,base,'HEAD','#d62828','#8f1414','#fff',new='HEAD' in new)
            o.append(arrow(hx+(-hw/2 if left else hw/2),base,x+(tw/2+3 if left else -tw/2-3),base,RED)); o.append(tt)
    if isinstance(st.get('head'),tuple):
        x,y=pos[st['head'][1]]; tt,hw=tag(x,y-78,'HEAD','#d62828','#8f1414','#fff',new='HEAD' in new); o.append(arrow(x,y-60,x,y-31,RED)); o.append(tt)
    return ''.join(o)
def height(*sts):
    lo=max(c[2] for st in sts for c in st['c']); dn=any(v[1]=='down' for st in sts for v in st['b'].values())
    top=max(st.get('oy',190) for st in sts); dc=max([sum(1 for q in st['b'].values() if q==v) for st in sts for v in st['b'].values() if v[1]=='down'] or [0])
    return top+lo*DY+(155+50*(dc-1) if dn else 90)
def pair(cmd,before,after,note,w=1400,h=None):
    pw=(w-60)//2; h=h or height(before,after)+84+64
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{DEFS}<rect width="{w}" height="{h}" fill="#fbfaf6"/>']
    if cmd: s.append(f'<rect x="20" y="16" width="{w-40}" height="50" rx="10" fill="#112035"/><text x="44" y="49" font-family="{MONO}" font-size="24" font-weight="700" fill="#7ee3dc">$ {html.escape(cmd)}</text>')
    for k,(st,lab,col) in enumerate(((before,'ก่อน','#4b5d73'),(after,'หลัง','#c2410c'))):
        x=20+k*(pw+20)
        s.append(f'<rect x="{x}" y="80" width="{pw}" height="{h-144}" rx="14" fill="#fff" stroke="#dedad0" stroke-width="2"/><text x="{x+20}" y="112" font-family="{FONT}" font-size="22" font-weight="700" fill="{col}">{lab}</text><g transform="translate({x} 84)">{panel(st)}</g>')
    s.append(f'<text x="{w/2}" y="{h-22}" text-anchor="middle" font-family="{FONT}" font-size="24" font-weight="700" fill="{INK}">{html.escape(note)}</text></svg>')
    return ''.join(s)
A=('A',0,0,'KNN baseline','0.722',[]); B=('B',1,1,'Scale features','0.944',['A'])
def S(c,b,head,**k): return dict(c=c,b=b,head=head,**k)
up,dn='up','down'
D={}
D['lab1-05']=('git branch add-scaling',S([A],{'main':('A',up)},'main',x0=200),S([A],{'main':('A',up),'add-scaling':('A',dn)},'main',new=['add-scaling'],x0=200),'มี branch ใหม่ชี้ commit เดิม · HEAD ยังอยู่ที่ main')
D['lab1-06']=('git switch add-scaling',S([A],{'main':('A',up),'add-scaling':('A',dn)},'main',x0=200),S([A],{'main':('A',up),'add-scaling':('A',dn)},'add-scaling',new=['HEAD'],x0=200),'HEAD ย้ายไปที่ add-scaling · commit ยังเหมือนเดิม')
D['lab1-07']=('git commit -m "Scale features before KNN"',S([A],{'main':('A',up),'add-scaling':('A',dn)},'add-scaling',x0=200),S([A,B],{'main':('A',up),'add-scaling':('B',dn)},'add-scaling',new=['B','add-scaling'],dx=250,x0=200),'ป้ายที่ HEAD ชี้อยู่เลื่อนตาม commit ใหม่ · main ไม่ขยับ')
D['lab1-08']=('git checkout main',S([A,B],{'main':('A',up),'add-scaling':('B',dn)},'add-scaling',dx=250,x0=200),S([A,B],{'main':('A',up),'add-scaling':('B',dn)},'main',new=['HEAD'],dx=250,x0=200),'HEAD กลับมาที่ main · train.py กลับเป็นรุ่นที่ได้ 0.722')
X=('X',1,-0,'Try k=101','0.667',['A'])
def two(extra=None,**k):
    c=[A,('B',1,1,'Scale features','0.944',['A'])]
    return c
b2=[A,B]; X=('X',2.1,0,'Try k=101','0.667',['A'])
m={'main':('A',up),'add-scaling':('B',dn)}
D['lab2-02']=('git branch -d idea',S(b2,{**m,'idea':('A',up)},'main',dx=250,x0=200,oy=240),S(b2,m,'main',dx=250,x0=200,oy=240),'ลบแค่ป้าย idea · commit A ยังอยู่ เพราะ main ยังชี้ถึง')
D['lab2-04']=('git commit -m "Try k=101"',S(b2,{**m,'experiment':('A',up)},'experiment',dx=170,x0=170,oy=240),S(b2+[X],{**m,'experiment':('X',up)},'experiment',new=['X','experiment'],dx=170,x0=170,oy=240),'commit X อยู่บน experiment เท่านั้น · main ยังได้ 0.722')
D['lab2-05']=('git branch -m k101',S(b2+[X],{**m,'experiment':('X',up)},'experiment',dx=200),S(b2+[X],{**m,'k101':('X',up)},'k101',new=['k101'],dx=200),'เปลี่ยนแค่ชื่อป้าย · commit X ยังเป็นตัวเดิม')
D['lab2-07']=('git switch main  →  git branch -m k101 k101-bad',S(b2+[X],{**m,'k101':('X',up)},'k101',dx=200),S(b2+[X],{**m,'k101-bad':('X',up)},'main',new=['k101-bad','HEAD'],dx=200),'HEAD ย้ายออกมาที่ main ก่อน แล้วเปลี่ยนชื่อ branch อื่นได้')
D['lab2-09']=('git branch -D k101-bad',S(b2+[X],{**m,'k101-bad':('X',up)},'main',dx=200),S(b2+[X],m,'main',ghost=['X'],dx=200),'ไม่มีป้ายใดชี้ถึง X แล้ว · git log --all จึงไม่แสดง X')
Bl=('B',1,0,'Scale features','0.944',['A'])
D['lab3-02']=('git merge add-scaling',S([A,Bl],{'main':('A',up),'add-scaling':('B',dn)},'main',dx=300),S([A,Bl],{'main':('B',up),'add-scaling':('B',dn)},'main',new=['main'],dx=300),'Fast-forward · main เลื่อนไปที่ B โดยไม่สร้าง commit ใหม่')
A0=('A',0,0,'baseline','',[]);B0=('B',1,0,'Scale','0.944',['A']);R=('D',2,0,'README','',['B']);C=('C',2,1,'check_data','',['B']);M=('M',3,0,'Merge','',['D','C'])
D['lab3-05']=('git commit -m "Record result in README"',S([A0,B0,C],{'main':('B',up),'check-data':('C',dn)},'main',dx=165),S([A0,B0,C,R],{'main':('D',up),'check-data':('C',dn)},'main',new=['D','main'],dx=165),'สอง branch มี commit ของตัวเอง · เส้นประวัติแยกออกจากกัน')
D['lab3-06']=('git merge --no-edit check-data',S([A0,B0,C,R],{'main':('D',up),'check-data':('C',dn)},'main',dx=165),S([A0,B0,C,R,M],{'main':('M',up),'check-data':('C',dn)},'main',new=['M','main'],dx=165),'Git สร้าง merge commit M ที่มี parent สองตัว คือ D และ C')
P=('M',0,0,'main จาก LAB 3','0.944',[]);E=('E',1,1,'Set k to 15','0.981',['M']);F=('F',1,0,'Set k to 75','0.870',['M']);G=('G',2,0,'Merge','0.981',['F','E'])
D['lab4-02']=('git commit -m "Set k to 75"',S([P,E],{'main':('M',up),'min-k15':('E',dn)},'main',dx=230),S([P,E,F],{'main':('F',up),'min-k15':('E',dn)},'main',new=['F','main'],dx=230),'สอง branch แก้บรรทัดเดียวกันใน params.json')
D['lab4-06']=('git commit -m "Merge min-k15, keep k=15"',S([P,E,F],{'main':('F',up),'min-k15':('E',dn)},'main',dx=230),S([P,E,F,G],{'main':('G',up),'min-k15':('E',dn)},'main',new=['G','main'],dx=230),'แก้ conflict เสร็จ · main ได้ 0.981')
G0=('G',0,0,'main จาก LAB 4','0.981',[]);H=('H',1,0,'confusion matrix','',['G']);P2=('P',2,0,'Merge PR #1','',['G','H'])
H1=('H',1,1,'confusion matrix','',['G']);P3=('P',2,0,'Merge pull request','',['G','H'])
D['lab5-04']=('git push -u origin add-report',S([G0,H1],{'main':('G',up),'origin/main':('G',up),'add-report':('H',dn)},'add-report',oy=200,dx=250,x0=200),S([G0,H1],{'main':('G',up),'origin/main':('G',up),'add-report':('H',dn),'origin/add-report':('H',dn)},'add-report',new=['origin/add-report'],oy=200,dx=250,x0=200),'GitHub มี branch add-report แล้ว · main ยังไม่เปลี่ยน')
D['lab5-07']=('git pull',S([G0,H1],{'main':('G',up),'origin/main':('G',up),'add-report':('H',dn),'origin/add-report':('H',dn)},'main',oy=200,dx=220,x0=130),S([G0,H1,P3],{'main':('P',up),'origin/main':('P',up),'add-report':('H',dn),'origin/add-report':('H',dn)},'main',new=['P','main','origin/main'],oy=200,dx=220,x0=130),'main ในเครื่องได้ merge commit ที่กดรวมไว้บน GitHub')
def render_pngs():
    import os,subprocess,sys
    os.makedirs('dia',exist_ok=True)
    CH=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    from concurrent.futures import ThreadPoolExecutor
    def one(kv):
        k,v=kv
        if len(sys.argv)>1 and k not in sys.argv[1:]: return
        open(f'dia/{k}.html','w',encoding='utf-8').write('<body style="margin:0">'+pair(*v)+'</body>')
        p=os.path.abspath(f'dia/{k}')
        subprocess.run([CH,'--headless=new',f'--user-data-dir={p}-prof','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size=1400,{height(v[1],v[2])+148}',f'--screenshot={p}.png',f'file:///{p}.html'],capture_output=True)
    list(ThreadPoolExecutor(6).map(one,D.items()))
    from PIL import Image
    import shutil,glob
    [shutil.rmtree(x,ignore_errors=True) for x in glob.glob('dia/*-prof')]
    fs=[f'dia/{k}.png' for k in D]; W=Image.new('RGB',(1400,((len(fs)+1)//2)*340),'white')
    for i,f in enumerate(fs):
        im=Image.open(f).convert('RGB'); W.paste(im.resize((700,im.height//2)),((i%2)*700,(i//2)*340))
    W.save('dia/sheet.png'); print(len(fs),W.size)
