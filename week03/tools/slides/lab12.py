"""LAB 1 and LAB 2 pages, in the order of the LAB guides."""
from deck import *
from deck import _tp,rich
from labs9 import graph,folder,out,scene,opener,qa,rec,C,clean_hash
import html
C['X1']=(clean_hash('lab2',4,3),)+C['X1'][1:]
# ==================== LAB 1 ====================
group('01 LAB 1 · สร้างและสลับ branch')
opener('LAB 1: มินอยากทดลองโมเดล โดยไม่ให้งานของก้องพัง','LAB 1','lab1','ก้องใช้ main ได้ 0.722 ส่วนมินทดลองบน add-scaling ได้ 0.944',
 ['กราฟในหน้า 2–7 เป็นตัวอย่าง จากหน้านี้เรา**เริ่มโปรเจกต์ใหม่เอง**ใน `/workspace/wine-lab`','ก้องใช้โมเดลบน `main` ทุกวัน มินจะลองปรับสเกลบน `add-scaling`','ขั้น 1: พิมพ์ `ssh root@localhost -p 2222` ใน PowerShell เห็น `root@devtools` แปลว่าเข้าแล้ว'],
 [('เข้า devtools','ssh'),('สร้างไฟล์','`params` `train`'),('commit แรก','`git commit`'),('ดู HEAD','`git branch`'),('สร้าง branch','`git branch ชื่อ`'),('ย้าย HEAD','`git switch`'),('ทดลอง','0.944'),('กลับ main','`git checkout`')],
 'เลขในวงกลมของหน้าถัดไปคือเลขขั้นใน LAB จะได้เปิดคู่มือตามได้ทันที',
 q='ก่อนเริ่มต้องตรวจอะไร',a='เข้า devtools แล้ว ตั้ง `user.name` และ `user.email` แล้ว และ `ls /workspace` ยังไม่มีโฟลเดอร์ `wine-lab` ถ้ามีให้เปลี่ยนชื่อเก็บไว้ก่อน รหัส commit ของแต่ละคนจะต่างจากในสไลด์ ให้เทียบข้อความแทน')
