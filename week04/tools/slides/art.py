"""Shared comic art and lettering, in 1600 × 900 SVG coordinates."""
import base64
from html import escape
from functools import cache
from importlib import import_module
from math import cos, sin, radians, pi
from pathlib import Path
from typing import NamedTuple
import random

IMG = Path(__file__).resolve().parent / 'img'
_FILES = sorted((IMG.parent/'pages').glob('s[0-9][0-9].py'))
TOTAL = len(_FILES)
FUR = ink = '#18141f'
NAVY = '#12305e'
TEAL = '#0f8f8c'
base = '#fffbef'
accent = art = hot = '#ff5997'
light = '#ffcedd'
hilite = '#ffb6d2'
WHITE = '#ffffff'
MAIN = '#006b61'
SIDE = '#1d5c86'
HEAD = '#b80f17'
VIOLET = '#713f97'
ACTIVE = '#f0892b'
EDGE = '#c86005'


class Palette(NamedTuple):
    label: str
    accent: str
    tint: str
    highlight: str
    screen: str


THEORY = Palette('ทฤษฎี', hot, light, hilite, 'screen')
LAB = Palette('LAB', '#66ded1', '#bcf5ea', '#8aebdb', 'lab-screen')


@cache
def pages():
    """Load the ordered modules once, after the drawing helpers are defined."""
    for n, file in enumerate(_FILES, 1):
        assert file.stem == f's{n:02}', file
    return tuple(import_module('pages.' + file.stem) for file in _FILES)


@cache
def part_number(page):
    # The cover precedes both parts.
    return next((p.PART for p in reversed(pages()[:page]) if hasattr(p, 'PART')), 0)


def theme(page):
    return (THEORY, THEORY, LAB)[part_number(page)]


def part(name, content, delay=0, effect='appear'):
    """Only changed parts may animate. The deck matches them across adjacent frames."""
    return f'<g data-part="{name}" data-delay="{delay}" data-effect="{effect}">{content}</g>\n'


