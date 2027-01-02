"""Data-driven Git graph. Geometry is in canvas units, independent of the deck."""
from dataclasses import dataclass
from math import atan2, degrees, hypot
from art import (MAIN, SIDE, VIOLET, HEAD, EDGE, ACTIVE, NAVY, WHITE,
                 circle, rect, path, group, code, part, rayburst, sparkle)

# node -> (short id, visible parent or parents, lane colour)
# A node shows the part of its name before '@': '7@lab' is drawn as 7.
HISTORY = {
    '1': ('c52faaa', None, MAIN),
    '2': ('2be8021', '1', MAIN),
    '3': ('e2c0658', '2', MAIN),
    '4': ('fb272e4', '3', MAIN),
    '5': ('5687d52', '4', MAIN),
    '6': ('e39464d', '5', MAIN),
    'A1': ('fbcc0c8', '4', SIDE),
    'A2': ('c62c1b2', 'A1', SIDE),
    'A3': ('c5a6871', 'A2', SIDE),
    'X': ('3e0d9a1', '4', VIOLET),
    # theory: revert, tag and hotfix (data/theory2.txt)
    '7': ('f25d8a7', '6', MAIN),
    '8': ('7b804db', '7', MAIN),  # opening story (data/story.txt): the commit that misreads the letter
    '9': ('7e34082', '8', MAIN),
    'R@9': ('9fd20f3', '9', MAIN),
    'R': ('bd41bc9', '6', MAIN),
    'R@7': ('f4b085c', '7', MAIN),
    '+@R': ('4167e84', 'R@9', MAIN),     # Reapply (data/case.txt)
    'C': ('b9f874b', '9', MAIN),         # revert of commit 5 after a conflict
    'F': ('766a1cb', '6', SIDE),
    'M': ('c46bba0', ('7', 'F'), MAIN),
    # theory: join, split and move a commit (data/theory3.txt)
    'S': ('2eb3b30', '4', SIDE),        # A1, A2 and A3 joined on add-area
    'U@6': ('0006140', '6', MAIN),      # two subjects in one commit ...
    'U1@split': ('044765d', '6', MAIN),  # ... split into two
    'U2@split': ('b0dfb28', 'U1@split', MAIN),
    'D@6': ('cd028e5', '6', SIDE),      # made on main by mistake
}
HISTORY |= {
    # theory: git reset from commit 6 (data/theory4.txt)
    '6′@new': ('d149735', '5', MAIN),    # commit 6 again with a better message
    'W1@6': ('9e36ba7', '6', MAIN), 'W2@6': ('eebb2fe', 'W1@6', MAIN), 'W3@6': ('cdc7cfd', 'W2@6', MAIN),
    'S@6': ('3f32a89', '6', MAIN),      # the three joined
    'T@6': ('29bb96e', '6', MAIN),      # to be thrown away
    # theory: tag and hotfix after the revert (data/theory5.txt)
    'N': ('9c54d44', 'R@9', MAIN), 'F@R': ('21ab2fe', 'R@9', SIDE), 'M@N': ('8abe621', ('N', 'F@R'), MAIN),
}
# LAB commits on main, in order (rec/lab1-4.rec.json)
LAB_MAIN = ['ce1bbec', 'a0b5544', '22034dd',                                  # LAB 1: 7-9
            '68884da', '35a5f36', 'fb2dd8b', 'cefd48a',                       # LAB 2: 10-13
            '71b141e', '933f8a6', 'f7bd365', 'bacf066', 'b03bc09', 'ddd3583', '880d680',  # LAB 3: 14-20
            '5cd60c7']                                                        # LAB 4: 21
for n, sha in enumerate(LAB_MAIN, 7):
    HISTORY[f'{n}@lab'] = (sha, '6' if n == 7 else f'{n-1}@lab', MAIN)
HISTORY |= {
    'W1': ('fb7c828', '10@lab', MAIN), 'W2': ('ee66250', 'W1', MAIN), 'W3': ('95d7ed3', 'W2', MAIN),
    'U': ('4537d98', '11@lab', MAIN),
    'D': ('0952b96', '13@lab', SIDE), 'T': ('027a41d', '13@lab', MAIN),
    'F@lab': ('16bdbb2', '20@lab', SIDE),
    'M@lab': ('7463f27', ('21@lab', 'F@lab'), MAIN),
    '22@lab': ('3794896', 'M@lab', MAIN),
}
PALE = {MAIN:'#eaf6f3', VIOLET:'#f3ecf9', SIDE:'#e8f2f9'}
HALO = {MAIN:'#dfefed', VIOLET:'#efe8f8', SIDE:'#e1eff9'}


@dataclass(frozen=True)
class Commit:
    name: str
    x: int
    y: int
    r: int = 32
    fs: int = 22
    new: bool = False


@dataclass(frozen=True)
class Branch:
    name: str
    target: str
    x: int
    y: int
    w: int = 136
    h: int = 54
    fs: int = 28


@dataclass(frozen=True)
class Head:
    target: str  # a branch name or a commit name for detached HEAD
    x: int
    y: int
    w: int = 142
    h: int = 62
    fs: int = 35
    delay: int = 0


def line(xs, y, r=32, first=1, fs=22):
    return [Commit(str(n), x, y, r, fs) for n,x in enumerate(xs,first)]


def arrow(x1,y1,x2,y2,color,w=4.6,tip=17):
    angle=degrees(atan2(y2-y1,x2-x1))
    length=hypot(x2-x1,y2-y1)
    assert length>=14, (x1,y1,x2,y2)
    h=min(tip,length*.55)
    shaft=path(f'M{-length:.2f} 0H{-h*.68:.2f}',stroke=color,w=w,extra='stroke-linecap="butt"')
    end=path(f'M0 0L{-h} {-h/2}L{-h*.77} 0L{-h} {h/2}Z',color)
    return group(shaft+end,x2,y2,1,angle)


