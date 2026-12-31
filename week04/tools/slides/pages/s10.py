from math import atan2, degrees
from art import *
from graph import Head, graph
from pages.s08 import MAIN_LINE, AREA_LINE, BRANCHES, ON_MAIN
from panels import file_frame, graph_frame
from sources import output

TITLE = 'HEAD ชี้ไปยัง commit โดยตรงได้หรือไม่?'
QUESTION = 'ขณะ HEAD ชี้ A2 คำสั่ง git log --oneline จะแสดง commit 5 และ 6 หรือไม่'
ANSWER = 'ไม่แสดง เพราะเริ่มไล่ history จาก A2 ผ่าน A1 ไปยัง commit 4'
STEPS = 5
CAPTIONS = ['HEAD~2 หมายถึง commit ใด',
            'สถานะนี้เรียกว่า detached HEAD และไม่ใช่ข้อผิดพลาด',
            'HEAD ชี้ไปยัง commit ใน branch อื่นได้เช่นกัน',
            'ไฟล์เปลี่ยนตาม commit ที่ HEAD ชี้ ส่วน branch pointer คงเดิม',
            'ตรวจสอบ version เดิมแล้ว กลับด้วย git switch main']
COMMANDS = ['git switch --detach HEAD~2', 'git switch --detach HEAD~2',
            'git switch --detach add-area~2', 'git switch --detach add-area~1',
            'git switch main']
FILES = [output('switch','cat postcodes.txt'), output('detach','cat postcodes.txt'),
         *[output('detach other branch','cat postcodes.txt',i) for i in (1,2,3)]]


def count_back(lane,steps):
    result=''
    for i in range(1,steps+1):
        start,end=lane[-i],lane[-i-1]
        # Stay inside the fork as the last hop reaches the upper right rim of 4.
        fork=end.name=='4'
        angle=radians(23 if fork else 46)
        x=end.x+end.r*cos(angle)
        y=end.y-end.r*sin(angle)
        cx=(end.x+start.x)/2+(16 if fork else 0)
        cy=end.y-66
        # Trim the curve behind the arrowhead and point along its final tangent.
        r=start.r*cos(radians(45))
        control_y=2*cy-end.y+26
        direction=atan2(y-control_y,x-cx)
        arc=path(f'M{start.x-r} {start.y-r} Q{cx} {control_y} {x-12*cos(direction)} {y-12*sin(direction)}',stroke=NAVY,w=4)
        arc+=group(path('M0 0L-16 -8L-12 0L-16 8Z',NAVY),x,y,1,degrees(direction))
        arc+=circle(cx,cy,24,'#fff2cf',NAVY,3)+code(cx,cy+9,'~'+str(i),25,NAVY)
        result+=part('back-'+str(i),arc,(i-1)*145)
    return result


def render(step):
    o=header(TITLE,int(__name__[-2:]),1195,61,f'{step}/{STEPS}')
    command=COMMANDS[step-1]
    if step<5:
        prefix,revision=command.rsplit(' ',1)
        a=path(slant(86,243,426,130),ink)
        a+=code(301,292,prefix,32,base)
        a+=part('command',code(296,349,revision,43,'#ffda83'))
    else:
        a=part('command',band(86,267,426,82,command,38))
    a=group(a,extra=f'aria-label="{command}"')
    head=ON_MAIN
    origins=[]
    if step==2:
        head=Head('4',MAIN_LINE[3].x,419,124,54,33,delay=275)
    elif step in (3,4):
        visited=AREA_LINE[:step-2]
        target=visited[-1]
        head=Head(target.name,target.x,243,124,54,33,delay=275 if step==3 else 135)
        origins=[n.name for n in visited]
    a+=graph('detach',MAIN_LINE+AREA_LINE,BRANCHES,head)
    if step in (2,3,4):
        a+=count_back(MAIN_LINE if step==2 else AREA_LINE,1 if step==4 else 2)
    b=file_frame(FILES[step-1],['look','idea','look','idea','relief'][step-1],
                 'Working Directory',True,origins=origins)
    return o+graph_frame(a)+b+takeaway(CAPTIONS[step-1],1390,34,.82,step==1)
