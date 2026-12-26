import re
"""Week 03 slide engine. content.py calls the layout functions; build() writes one self-contained HTML file."""
import html,json,re,base64,os,io,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import gd,story
E_=html.escape; SL=[]; IMG={}; _grp=['']; _tp=[None]; TOPIC={}
A=re.compile(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[=>]')
def clean(raw):
    t=re.sub(r'\r+\n','\n',A.sub('',raw)); return [([p for p in l.split('\r') if p] or [''])[-1].rstrip() for l in t.split('\n')]
def group(name): _grp[0]=name; _tp[0]=None
def mark(key): TOPIC[key]=len(SL)+1      # the command map points at the next slide
def topic(key,no,name):
    """following slides belong to topic `no`; key is used by the command map"""
    _tp[0]=(no,name); TOPIC[key]=len(SL)+1
def img(name,alt='',cls=''):
    """picture from img/<name>.png or .jpg; embedded once"""
    if name not in IMG:
        from PIL import Image
        p=next(os.path.join(HERE,'img',name+x) for x in ('.png','.jpg') if os.path.exists(os.path.join(HERE,'img',name+x)))
        im=Image.open(p).convert('RGB'); im.thumbnail((1600,1600)); b=io.BytesIO(); im.save(b,'JPEG',quality=88,optimize=True)
        IMG[name]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    return f'<img class="{cls}" data-img="{name}" alt="{E_(alt)}">'
def rich(t):
    t=re.sub(r'(LAB \d) ขั้น (\d)','\\1\u00a0ขั้น\u00a0\\2',t)
    """`code` and **bold** in Thai text"""
    t=E_(t); t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t); return re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',t)
def cmdbar(cmd):
    if not cmd: return ''
    ls=cmd if isinstance(cmd,list) else [cmd]; nc=ls[0].startswith('!'); ls=[c.lstrip('!') for c in ls]
    return f'<div class="cmd{" many" if len(ls)>3 else ""}"><pre>'+'\n'.join('<i>$</i> '+E_(c) for c in ls)+'</pre>'+('<span class="ex">ตัวอย่าง ไม่ต้องรัน</span>' if nc else f'<button class="copy" data-copy="{E_(chr(10).join(ls))}">คัดลอก</button>')+'</div>'
def _add(title,lab,body,say,q,a,cls='',plain=False):
    n=len(SL)+1
    hd='' if plain else f'<header><div class="top"><div class="kl"><span class="kick">{E_(_grp[0])}</span>'+(f'<span class="tp"><b>หัวข้อ {_tp[0][0]}</b>{rich(_tp[0][1])}</span>' if _tp[0] else '')+'</div>'+(f'<span class="lab">ใช้ใน {E_(lab)}</span>' if lab else '')+f'</div><h2>{rich(title)}</h2></header>'
    if _tp[0]: title=f'{_tp[0][0]} {title}'
    SL.append(f'<section class="slide {cls}" data-title="{E_(title.replace("`","").replace("**",""))}" data-group="{E_(_grp[0])}" data-q="{E_(q)}" data-a="{E_(a)}">{hd}<div class="stage">{body}</div>'+(f'<p class="say">{rich(say)}</p>' if say else '')+'</section>'); return n
def _w(*sts):
    return min(680,max(430,max(st.get('x0',gd.X0)+max(c[1] for c in st['c'])*st.get('dx',gd.DX)+140 for st in sts)))
def step(title,lab,cmd,before,after,say,q='',a=''):
    """before/after commit graph for one command. before/after = gd state dicts"""
    h=gd.height(before,after)+10; w=_w(before,after)
    def p(st,l,c): return f'<div class="pane"><b class="{c}">{l}</b><svg viewBox="0 0 {w:.0f} {h}" xmlns="http://www.w3.org/2000/svg">{gd.panel(st)}</svg></div>'
    return _add(title,lab,cmdbar(cmd)+f'<div class="pair">{p(before,"ก่อน","bf")}{p(after,"หลัง","af")}</div>',say,q,a)
def graph(title,lab,state,side,say,cmd=None,q='',a=''):
    """one commit graph (left) + bullet list or raw html (right)"""
    h=gd.height(state)+10; w=_w(state)
    return _add(title,lab,cmdbar(cmd)+f'<div class="split"><div class="pane"><svg viewBox="0 0 {w:.0f} {h}" xmlns="http://www.w3.org/2000/svg">{gd.panel(state)}</svg></div><div class="side">{_side(side)}</div></div>',say,q,a)
