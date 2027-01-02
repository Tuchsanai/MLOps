#!/usr/bin/env python3
"""Check local deck layouts in real Chromium. Requires playwright, chromium and pillow."""
import argparse
import io
import json
import re
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SIZE = {"width": 1600, "height": 900}
# Account for glyph overhangs by comparing actual text runs, not padded parent boxes.
MEASURE = r"""() => {
  const stage = document.querySelector('#stage');
  const labels = 'header,footer,.termbar,.phases,.flow,.stub div code,.stub p,.references a';
  const sizes = {body:[],label:[]}, boxes = [], issues = [];
  const tag = el => el.localName+'.'+(el.classList[0]||'');
  const sample = s => s.trim().replace(/\s+/g,' ').slice(0,38);
  const ctx = document.createElement('canvas').getContext('2d');
  const walker = document.createTreeWalker(stage, NodeFilter.SHOW_TEXT);
  for(let node; node=walker.nextNode();) {
    const el=node.parentElement, s=sample(node.data);
    if(!s || !el.getClientRects().length) continue;
    const css=getComputedStyle(el), font=parseFloat(css.fontSize);
    const label=!!el.closest(labels);
    sizes[label?'label':'body'].push(font);
    if(font<(label?18:22)) issues.push(['small',s,font]);
    const range = new Range();
    range.selectNodeContents(node);
    for(const r of range.getClientRects()){
      if(r.width<1 || r.height<1)continue;
      // A Range includes the typeface's full Thai vowel/tone mark space even
      // for plain Latin letters. Measure ink relative to the font's baseline.
      ctx.font = css.fontWeight+' '+css.fontSize+' '+css.fontFamily;
      const m = ctx.measureText(node.data.trim());
      const baseline = r.top + m.fontBoundingBoxAscent;
      const top = baseline - m.actualBoundingBoxAscent, bottom = baseline + m.actualBoundingBoxDescent;
      if(r.left < -1 || r.right>1601 || top < -1 || bottom>901) issues.push(['outside',s]);
      for(let box=el;box&&box!==stage;box=box.parentElement){
        if (getComputedStyle(box).display==='inline') continue;
        const bounds=box.getBoundingClientRect();
        if (r.left<bounds.left-3 || r.right>bounds.right+3 || top<bounds.top-3 || bottom>bounds.bottom+3) {
          issues.push(['overflow',tag(box),s,Math.round(Math.max(bounds.left-r.left,r.right-bounds.right,bounds.top-top,bottom-bounds.bottom))]);
          break;
        }
      }
      const color = css.color.match(/\d+/g).slice(0,3).map(Number);
      boxes.push({s,x:r.left,y:top,w:r.width,h:bottom-top,color,el});
    }
  }
  for(const el of stage.querySelectorAll('*')){
    if(el instanceof HTMLElement && el.innerText.trim() && getComputedStyle(el).overflow!=='visible'){
      if(el.clientWidth && el.scrollWidth>el.clientWidth+2) issues.push(['clip-x',tag(el)]);
      if(el.clientHeight && el.scrollHeight>el.clientHeight+3) issues.push(['clip-y',tag(el)]);
    }
    if(el.matches('img:not(.photo),svg:not(.routes)')) {
      const r=el.getBoundingClientRect();
      boxes.push({s:tag(el),x:r.left,y:r.top,w:r.width,h:r.height,el});
    }
  }
  for(let i=0;i<boxes.length;i++){
    const a=boxes[i];
    if(!a.color)continue;
    for(const b of boxes.slice(i+1)){
      // The version is printed inside the ticket or suitcase.
      if (b.el.matches('svg') && b.el.closest('.object')?.contains(a.el)) continue;
      const dx=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x);
      const dy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);
      if(dx>2 && dy>Math.min(a.h,b.h)*.18)
        issues.push(['overlap',a.s,b.s,Math.round(dx),Math.round(dy)]);
    }
  }
  return {minBody:Math.min(...sizes.body),minLabel:Math.min(...sizes.label),issues,
    boxes:boxes.filter(b=>b.color).map(({el,...box})=>box)};
}"""


