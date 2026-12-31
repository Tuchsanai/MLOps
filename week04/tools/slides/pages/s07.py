from art import *
from graph import Branch, Head, line, graph

TITLE = 'HEAD ชี้ไปยังสิ่งใด?'
QUESTION = 'เมื่อสร้าง commit ใหม่ สิ่งใดเลื่อนตำแหน่ง'
ANSWER = 'branch pointer เลื่อนไปยัง commit ใหม่ ส่วน HEAD ยังชี้ branch เดิม'
STEPS = 2
SECTION = 'HEAD'  # starts here
CAPTIONS = ['HEAD ชี้ไปยัง commit หรือ branch',
            'โดยปกติ HEAD ชี้ไปยัง branch และ branch ชี้ไปยัง commit ล่าสุด']


def render(step):
    o=header(TITLE,int(__name__[-2:]),738,68,f'{step}/{STEPS}')
    frame='M69 178H1550L1523 695H42Z'
    a=path('M46 169H553L429 700H30Z',hot)
    burst=rayburst(292,474,364,367,19,base,inner=.66)+speed(290,465,226,691,59)
    a+=clip('teachBG','M41 175H551L429 699H30Z',burst)
    a+=path('M551 175L429 698',stroke=ink,w=6)
    a+=cat(267,431,1.42,-9,'curious' if step==1 else 'teach',key='presenter')
    a+=sparkle(123,308,31,base,-7)
    a+=path('M360 571L796 330',stroke=ink,w=15)+path('M361 569L795 329',stroke=base,w=5)
    a+=circle(796,330,15,'#ffc140',ink,5)
    a+=use('paw',418,539,1.33,-24)+use('paw',136,674,1.4,10)
    a+=path('M1429 169H1576V325Z','url(#aqua)',extra='opacity=".23"')
    if step==1:
        a+=group(rayburst(0,0,108,98,12,'#fff0c6')+txt(0,38,'?',112,1),946,330,1,9)
    commits=line([581,747,913,1079,1245,1411],545,46,fs=28)
    a+=graph('normal',commits,[Branch('main','6',1411,330,179,75,38)],
             Head('main',946,330,188,81,46) if step==2 else None)
    return o+boxdraw(frame,a,'normalframe',WHITE)+takeaway(CAPTIONS[step-1],1320,37,question=step==1)