def _side(x): return x if isinstance(x,str) else '<ul>'+''.join(f'<li>{rich(t)}</li>' for t in x)+'</ul>'
def real(lab,n,pick=None):
    """real recorded terminal text: lab='lab1', n=step number, pick=list of command indexes (None=all)"""
    rec=json.load(open(os.path.join(HERE,'rec',lab+'.rec.json'),encoding='utf-8')); st=next(s for s in rec if s['n']==n); o=[]
    for i,c in enumerate(st['cmds']):
        if pick is not None and i not in pick: continue
        ls=clean(c['raw']); k=len(c['cmd'].split('\n'))
        o.append('<i>$</i> <em>'+E_(c['cmd'].split('\n')[0])+'</em>'+(' …' if k>1 else ''))
        b='\n'.join(ls[k:-1])
        if b:
            b=E_(b); b=re.sub(r'^((?:error|CONFLICT|json\.decoder).*)$',r'<s>\1</s>',b,flags=re.M); b=re.sub(r'(Accuracy: )([\d.]+)',r'\1<u>\2</u>',b); b=re.sub(r'(HEAD -&gt; )?([\w/-]*)(?=\))',lambda m:m.group(0),b); o.append(b)
    t='\n'.join(o); return f'<pre class="term{" sm" if t.count(chr(10))>15 else ""}">{t}</pre>'
def term(title,lab,terminal,side,say,q='',a=''):
    """real terminal (left, from real()) + explanation (right)"""
    return _add(title,lab,f'<div class="split t"><div>{terminal}</div><div class="side">{_side(side)}</div></div>',say,q,a)
def pic(title,lab,name,alt,side,say,q='',a=''):
    """picture (left) + 2-3 short bullets (right); side=None -> picture only"""
    if side is None: return _add(title,lab,f'<div class="full">{img(name,alt)}</div>',say,q,a)
    return _add(title,lab,f'<div class="split p"><div class="pane">{img(name,alt)}</div><div class="side">{_side(side)}</div></div>',say,q,a)
def table(title,lab,heads,rows,say,q='',a=''):
    b='<table><tr>'+''.join(f'<th>{rich(h)}</th>' for h in heads)+'</tr>'+''.join('<tr>'+''.join(('<td class="nw">' if re.match(r'LAB \d',c) else '<td>')+rich(c)+'</td>' for c in r)+'</tr>' for r in rows)+'</table>'
    return _add(title,lab,b,say,q,a)
def _cut(t,keep):
    """keep the command line and the output lines containing one of `keep`; mark that lines were removed"""
    c,*o=t.split('\n'); return '\n'.join([c,'<i>⋮ ตัดบางบรรทัดออก</i>']+[l for l in o if any(k in l for k in keep)])
def _one(x,cls=''):
    t=re.sub(r'^<pre[^>]*>|</pre>$','',real(*x[:3]))
    if len(x)>3: t=_cut(t,x[3]) if not isinstance(x[3],int) else '\n'.join(t.split('\n')[:x[3]]+['<i>⋮ ตัดบางบรรทัดออก</i>'])
    t=re.sub(r'^(\* [\w-]+)$',r'<b>\1</b>',t,flags=re.M)                       # current branch
    t=re.sub(r'^(commit )([0-9a-f]{40})',r'<u>\1\2</u>',t,flags=re.M)            # git colours the hash line
    if cls=='log': t=re.sub(r'^(\| \* .*)$',r'<mark>\1</mark>',t,flags=re.M)      # the commit only --all shows
    return re.sub(r'(HEAD -&gt; )([\w-]+)',r'<b>\1\2</b>',t)
def frames(title,lab,items,q='',a=''):
    """one slide, several frames; right arrow adds the next frame. item=(chip,command or None,svg,caption)"""
    o=''
    for k,(chip,cmd,svg,cap) in enumerate(items):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{i+1}</i>{rich(x[0])}</button>' for i,x in enumerate(items))
        o+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div>'+(f'<div class="cmd"><pre><i>$</i> {E_(cmd)}</pre></div>' if cmd else '')+f'<div class="pane">{svg}</div>'+(cap if cap.startswith('<') else f'<p class="say">{rich(cap)}</p>')+'</div>'
    return _add(title,lab,o,'',q,a)
def demo(title,lab,items,q='',a='',tint=None):
    """stepped slide: real terminal (left) + drawing (right). item=(chip,command,what it does,srcs,svg,caption)"""
    o=''
    for k,(chip,c,d,src,svg,cap) in enumerate(items):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{i+1}</i>{rich(x[0])}</button>' for i,x in enumerate(items))
        t='' if isinstance(src,str) else '\n'.join(_one(x) for x in src)
        for h,c_ in (tint or {}).items(): t=re.sub(r'(?<![0-9a-f])'+h+r'(?=[ 0-9a-f])',f'<span style="color:{c_};font-weight:700">{h}</span>',t)
        o+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div><div class="hd"><strong>{E_(c)}</strong><span>{rich(d)}</span></div><div class="dm{" lgm" if isinstance(src,str) else ""}">{src if isinstance(src,str) else f'<pre class="term{" xs" if max(map(len,t.split(chr(10))))>110 and c=="git log" else ""}">{t}</pre>'}<div class="pane">{svg}</div></div><p class="say">{rich(cap)}</p></div>'
    return _add(title,lab,o,'',q,a)
def free(title,lab,body,say,q='',a=''): return _add(title,lab,body,say,q,a)
def divider(kicker,title,sub,name=None,q='',a=''):
    return _add(title,'',f'<div class="dv"><div><span>{E_(kicker)}</span><h1>{rich(title)}</h1><p>{rich(sub)}</p></div>'+(img(name,title) if name else '')+'</div>','',q,a,'dark',True)