def path(d,fill='none',stroke='none',w=0,extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>\n'
def rect(x,y,w,h,bg,stroke='none',sw=0,r=0,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{bg}" stroke="{stroke}" stroke-width="{sw}" {extra}/>\n'
def circle(x,y,r,bg,stroke="none",w=0,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{bg}" stroke="{stroke}" stroke-width="{w}" {extra}/>\n'
def group(stuff,x=0,y=0,s=1,rot=0,extra=''):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" {extra}>\n{stuff}</g>\n'
def use(name,x=0,y=0,s=1,rot=0):
    return f'<use href="#{name}" transform="translate({x} {y}) rotate({rot}) scale({s})"/>\n'
def txt(x,y,t,size,bold=0,fill=None,anchor='middle',stroke=None,sw=0,mono=False,extra='',width=0,maxw=0):
    font,weight=('SpaceMono',600) if mono else ('Mitr',700 if bold else 500)
    if width: extra+=f' textLength="{width}" lengthAdjust="spacingAndGlyphs"'
    if maxw: extra+=f' data-max="{maxw}"'
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{fill or ink}" stroke="{stroke or "none"}" stroke-width="{sw}" paint-order="stroke" {extra}>{escape(t)}</text>\n')
def code(x,y,t,size,fill=None,**kw):
    return txt(x,y,t,size,fill=fill,mono=True,**kw)
def defs():
    o='<defs>\n'
    for name,w,r,color in [('dot',13,2.4,ink),('screen',14,3,accent),(LAB.screen,14,3,LAB.accent),
                           ('white',17,3.8,base),('hatch',8,1.45,ink),('tiny',10,2,hot),('aqua',14,3,TEAL)]:
        o+=f'<pattern id="{name}" width="{w}" height="{w}" patternUnits="userSpaceOnUse">'+circle(w/4,w/4,r,color)+circle(3*w/4,3*w/4,r,color)+'</pattern>\n'
    for stem in ('cat','min-kong'):
        artdef=(IMG/(stem+'.svg')).read_text(encoding='utf-8').split('<defs>')[1].split('</defs>')[0]
        o+=artdef.replace('#ff5997',art).replace('#ffcedd',light).replace('#fffbef',base)
    # Generated scenes are stored once and placed with use('pic-<name>').
    for file in sorted((IMG/'scenes').glob('*.jpg')):
        data=base64.b64encode(file.read_bytes()).decode('ascii')
        o+=f'<image id="pic-{file.stem}" width="474" height="440" href="data:image/jpeg;base64,{data}"/>\n'
    return o+'</defs>\n'
def cat(x,y,s,rot,pose='inspect',body=True,key=None):
    poses={'look':('gaze-l','smile'),'focus':('gaze-r','smile'),'shock':('wide','gasp','sweat'),
           'worry':('nervous','worry','sweat'),'wink':('wink','happy'),'idea':('gaze-l','happy'),
           'inspect':('gaze-l','gasp','lens'),'check':('gaze-l','smile','lens'),'teach':('gaze-r','happy'),'curious':('gaze-r','gasp'),'relief':('wink','smile')}
    features=''.join(map(use,poses[pose]))
    if key:
        features=part(key,features,effect='expression')
    return group((use('body') if body else '')+use('face')+features,x,y,s,rot)
def clip(uid,d,inside):
    return f'<defs><clipPath id="{uid}"><path d="{d}"/></clipPath></defs>\n<g clip-path="url(#{uid})">\n{inside}</g>\n'
def sparkle(x,y,r,fill=None,rot=0):
    return group(path('M0 -47Q1 -5 36 0Q1 2 0 47Q-2 3 -36 0Q-2 -5 0 -47Z',fill or hot,ink,4.5),x,y,r/47,rot)
def exclaim(x,y,s=1,rot=14,fill=None):
    return group(path('M-22 -78H22L10 14H-11Z',fill or base,ink,6)+circle(0,41,15,fill or base,ink,6),x,y,s,rot)
def rayburst(x,y,rx,ry,n,fill,seed=8,var=.16,inner=.59,rot=0,edge='none',sw=0):
    rng=random.Random(seed)
    pts=[]
    for i in range(n*2):
        a=pi*i/n+rot
        r=(inner if i%2 else 1)*rng.uniform(1-var,1+var)
        pts.append(f'{x+r*rx*cos(a):.1f} {y+r*ry*sin(a):.1f}')
    return path('M'+'L'.join(pts)+'Z',fill,edge,sw,'stroke-linejoin="miter"')
def speed(x,y,inner,outer,n=62,fill=None,start=0,end=360,seed=24,width=1.2):
    rng=random.Random(seed)
    pts=''
    for i in range(n):
        a=radians(start+(end-start)*(i+rng.uniform(-.36,.36))/n)
        r=inner*rng.uniform(.74,1.27)
        w=radians(width*rng.uniform(.3,1.52))
        pts+=f'M{x+r*cos(a):.1f} {y+r*sin(a):.1f}L{x+outer*cos(a-w/2):.1f} {y+outer*sin(a-w/2):.1f}L{x+outer*cos(a+w/2):.1f} {y+outer*sin(a+w/2):.1f}Z'
    return path(pts,fill or ink)
def slant(x,y,w,h,skew=16):
    return f'M{x+skew} {y}h{w-skew}l{-skew} {h}h{-w+skew}Z'
def boxdraw(d,inside,uid,bg=None,shadow=8,w=6):
    return group(path(d,ink),shadow,shadow)+path(d,bg or base)+clip(uid,d,inside)+path(d,'none',ink,w)
def band(x,y,w,h,t,size=34,color=None,fg=None,skew=13,outline=0,txlen=0):
    return path(slant(x,y,w,h,skew),color or ink,ink,outline)+code(x+w/2,y+h/2+size*.35,t,size,fg or base,width=txlen,maxw=w-skew-8)
def lensicon(x,y,s,question=False):
    mark=txt(0,10,'?',29,1) if question else path('M-10 0L-3 7L11 -8',stroke=ink,w=5)
    return group(path('M16 15L36 35',stroke=ink,w=15)+path('M18 17L36 35',stroke=hot,w=6)+circle(0,0,25,base,ink,5)+circle(0,0,17,light)+mark,x,y,s,-6)


def badge(page):
    palette = theme(page)
    a = path('M1420 -6H1557L1535 111H1398Z', ink)
    a += txt(1477, 79, str(page), 44, 1, base)
    a += txt(1470, 105, f'จาก {TOTAL}', 27, 1, palette.highlight)
    a += path(slant(1412, -5, 145, 48, 8), palette.accent, ink, 4)
    a += txt(1485, 31, palette.label, 27, 1)
    return group(a, extra=f'data-badge="{page}"')


@cache
def topics():
    """First page and name of each command in the theory part, in teaching order."""
    return tuple((i, p.SECTION.removeprefix('git ')) for i, p in enumerate(pages(), 1)
                 if part_number(i) == 1 and getattr(p, 'SECTION', '').startswith('git '))


def tracker(page):
    """Where this page is among the four commands. Done before the current one, all done in the recap."""
    if part_number(page) != 1:
        return ''
    section = max(i for i, p in enumerate(pages()[:page], 1) if hasattr(p, 'SECTION'))
    a = ''
    for i, (first, name) in enumerate(topics()):
        x, active, done = 46+147*i, first == section, first < section
        color = ink if active else MAIN if done else '#6b6876'
        a += path(slant(x, 3, 140, 36, 7), theme(page).accent if active else theme(page).tint if done else base,
                  color, 3.5 if active else 2)
        a += txt(x+71, 31, f"{i+1} {name}", 27, 1, color)
    return group(a, extra=f'data-topic="{section}"')


def header(title, page, length, fs=65, step='', width=0):
    palette=theme(page)
    o=rect(0,0,1600,900,base)
    o+=path('M-4 -3H1606V42L0 125Z',f'url(#{palette.screen})',extra='opacity=".32"')
    o+=path(f'M-4 92L{length} 67l-23 44L-4 138Z',palette.accent)
    o+=path(f'M{length+12} 67l23 -1l-22 44l-25 1Z',palette.accent)
    o+=txt(53,112,title,fs,1,ink,'start',base,11,maxw=1190 if step else 1280,width=width)
    if step:
        o+=path('M1278 37L1445 32L1427 95L1266 100Z',palette.tint,ink,4)
        o+=code(1344,80,step,32,ink)
    return o+tracker(page)+badge(page)


def footer():
    # The frame supplies the part colour, even on pages with a custom header.
    edge='M-5 792L1606 744V905H-5Z'
    return path(edge,'currentColor',ink,6)+path(edge,'url(#dot)',extra='opacity=".42"')


def speech(x, y, width, text, fs=36, tail=.83, question=False, delay=0, key='speech'):
    t=round(width*tail)
    outline=f'M68 0H{t-48}Q{t+10} 0 {t+55} -37L{t+25} 0H{width-68}C{width+25} 0 {width+25} 109 {width-68} 109H68C-24 109 -24 0 68 0Z'
    a=group(path(outline,ink),5,6)+path(outline,base,ink,5.5)
    icon = lensicon(62,51,1.05,question)
    lines=text.split('\n')
    baseline=55+fs*.34-(len(lines)-1)*fs*.62
    label=''.join(txt((width+74)/2,baseline+i*fs*1.24,line,fs,maxw=width-148) for i,line in enumerate(lines))
    a+=part(key,icon+label,delay)
    return group(a,x,y)


def takeaway(text,width=1340,fs=36,tail=.83,question=False,delay=0):
    return footer()+speech((1600-width)//2,755,width,text,fs,tail,question,delay)


def cover_panel(d,x,y,scale=1):
    # A closed comic panel. No hints about the answer underneath.
    art=path(d,'url(#screen)',extra='opacity=".20"')
    q=rayburst(0,0,154,139,13,base,seed=30,var=.12)
    q+=txt(4,61,'?',166,1,ink,stroke=ink,sw=10)
    q+=txt(0,53,'?',166,1,accent,stroke=ink,sw=9)
    q+=sparkle(98,6,25,ink)+sparkle(-89,-43,18,accent)
    return path(d,light,ink,5)+art+group(q,x,y,scale,-8)


def chevron(x,y,color=hot):
    return group(path('M0 -15l15 15 -15 15M21 -15l15 15 -15 15',stroke=color,w=6),x,y)