TR=rec('lab1')[2]['cmds'][5]['cmd'].split('\n')[1:-1]; T2=rec('lab1')[7]['cmds'][0]['cmd'].split('\n')[1:-1]
def code(L,hl=()): return '\n'.join('<mark>'+html.escape(l,quote=False)+'</mark>' if any(h in l for h in hl) else html.escape(l,quote=False) for l in L)
def win(name,tag_,body): return f'<div class="win"><h4>{name}<span>{tag_}</span></h4><pre>{body}</pre></div>'
W2='<div class="cf"><div>'+win('params.json','เก็บค่า k','<mark>{"k": 5}</mark>')+'<p class="cfn">'+rich('KNN ดูเพื่อนบ้าน **k ตัว** ที่ใกล้ที่สุดแล้วให้โหวตว่าเป็นไวน์ชนิดไหน เก็บ k แยกไว้ในไฟล์นี้ จะได้เปลี่ยนค่าโดยไม่ต้องแก้โค้ด')+'</p></div>'+win('train.py','ฝึกโมเดลแล้วพิมพ์ Accuracy',code(TR,('params.json','KNeighborsClassifier(n','Accuracy')))+'</div>'
EMPTY='<div class="cf one"><div class="big">'+rich('โฟลเดอร์ `wine-lab` เป็น Git repo แล้ว')+'<br>'+rich('แต่**ยังไม่มีไฟล์ และยังไม่มี commit**')+'<small>'+rich('`git init -b main` สร้างโฟลเดอร์ซ่อน `.git` ไว้เก็บประวัติ และตั้งชื่อ branch แรกว่า `main`')+'</small></div></div>'
A=(150,250)
f0='<div class="fold"><div class="fh"><b>wine-lab</b><span>ยังไม่มีไฟล์</span></div><div class="ff"><b>.git</b><span>โฟลเดอร์ซ่อนของ Git</span></div></div>'
one={'n':{'1':A},'b':{'main':('1','r')},'head':'main'}
scene('จุดเริ่มต้น: มีไฟล์อะไรบ้าง ก่อนจะมี commit แรก','LAB 1 ขั้น 2-3',[
 ('2','สร้าง repo',EMPTY,f0+out('lab1',2,[0,1,2,3]),('สร้าง repo ว่าง','ยังไม่มีโนด เพราะยังไม่ได้ commit อะไร','ได้โฟลเดอร์ `wine-lab` ที่ Git ดูแล พร้อม branch ชื่อ `main`')),
 ('2','สร้างสองไฟล์',W2,folder('1','ยังไม่ commit',{'params.json':'new','train.py':'new'}),('มีสองไฟล์แล้ว','ยังไม่มีโนด ไฟล์อยู่ในโฟลเดอร์เฉย ๆ Git ยังไม่ได้บันทึก','`train.py` อ่านค่า k จาก `params.json` แล้วใช้ฝึกโมเดล KNN')),
 ('2','รันก่อนบันทึก',W2,folder('1','ยังไม่ commit',{'params.json':'new','train.py':'new'},acc=True)+out('lab1',2,6),('รันให้ผ่านก่อน','ยังไม่มีโนดเหมือนเดิม การรันไม่ได้บันทึกประวัติ','ทายถูก 0.722 คือราว 72% ใช้เป็นคะแนนเริ่มต้นของทั้งโปรเจกต์')),
 ('3','commit แรก',graph({**one,'new':['1','main'],'act':(['git add params.json train.py','git commit -m "Add KNN baseline"'],'1',-70,-190)}),folder('1','อยู่ที่ <code>main</code>')+out('lab1',3,2),('ได้โนดแรก','ได้ commit 1 ที่เก็บทั้งสองไฟล์ไว้ HEAD ชี้ `main` และ `main` ชี้ 1','จากนี้กลับมาที่รุ่น 0.722 ได้เสมอ')),
],q='ทำไมรันก่อนแล้วค่อย commit',a='commit คือ checkpoint ที่เราตั้งใจกลับมาใช้ จึงควรเป็นรุ่นที่รันได้ เอกสารเก่าเรียก branch แรกว่า `master` ความหมายเหมือน `main`')
A=(150,250); mk={'main':('1','r')}; both={'main':('1','r'),'add-scaling':('1','d')}
g1={'n':{'1':A},'b':mk,'head':'main'}; g2={'n':{'1':A},'b':both,'head':'main'}; g3={'n':{'1':A},'b':both,'head':'add-scaling'}
mark('list'); mark('new'); mark('switch')
scene('สร้าง add-scaling แล้วย้าย HEAD ไปหา','LAB 1 ขั้น 4-6',[
 ('4','ดูว่าอยู่ที่ไหน',graph({**g1,'act':(['git branch'],'main',-40,-120)}),folder('1','อยู่ที่ <code>main</code>')+out('lab1',4,[0,1]),('ดูก่อนเริ่ม','มี branch เดียว HEAD ชี้ `main`','`*` หน้า `main` และไฟล์ `.git/HEAD` บอกตรงกันว่าเราอยู่ที่ `main`')),
 ('5','สร้าง branch',graph({**g2,'new':['add-scaling'],'act':(['git branch add-scaling'],'add-scaling',190,-22)}),folder('1','อยู่ที่ <code>main</code>')+out('lab1',5,[0,1]),('สร้างอย่างเดียว','มีชื่อ `add-scaling` เพิ่ม ชี้ commit 1 เหมือน `main` แต่ HEAD ยังอยู่ที่ `main`','ไฟล์ไม่เปลี่ยน และไม่มีการคัดลอกไฟล์เพิ่ม')),
 ('5','ข้างในคืออะไร',graph({**g2}),folder('1','อยู่ที่ <code>main</code>')+out('lab1',5,[3,4]),('ข้างในของ branch','สองชื่อเก็บรหัสเดียวกัน จึงชี้มาที่โนดเดียวกัน','ที่นี่ Git เก็บรหัสของแต่ละชื่อไว้ในไฟล์เล็ก ๆ บรรทัดเดียว สร้าง branch จึงเร็วและไม่เปลืองที่')),
 ('6','ย้าย HEAD',graph({**g3,'prev':g2,'cmd':['git switch add-scaling']}),folder('1','อยู่ที่ <code>add-scaling</code>')+out('lab1',6,[0,1]),('ย้ายไป `add-scaling`','HEAD ย้ายจาก `main` มาชี้ `add-scaling`','ไฟล์ยังเหมือนเดิม เพราะสอง branch ชี้ commit เดียวกัน')),
],q='ถ้าสร้าง branch แล้วลืม `git switch` งานที่ commit จะไปอยู่ที่ไหน',a='ไปอยู่บน `main` เพราะ commit ใหม่ต่อที่ branch ที่ HEAD ชี้เสมอ จึงควรพิมพ์ `git branch` ดู `*` ก่อน commit')
A,S=(120,330),(330,150); s1={'n':{'1':A,'S1':S},'b':{'main':('1','r'),'add-scaling':('S1','r')}}
g3b={'n':{'1':A},'b':both,'head':'add-scaling'}; NW='<div class="cf two">'+win('train.py เดิม (commit 1)','ใช้ KNN ตรง ๆ',code([l for l in TR if 'neighbors' in l],('KNeighborsClassifier(n',)))+win('train.py ที่มินแก้','ปรับสเกลก่อนเข้า KNN',code([l for l in T2 if any(k in l for k in ('neighbors','pipeline','preprocessing','make_pipeline'))],('pipeline','Scaler')))+'<p class="cfn">'+rich('คอลัมน์ `proline` มีค่าหลักร้อยถึงพัน ส่วน `hue` มีค่าราว 1 KNN วัดระยะทาง คอลัมน์ที่ตัวเลขใหญ่จึงมีผลมากเกินไป **StandardScaler** ปรับทุกคอลัมน์ให้อยู่ในช่วงใกล้กันก่อน')+'</p></div>'
mark('checkout')
scene('ทดลองบน add-scaling แล้วกลับ main มาดูว่าอะไรเปลี่ยน','LAB 1 ขั้น 7-8',[
 ('7','แก้ไฟล์',NW,folder('S1','อยู่ที่ <code>add-scaling</code>',{'train.py':'edit'},acc=True)+out('lab1',7,[1,2]),('แก้ `train.py` แล้วรัน','ยังไม่มีโนดใหม่ เพราะยังไม่ได้ commit','ได้ 0.944 ดีขึ้นจาก 0.722 แต่งานยังอยู่แค่ในโฟลเดอร์')),
 ('7','commit',graph({**s1,'head':'add-scaling','new':['S1'],'act':(['git add train.py','git commit -m "Scale features before KNN"'],'S1',-90,-140)},Hh=540),folder('S1','อยู่ที่ <code>add-scaling</code>')+out('lab1',7,[4,5]),('บันทึกเป็น S1','ได้โนด S1 และ `add-scaling` เลื่อนมาชี้ S1 ส่วน `main` ยังชี้ 1','commit ใหม่เลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่')),
 ('8','กลับ main',graph({**s1,'head':'main','prev':{**s1,'head':'add-scaling'},'cmd':['git checkout main']},Hh=540),folder('1','อยู่ที่ <code>main</code>',{'train.py':'mod'},acc=True)+out('lab1',8,[0,1]),('กลับมาที่ `main`','HEAD ย้ายกลับมาชี้ `main` (`git checkout` เป็นคำสั่งแบบเก่าของ `git switch`)','`train.py` กลับเป็นรุ่นเดิม ได้ 0.722 งานของก้องไม่กระทบ')),
 ('8','งานมินหายไหม',graph({**s1,'head':'main'},Hh=540),folder('1','อยู่ที่ <code>main</code>')+out('lab1',8,[2,3]),('งานมินยังอยู่','S1 ยังอยู่บน `add-scaling` แค่ไม่ได้อยู่บนเส้นของ `main`','`git log` ธรรมดาไม่แสดง S1 ต้องเติม `--all` จึงเห็นทุก branch')),
],q='ทำไม `train.py` เปลี่ยนกลับเองตอนย้ายมา `main`',a='Git เปลี่ยนไฟล์ในโฟลเดอร์ให้ตรงกับ commit ที่ branch นั้นชี้อยู่ รุ่นที่ปรับสเกลไม่ได้หาย เก็บอยู่ใน S1')
table('เลือกคำสั่งไหน: git branch, git switch หรือ git checkout','LAB 1 ขั้น 8',['อยากทำอะไร','คำสั่งที่แนะนำ','แบบเก่าที่ให้ผลเหมือนกัน','HEAD ย้ายไหม'],[
 ['ดูรายชื่อ branch','`git branch`','-','ไม่ย้าย'],['สร้างอย่างเดียว','`git branch ชื่อ`','-','ไม่ย้าย'],['ย้ายไป branch ที่มีอยู่','`git switch ชื่อ`','`git checkout ชื่อ`','**ย้าย**'],['สร้างแล้วย้ายทันที','`git switch -c ชื่อ`','`git checkout -b ชื่อ`','**ย้าย**']],
 'วิชานี้ใช้ `git switch` เป็นหลัก และจะใช้ `git switch -c` ใน LAB 2 ส่วน `git checkout` ต้องอ่านออกเพราะเอกสารเก่าใช้บ่อย',
 q='ทำไม Git ต้องเพิ่ม `git switch` ในเมื่อมี `git checkout` แล้ว',a='`git checkout` ทำได้หลายอย่าง ทั้งย้าย branch และคืนไฟล์เป็นรุ่นเก่า จึงสับสนง่าย `git switch` ทำเรื่อง branch อย่างเดียว')
