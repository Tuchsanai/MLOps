from art import *
from graph import Branch, tag
from panels import DIAGRAM, PAPER
from sources import output, POSTCODES, PHAYA

TITLE = 'หากมีการแก้ไขที่ยังไม่ได้ commit จะสลับ branch ได้หรือไม่?'
QUESTION = 'git stash เก็บไฟล์ใหม่ที่ยังไม่เคย git add หรือไม่'
ANSWER = 'ไม่เก็บ ต้องใช้ git stash -u'
STEPS = 4
CAPTIONS = ['Git จะดำเนินการอย่างไรกับการแก้ไขนี้',
            'Git ไม่อนุญาตให้สลับ เพราะการแก้ไขจะถูกเขียนทับ',
            'git stash เก็บการแก้ไขไว้ชั่วคราว จึงสลับ branch ได้',
            'git stash pop นำการแก้ไขกลับสู่ Working Directory']


def console(step):
    a=''
    if step==3:
        a+=band(99,204,305,66,'git stash',35,base,ink)+chevron(435,236)
        a+=band(496,204,365,66,'git status',35,base,ink)
    elif step==4:
        a+=band(99,204,443,66,'git switch add-area',33,base,ink)+chevron(566,236)
        a+=band(625,204,346,66,'git switch main',32,base,ink)
        a+=band(99,296,340,66,'git stash pop',34,base,ink)
        a+=code(161,422,output('stash','git stash pop')[4].strip(),30,'#ffda83',anchor='start')
        return a
    else:
        a+=band(99,204,392 if step==1 else 528,66,'git status' if step==1 else 'git switch add-area',35,base,ink)
    if step==2:
        error=output('stash','git switch add-area')
        first,second=error[0].split(' would')
        lines=[first,'would'+second,error[1].strip(),error[-1]]
        for j,content in enumerate(lines):
            a+=code(108+(60 if j==2 else 0),312+39*j,content,28,base if j in (1,2) else '#ffda83',anchor='start',maxw=851)
    elif step==3:
        result=output('stash','git status',2)
        a+=code(108,333,result[0],30,base,anchor='start')
        a+=code(108,399,result[1],33,'#97f6d2',anchor='start')
    else:
        result=output('stash','git status')
        a+=code(108,333,result[1],30,base,anchor='start')
        a+=code(168,399,result[4].strip(),30,'#ffda83',anchor='start')
    return a


def drawer(step):
    # A single sheet travels from the working directory to the open drawer and back.
    b=rayburst(1293,400,331,289,18,base,seed=11,inner=.69)+speed(1300,400,193,547,48)
    b+=cat(1212,336,1.01,-7,['focus','worry','teach','wink'][step-1],key='keeper')
    if step==2:
        b+=exclaim(1442,293,.76,15,base)
    elif step in (3,4):
        b+=sparkle(1466,296,34,base,-4)+sparkle(1434,264,16,hot,4)
    b+=path('M1102 555L1155 497H1438L1482 555V698H1102Z',NAVY,ink,6)
    b+=path('M1102 555L1155 497H1438L1482 555Z','#a5cee0',ink,5)
    # Waiting, filing, or retrieving the same edit.
    card=path('M-118 -66H80L118 -28V85H-118Z',base,ink,6)
    card+=path('M80 -66V-28H118Z',light,ink,4)
    card+=path('M-95 -34H20M-95 -11H39',stroke=ink,w=5)
    card+=rect(-101,11,206,42,hilite)
    card+=path('M-86 31h20M-76 21v20M-48 31H86',stroke=ink,w=5)
    card+=use('paw',-71,-64,.88,-17)
    x,y,r=[(1384,454,9),(1384,454,9),(1318,519,4),(1366,445,-7)][step-1]
    position=f'data-x="{x}" data-y="{y}" data-angle="{r}"'
    b+=part('sheet',group(card,x,y,.91,r,position),40,'move')
    b+=path('M1102 555H1233L1243 572H1340L1351 555H1482V710H1102Z',hot,ink,6)
    b+=rect(1216,586,149,17,ink,r=8)
    if step==3:
        b+=part('stash-label',rect(1140,615,309,60,base,ink,4,6)+code(1295,657,'stash@{0}',38),200)
        b+=path('M1450 389V488M1436 470L1450 488L1464 470',stroke=ink,w=7)
    elif step==4:
        b+=path('M1502 506V407M1489 426L1502 407L1515 426',stroke=ink,w=7)
    b+=use('paw',1155,560,1.03,-12)
    return boxdraw(PAPER,b,'stash-art',accent)


def render(step):
    o=header(TITLE,int(__name__[-2:]),1226,47,f'{step}/{STEPS}',width=1150)
    a=rect(35,174,990,280,ink)+part('terminal',console(step))
    a+=tag(Branch('main','6',263,508,159,51,33),True)
    a+=txt(263,600,'Working Directory',34,1)
    a+=code(263,650,'postcodes.txt',32,NAVY)
    a+=path('M471 480V668',stroke=ink,w=3)
    for j,t in enumerate(POSTCODES[:3]):
        a+=code(552,508+49*j,t,34,anchor='start')
    if step!=3:
        addition=path('M495 626L954 622L949 669L498 674Z',hilite)
        addition+=path('M512 649h22M523 638v22',stroke=ink,w=4)
        addition+=code(552,659,PHAYA,34,anchor='start')
        a+=part('uncommitted',addition,135)
    return o+boxdraw(DIAGRAM,a,'stash-left',WHITE)+drawer(step)+takeaway(CAPTIONS[step-1],1290,37,question=step==1)