# one page in front of every LAB: number, name, colour (same as the command map), question, what comes next, picture, (teacher question, answer)
LABS=[
 (1,'สร้างและสลับ branch','#006b61','จะทดลองโมเดลใหม่อย่างไร โดยไม่ให้งานของก้องพัง','ใช้ทฤษฎีจากหน้า 2–7 แล้วลงมือทำ 8 ขั้น','head',('ก่อนเริ่ม LAB 1 ต้องรู้อะไรมาก่อน','commit คือ checkpoint, branch คือชื่อที่ชี้ commit และ HEAD บอกว่าเราอยู่ที่ไหน จากหน้า 2–7')),
 (2,'เปลี่ยนชื่อและลบ branch','#b04f0d','ทดลองแล้วไม่ดีขึ้น จะลบ branch อย่างไรให้ปลอดภัย','ทฤษฎีก่อน แล้วลงมือทำ 9 ขั้น','sitting',('จบ LAB 1 แล้วเรามีอะไรอยู่','อยู่ที่ `main` ได้ 0.722 และมี `add-scaling` ที่ได้ 0.944 รอไว้รวมใน LAB 3')),
 (3,'รวมงานด้วย git merge','#1d5c86','การทดลองได้ผลดี จะรวมเข้า main อย่างไร','ทฤษฎีก่อน แล้วลงมือทำ 7 ขั้น','mergecommit',('จบ LAB 2 แล้วเหลือ branch อะไร','เหลือ `main` กับ `add-scaling` ส่วนงานที่ลองค่า k แล้วแย่ลงถูกลบไปแล้ว')),
 (4,'แก้ conflict','#c92a2a','สองคนแก้บรรทัดเดียวกันเป็นคนละค่า จะใช้ค่าไหน','ทฤษฎีก่อน แล้วลงมือทำ 7 ขั้น','lab4-conflict',('จบ LAB 3 แล้ว `main` ได้เท่าไร','ได้ 0.944 ที่ k=5 มีครบ 6 ไฟล์ และเหลือ branch เดียว')),
 (5,'Pull Request บน GitHub','#713f97','จะให้เพื่อนตรวจงาน ก่อนรวมเข้า main ได้อย่างไร','ทฤษฎีก่อน แล้วลงมือทำ 9 ขั้น','lab5',('จบ LAB 4 แล้ว `main` ได้เท่าไร','ได้ 0.981 ที่ k=15 แต่งานทั้งหมดยังอยู่แค่ในเครื่องเรา')),
]
def lab_page(n):
    """divider: which LAB starts here, and where it is among the five LABs (click a stop to jump)"""
    mark(f'L{n}'); _,name,col,ask,todo,pic_,(q,a)=LABS[n-1]
    way=''.join(f'<button data-go="L{k}" class="{"cur" if k==n else "past" if k<n else ""}"><i>{"✓" if k<n else k}</i><span>{rich(nm)}</span></button>' for k,nm,*_ in LABS)
    return _add(f'เริ่ม LAB {n} · {name}','',f'<div class="lbk"><div class="lbt"><strong>LAB {n}</strong><h1>{rich(name)}</h1><p>{rich(ask)}</p><em>{rich(todo)}</em></div><div class="lbp">{img(pic_,name)}</div></div><div class="way">{way}</div>','',q,a,f'dark lb{n}',True)
def cover(kicker,title,sub,name,who,where,q='',a=''):
    """full-bleed cover in the Week 02 layout"""
    return _add(title.replace('\n',' '),'',f'{img(name,"",cls="bg")}<div class="scrim"></div><div class="cv"><span class="ck">{E_(kicker)}</span><h1>{E_(title).replace(chr(10),"<br>")}</h1><p>{E_(sub).replace(chr(10),"<br>")}</p><div class="who"><b>{E_(who)}</b><span>{E_(where).replace(chr(10),"<br>")}</span></div></div>','',q,a,'dark cov',True)
def quiz(title,lab,qsvg,qtext,asvg,atext,say,qa=('','')):
    """question first, answer on the next arrow press"""
    o=''
    for k,(chip,svg,tx,cap) in enumerate((('โจทย์',qsvg,qtext,'คิดก่อน แล้วกดลูกศรขวาเพื่อดูเฉลย'),('เฉลย',asvg,atext,say))):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{i+1}</i>{x}</button>' for i,x in enumerate(('โจทย์','เฉลย')))
        o+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div><div class="split" style="flex:1">'+f'<div class="pane">{svg}</div><div class="side">{_side(tx)}</div></div><p class="say">{rich(cap)}</p></div>'
    return _add(title,lab,o,'',*qa)