def fork(a,b,c):
    """Route an edge between two rows, up or down. Both endpoints lie on node rims."""
    s=1 if b.y<a.y else -1
    x0,y0=a.x+.707107*a.r,a.y-s*.707107*a.r
    xt,yt=b.x-.819152*b.r,b.y+s*.573576*b.r
    x3,y3=xt-11*.819152,yt+s*11*.573576
    bend=min((x3-x0)*.77,abs(y0-y3)*.62)
    curve=f'M{x0:.2f} {y0:.2f}C{x0+bend:.2f} {y0-s*bend*.54:.2f} {x3-bend:.2f} {y3+s*bend*.7:.2f} {x3:.2f} {y3:.2f}'
    return path(curve,stroke=c,w=4.8)+group(path('M0 0L-16 -8L-12 0L-16 8Z',c),xt,yt,1,-35*s)


def node(n):
    x,y,r=n.x,n.y,n.r
    sha,_,c=HISTORY[n.name]
    halo=circle(x,y,r+5,HALO[c])
    if n.new:
        halo+=rayburst(x,y,r+25,r+25,13,'#e2d5f3',seed=72,var=.08,inner=.63,rot=.18)
        halo+=sparkle(x+44,y-39,15,'#fdb33f',-9)+sparkle(x+61,y-22,8,VIOLET)
    o=circle(x,y,r,c)+circle(x,y,r-4,'none',WHITE,2,'stroke-opacity=".42"')
    label=n.name.split('@')[0]
    fs=round(r*(.94 if len(label)==1 else .82))
    o+=code(x,y+fs*.35,label,fs,WHITE)
    o+=code(x,y+r+n.fs+(23 if n.new else 12),sha,n.fs,c)
    return halo,group(o,extra=f'data-commit="{n.name}"')


def tag(b,current):
    x,y,w,h,fs=b.x,b.y,b.w,b.h,b.fs
    color=HISTORY[b.target][2]
    stroke,fg,bg=(EDGE,NAVY,ACTIVE) if current else (color,color,PALE[color])
    o=rect(x-w/2,y-h/2,w,h,bg,stroke,3,9)
    if current:
        o+=rect(x-w/2-6,y-h/2-6,w+12,h+12,'none',EDGE,2.3,14,'stroke-dasharray="6 6"')
    label=('* ' if current else '')+b.name
    return o+code(x,y+fs*.35,label,fs,fg,maxw=w-10)


def badge(h):
    x,y,w,t=h.x,h.y,h.w,h.h
    return (rect(x-w/2-5,y-t/2-5,w+10,t+10,WHITE,r=t/2+5)
            +rect(x-w/2,y-t/2,w,t,HEAD,'#42070c',4.5,t/2)
            +rect(x-w/2+3,y-t/2+3,w-6,t-6,'none','#ec493b',2,t/2-3)
            +code(x,y+h.fs*.35,'HEAD',h.fs,WHITE,maxw=w-14))


def connect(start,target,color,active=False,pointing_at_active=False):
    """Pointers are orthogonal. Trim each end to its visible boundary."""
    horizontal=start.y==target.y
    assert horizontal or start.x==target.x, (start,target)
    def radius(obj,on):
        if isinstance(obj,Commit):
            return obj.r
        border=2.25 if isinstance(obj,Head) else (7 if on else 1.5)
        return (obj.w if horizontal else obj.h)/2 + border
    dx,dy=target.x-start.x,target.y-start.y
    length=hypot(dx,dy)
    d0=radius(start,active)
    d1=radius(target,pointing_at_active)
    assert length>d0+d1+13, (start,target)
    return arrow(start.x+dx*d0/length,start.y+dy*d0/length,
                 target.x-dx*d1/length,target.y-dy*d1/length,color,
                 5.8 if color==HEAD else 4.6,20 if color==HEAD else 17)


def graph(key,commits,branches,head=None):
    """Draw a frame of history. Adjacency and the active branch follow the data."""
    nodes={n.name:n for n in commits}
    refs={b.name:b for b in branches}
    assert len(nodes)==len(commits) and len(refs)==len(branches)
    assert nodes.keys().isdisjoint(refs)
    current=head.target if head and head.target in refs else None
    background=edges=labels=''
    for n in commits:
        _,parents,color=HISTORY[n.name]
        halo,body=node(n)
        edge=''
        for parent in (parents if isinstance(parents,tuple) else (parents,)):
            if parent in nodes:
                a=nodes[parent]
                edge+=connect(a,n,color) if a.y==n.y else fork(a,n,color if parents==parent else HISTORY[parent][2])
        background+=halo
        edges+=part(key+'-edge-'+n.name,edge)
        labels+=part(key+'-node-'+n.name,body)
    for b in branches:
        active=b.name==current
        color=EDGE if active else HISTORY[b.target][2]
        ref=connect(b,nodes[b.target],color,active)+tag(b,active)
        labels+=part(key+'-branch-'+b.name,group(ref,extra=f'data-branch="{b.name}" data-target="{b.target}"'))
    if head:
        target=(refs|nodes)[head.target]
        pointer=connect(head,target,HEAD,pointing_at_active=current is not None)
        item=group(badge(head),extra=f'data-head="{head.target}" data-x="{head.x}" data-y="{head.y}"')
        labels+=part(key+'-head',item,head.delay,'move')
        labels+=part(key+'-pointer',pointer,head.delay+120)
    return f'<g data-graph="{key}">{background}{edges}{labels}</g>\n'