at1={**s1,'head':'main'}; at2={**s1,'head':'add-scaling'}; dt={**s1,'head':'@S1'}
qa('ลองทาย: HEAD อยู่ไหน และรันได้เท่าไร','LAB 1 ขั้น 8',[
 ('โจทย์ 1',graph(at1,Hh=560),['ตอนนี้อยู่ที่ `main`','พิมพ์ `git checkout add-scaling` แล้ว `python train.py`','HEAD ชี้ที่ไหน และได้กี่คะแนน'],'คิดก่อน แล้วกดลูกศรขวาเพื่อดูเฉลย'),
 ('เฉลย 1',graph({**at2,'prev':at1,'cmd':['git checkout add-scaling']},Hh=560),['HEAD ชี้ `add-scaling`','ไฟล์เป็นรุ่น S1 จึงได้ **0.944**'],'ถามตัวเองสองข้อ: HEAD ชี้ branch ไหน และ branch นั้นชี้ commit ไหน'),
 ('โจทย์ 2',graph(at2,Hh=560),['ตอนนี้อยู่ที่ `add-scaling`','อยากกลับไปใช้โมเดลของก้องที่ได้ 0.722 ต้องพิมพ์อะไร'],'โมเดลของก้องอยู่ที่ branch ไหน'),
 ('เฉลย 2',graph({**at1,'prev':at2,'cmd':['git switch main']},Hh=560),['`git switch main` หรือ `git checkout main` ก็ได้','รันแล้วกลับมาได้ 0.722'],'ไฟล์เปลี่ยนตาม commit ที่ branch นั้นชี้'),
 ('โจทย์ 3',graph(at1,Hh=560),['อยู่ที่ `main` แต่อยากไปที่ S1 ด้วย**รหัส** ไม่ใช้ชื่อ branch','ต้องพิมพ์อะไร และ HEAD จะชี้อะไร'],'ย้อนดูหน้า 6 ได้'),
 ('เฉลย 3',graph({**dt,'prev':at1,'cmd':['git switch --detach 58994a7']},Hh=560),['หา**รหัสของตัวเอง**ก่อนด้วย `git log --oneline --all`','`git switch --detach` ตามด้วยรหัสนั้น HEAD ชี้ S1 โดยตรง ได้ 0.944','กลับด้วย `git switch main` ได้ 0.722'],'จบ LAB 1: อยู่ที่ `main` (0.722) และมี `add-scaling` (0.944) รอไว้ใช้ใน LAB 3'),
],q='ในเครื่องของนักศึกษารหัสจะเป็น `58994a7` ไหม',a='ไม่ รหัสขึ้นกับชื่อผู้ทำและเวลา ให้ดูรหัสของตัวเองจากแถว Scale features before KNN ใน `git log --oneline --all`')
# ==================== LAB 2 ====================
group('02 LAB 2 · เปลี่ยนชื่อและลบ branch')
opener('LAB 2: ทดลองแล้วไม่ดีขึ้น จะเก็บกวาด branch อย่างไร','LAB 2','lab2-delete','-d มีผู้คุมห้ามไว้ ส่วน -D ลบทันที',
 ['การทดลองส่วนใหญ่ไม่ได้ผลดีขึ้น ถ้าเก็บทุก branch ทีมจะไม่รู้ว่าอันไหนยังใช้','ก้องลอง `k=101` ได้ผลแย่ลง จึงต้อง**ตั้งชื่อให้ชัด**แล้ว**ลบทิ้ง**','ขั้น 1: ใน `/workspace/wine-lab` พิมพ์ `git status` ต้องขึ้น On branch main และ working tree clean'],
 [('ตรวจจุดเริ่ม','`git status`'),('ลบ idea','`git branch -d`'),('สร้าง+ย้าย','`switch -c`'),('ลอง k=101','0.667'),('เปลี่ยนชื่อ','`git branch -m`'),('ลบไม่ได้','error'),('ย้ายออก','`git switch`'),('-d ไม่ยอม','error'),('-D ลบเลย','`git branch -D`')],
 'ขั้น 6 และ 8 จะขึ้น error ซึ่งเป็นผลที่ถูกต้อง เราตั้งใจให้เจอเพื่ออ่านให้เป็น',
 q='ก่อนเริ่ม LAB 2 ต้องเห็นอะไร',a='`git status` บอก On branch main และ working tree clean ส่วน `git branch` มี `add-scaling` กับ `* main`')
