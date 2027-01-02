"""Press the right arrow through the whole deck in real Chrome, in 5 parts at once.
Photographs every step and compares it with opening #page.step directly.
python -B check.py deck.html outdir [first-last page]"""
import sys,os,io,re,json
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageChops
def diff(a,b): return sum(ImageChops.difference(a,b).point(lambda v:255 if v>60 else 0).histogram()[255:])
def part(job):
    D,O,steps,nxt=job
    from playwright.sync_api import sync_playwright
    err=[];bad=[]
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome'); u='file:///'+D.replace('\\','/')
        g=b.new_page(viewport={'width':1600,'height':900}); q=b.new_page(viewport={'width':1600,'height':900})
        for t in (g,q):
            t.on('pageerror',lambda e:err.append(str(e))); t.on('request',lambda r: err.append('NET '+r.url) if r.url.startswith('http') else None)
        g.goto(u+f'#{steps[0]}'); g.wait_for_timeout(700)
        for i,s in enumerate(steps):
            h=(g.evaluate('location.hash') or '#1.1')[1:]
            if h!=s: err.append(f'expected {s}, deck is at {h}')
            q.goto('about:blank'); q.goto(u+'#'+s); q.evaluate('document.fonts.ready.then(()=>1)'); q.wait_for_timeout(250)
            g.evaluate('Promise.all(document.getAnimations().map(a=>a.finished)).then(()=>1)'); g.wait_for_timeout(60)
            a=g.screenshot(); open(f'{O}/{s.replace(".","-")}.png','wb').write(a)
            d=diff(Image.open(io.BytesIO(a)).convert('L'),Image.open(io.BytesIO(q.screenshot())).convert('L'))
            if d>1500: bad.append((s,d))
            g.keyboard.press('ArrowRight'); g.wait_for_timeout(40)
        h=(g.evaluate('location.hash'))[1:]
        if h!=(nxt or steps[-1]): err.append(f'after {steps[-1]} the deck went to {h}')
        b.close()
    return len(steps),bad,err
if __name__=='__main__':
    D=os.path.abspath(sys.argv[1]); O=sys.argv[2]; os.makedirs(O,exist_ok=True)
    s=open(D,encoding='utf-8').read(); every=list(dict.fromkeys(f'{a}.{b}' for a,b in re.findall(r'class="frame" data-page="(\d+)" data-step="(\d+)"',s)))
    lo,hi=map(int,sys.argv[3].split('-')) if len(sys.argv)>3 else (1,999)
    todo=[x for x in every if lo<=int(x.split('.')[0])<=hi]; n=min(5,len(todo)); k=-(-len(todo)//n)
    jobs=[(D,O,todo[i:i+k],(every+[None])[every.index(todo[i:i+k][-1])+1]) for i in range(0,len(todo),k)]
    with ProcessPoolExecutor(n) as ex: r=list(ex.map(part,jobs))
    print(sum(x[0] for x in r),'steps, direct link differs:',sum((x[1] for x in r),[]),'errors:',sum((x[2] for x in r),[]))
