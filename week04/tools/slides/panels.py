"""Repeated two-panel layout and a working-directory prop."""
from art import *
from sources import POSTCODES

DIAGRAM='M68 182H1016L989 693H41Z'
PAPER='M1045 182H1559L1531 693H1017Z'


def graph_frame(content):
    dots=path('M414 177H991L672 263H392ZM775 696L1018 616V714Z','url(#aqua)',extra='opacity=".24"')
    return boxdraw(DIAGRAM,dots+content,'timeline',WHITE)


def file_frame(count,pose,caption,lens=False,*,origins=()):
    """Accept the original POSTCODES count or transcript rows with labels for the last lines."""
    legacy=isinstance(count,int)
    rows=POSTCODES[:count] if legacy else count
    first_marked=len(rows)-len(origins)
    x,first_y,spacing=(1130,499,39) if legacy else (1149,477,36)
    b=rayburst(1308,375,354,264,18,base,seed=15)+speed(1306,391,152,605,64,width=1.32)
    b+=cat(1307,303,.91,4,pose,key='reader')
    b+=sparkle(1146,267,31,base,6)+sparkle(1472,234,22,hot,8)
    if lens:
        b+=use('lens',1307,303,.91,4)
    b+=rect(1065,390,437,362,base,ink,5)
    b+=use('paw',1120,392,1,-16)
    if not lens:
        b+=use('paw',1445,390,1,15)
    b+=code(1283,447 if legacy else 437,'postcodes.txt',32)
    b+=path('M1094 461H1475' if legacy else 'M1094 448H1475',stroke=ink,w=3)
    if legacy and count==4:
        b+=part('highlight',path('M1085 585L1484 579L1479 623L1091 627Z',hilite)+path('M1098 605h19M1107.5 595.5v19',stroke=ink,w=4))
    for i,line in enumerate(rows):
        y=first_y+spacing*i
        j=i-first_marked
        if j>=0:
            mark=path(slant(1083,y-25,400,33,6),hilite)
            mark+=rect(1090,y-25,48,33,SIDE,r=7)+code(1114,y,origins[j],24,WHITE)
            b+=part('origin-'+str(i),mark,110+75*j)
        row=code(x,y,line,29,anchor='start')
        b+=part('line-'+str(i),row,110+75*max(j,0))
    b+=path('M1094 636H1475',stroke=ink,w=2.5)
    b+=part('caption',txt(1284,675,caption,28,width=399 if len(caption)>24 else 0,maxw=414))
    return boxdraw(PAPER,b,'file-frame',accent)
