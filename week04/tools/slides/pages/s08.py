from art import *
from graph import Branch, Commit, Head, line, graph
from panels import file_frame, graph_frame
from sources import AREAS, output

TITLE = 'เมื่อย้าย HEAD ด้วย git switch สิ่งใดเปลี่ยนไป?'
QUESTION = 'เหตุใด 10500 Bang Rak จึงไม่ปรากฏเมื่ออยู่ที่ add-area'
ANSWER = 'commit 5 เพิ่มบรรทัดนี้ใน main หลังจาก add-area แยกออกไปแล้วที่ commit 4'
STEPS = 3
CAPTIONS = ['เมื่อย้ายไป add-area บรรทัดใดจะเปลี่ยนไป',
            'HEAD และ Working Directory เปลี่ยน แต่ branch pointer ทั้งสองคงเดิม',
            'commit ทั้งสามยังอยู่ใน add-area แม้ไม่ปรากฏใน Working Directory']

# Page 7 uses the same map. Only HEAD and the active tag change between frames.
MAIN_LINE = line([115,228,341,454,648,883],595,35,fs=23)
AREA_LINE = [Commit('A1',587,386,35,23), Commit('A2',704,386,35,23),
             Commit('A3',883,386,35,23)]
BRANCHES = [Branch('main','6',883,503,138,50,30),
            Branch('add-area','A3',883,243,200,54,30)]
ON_MAIN = Head('main',659,503,124,54,33)
ON_AREA = Head('add-area',600,243,124,54,33)


def render(step):
    o=header(TITLE,int(__name__[-2:]),1225,55,f'{step}/{STEPS}')
    a=part('origin',txt(298,286,'เริ่มจาก add-area' if step==3 else 'เริ่มจาก main',35,1))
    if step==1:
        a+=cover_panel(slant(86,315,430,112),301,371,.34)
    else:
        command='git switch add-area' if step==2 else 'git switch main'
        a+=part('command',band(86,327,430,88,command,33))
    a+=graph('switch',MAIN_LINE+AREA_LINE,BRANCHES,ON_AREA if step==2 else ON_MAIN)
    rows=AREAS if step==2 else output('switch','cat postcodes.txt',step)
    origins=[n.name for n in AREA_LINE] if step==2 else []
    b=file_frame(rows,['look','wink','idea'][step-1],'Working Directory',origins=origins)
    return o+graph_frame(a)+b+takeaway(CAPTIONS[step-1],1340,35,.81,step==1)