def luminance(rgb):
    def linear(n):
        c = n / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = map(linear, rgb)
    return .2126 * r + .7152 * g + .0722 * b


def contrast(tab, result):
    # Hide glyphs only for background sampling. The saved screenshot is untouched.
    style = tab.add_style_tag(content="#stage *{-webkit-text-fill-color:transparent!important}")
    bg = Image.open(io.BytesIO(tab.screenshot())).convert("RGB")
    style.evaluate("s=>s.remove()")
    minimum = 21
    for box in result.pop("boxes"):
        light = luminance(box["color"]) + .05
        ratios = []
        for u in (.1, .3, .5, .7, .9):
            for v in (.3, .5, .7):
                x, y = int(box['x'] + box['w']*u), int(box['y']+box['h']*v)
                if 0 <= x < 1600 and 0 <= y < 900:
                    other = luminance(bg.getpixel((x, y))) + .05
                    ratios.append(max(light, other) / min(light, other))
        if ratios:
            minimum = min(minimum, min(ratios))
            if min(ratios) < 4.5:
                result["issues"].append(["contrast", box["s"], round(min(ratios), 2)])
    result["minContrastSample"] = round(minimum, 2)


def verify_source(item, displayed, commands_only=False):
    """Check the visible excerpt against the guide, independently of the compiler."""
    ref = item.get("run") or item["snippet"]
    lab, key = ref.split("/", 1)
    source = (ROOT / "labs" / f"lab{lab}.md").read_text(encoding="utf-8")
    if "snippet" in item:
        lang, selection = key.split("/")
        blocks = re.findall(rf"```{lang}\n(.*?)\n```", source, re.S)
        original = '\n'.join(blocks[int(i)-1] for i in selection.split(','))
    else:
        block, _, selection = key.partition(":")
        if re.fullmatch(r"p\d+", block):
            practice = source.partition("## โจทย์ฝึก\n")[2].partition("\n## ")[0]
            entry = practice.partition(f"**ข้อ {block[1:]}**")[2].partition("**ข้อ ")[0]
            match = re.search(r"```text\n(.*?)\n```", entry, re.S)
        else:
            block_id = re.escape(f"images/lab{lab}-{block}.gif")
            match = re.search(block_id+r"\)\s+```text\n(.*?)\n```", source, re.S)
        if not match:
            return False
        original = match[1]
        if selection:
            records = re.split(r"\n(?=\$ )", original)
            original = '\n'.join(records[int(i)-1] for i in selection.split(','))
        if "keep" in item:
            lines = original.split('\n')
            original = '\n'.join(lines[n-1] for n in item["keep"])
        if item.get("cd"):
            # Verify the extra prompt against the shell example for this recording.
            shell = source[:match.start()].rpartition("```bash\n")[2].partition("\n```")[0]
            first = re.escape(original.splitlines()[0].removeprefix("$ "))
            cd = re.search(r"^(cd .+)\n"+first+r"$", shell, re.M)
            if not cd:
                return False
            original = "$ " + cd[1] + "\n" + original
        if commands_only:
            original = '\n'.join(s for s in original.split('\n') if s.startswith('$ '))
    return original == displayed


