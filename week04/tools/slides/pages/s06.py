from art import *

TITLE = 'ควรใช้คำสั่งใดในแต่ละสถานะ?'
QUESTION = 'เหตุใดการเปลี่ยนแปลงที่ push แล้วจึงใช้คำสั่งต่างจากงานที่อยู่ในเครื่อง'
ANSWER = 'ผู้ร่วมงานอาจมี commit นั้นแล้ว การลบออกจาก history จะทำให้ repository ของแต่ละคนไม่ตรงกัน'
STEPS = 4


def render(step):
    o=header(TITLE,int(__name__[-2:]),987,68,f'{step}/{STEPS}')
    # Same error, different state. A single circle with a cross appears in all four drawings.
    art0=rect(-216,-170,450,340,'url(#white)')+cat(32,2,1,6,'look')+use('paw',109,110,1,-13)+use('laptop',-41,96,1.05,-2)
    art0+=path('M-166 -36l35 22M-172 -6l32 9M-129 -60l17 31',stroke=ink,w=5)
    art0+=group(circle(0,0,31,art,ink,4)+path('M-12 12L12 -12M-12 -12L12 12',stroke=ink,w=7),-115,-86,1.05,-6)
    art1=rect(-219,-170,440,340,'url(#screen)',extra='opacity=".38"')+cat(-103,6,.73,0,'focus')
    art1+=use('file',74,-41,1.1,13)+use('paw',-1,16,.79,-27)+use('tray',-1,-1)
    art1+=path('M4 -124V-80M-5 -91L4 -78L13 -91M164 -88V-44M152 -57L164 -43L176 -57',stroke=ink,w=5.5)
    art2=speed(15,42,98,382,54,ink,width=1.35)+cat(-62,-5,.94,-6,'wink')
    art2+=use('snapshot',53,28,1.03,10)+use('paw',-45,93,.78,27)+use('paw',141,91,.78,-42)
    art2+=sparkle(114,-111,34,hot,8)+sparkle(150,-78,18,base,-6)
    art3=rect(-210,-160,420,330,'url(#dot)',extra='opacity=".39"')+rayburst(0,40,294,195,19,base,seed=25)
    art3+=use('min',-95,-46,.88,7)+use('kong',105,-46,.86,-6)
    art3+=cat(4,42,.495,3,'worry')+use('screen-base',6,143,.86,-2)
    art3+=use('paw',-94,84,.6,-9)+use('paw',85,84,.6,11)
    art3+=exclaim(9,-89,.57,7,base)
    # The laptop in the shared repository shows the same error.
    art3+=group(circle(0,0,24,art,ink,4)+path('M-10 10L10 -10M-10 -10L10 10',stroke=ink,w=6),-16,119,1,4)
    names=['Working Directory','Staging Area','Local Repository','Remote Repository']
    states=['แก้ไขไฟล์ ยังไม่ได้ stage','stage แล้ว ยังไม่ได้ commit','commit แล้ว ยังไม่ได้ push','push แล้ว']
    commands=['git restore','git restore --staged','git reset','git revert']
    for i,cx in enumerate([224,598,982,1366]):
        w=[352,366,364,368][i]
        d=f'M{-w//2+11} -151h{w}l-22 302h{-w}Z'
        cell=txt(0,-181,names[i],34,1,maxw=w)
        if i>=step:
            cell+=cover_panel(d,0,0,.94)
        else:
            inside=[art0,art1,art2,art3][i]
            image=boxdraw(d,inside,'case'+str(i),[light,base,light,accent][i])
            image+=txt(-1,218,states[i],28,maxw=w+4)
            last=i==3
            strip=band(-w//2-4,248,w+8,70,commands[i],32,hot if last else NAVY,ink if last else base,12,4 if last else 0,330 if i==1 else 0)
            cell+=part('case-'+str(i),image,0,'reveal')+part('command-'+str(i),strip,340,'reveal')
        o+=group(cell,cx,378)
    if step==4:
        return o+footer()+part('case-summary',speech(233,755,1134,'เมื่อ push แล้ว ควรใช้ git revert เพื่อรักษา history เดิม',36,.87),520)
    return o+footer()
