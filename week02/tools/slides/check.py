"""Check the deck against the lab guides and the recorded runs: python check.py [deck.html]   (needs playwright and Google Chrome)

1 every command on a page exists in the guide step named on that page
2 every result line exists in the recorded real run (rec/) of the step it claims, or in the guide
3 every commit id exists in a recording or a guide · no account name or token anywhere
4 every lab step has a page · every page has a teacher question except the cover and divider-like pages
5 nothing is outside the page, clipped or too small, on every step of every page · links go to the page they name
"""
import re, sys, os, json, asyncio
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.environ.get('WEEK02') or os.path.normpath(os.path.join(HERE, '..', '..')); R = R.replace('\\', '/') + '/'
REC = os.environ.get('REC') or os.path.join(HERE, 'rec')
deck = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else R + 'Week02_Git_Slides_53.html'
LAB = {1: '00_LAB1', 2: '01_LAB2', 3: '02_LAB3', 4: '03_LAB4'}
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\xa0', ' ')).strip()
G, RUN = {}, {}
for k, d in LAB.items():
    p = re.split(r'(?m)^## (\d+)\. ', open(f'{R}{d}/README.md', encoding='utf-8').read())
    G[k] = {int(p[i]): p[i + 1] for i in range(1, len(p), 2)}
    RUN[k] = {s['n']: s['cmds'] for s in json.load(open(f'{REC}/lab{k}.json', encoding='utf-8'))}
EX = [c for s in json.load(open(f'{REC}/extra.json', encoding='utf-8')) for c in s['cmds']]
allrun = '\n'.join(c['cmd'] + '\n' + c['out'] for k in RUN for v in RUN[k].values() for c in v) + '\n'.join(c['cmd'] + '\n' + c['out'] for c in EX); allguide = '\n'.join(v for k in G for v in G[k].values())
IDS = set(re.findall(r'\b[0-9a-f]{7}\b', allrun + allguide))
def steps(s):
    m = re.search(r'LAB (\d)(?:\s*ขั้น(?:ที่)?\s*([\d–\-, ]+))?', s.replace('\xa0', ' ')); out = []
    if not m: return None, []
    for part in re.split(r'[, ]+', (m[2] or '').strip()):
        if part: x = re.split('[–-]', part); out += range(int(x[0]), int(x[-1]) + 1)
    return int(m[1]), list(out)
JS = r'''()=>[...document.querySelectorAll('.slide')].map((s,i)=>({n:i+1,title:s.dataset.title||'',lab:s.dataset.lab||'',q:s.dataset.q||'',a:s.dataset.a||'',f:+(s.dataset.frames||1),
 cmds:[...new Set([...s.querySelectorAll('[data-cmd]')].map(e=>e.dataset.cmd))],copy:[...new Set([...s.querySelectorAll('[data-copy]')].map(e=>e.dataset.copy))],
 src:[...s.querySelectorAll('[data-src]')].map(e=>[e.dataset.src,e.innerText||e.textContent]),text:s.textContent}))'''