def inspect_content(tab, page, beat, issues):
    kind = beat["kind"]
    def expect(condition, reason):
        if not condition:
            issues.append([reason])

    def count(selector):
        return tab.locator('#stage '+selector).count()

    expect(not tab.evaluate("document.getAnimations().length"), "motion on direct load")
    if kind == "compare":
        sources = page["options"]
    elif kind in ("predict", "commits") or kind == page["type"] == "divider":
        sources = [page]
    else:
        sources = [beat]
    refs = [r for r in sources if "run" in r or "snippet" in r]
    terminals = tab.locator('#stage .terminal pre').all_text_contents()
    expect(len(refs) == len(terminals), "terminal count")
    for ref, displayed in zip(refs, terminals):
        guess = beat.get("asking") or (kind == "predict" and not beat.get("reveal"))
        expect(verify_source(ref, displayed, guess), "lab-mismatch " + (ref.get("run") or ref["snippet"]))
    if kind == "lab":
        expect(beat["role"] in tab.locator(".role").inner_text() and
               str(beat["step"]) in tab.locator("header").inner_text(), "role/step")
        if beat.get("asking"):
            expect(beat["answer"] not in tab.locator("#stage").inner_text(), "early answer")
    if kind == "files":
        for i, item in enumerate(page["files"]):
            lines = tab.locator('#stage article').nth(i).locator('.source-line').all_text_contents()
            expect(verify_source(item, item["text"].split('\n')[0]+'\n'+'\n'.join(lines)), "file mismatch")
        expect(count(".routes > path") == len(beat["matches"]), "file connections")
    if kind == "walk":
        locs = tab.locator('#stage .loc')
        expect(locs.count() == len(page["panels"]), "panel count")
        for i, panel in enumerate(page["panels"]):
            val = panel["states"][beat["locations"][i]]
            found = locs.nth(i).locator(".object").evaluate_all("els=>els.map(e=>e.dataset.object)")
            expect(found == (val.get("items", []) if isinstance(val,dict) else []), "objects in panel")
    if kind in ("walk","commits") and "nodes" in page:
        expect(count('li[aria-current],.timeline article[aria-current]') == 1 and
               count(f'[aria-current]:nth-child({beat["head"]}) strong') == 1, "HEAD position")
        if kind == "commits":
            expect(count(".timeline article") == beat["count"], "visible commits")
    if kind == "pipeline":
        for job, state in zip(("prepare","train","evaluate"),beat["status"]):
            expect(count(f".job.{job}.{state}")==1, f"stage {job}")
        if len(beat["status"])==3:
            expect(count('.routes > path[data-edge="test.csv"]')==2, "test.csv direct dependency")
        hot = tab.locator('.routes > path.cause').evaluate_all("els=>els.map(e=>e.dataset.edge)")
        expect(set(hot)==set(beat.get("cause", [])), "cause edges")
    if kind == "quiz":
        expect(tab.locator(".questions strong").all_text_contents() ==
               [q["answer"] for q in page["items"][:beat["shown"]]], "revealed answers")
    if kind in ("resources","history"):
        hrefs = tab.locator("section a").evaluate_all("a=>a.map(x=>x.getAttribute('href'))")
        expect(hrefs==[url for _,url in (page if kind=="history" else beat).get("links",[])], "external links")
    if kind == "labmap":
        hrefs = tab.locator(".backlinks a").evaluate_all("a=>a.map(x=>x.hash)")
        expect(hrefs==[f"#{n}.{s}" for n,s,_ in page["targets"]], "theory links")
    if beat.get("bars"):
        bars = tab.locator(".track i").evaluate_all("a=>a.map(x=>x.offsetWidth)")
        maximum = max(v for _, v in beat["bars"])
        expect(len(bars)==len(beat["bars"]) and all(abs(w - max(bars)*v/maximum)<=1
               for w,(_,v) in zip(bars,beat["bars"])), "bar scale")


def inspect_movement(tab, url, key, moves, issues):
    """Compare the direct URL with the end of both kinds of keyboard navigation."""
    n, s = map(int, key.split("."))
    target = tab.locator("#stage").inner_text()
    for preference in ("reduce", "no-preference"):
        tab.emulate_media(reduced_motion=preference)
        tab.goto('about:blank')
        tab.goto(f"{url}#{n}.{s-1}")
        tab.evaluate("document.fonts.ready")
        flights = tab.evaluate("""() => {
          document.dispatchEvent(new KeyboardEvent("keydown",{key:"ArrowRight"}));
          const list = document.getAnimations().filter(a=>a.effect.target.matches('.object'));
          const keys = list.map(a=>{
            const obj=a.effect.target;
            const col=[...document.querySelectorAll('.loc')].indexOf(obj.closest('.loc'))+1;
            const initial=new DOMMatrix(a.effect.getKeyframes()[0].transform);
            return [col,obj.dataset.object,Math.sign(initial.m41)];
          });
          for (const a of document.getAnimations()) a.finish();
          return keys;
        }""")
        expected = [] if preference == "reduce" else [
            [dst, obj, 1 if src > dst else -1] for src, dst, obj in moves]
        if sorted(flights) != sorted(expected):
            issues.append(["motion", preference, flights, expected])
        if not tab.url.endswith('#'+key) or tab.locator("#stage").inner_text() != target:
            issues.append(["inconsistent end state", preference])
    tab.emulate_media(reduced_motion="reduce")


