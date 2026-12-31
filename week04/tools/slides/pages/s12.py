from art import *
from graph import Commit, Branch, Head, graph, line
from sources import output

TITLE = 'หาก commit ไปแล้วโดยไม่มี branch จะกู้คืนได้อย่างไร?'
QUESTION = 'หาก HEAD ยังอยู่ที่ X ควรใช้คำสั่งใด'
ANSWER = 'git switch -c keep-days เพื่อสร้าง branch ที่ตำแหน่งปัจจุบัน'
STEPS = 2
CAPTIONS = ['ข้อมูลใดในข้อความนี้ใช้กู้คืน commit ได้',
            'สร้าง branch ให้ชี้ไปยังรหัส commit เพื่อให้ X กลับสู่ history']


def warning(recovered):
    frame='M68 179H882L856 695H41Z'
    a=path('M69 174H890V428H47Z','url(#white)')
    a+=band(109,253,441,82,'git switch main',39)
    a+=cat(690,321,.9,8,'look' if recovered else 'curious',key='search')
    a+=sparkle(554,211,24,accent,-4) if recovered else exclaim(552,224,.43,-14,base)
    a+=rect(34,405,850,298,ink)
    a+=use('paw',598,408,.95,-5)+use('lens',690,321,.9,8)
    warning=output('commit there','git switch main')
    first,second=warning[0].split(' behind')
    rows=[first,'behind'+second,warning[1]]
    for i,row in enumerate(rows):
        a+=code(95,466+i*46,row,30,base,anchor='start',maxw=721)
    sha,message=warning[3].strip().split(' ',1)
    if recovered:
        a+=part('marked',rect(139,603,161,64,'#ffda72',r=6))
    a+=code(148,648,sha,34,ink if recovered else base,anchor='start')
    a+=code(314,648,message,34,base,anchor='start')
    return boxdraw(frame,a,'warning',light)


def render(step):
    o=header(TITLE,int(__name__[-2:]),1225,51,f'{step}/{STEPS}',width=1145)
    frame='M911 179H1557L1530 695H885Z'
    a=path('M890 180H1565L1557 221L906 275Z','url(#aqua)',extra='opacity=".23"')
    commits=line([1001,1216,1431],559,39,first=4,fs=25)
    branches=[Branch('main','6',1431,448,150,56,32)]
    if step==2:
        a+=part('rescue-command',band(923,205,610,73,'git branch keep-days 3e0d9a1',32))
        commits.append(Commit('X',1216,378,36,24))
        branches.append(Branch('keep-days','X',1037,378,199,55,29))
    else:
        a+=group(txt(0,47,'?',138,1,NAVY,stroke=WHITE,sw=9),1120,357,1,-8)
    a+=graph('recovered',commits,branches,Head('main',1431,343))
    return o+warning(step==2)+boxdraw(frame,a,'rescue',WHITE)+takeaway(CAPTIONS[step-1],1350,37,question=step==1)