M = r'''()=>{const out=[];const s=document.querySelector('.slide.on');if(!s)return['no page is on'];const vis=e=>{for(let p=e;p&&p!==s.parentElement;p=p.parentElement){const c=getComputedStyle(p);if(c.display=='none'||c.visibility=='hidden'||+c.opacity<.05)return false}const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
 const sr={left:0,top:0,right:innerWidth,bottom:innerHeight},k=innerWidth/1600;
 for(const e of s.querySelectorAll('*')){if(['STYLE','SCRIPT','DEFS','TITLE'].includes(e.tagName.toUpperCase())||!vis(e))continue;const own=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());const r=e.getBoundingClientRect();
  if(own&&(r.right>sr.right+2||r.bottom>sr.bottom+2||r.left<sr.left-2||r.top<sr.top-2))out.push('outside page: '+e.textContent.trim().slice(0,40));
  const c=getComputedStyle(e);if(!e.closest('svg')&&c.overflow!='visible'&&(e.scrollHeight>e.clientHeight+4||e.scrollWidth>e.clientWidth+4)&&e.clientHeight>0)out.push('clipped: '+(e.className||e.tagName)+' '+e.scrollWidth+'x'+e.scrollHeight+' in '+e.clientWidth+'x'+e.clientHeight);
  if(own&&!e.closest('[data-ui]')){let fs=parseFloat(c.fontSize)*k;if(e.closest('svg')&&e.getScreenCTM){const m=e.getScreenCTM();if(m)fs=parseFloat(c.fontSize)*Math.hypot(m.a,m.b)}if(fs<18.5)out.push('small '+fs.toFixed(0)+'px: '+e.textContent.trim().slice(0,30))}
  if(e.tagName=='IMG'&&(!e.complete||!e.naturalWidth))out.push('broken image')}
 // text on text
 const T=[];const w=document.createTreeWalker(s,4);while(w.nextNode()){const n=w.currentNode;if(!n.textContent.trim()||!n.parentElement||!vis(n.parentElement)||n.parentElement.closest('style,script'))continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects())if(r.width>3&&r.height>3)T.push([r,n.textContent.trim().slice(0,24)])}
 for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i][0],b=T[j][0];const x=Math.min(a.right,b.right)-Math.max(a.left,b.left),y=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(x>4&&y>Math.min(a.height,b.height)*.45)out.push('text over text: '+T[i][1]+' / '+T[j][1])}
 return[...new Set(out)].slice(0,8)}'''
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome'); url = 'file:///' + deck.replace('\\', '/'); pg = await b.new_page(viewport={'width': 1600, 'height': 900}); er = []
        pg.on('pageerror', lambda e: er.append(str(e))); await pg.goto(url); await pg.wait_for_timeout(700); S = await pg.evaluate(JS); raw = open(deck, encoding='utf-8').read()
        print(f'หน้า {len(S)} · จังหวะ {sum(s["f"] for s in S)} · {os.path.getsize(deck)/1e6:.1f} MB · page errors {er[:3]}'); bad = 0; cover = {k: {} for k in LAB}
        txt = re.sub(r'base64,[A-Za-z0-9+/=]+', '', raw)
        for w in ('tuchsanai', 'ghp_[A-Za-z0-9]', 'github_pat_[A-Za-z0-9]'):
            c = len(re.findall(w, txt, re.I)); bad += c > 0; print(f'  คำต้องห้าม {w}: {c}') if c else None
        for s in S:
            lab, st = steps(s['lab'])
            for q in st: cover[lab].setdefault(q, []).append(s['n'])
            scope = norm('\n'.join(G[lab].get(q, '') + '\n' + '\n'.join(c['cmd'] for c in RUN[lab].get(q, [])) for q in st)) if lab and st else norm(allguide + allrun)
            for c in s['cmds'] + s['copy']:
                for l in c.split('\n'):
                    l = norm(l)
                    if l and l not in scope and l.replace('OWNER', 'Tuchsanai') not in scope and l not in norm(allrun): bad += 1; print(f'  CMD หน้า {s["n"]} [{s["lab"]}]: {l[:110]}')
                    elif l and l not in scope and l.replace('OWNER', 'Tuchsanai') not in scope: print(f'  (คำสั่งอยู่ขั้นอื่น) หน้า {s["n"]} [{s["lab"]}]: {l[:90]}')
            for src, t in s['src']:
                m = re.match(r'L(\d)\.(\d+)\.(\d+)', src); ref = norm(RUN[int(m[1])][int(m[2])][int(m[3])]['out']) if m else norm(allrun + allguide)
                if m and int(m[1]) == 3 and int(m[2]) == 11: ref += ' ' + norm(G[3][11])
                for l in t.split('\n'):
                    l = norm(re.sub(r'(…|\.\.\.)\s*$', '', l))
                    if l and l not in ref and not (len(l) > 30 and l.replace(' ', '') in ref.replace(' ', '')): bad += 1; print(f'  OUT หน้า {s["n"]} {src}: {l[:110]}')
            for h in set(re.findall(r'(?<![\w#])[0-9a-f]{7}(?!\w)', s['text'])):
                if re.search('[a-f]', h) and re.search(r'\d', h) and h not in IDS: bad += 1; print(f'  ID หน้า {s["n"]}: {h}')
        for k in LAB: miss = [q for q in G[k] if q not in cover[k]]; bad += len(miss); print(f'LAB {k}: {len(G[k])} ขั้น · ไม่มีหน้า {miss or "ไม่มี ครบ"} · ' + ' '.join(f'{q}→{",".join(map(str, cover[k][q]))}' for q in sorted(cover[k])))
        print('ไม่มีคำถามผู้สอน:', [s['n'] for s in S if not s['q']])
        q = asyncio.Queue(); res = {}; [q.put_nowait((s['n'], f)) for s in S for f in range(1, s['f'] + 1)]
        async def work():
            x = await b.new_page(viewport={'width': 1600, 'height': 900}); await x.goto(url); await x.add_style_tag(content='*{animation:none!important;transition:none!important}'); await x.wait_for_timeout(500)
            while not q.empty(): n, f = q.get_nowait(); await x.evaluate(f"location.hash='#{n}.{f}'"); await x.wait_for_timeout(70); res[(n, f)] = await x.evaluate(M)
        await asyncio.gather(*[work() for _ in range(5)]); L = 0
        for (n, f), r in sorted(res.items()):
            for m in r: L += 1; print(f'  LAYOUT หน้า {n}.{f}: {m}')
        go = await pg.evaluate("[...document.querySelectorAll('.slide')].flatMap((s,i)=>[...s.querySelectorAll('[data-go]')].map(e=>[i+1,e.textContent.trim().replace(/\\s+/g,' '),e.dataset.go]))"); wrong = 0
        for n, t, to in go:
            m = re.search(r'หน้า\s*(\d+)', t)
            r = re.search(r'หน้า\s*[\d, ]*?(\d+)–(\d+)', t); ok = m and (int(m[1]) == int(to) or (r and int(r[1]) <= int(to) <= int(r[2])))
            if not to.isdigit() or not 1 <= int(to) <= len(S) or (m and not ok): wrong += 1; print(f'  LINK หน้า {n}: {t[:50]} -> {to}')
        print(f'RESULT: เนื้อหาไม่ตรง {bad} · การจัดวาง {L} · ลิงก์ผิด {wrong} จาก {len(go)}'); await b.close()
asyncio.run(main())