A,S,X=(150,300),(370,130),(370,470); H2=570
b0={'n':{'1':A,'S1':S},'b':{'main':('1','r'),'add-scaling':('S1','r')},'head':'main'}
bx={'n':{'1':A,'S1':S,'X1':X},'b':{'main':('1','r'),'add-scaling':('S1','r')}}
def B(st,**k): return {**st,'b':{**st['b'],**k.pop('b',{})},**k}
idea=B(b0,b={'idea':('1','d')}); ex0=B(b0,b={'experiment':('1','d')})
mark('rename'); mark('switchc')
scene('สร้าง ทดลอง และเปลี่ยนชื่อ branch','LAB 2 ขั้น 2-5',[
 ('2','สร้าง idea',graph({**idea,'new':['idea'],'act':(['git branch idea'],'idea',120,-22)},Hh=H2),folder('1','อยู่ที่ <code>main</code>')+out('lab2',2,[0,1]),('สร้างแล้วเปลี่ยนใจ','`idea` ชี้ commit 1 เหมือน `main` ไม่มี commit ของตัวเอง','ก้องยังไม่ได้ทำงานอะไรบน branch นี้')),
 ('2','ลบ idea',graph({**idea,'gone':['idea'],'act':(['git branch -d idea'],'idea',120,-22)},Hh=H2),folder('1','อยู่ที่ <code>main</code>')+out('lab2',2,[2,3]),('ลบด้วย `-d` ได้ทันที','หายแค่ชื่อ `idea` ส่วน commit 1 ยังอยู่ เพราะ `main` ยังชี้','การลบ branch คือลบชื่อ ไม่ได้ลบ commit หรือไฟล์')),
 ('3','สร้างแล้วย้าย',graph({**ex0,'head':'experiment','prev':b0,'cmd':['git switch -c experiment']},Hh=H2),folder('1','อยู่ที่ <code>experiment</code>')+out('lab2',3,[0,1]),('คำสั่งเดียวได้สองอย่าง','สร้าง `experiment` ที่ commit 1 แล้ว HEAD ย้ายไปทันที','`-c` ย่อจาก create เท่ากับ `git branch` ต่อด้วย `git switch`')),
 ('4','ลอง k=101',graph({**B(bx,b={'experiment':('X1','r')}),'head':'experiment','new':['X1'],'act':(['echo \'{"k": 101}\' > params.json','git add params.json','git commit -m "Try k=101"'],'X1',110,-195)},Hh=H2),folder('X1','อยู่ที่ <code>experiment</code>',{'params.json':'mod'},acc=True)+out('lab2',4,[1,3]),('ผลแย่ลง','ได้โนด X1 บน `experiment` ส่วน `main` ยังชี้ 1','ให้เพื่อนบ้าน 101 จาก 124 แถวช่วยโหวต จึงเหลือ 0.667 ต่ำกว่า 0.722')),
 ('5','เปลี่ยนชื่อ',graph({**B(bx,b={'k101':('X1','r')}),'head':'k101','act':(['git branch -m k101'],'k101',-60,-120)},Hh=H2),folder('X1','อยู่ที่ <code>k101</code>')+out('lab2',5,[0,1]),('ตั้งชื่อให้รู้ว่าลองอะไร','`experiment` กลายเป็น `k101` โนด X1 และรหัสเหมือนเดิม','ใส่ชื่อเดียวหลัง `-m` คือเปลี่ยนชื่อ branch ที่เราอยู่')),
],q='เปลี่ยนชื่อ branch แล้ว commit เปลี่ยนไหม',a='ไม่ รหัส commit ยังเป็นตัวเดิม เปลี่ยนแค่ชื่อที่ชี้ไปหา')
k1=B(bx,b={'k101':('X1','r')}); kb=B(bx,b={'k101-bad':('X1','r')})
mark('delete')
scene('ลบ k101: เจอ error สองแบบที่ความหมายไม่เหมือนกัน','LAB 2 ขั้น 6-9',[
 ('6','ลบที่ที่เราอยู่',graph({**k1,'head':'k101','act':(['git branch -d k101'],'k101',-60,-120),'notes':[(500,545,'ลบไม่ได้ HEAD อยู่ที่นี่',"#d62828")]},Hh=H2),'<div class="pane mini">'+img('sitting','ก้องกำลังเลื่อยกิ่ง k101 ที่ตัวเองนั่งอยู่')+'</div>'+out('lab2',6,0),('error แบบที่ 1','HEAD ยังชี้ `k101` อยู่ Git จึงไม่ให้ลบ เหมือนเลื่อยกิ่งที่ตัวเองนั่ง','ใช้ `-D` ก็ลบไม่ได้ ต้องย้ายออกไปก่อน')),
 ('7','ย้ายออก',graph({**k1,'head':'main','prev':{**k1,'head':'k101'},'cmd':['git switch main']},Hh=H2),folder('1','อยู่ที่ <code>main</code>',{'params.json':'mod'})+out('lab2',7,0),('ย้ายออกก่อน','HEAD กลับมาที่ `main` ส่วน `k101` ยังชี้ X1','`params.json` กลับเป็น k=5 เพราะไฟล์เปลี่ยนตาม branch')),
 ('7','เปลี่ยนชื่ออีกครั้ง',graph({**kb,'head':'main','new':['k101-bad'],'act':(['git branch -m k101 k101-bad'],'k101-bad',-60,-120)},Hh=H2),folder('1','อยู่ที่ <code>main</code>')+out('lab2',7,[1,2]),('เปลี่ยนชื่อจากข้างนอก','`k101` กลายเป็น `k101-bad` โดย HEAD อยู่ที่ `main` ตลอด','ใส่สองชื่อ คือชื่อเก่าแล้วชื่อใหม่ ไม่ต้องย้ายไปก่อน')),
 ('8','-d ไม่ยอม',graph({**kb,'head':'main','act':(['git branch -d k101-bad'],'k101-bad',-60,-120),'notes':[(500,545,'X1 ยังไม่ได้ merge เข้า main',"#d62828")]},Hh=H2),folder('1','อยู่ที่ <code>main</code>')+out('lab2',8,1,cut=1),('error แบบที่ 2','ถ้าลบชื่อนี้ จะไม่มี branch ไหนชี้ถึง X1 อีก','`not fully merged` คือ Git เตือนว่ายังมีงานที่ไม่ได้รวม ยังไม่มีอะไรถูกลบ')),
 ('9','-D ลบทันที',graph({**kb,'head':'main','gone':['k101-bad'],'fade':['X1'],'act':(['git branch -D k101-bad'],'k101-bad',-60,-120)},Hh=H2),folder('1','อยู่ที่ <code>main</code>',acc=True)+out('lab2',9,[0,1]),('ตั้งใจทิ้งจริง','ชื่อหายไป และ `git log --all` ไม่แสดง X1 แล้ว','`main` ยังได้ 0.722 เท่าเดิม การทดลองที่ล้มเหลวไม่ทิ้งร่องรอยในงานจริง')),
],q='error สองแบบนี้แก้ต่างกันอย่างไร',a='`used by worktree` แก้ด้วยการย้าย HEAD ออกไปก่อน ส่วน `not fully merged` ต้องตัดสินใจ: ถ้ายังอยากได้งานให้ merge ถ้าไม่เอาแล้วจึงใช้ `-D`')
free('เลือก -d หรือ -D และถ้าลบผิดทำอย่างไร','LAB 2 ขั้น 9','<div class="dd"><div class="pane">'+img('lab2-delete','-d มีผู้คุมห้ามไว้ ส่วน -D ลบทันที')+'</div><div><table><tr><th>สถานการณ์</th><th><code>-d</code></th><th><code>-D</code></th></tr>'+''.join('<tr>'+''.join(f'<td>{rich(c)}</td>' for c in r)+'</tr>' for r in (('HEAD อยู่ที่ branch นั้น','ลบไม่ได้','ลบไม่ได้'),('merge แล้ว หรือไม่มี commit ใหม่','ลบได้','ลบได้'),('มีงานที่ยังไม่ได้ merge และยังไม่ได้ push','**ไม่ลบ ขึ้น error**','**ลบทันที**')))+'</table><div class="res"><b>'+rich('ถ้าลบผิด (อ่านไว้ ไม่ต้องรันใน LAB)')+'</b><span>'+rich('ดูรหัสหลังคำว่า `was` ตอนลบ แล้วสร้าง branch ใหม่ที่รหัสนั้น งานจะกลับมาครบ')+'</span>'+out('lab2b',1,[1,2])+'</div></div></div>',
 'เริ่มจาก `-d` ทุกครั้ง ถ้า Git ไม่ยอมลบ ให้หยุดคิดก่อนใช้ `-D`',
 q='กู้คืนได้ตลอดไปไหม',a='ไม่ commit ที่ไม่มี branch ไหนชี้ถึงจะถูก Git เก็บกวาดในภายหลัง จึงควรกู้ทันที ถ้า branch ถูก push ขึ้น upstream ครบแล้ว `-d` อาจลบได้พร้อมคำเตือน')