def inspect(tab, key, url, folder, page, beat):
    tab.goto('about:blank')
    tab.goto(url+'#'+key)
    tab.evaluate("document.fonts.ready")
    tab.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
    result = tab.evaluate(MEASURE)
    tab.screenshot(path=folder / f'{key}.png')
    contrast(tab, result)
    if not tab.title().endswith('#'+key):
        result["issues"].append(["wrong-link",tab.title()])
    inspect_content(tab, page, beat, result["issues"])
    tab.keyboard.press('h')
    if not tab.evaluate("""() => {
      const hint = document.querySelector('#hint'), h = hint.getBoundingClientRect();
      const s = document.querySelector('#stage').getBoundingClientRect();
      return hint.innerText.trim() && h.top>=s.bottom-1 && h.bottom<=innerHeight+1 && s.top>=-1;
    }"""):
        result['issues'].append(['hint missing or covering stage'])
    tab.keyboard.press('h')
    for w,h in ((1366,768),(390,844),(320,640)):
        tab.set_viewport_size(dict(width=w,height=h))
        tab.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
        bad = tab.evaluate("""() => {
          const stage = document.querySelector('#stage'), box = stage.getBoundingClientRect();
          if (box.x < -1 || box.right>innerWidth+1 || box.y < -1 || box.bottom>innerHeight+1) return ['stage'];
          return [...stage.querySelectorAll('section,header,footer,.terminal,pre,.stub,.trial,.loc,.places,td,.diagram,.rail,.task,.options,.questions,.decisions,.backlinks,.termbar')]
            .filter(el=>el.clientWidth && el.scrollWidth>el.clientWidth+2)
            .map(el=>el.tagName+'.'+el.className)
        }""")
        if bad:
            result['issues'].append(['viewport overflow',w,bad])
    tab.set_viewport_size(SIZE)
    if beat.get("moves"):
        inspect_movement(tab, url, key, beat["moves"], result["issues"])
    if beat["kind"] == "labmap":
        for i, (n,s,_) in enumerate(page["targets"]):
            tab.locator(".backlinks a").nth(i).click()
            if not tab.url.endswith(f"#{n}.{s}") or tab.locator("#stage.practical").count():
                result["issues"].append(["theory link", i+1])
            tab.go_back()
            tab.wait_for_selector(".backlinks")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('week', choices=['week05','week06','samples'], default='week05', nargs='?')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    folder = args.out or ROOT / {'week05':'shots','week06':'shots06','samples':'samples/shots'}[args.week]
    folder.mkdir(exist_ok=True, parents=True)
    url = (ROOT / ('samples/index.html' if args.week=='samples' else f"{args.week.capitalize()}_DVC_Slides.html")).as_uri()
    report, errors = {}, []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        tab = browser.new_page(viewport=SIZE, device_scale_factor=1, reduced_motion='reduce', offline=True)
        tab.on('pageerror', lambda err: errors.append(str(err)))
        tab.on('request',lambda req: errors.append(req.url) if req.url.startswith(('http:','https:')) else None)
        tab.goto(url)
        pages = tab.evaluate("JSON.parse(document.querySelector('#deck').textContent).pages")
        for num, page in enumerate(pages,1):
            for step, beat in enumerate(page["beats"],1):
                key = f"{num}.{step}"
                report[key] = row = inspect(tab,key,url,folder,page,beat)
                print(key, row["issues"] or "OK", flush=True)
        browser.close()
    final = {"beats":report, "browserErrors":errors}
    (folder/'report.json').write_text(json.dumps(final,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    n = sum(len(row["issues"]) for row in report.values()) + len(errors)
    print(f"{len(report)} beats · {n} issues", *errors)
    raise SystemExit(int(n > 0))


if __name__=='__main__':
    main()