def cmdmap(title,cols,say,q='',a=''):
    """clickable list of every command, two columns; cols=[[(heading,lab,colour,[(topic key,command,meaning)])]]. Page numbers are filled in by build()"""
    o=''.join('<div class="mc">'+''.join(f'<h3 style="--c:{c}">{E_(h)}<span>{l}</span></h3>'+''.join(f'<button data-go="{k}" style="--c:{c}"><code>{E_(m)}</code><span>{rich(t)}</span><em>หน้า @{k}@</em></button>' for k,m,t in r) for h,l,c,r in col)+'</div>' for col in cols)
    return _add(title,'',f'<div class="cm">{o}</div>',say,q,a)
CSS='''
:root{--navy:#12305e;--teal:#0f8f8c;--ink:#1b2636;--muted:#4b5d73;--line:#dedad0;--f:'NotoSansThaiEmbed','Leelawadee UI',sans-serif;--m:'NotoMonoEmbed',Consolas,'NotoSansThaiEmbed',monospace}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:#0b1322;overflow:hidden;font-family:var(--f);color:var(--ink)}
#deck{position:absolute;left:50%;top:50%;width:1600px;height:900px;transform-origin:0 0}
.slide{position:absolute;inset:0;background:#fbfaf6;display:none;padding:26px 72px 0}.slide.on{display:block}
header{height:112px;border-bottom:2px solid var(--line)}.top{display:flex;justify-content:space-between;font-size:20px;font-weight:700;color:var(--teal);line-height:1.5}
.lab{background:#fff4e5;color:#b45309;border:1.5px solid #f3c78a;border-radius:99px;padding:1px 18px}h2{margin:2px 0 0;font-size:38px;line-height:1.55;color:var(--navy);white-space:nowrap}
code{font-family:var(--m);font-size:.88em;background:#e3f5f4;color:#0b5e5c;border-radius:6px;padding:1px 8px}
.stage{position:absolute;left:72px;top:156px;width:1456px;height:590px;display:flex;flex-direction:column;gap:14px;justify-content:center}
.say{position:absolute;left:72px;bottom:58px;width:1456px;margin:0;padding:12px 24px;background:#fff;border-left:7px solid var(--teal);border-radius:8px;font-size:25px;line-height:1.6;box-shadow:0 1px 4px #0001}
.cmd{display:flex;align-items:center;background:#112035;border-radius:12px;padding:10px 20px;flex:none}.cmd pre{margin:0;flex:1;font:700 25px/1.5 var(--m);color:#7ee3dc}.cmd i,.term i{color:#8fa3bf;font-style:normal}
.copy{font:700 17px var(--f);background:#1d3557;color:#fff;border:1px solid #48648c;border-radius:8px;padding:7px 14px;cursor:pointer}
.slide .cmd.many pre{font-size:20px;line-height:1.32}.slide .term.sm{font-size:18px;line-height:1.42;padding:16px 24px}
.ex{color:#ffd866;font-size:19px;font-weight:700}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;flex:1;min-height:0}.pane{position:relative;background:#fff;border:2px solid var(--line);border-radius:14px;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden;cursor:zoom-in}
.pane svg{width:100%;height:100%}.pane>b{position:absolute;left:20px;top:8px;font-size:25px;z-index:1}.bf{color:var(--muted)}.af{color:#c2410c}
.pane img{width:100%;height:100%;object-fit:contain}.full{flex:1;min-height:0;display:flex;justify-content:center}.full img{height:100%;max-width:100%;object-fit:contain;border-radius:14px;cursor:zoom-in}
.split{display:grid;grid-template-columns:1.35fr 1fr;gap:32px;flex:1;min-height:0;align-items:stretch}.split.t{align-items:center}.split.p{grid-template-columns:1.5fr 1fr}
.side{font-size:27px;line-height:1.65;align-self:center}.side ul{margin:0;padding-left:30px}.side li{margin:0 0 18px}.side li::marker{color:var(--teal)}
.term{margin:0;background:#102642;color:#e8edf4;border-radius:14px;padding:22px 26px;font:20px/1.5 var(--m);max-height:590px;overflow:hidden;white-space:pre-wrap}.term em{font-style:normal;color:#7ee3dc;font-weight:700}.term s{text-decoration:none;color:#ff8b82;font-weight:700}.term u{text-decoration:none;color:#ffd866;font-weight:700}
.ch{display:flex;align-items:center;gap:12px}.ch i{font:700 19px/32px var(--m);width:32px;height:32px;border-radius:50%;background:var(--navy);color:#fff;text-align:center;flex:none}.ch strong{font:700 25px/1.5 var(--m);color:#0b5e5c;white-space:nowrap}.ch span{margin-left:auto;font-size:17px;font-weight:700;color:#b45309;background:#fff4e5;border:1.5px solid #f3c78a;border-radius:99px;padding:0 13px;white-space:nowrap}
.card p{margin:2px 0 8px;font-size:22px;line-height:1.55;white-space:nowrap}.tw{flex:1;display:flex;gap:14px;min-height:0}.card .term{flex:1;font-size:20px;line-height:1.42;padding:11px 18px;border-radius:10px;min-height:0;white-space:pre}.term b{color:#ffb35c}.term mark{background:#ffd866;color:#0b1220;border-radius:4px;font-weight:700}
.ch strong.th{font-family:var(--f);color:var(--navy);font-size:23px}.ba{flex:1;display:flex;gap:14px;min-height:0;margin-top:8px}.ba div{flex:1;position:relative;background:#fbfaf6;border-radius:10px;min-width:0}.ba svg{width:100%;height:100%}.ba b{position:absolute;left:16px;top:6px;font-size:21px}.ba em{align-self:center;font:700 40px var(--f);color:var(--teal)}

table{border-collapse:separate;border-spacing:0;width:100%;font-size:25px;line-height:1.6;background:#fff;border:2px solid var(--line);border-radius:14px;overflow:hidden}th{background:var(--navy);color:#fff;text-align:left;padding:12px 22px}td{padding:12px 20px;border-top:1.5px solid var(--line)}td code,td.nw,th{white-space:nowrap}
.dark{background:linear-gradient(120deg,#0b1c38,#12305e);color:#fff}.dark .stage{top:0;height:860px}.dv{display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:center}.dv span{display:inline-block;color:#99f6e4;border:2px solid #5eead4;border-radius:99px;padding:3px 20px;font-size:22px;font-weight:700}.dv h1{font-size:54px;line-height:1.5;margin:18px 0}.dv p{font-size:27px;line-height:1.65;color:#dbe7ff;margin:0}.dv img{width:100%;border-radius:20px}.dark code{background:#ffffff22;color:#7ee3dc}
#bar{position:fixed;left:0;bottom:0;height:4px;background:#e87f1c;z-index:5}#hud{position:fixed;right:16px;bottom:12px;display:flex;gap:6px;z-index:6;opacity:.85}#hud button{font:700 15px var(--f);background:#1d3557;color:#fff;border:0;border-radius:7px;padding:6px 12px;cursor:pointer}
#ov{position:fixed;inset:0;background:#0b1322f5;color:#fff;overflow:auto;padding:26px 50px;display:none;z-index:9}#ov.on{display:block}#ov h4{color:#5fe3dc;margin:18px 0 8px;font-size:19px}#ov button{font:16px/1.5 var(--f);color:#fff;background:#1a2b48;border:1px solid #33486c;border-radius:8px;margin:4px;padding:6px 14px;cursor:pointer;text-align:left}
#lb{position:fixed;inset:0;background:#050a14ee;display:none;align-items:center;justify-content:center;z-index:10;cursor:zoom-out}#lb.on{display:flex}#lb>*{width:92vw;height:90vh;object-fit:contain;background:#fff;border-radius:12px}
#nt{position:fixed;right:0;top:0;bottom:0;width:400px;background:#fff;padding:24px;display:none;z-index:7;font-size:18px;line-height:1.7;overflow:auto;box-shadow:-4px 0 20px #0004}#nt.on{display:block}#nt h3{color:var(--teal);margin:12px 0 2px;font-size:18px}
@media print{@page{size:1600px 900px;margin:0}html,body{overflow:visible;height:auto}#deck{position:static;transform:none!important}.slide{display:block!important;position:relative;height:900px;break-after:page}#hud,#bar{display:none}}
.lb1{background:linear-gradient(115deg,#006b61 0%,#006b61 38%,#0b1c38 100%);--lc:#006b61}.lb2{background:linear-gradient(115deg,#b04f0d 0%,#b04f0d 38%,#0b1c38 100%);--lc:#b04f0d}.lb3{background:linear-gradient(115deg,#1d5c86 0%,#1d5c86 38%,#0b1c38 100%);--lc:#1d5c86}.lb4{background:linear-gradient(115deg,#c92a2a 0%,#c92a2a 38%,#0b1c38 100%);--lc:#c92a2a}.lb5{background:linear-gradient(115deg,#713f97 0%,#713f97 38%,#0b1c38 100%);--lc:#713f97}
.dcs{display:grid;grid-template-columns:1fr 1fr;gap:28px}.dc{background:#fff;border:3px solid var(--k);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}.dc.ok{--k:#0f8f6c;--t:#e9f7f1}.dc.no{--k:#c92a2a;--t:#fdeeee}.dc h3{margin:0;background:var(--k);color:#fff;font-size:27px;line-height:1.6;padding:7px 22px;display:flex;align-items:center;gap:20px}.dc h3 code{background:#fff;color:var(--k);font-size:27px;font-weight:700;padding:0 14px}.dc .pane{border:0;border-radius:0;height:292px;flex:none}.dc>div:not(.pane){display:grid;grid-template-columns:176px 1fr;align-items:center;min-height:62px;padding:0 22px;border-top:2px solid #eef1f5;font-size:23px;line-height:1.5}.dc>div:not(.pane)>b{color:var(--muted);font-size:21px}.dc .key{background:var(--t)}.dc .key span>b{color:var(--k)}
.dc.fw{--k:#1d5c86;--t:#eaf2f8}.dc.mg{--k:#946200;--t:#fdf5e2}.dcs.four .pane{height:308px}.dcs.four .dc>div:not(.pane){min-height:55px;grid-template-columns:140px 1fr;font-size:22px}.dcs.four .dc>div:not(.pane)>b{font-size:20px}.dcs.four .dc h3{padding:4px 22px}
.lbk{display:grid;grid-template-columns:760px 1fr;gap:56px;align-items:center;height:560px;flex:none}.lbt strong{display:inline-block;background:#fff;color:var(--lc);font-size:76px;line-height:1.3;padding:0 34px;border-radius:20px}.lbt h1{font-size:58px;line-height:1.5;margin:22px 0 10px;color:#fff;white-space:nowrap}.lbt p{font-size:31px;line-height:1.6;margin:0 0 22px;color:#fff}.lbt em{font-style:normal;display:inline-block;font-size:24px;line-height:1.6;color:#fff;background:#0003;border:1.5px solid #ffffff80;border-radius:99px;padding:4px 24px}.lbp img{display:block;width:100%;border-radius:24px;box-shadow:0 14px 40px #0006}
.way{position:relative;display:grid;grid-template-columns:repeat(5,1fr);flex:none;margin-top:26px}.way:before{content:"";position:absolute;left:10%;right:10%;top:33px;height:5px;background:#ffffff59}.way button{position:relative;background:none;border:0;color:#ffffffc9;font:400 21px/1.5 var(--f);cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:8px;padding:0}.way i{font:700 26px/52px var(--m);width:52px;height:52px;margin:9px 0;border-radius:50%;background:#0b1c38;border:3px solid #ffffffb0;box-sizing:content-box;margin:5px 0}.way .past i{background:#dbe7ff;color:#12305e}.way .cur{color:#fff;font-weight:700;font-size:24px}.way .cur i{background:#fff;color:var(--lc);width:62px;height:62px;line-height:62px;font-size:34px;margin:0;border-color:#ffd866}
.cov .stage{inset:0;width:auto;height:auto;display:block}.cov .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.scrim{position:absolute;inset:0;background:linear-gradient(90deg,#030822 0%,#030822cc 42%,#03082200 62%)}.cv{position:absolute;left:88px;top:140px;width:760px}.ck{display:inline-block;font-size:20px;font-weight:700;color:#8ff5e2;background:#0b3b4a;border:1.5px solid #2f8f8a;border-radius:99px;padding:6px 18px}.cv h1{font-size:68px;line-height:1.38;margin:26px 0 30px;color:#fff}.cv p{font-size:34px;line-height:1.6;color:#8ff5e2;margin:0 0 38px}.who{border-left:5px solid #5fe3cf;padding-left:22px}.who b{display:block;font-size:33px;line-height:1.5}.who span{font-size:24px;line-height:1.62;color:#dbe7ff;white-space:nowrap}
.kl{display:flex;align-items:center;gap:14px}.tp{font-size:19px;color:var(--navy);background:#e6edf7;border-radius:99px;padding:0 16px 0 0;font-weight:700;white-space:nowrap}.tp b{display:inline-block;background:var(--navy);color:#fff;border-radius:99px;padding:0 14px;margin-right:10px}.tp code{background:none;padding:0;color:inherit}
.cm{display:grid;grid-template-columns:1fr 1fr;gap:26px;flex:1;min-height:0}.mc{display:flex;flex-direction:column;gap:5px;min-width:0}.mc h3{margin:0;font-size:21px;line-height:1.5;color:var(--c);display:flex;align-items:center;gap:12px;height:38px;border-bottom:3px solid var(--c)}.mc h3:not(:first-child){margin-top:6px}.mc h3 span{font-size:16px;color:#b45309;background:#fff4e5;border:1.5px solid #f3c78a;border-radius:99px;padding:0 12px}.mc button{font-family:var(--f);text-align:left;background:#fff;border:1.5px solid var(--line);border-left:6px solid var(--c);border-radius:8px;height:43px;padding:0 10px 0 12px;cursor:pointer;display:grid;grid-template-columns:262px 1fr auto;align-items:center;gap:8px}.mc button:hover{background:#eef8f7}.mc code{background:none;padding:0;font-size:17px;font-weight:700;color:var(--c);white-space:nowrap}.mc button span{font-size:19.5px;line-height:1.4;color:var(--ink);white-space:nowrap}.mc button span code{font-size:17px}.mc em{font-style:normal;font-size:15px;color:#7b8798;white-space:nowrap}
.by{display:grid;grid-template-columns:830px 1fr;gap:36px;flex:1;min-height:0}.by .pts{gap:26px}.by .pts b{font-size:28px}.by .pts span{font-size:24px}.why table{margin:0;height:263px}.why td,.why th{font-size:22px;padding:6px 16px}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{opacity:1;transform:scale(1.06)}100%{transform:none}}.nw{animation:pop .5s ease-out both;transform-box:fill-box;transform-origin:center}
.fr{display:none;flex-direction:column;gap:12px;height:100%}.fr.on{display:flex}.fr .say{position:static;width:100%;order:9;flex:none;margin:0}.fr .pane{flex:1}.fr .cmd{padding:7px 20px}.stage:has(.fr){height:690px;top:150px}
.why{flex:none;display:flex;flex-direction:column;gap:11px}.roles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.role{height:160px;background:#fff;border:2px solid var(--line);border-left:7px solid var(--c);border-radius:12px;padding:5px 14px 0;min-width:0;display:flex;flex-direction:column;overflow:hidden}.role.none{border:2px dashed #dcd8cd;background:none}.role.now{border-color:#e87f1c;border-left-color:var(--c)}
.role div{display:flex;justify-content:space-between;align-items:center}.role code{background:none;padding:0;color:var(--c);font-size:21px;font-weight:700}.role i{font-style:normal;font-size:17px;font-weight:700;color:var(--muted)}.role b.g{font-size:19px;line-height:1.45;color:var(--navy);white-space:nowrap}.role small{font-size:17px;line-height:1.5;color:var(--muted);white-space:nowrap}.role small u{text-decoration:none;display:inline-block;background:var(--c);color:#fff;font-weight:700;border-radius:99px;padding:0 9px;line-height:1.4;margin:0 3px}.role em{font-style:normal;margin:auto -14px 0 -14px;padding:2px 14px 3px;font-size:18px;line-height:1.5;font-weight:700;color:var(--c);white-space:nowrap;background:color-mix(in srgb,var(--c) 10%,#fff)}
.xp{display:grid;grid-template-columns:270px 1fr;height:92px;background:#fff;border:1.5px solid var(--line);border-radius:12px;overflow:hidden}.xp>div:first-child{background:var(--navy);color:#fff;padding:9px 20px}.xp small{display:block;font-size:17px;line-height:1.5;color:#ffc58a;font-weight:700}.xp strong{display:block;font-size:22px;line-height:1.55;white-space:nowrap}.xp dl{margin:0;padding:6px 20px;display:grid;grid-template-columns:86px 1fr;align-content:center;font-size:22px;line-height:1.72;white-space:nowrap}.xp dt{font-size:19px;font-weight:700;color:#006b61}.xp dd{margin:0}.xp code{font-size:.88em}
.roles.hd3{grid-template-columns:repeat(3,1fr)}.roles.hd3 .role{height:122px}.role p.hv{font-size:22px;line-height:1.6;margin:4px 0 0;font-weight:700}.role p.hv code{font-size:20px}.hpic{position:absolute;left:40px;top:10px;width:310px;height:166px}.pane .hpic img{width:100%;height:100%;object-fit:contain}
.pts{display:flex;flex-direction:column;gap:15px;align-self:center}.pts div{border-left:5px solid var(--teal);padding-left:20px}.pts b{display:block;font-size:25px;line-height:1.5;color:#006b61}.pts span{font-size:23px;line-height:1.6}
.rv{display:grid;grid-template-columns:470px 1fr;gap:34px;flex:1;min-height:0}.rv .side li{margin:0 0 12px}.rv .side{font-size:26px}
.chips{display:flex;gap:10px;flex:none}.chip{display:flex;align-items:center;gap:8px;flex:1;justify-content:center;font:700 19px/1.6 var(--f);color:#7b8798;background:#fff;border:2px solid var(--line);border-radius:99px;padding:3px 10px;cursor:pointer;white-space:nowrap}.chip i{font:700 16px/26px var(--m);width:26px;height:26px;border-radius:50%;background:#dfe5ec;color:#4b5d73}.chip.done{color:var(--teal);border-color:#9ed6d3}.chip.done i{background:var(--teal);color:#fff}.chip.cur{background:var(--navy);color:#fff;border-color:var(--navy)}.chip.cur i{background:#e87f1c;color:#fff}.chip code{background:none;color:inherit;padding:0}
.hd{display:flex;align-items:center;gap:22px;flex:none}.hd strong{font:700 27px/1.5 var(--m);color:#0b5e5c;background:#e3f5f4;border-radius:9px;padding:1px 16px;white-space:nowrap}.hd span{font-size:25px;white-space:nowrap}.dm{display:grid;grid-template-columns:640px minmax(0,1fr);gap:18px;flex:1;min-height:0}.dm .term{font-size:21px;line-height:1.5;padding:18px 20px;max-height:none}.dm.lgm{grid-template-columns:664px minmax(0,1fr)}.dm .term.lg{font-size:17.5px;line-height:1.46;padding:12px 14px 10px 18px;white-space:pre}.dm .term.lg.lgf{font-size:15.5px;line-height:1.5}.ln{display:flex;justify-content:space-between;align-items:center;height:1.46em}.ln .nd{font:700 14px/21px var(--m);color:#fff;border-radius:99px;min-width:32px;text-align:center;border:1px solid #ffffff66}.term .hb{color:#ffb35c}.dm .term.xs{font-size:16px;line-height:1.45}
@media print{.fr{display:none!important}.fr:last-child{display:flex!important}}
'''
JS='''const S=[...document.querySelectorAll('.slide')],$=i=>document.getElementById(i);let c=0,f=0;
document.querySelectorAll('img[data-img]').forEach(i=>i.src=IMGS[i.dataset.img]);
function fit(){const w=innerWidth-($('nt').classList.contains('on')?400:0),s=Math.min(w/1600,innerHeight/900);$('deck').style.transform=`scale(${s}) translate(-50%,-50%)`;$('deck').style.left=w/2+'px'}
const F=()=>S[c].querySelectorAll('.fr'),hs=()=>{const h=location.hash.slice(1).split('.');go((parseInt(h[0])||1)-1,(parseInt(h[1])||1)-1)};
function go(n,g=0){c=Math.max(0,Math.min(S.length-1,n));S.forEach((e,k)=>e.classList.toggle('on',k==c));const r=F(),m=r.length;f=m?(g<0?m-1:Math.min(g,m-1)):0;r.forEach((e,k)=>e.classList.toggle('on',k==f));$('ct').textContent=(c+1)+' / '+S.length+(m?' · ขั้น '+(f+1)+'/'+m:'');$('bar').style.width=(c+1)/S.length*100+'%';history.replaceState(null,'','#'+(c+1)+(f?'.'+(f+1):''));const d=S[c].dataset;$('nt').innerHTML='<b>หน้า '+(c+1)+'</b><h3>ชวนคิด</h3>'+(d.q||'–')+'<h3>แนวอธิบาย</h3>'+(d.a||'–')}
const nx=()=>f<F().length-1?go(c,f+1):c<S.length-1&&go(c+1),pv=()=>f>0?go(c,f-1):c>0&&go(c-1,-1);
let g='';S.forEach((e,k)=>{if(e.dataset.group!=g){g=e.dataset.group;const h=document.createElement('h4');h.textContent=g;$('ov').append(h)}const b=document.createElement('button');b.textContent=(k+1)+' · '+e.dataset.title;b.onclick=()=>{go(k);ov()};$('ov').append(b)});
const ov=()=>$('ov').classList.toggle('on'),nt=()=>{$('nt').classList.toggle('on');fit()},fs=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
$('bp').onclick=pv;$('bn').onclick=nx;$('bo').onclick=ov;$('bt').onclick=nt;$('bf').onclick=fs;$('ct').onclick=()=>{const n=+prompt('ไปหน้า (1–'+S.length+')');n&&go(n-1)};
document.addEventListener('click',e=>{const b=e.target.closest('.copy');if(b){const t=b.dataset.copy,ok=()=>{b.textContent='คัดลอกแล้ว ✓';setTimeout(()=>b.textContent='คัดลอก',1400)};const fb=()=>{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove();ok()};navigator.clipboard&&isSecureContext?navigator.clipboard.writeText(t).then(ok,fb):fb();return}
const m=e.target.closest('[data-go]');if(m){go(+m.dataset.go-1);return}const h=e.target.closest('.chip');if(h){go(c,+h.dataset.f);return}if(e.target.closest('#lb')){$('lb').className='';$('lb').innerHTML='';return}const p=e.target.closest('.pane,.full');if(p){$('lb').append(p.querySelector('svg,img').cloneNode(true));$('lb').className='on'}});
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key;if($('lb').classList.contains('on')){$('lb').click();return}if(k=='Escape'){$('ov').classList.remove('on');return}
if(['ArrowRight','PageDown',' ','Enter'].includes(k)){e.preventDefault();nx()}else if(['ArrowLeft','PageUp','Backspace'].includes(k)){e.preventDefault();pv()}else if(k=='Home')go(0);else if(k=='End')go(1e9);else if('oO'.includes(k))ov();else if('nN'.includes(k))nt();else if('fF'.includes(k))fs()});
addEventListener('resize',fit);addEventListener('hashchange',hs);fit();hs();'''
def build(out,title):
    import labs9
    for k,p in TOPIC.items(): SL[:]=[x.replace(f'data-go="{k}"',f'data-go="{p}"').replace(f'@{k}@',str(p)) for x in SL]
    fonts=open(os.path.join(HERE,'fonts.css'),encoding='utf-8').read()
    h=f'<!doctype html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E_(title)}</title><style>{fonts}{CSS}{labs9.CSS}</style></head><body><svg width="0" height="0" style="position:absolute">'+gd.DEFS+'<defs>'+story.MARK+'</defs></svg><div id="deck">'+'\n'.join(SL)+'</div><div id="bar"></div><aside id="nt"></aside><div id="hud"><button id="bt" title="คำอธิบายผู้สอน (N)">คำอธิบาย N</button><button id="bo" title="สารบัญ (O)">☰</button><button id="bp" title="ก่อนหน้า (←)">‹</button><button id="ct" title="พิมพ์เลขหน้า"></button><button id="bn" title="ถัดไป (→)">›</button><button id="bf" title="เต็มจอ (F)">⛶</button></div><div id="ov"></div><div id="lb"></div><script>const IMGS='+json.dumps(IMG)+';'+JS+'</script></body></html>'
    open(out,'w',encoding='utf-8').write(h); print('slides',len(SL),'MB',round(len(h)/1e6,2))
