from art import *
from graph import Commit, Branch, Head, graph

TITLE = 'สรุป: การเลือกคำสั่งย้าย HEAD'
QUESTION = 'หากมีการแก้ไขค้างอยู่ก่อนใช้คำสั่งเหล่านี้ ควรดำเนินการอย่างไร'
ANSWER = 'commit หรือใช้ git stash ก่อน'
STEPS = 1
ROWS = [
    ('ตรวจสอบ version เดิม','git switch --detach fb272e4','commit โดยตรง'),
    ('พัฒนาต่อจาก version เดิม','git switch -c open-days','branch ใหม่'),
    ('กลับสู่งานปัจจุบัน','git switch main','main')
]


def vignette(i):
    if i==0:
        b=rect(-270,205,537,264,'url(#white)')
        b+=cat(-20,353,.88,5,'check')+sparkle(-176,312,31,hot)+sparkle(160,299,23,base,7)
        b+=use('paw',-130,415,.82,-17)
    elif i==1:
        b=speed(-32,408,175,460,56,width=1.45)
        b+=cat(-48,354,.85,-5,'teach')
        b+=path('M92 460L125 255',stroke=ink,w=11)+path('M92 460L125 255',stroke=base,w=3)
        b+=path('M125 254L224 315L110 347Z',hot,ink,5)
        b+=use('paw',97,403,.91,-58)+use('paw',-152,420,.84,12)
        b+=sparkle(-193,299,24,base)
    else:
        b=rect(-270,210,543,239,'url(#dot)',extra='opacity=".3"')
        b+=rayburst(26,380,246,186,17,base,seed=21)
        b+=cat(48,349,.87,5,'wink')
        # A return arrow next to the cat
        b+=path('M-201 294L-135 243V273Q-80 276 -84 334Q-101 303 -135 313V345Z',base,ink,6)
        b+=use('paw',-72,418,.86,-15)+use('paw',151,418,.83,12)
        b+=sparkle(193,302,25,hot)
    return b


def panel(i):
    purpose,command,_=ROWS[i]
    bg='M-229 224H254L229 700H-254Z'
    a=vignette(i)
    a+=rect(-266,436,532,276,WHITE)
    a+=rect(-266,433,532,72,NAVY)
    a+=code(0,480,command,30 if i==0 else 32,base,width=440 if i==0 else 0,maxw=452)
    target='6' if i==2 else '4'
    commits=[Commit(target,160,588,34,22)]
    if i==0:
        branches=[]
        head=Head(target,-117,588,136,57,33)
    else:
        branch='main' if i==2 else 'open-days'
        branches=[Branch(branch,target,9,588,176 if i==1 else 136,48,24 if i==1 else 27)]
        head=Head(branch,-166,588,114,51,29)
    a+=graph('choice-'+str(i),commits,branches,head)
    return txt(3,198,purpose,34,1,maxw=482)+boxdraw(bg,a,'summary-'+str(i),[light,light,hot][i])


def render(step):
    o=header(TITLE,int(__name__[-2:]),980,61)+footer()
    for i,x in enumerate([286,800,1314]):
        o+=group(panel(i),x)
        o+=speech(x-203+(1-i)*25,753,406,'HEAD ชี้ไปยัง\n'+ROWS[i][2],32,.63,key='outcome-'+str(i))
    return o
