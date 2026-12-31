"""Build a single offline file from ordered page modules. Standard library only."""
import base64
from html import escape
from importlib import import_module
import json
from pathlib import Path
import re
import sys
sys.dont_write_bytecode = True
from art import defs

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT/'Week04_Git_Slides.html'


def font_css():
    for font, weight, filename in [('Mitr',500,'Face-500'), ('Mitr',700,'Face-700'), ('SpaceMono',600,'Code-600')]:
        fontdata=base64.b64encode((ROOT/'fonts'/(filename+'.ttf')).read_bytes()).decode('ascii')
        yield f"@font-face{{font-family:{font};font-weight:{weight};src:url(data:font/ttf;base64,{fontdata}) format('truetype')}}"


def pages():
    files=sorted((ROOT/'pages').glob('s[0-9][0-9].py'))
    for n,file in enumerate(files,1):
        assert file.stem==f's{n:02}',file
        yield import_module('pages.'+file.stem)


def frame(n,step,page):
    svg=page.render(step)
    # Inline SVGs share IDs, so give local clips a per-frame namespace.
    for uid in re.findall('<clipPath id="([^"]+)"',svg):
        scoped=f'p{n}s{step}_{uid}'
        svg=svg.replace(f'id="{uid}"',f'id="{scoped}"').replace(f'url(#{uid})',f'url(#{scoped})')
    keys=re.findall('data-part="([^"]+)"',svg)
    assert len(set(keys))==len(keys),(n,step,keys)
    return f'<g class="frame" data-page="{n}" data-step="{step}" aria-label="{escape(page.TITLE)}">{svg}</g>'


def build():
    meta=[]
    frames=[]
    for n,page in enumerate(pages(),1):
        meta.append(dict(title=page.TITLE,count=page.STEPS,question=page.QUESTION,answer=page.ANSWER,
                         section=getattr(page,'SECTION','')))
        for step in range(1,page.STEPS+1):
            frames.append(frame(n,step,page))
    doc=(ROOT/'deck.html').read_text(encoding='utf-8')
    data={'FONTS':'\n'.join(font_css()),'ART':defs()+'\n'.join(frames),
          'STYLES':(ROOT/'deck.css').read_text(encoding='utf-8'),'SCRIPT':(ROOT/'deck.js').read_text(encoding='utf-8'),
          'DATA':json.dumps(meta,ensure_ascii=False).replace('</','<\\/')}
    for key,value in data.items():
        doc=doc.replace('<!--'+key+'-->',value)
    OUTPUT.write_text(doc,encoding='utf-8',newline='\n')
    print(f'{OUTPUT.name}, {len(meta)} pages, {len(frames)} steps, {OUTPUT.stat().st_size:,} bytes')
    return meta


if __name__=='__main__':
    build()
