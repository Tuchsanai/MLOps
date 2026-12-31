from art import *
from graph import Branch, Commit, Head, graph, line

TITLE = 'การ commit ในสถานะ detached HEAD'
QUESTION = 'กรณีที่ไม่ปรากฏ X แสดงว่า Git ลบ X แล้วหรือไม่'
ANSWER = 'ยังไม่ถูกลบทันที สามารถค้นหารหัสได้จาก git reflog'
STEPS = 3
CAPTIONS = ['หลังกลับไปที่ main คำสั่ง git log --oneline --all จะแสดง X หรือไม่',
            'ไม่มี branch ใดชี้ไปยัง X จึงไม่ปรากฏใน history',
            'ควรสร้าง branch ก่อน commit เพื่อให้มี pointer อ้างอิง X']


def detached(after):
    bg='M65 184H789L762 695H38Z'
    a=path('M32 161H790L772 261H33Z','url(#aqua)',extra='opacity=".20"')
    commits=line([121,236,351,466,581,696],547,30,fs=21)
    branches=[Branch('main','6',696,427,98,46,26)]
    if not after:
        head=Head('4',466,394,132,56,33)
        a+=band(89,204,644,72,'git switch --detach HEAD~2',35)
        a+=path('M54 293L317 283L297 475L44 496Z',light)
        a+=path('M54 293L317 283L297 475L44 496Z','url(#white)')
        a+=cat(183,390,.6,3,'check',False)
        a+=sparkle(83,363,22,hot,-5)+sparkle(102,337,11,base,7)
        a+=txt(541,332,'เริ่มจาก main ที่ commit 6',29)
    else:
        commits.append(Commit('X',581,365,33,22,True))
        head=Head('X',375,365,132,56,33)
        a+=band(89,204,351,72,'git commit',38)
        a+=rayburst(148,401,136,107,15,light,seed=11)
        a+=cat(163,406,.68,-8,'shock',False)+exclaim(262,329,.5,16,hot)
        a+=path('M75 285l13 14M96 285l3 12',stroke=ink,w=5)
    a+=graph('detached-'+str(after),commits,branches,head)
    a+=txt(406,664,'มีเพียง HEAD ที่ชี้ commit ใหม่ X' if after else 'HEAD ชี้ commit 4 โดยตรง',31,1)
    return boxdraw(bg,a,f'detached-{after}',WHITE)


COMPARE='M69 164H789L762 698H40Z'


def sequence(with_branch):
    # Keep the commands local to their frame. Common commands share baselines.
    a=path('M46 151H801V226H49Z',light)
    a+=path('M48 151H155L107 227H48ZM739 151H799V227H700Z','url(#screen)',extra='opacity=".4"')
    a+=txt(424,209,'สร้าง branch ก่อน commit' if with_branch else 'ไม่สร้าง branch ก่อน commit',35,1)
    a+=rect(30,226,760,170,NAVY)
    commands=['git commit','git switch main','git log --oneline --all']
    if with_branch:
        commands.insert(0,'git switch -c open-days')
    for n,cmd in enumerate(commands,1):
        y=261+(n-1)*39 if with_branch else 271+(n-1)*52
        fg='#ffdf88' if with_branch and n==1 else base
        a+=circle(142,y-11,16,fg)+code(142,y-3,str(n),23,NAVY)
        a+=code(179,y,cmd,32,fg,anchor='start')
    return a


def compare(with_branch):
    a=sequence(with_branch)
    commits=line([349,510,681],615,31,first=4,fs=22)
    branches=[Branch('main','6',681,530,128,46,27)]
    if with_branch:
        commits.append(Commit('X',510,471,30,21))
        branches.append(Branch('open-days','X',356,471,165,47,24))
    else:
        a+=txt(427,489,'ไม่มี branch ใดชี้ X',30)
    a+=graph('log-'+str(with_branch),commits,branches,Head('main',681,446,120,50,30))
    a+=path('M50 396H264L239 703H16Z',accent)
    a+=path('M50 396H264L239 703H16Z','url(#dot)',extra='opacity=".38"')
    a+=clip(f'burst-cut-{with_branch}','M0 396H260V695H0Z',rayburst(151,541,130,113,14,base,seed=48,var=.2))
    a+=cat(147,533,.71,4 if with_branch else -5,'wink' if with_branch else 'worry')
    a+=sparkle(236,431,18,hot,10)+sparkle(205,418,11,base) if with_branch else exclaim(236,428,.36,18)
    a+=path('M73 604H248L236 674H58Z',ink,base,4)
    a+=txt(152,652,'พบ X' if with_branch else 'ไม่พบ X',35,1,base)
    a+=use('paw',90,605,.51,-7)+use('paw',216,605,.51,10)
    return boxdraw(COMPARE,a,f'log-box-{with_branch}',WHITE)


def render(step):
    o=header(TITLE,int(__name__[-2:]),1155 if step==1 else 950,61 if step==1 else 50,f'{step}/{STEPS}')
    if step==1:
        o+=detached(False)+group(detached(True),764)
    else:
        o+=path(slant(997,29,252,105),NAVY)
        o+=txt(1126,74,'เริ่มจาก HEAD',30,1,base,maxw=218)
        o+=txt(1120,113,'ที่ commit 4',30,1,base,maxw=218)
        o+=compare(False)
        if step==2:
            right=cover_panel(COMPARE,411,365,1.23)
            right+=txt(411,588,'หากสร้าง branch ก่อน commit',36,1,stroke=base,sw=8,maxw=652)
            right+=txt(411,641,'ผลจะต่างกันอย่างไร',36,1,stroke=base,sw=8,maxw=652)
        else:
            right=part('with-branch',compare(True),0,'reveal')
        o+=group(right,764)
    return o+takeaway(CAPTIONS[step-1],1380,34,.83,step==1)
