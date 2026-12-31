"""Build, render deep links, inspect letter sizes and test the offline deck."""
import os
from pathlib import Path
import sys
import tempfile
sys.dont_write_bytecode=True
from build import ROOT, OUTPUT, build

AUDIT="""() => {
  let result=[];
  const scene=document.querySelector('.current');
  for(let el of scene.querySelectorAll('text')){
    const b=el.getBoundingClientRect(), size=+el.getAttribute('font-size'), t=el.textContent;
    if (b.x<0||b.right>1600||b.y<0||b.bottom>900) result.push(['frame',t,b.x,b.right,b.y,b.bottom]);
    if (size<27 && /[ก-๙]/.test(t)) result.push(['Thai',t,size]);
    if ((size<30 && t.startsWith('git '))||(size<20 && /^[a-f0-9]{7}$/.test(t))) result.push(['size',t,size]);
    if (el.dataset.max && b.width>+el.dataset.max+0.5) result.push(['wide',t,b.width,el.dataset.max]);
  }
  for(let face of document.fonts) if(face.status==='error') result.push(['font',face.family]);
  for(let u of scene.querySelectorAll('use')) if(!document.getElementById(u.getAttribute('href').slice(1))) result.push(['use',u.getAttribute('href')]);
  for(let g of scene.querySelectorAll('[data-graph]')){
    const h=g.querySelector('[data-head]'), active=g.querySelectorAll('[data-branch] text');
    if (h && ![...g.querySelectorAll('[data-commit],[data-branch]')].some(el=>(el.dataset.branch||el.dataset.commit)===h.dataset.head)) result.push(['HEAD',h.dataset.head]);
    for(let tag of active)if(tag.textContent.startsWith('* ')!==(tag.textContent.replace(/^\\* /,'')===h?.dataset.head))result.push(['tag',tag.textContent]);
  }
  if(document.getAnimations().length) result.push('unexpected animation on direct load');
  return result;
}"""


def controls(page,url,meta):
    page.goto(url+'#1.1')
    page.evaluate('document.fonts.ready')
    def check(p,s):
        assert page.url.endswith(f'#{p}.{s}'), page.url
        assert page.locator('.current').count()==1
        assert page.locator('.current').get_attribute('data-page')==str(p)
        assert page.locator('.current').get_attribute('data-step')==str(s)
    for i,m in enumerate(meta,1):
        for s in range(1,m['count']+1):
            if (i,s)!=(1,1):
                page.keyboard.press('Space' if s%2==0 else 'ArrowRight')
            check(i,s)
            assert page.evaluate('document.getAnimations().every(a=>a.effect.getComputedTiming().endTime<=800)')
        page.keyboard.press('n')
        assert page.locator('#notes').is_visible()
        for k in ('question','answer'):
            assert page.locator('#'+k).text_content()==m[k]
        page.keyboard.press('n')
    page.keyboard.press('ArrowLeft')
    check(len(meta)-1,meta[-2]['count'])
    page.keyboard.press('Home')
    check(1,1)
    page.click('#next')
    check(2,1)
    page.click('#prev')
    check(1,1)
    page.keyboard.press('End')
    check(len(meta),meta[-1]['count'])
    page.keyboard.press('o')
    assert page.locator('#index').is_visible()
    page.locator('.entry').nth(7).locator('.step').nth(1).click()
    check(8,2)
    page.keyboard.press('f')
    page.wait_for_function('!!document.fullscreenElement')
    page.keyboard.press('f')
    page.wait_for_function('!document.fullscreenElement')
    page.emulate_media(reduced_motion='reduce')
    page.keyboard.press('ArrowRight')
    check(8,3)
    assert not page.evaluate('document.getAnimations().length')
    page.go_back()
    check(8,2)
    page.set_viewport_size({'width':1024,'height':768})
    b=page.locator('#canvas').bounding_box()
    assert b['height']==576 and b['y']==96,b
    print('Keyboard, notes, links, history, buttons, fullscreen, motion and letterboxing OK')


def run():
    meta=build()
    url=OUTPUT.as_uri()
    directory=ROOT/'shots'
    directory.mkdir(exist_ok=True)
    errors=[]
    if not os.environ.get('PLAYWRIGHT_BROWSERS_PATH'):
        default=Path.home()/'.cache/ms-playwright'
        os.environ['PLAYWRIGHT_BROWSERS_PATH']=str(default if default.exists() else '/opt/ms-playwright')
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        for key in ('TMPDIR','TEMP','TMP','HOME','XDG_CACHE_HOME','XDG_CONFIG_HOME','XDG_RUNTIME_DIR','XDG_DATA_HOME'):
            os.environ[key]=tmp
        tempfile.tempdir=tmp
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            chrome=pw.chromium.launch(args=['--disable-dev-shm-usage','--disable-breakpad','--disable-crash-reporter','--font-render-hinting=none'])
            pg=chrome.new_page(viewport={'width':1600,'height':900},device_scale_factor=1,offline=True)
            pg.set_default_timeout(5000)
            pg.on('pageerror',lambda e:errors.append(str(e)))
            pg.on('request',lambda r: errors.append(r.url) if r.url.startswith(('http:','https:')) else None)
            for i,m in enumerate(meta,1):
                if len(sys.argv)>1 and str(i) not in sys.argv[1:]:
                    continue
                for s in range(1,m['count']+1):
                    filename=f'{i:02}-{s}'
                    pg.goto('about:blank')
                    pg.goto(url+f'#{i}.{s}')
                    pg.wait_for_selector(f'.current[data-page="{i}"][data-step="{s}"]')
                    pg.evaluate('document.fonts.ready')
                    results=pg.evaluate(AUDIT)
                    if results:errors.append((filename,results))
                    print(filename,results or 'OK',flush=True)
                    pg.screenshot(path=directory/(filename+'.png'))
            controls(pg,url,meta)
            chrome.close()
    assert not errors,errors


if __name__=='__main__':
    run()