q0={'n':{'1':(150,300)},'b':{'main':('1','r')},'head':'main'}
qt={'n':{'1':(150,250),'X1':(400,420)},'b':{'main':('1','r')},'head':'main'}
C['T3']=(clean_hash('p2',2,-1,'Try k=3'),'Try k=3','k101',['1'])
qt={'n':{'1':(150,250),'T3':(400,420)},'b':{'main':('1','r'),'try-b':('T3','r')},'head':'main'}
qa('ลองทาย: ลบ branch เหล่านี้ด้วยคำสั่งอะไร','LAB 2 ขั้น 9',[
 ('โจทย์ 1',graph({**q0,'b':{'main':('1','r'),'try-a':('1','d')}}),['สร้าง `try-a` แล้วเปลี่ยนใจ ยังไม่ได้ commit','ตอนนี้อยู่ที่ `main` จะลบด้วยอะไร'],'ดูว่า branch นี้มี commit ที่ `main` ไม่มีหรือเปล่า'),
 ('เฉลย 1',graph({**q0,'b':{'main':('1','r'),'try-a':('1','d')},'gone':['try-a'],'act':(['git branch -d try-a'],'try-a',130,-22)}),['`git branch -d try-a`','ไม่มีงานใหม่ `-d` จึงลบได้เลย'],'หายแค่ชื่อ commit 1 ยังมี `main` ชี้อยู่'),
 ('โจทย์ 2',graph(qt,Hh=560),['ลอง k=3 บน `try-b` แล้ว commit ผลแย่กว่าเดิม','กลับมาที่ `main` แล้ว จะลบด้วยอะไร'],'งานนี้ยังไม่ได้ merge'),
 ('เฉลย 2',graph({**qt,'gone':['try-b'],'fade':['T3'],'act':(['git branch -D try-b'],'try-b',-60,-120)},Hh=560),['`-d` จะขึ้น `not fully merged`','ดูคะแนนแล้วไม่ใช้แน่ จึงใช้ `git branch -D try-b`'],'`-D` ใช้เมื่อตัดสินใจทิ้งงานแล้วเท่านั้น'),
 ('โจทย์ 3',graph({**q0,'b':{'main':('1','r'),'try-c':('1','d')},'head':'try-c'}),['เพิ่ง `git switch -c try-c` และยังอยู่ที่นี่','พิมพ์ `git branch -d try-c` จะเกิดอะไร'],'ดูว่า HEAD อยู่ที่ไหน'),
 ('เฉลย 3',graph({**q0,'b':{'main':('1','r'),'try-c':('1','d')},'head':'main','gone':['try-c'],'prev':{**q0,'b':{'main':('1','r'),'try-c':('1','d')},'head':'try-c'},'cmd':['git switch main','git branch -d try-c']}),['ขึ้น error เพราะ HEAD ยังอยู่ที่ `try-c`','`git switch main` ก่อน แล้ว `git branch -d try-c` จึงลบได้'],'จบ LAB 2: อยู่ที่ `main` และเหลือ `add-scaling` ไว้รวมใน LAB 3'),
],q='ก่อนลบ branch ควรดูอะไรสองอย่าง',a='HEAD อยู่ที่ branch นั้นไหม และงานบน branch นั้น merge แล้วหรือยัง')
