"""LAB 3 and LAB 4 pages, in the order of the LAB guides."""
from deck import *
from deck import rich
from labs9 import graph,folder,out,scene,opener,qa,C
from lab12 import win,B
import html,labs9
on=lambda b:f'อยู่ที่ <code>{b}</code>'
# ==================== LAB 3 ====================
group('03 LAB 3 · รวมงานด้วย git merge')
opener('LAB 3: ผลดีแล้ว จะรวมงานเข้า main อย่างไร','LAB 3','lab3','มินส่ง README.md ก้องส่ง check_data.py รวมลงโฟลเดอร์ main',
 ['งานปรับสเกลบน `add-scaling` ได้ 0.944 ดีกว่า `main` ที่ได้ 0.722 จึงถึงเวลารวม','รวมครั้งแรก `main` **ไม่มีงานใหม่** ครั้งที่สอง**ทั้งสองฝั่งมีงานใหม่** ผลในกราฟจะต่างกัน','หลักเดียวกันทุกครั้ง: อยู่ที่ปลายทาง แล้วดึงงานเข้ามา'],
 [('ตรวจจุดเริ่ม','`git log --graph`'),('merge ครั้งแรก','`git merge`'),('ลบ branch','`git branch -d`'),('ก้องเพิ่มไฟล์','`check_data.py`'),('มินเพิ่มไฟล์','`README.md`'),('merge ครั้งที่สอง','ได้โนดใหม่'),('รันตรวจ','0.944')],
 'ก่อน merge ทุกครั้งให้ดูว่า HEAD อยู่ที่ `main` และ `git status` ขึ้น working tree clean',
 q='ถ้าไม่ได้อยู่ที่ `main` แล้วสั่ง `git merge add-scaling` จะเกิดอะไร',a='งานจะไปรวมเข้า branch ที่ HEAD ชี้อยู่แทน `main` จึงต้องดู `git branch` ก่อนทุกครั้ง')
A,S=(120,260),(340,260); ff={'n':{'1':A,'S1':S},'b':{'main':('1','u'),'add-scaling':('S1','d')},'head':'main'}; fd={**ff,'b':{'main':('S1','u'),'add-scaling':('S1','d')}}
mark('ff')
scene('Fast-forward: main ไม่มีงานใหม่ Git แค่เลื่อนชื่อไปข้างหน้า','LAB 3 ขั้น 1-3',[
 ('1','ก่อน merge',graph(ff),folder('1',on('main'),acc=True)+out('lab3',1,[2,3]),('ดูกราฟก่อน','`main` ยังอยู่ที่ 1 และ S1 ต่อจาก 1 ตรง ๆ จึงเป็นเส้นเดียวกัน','ตั้งแต่แยก `add-scaling` ออกไป `main` ไม่มี commit ใหม่เลย')),
 ('2','merge',graph({**fd,'act':(['git merge add-scaling'],'main',-60,-125)}),folder('S1',on('main'),{'train.py':'mod'})+out('lab3',2,0),('ชื่อ `main` เลื่อนไปที่ S1','ไม่มีโนดใหม่ มีแค่ `main` กับ HEAD ที่เลื่อนจาก 1 มาที่ S1','เห็นคำว่า `Fast-forward` และ `train.py` บน `main` เป็นรุ่นปรับสเกลแล้ว')),
 ('2','รันตรวจ',graph(fd),folder('S1',on('main'),acc=True)+out('lab3',2,[1,2]),('รันให้แน่ใจ','สองชื่ออยู่ที่ S1 เหมือนกัน','คะแนนบน `main` ขึ้นจาก 0.722 เป็น 0.944 ก้องได้ใช้รุ่นใหม่แล้ว')),
 ('3','ลบ branch',graph({**fd,'gone':['add-scaling'],'act':(['git branch -d add-scaling'],'add-scaling',150,-22)}),folder('S1',on('main'))+out('lab3',3,[0,1]),('ลบชื่อที่ไม่ใช้แล้ว','หายแค่ชื่อ `add-scaling` ส่วน S1 ยังอยู่บน `main`','`-d` ลบได้โดยไม่เตือน ต่างจาก LAB 2 เพราะงานรวมแล้ว')),
],q='ทำไมแบบนี้ไม่มี commit ใหม่',a='เพราะ `main` เป็นจุดที่อยู่ก่อน S1 บนเส้นเดียวกัน Git จึงเลื่อนชื่อไปข้างหน้าได้เลย เรียกว่า fast-forward')
S,D,T,M=(120,250),(350,420),(350,250),(580,250)
d0={'n':{'S1':S},'b':{'main':('S1','u')},'head':'main'}
d1={'n':{'S1':S,'D1':D},'b':{'main':('S1','u'),'check-data':('D1','r')}}
d2={'n':{'S1':S,'D1':D,'2':T},'b':{'main':('2','u'),'check-data':('D1','r')},'head':'main'}
scene('สองคนทำงานพร้อมกัน: กราฟแยกเป็นสองเส้น','LAB 3 ขั้น 4-5',[
 ('4','ก้องเพิ่มไฟล์',graph({**d1,'head':'check-data','new':['D1'],'act':(['git switch -c check-data','cat > check_data.py …','git add check_data.py','git commit -m "Add data check"'],'D1',120,-225)}),folder('D1',on('check-data'),{'check_data.py':'new'})+out('lab3',4,[2,4]),('งานของก้อง','ได้โนด D1 บน `check-data` ส่วน `main` ยังอยู่ที่ S1','มีไฟล์ `check_data.py` ไว้ตรวจข้อมูลก่อนฝึกโมเดล')),
 ('5','กลับ main',graph({**d1,'head':'main','prev':{**d1,'head':'check-data'},'cmd':['git switch main']}),folder('S1',on('main'),{'check_data.py':'gone'})+out('lab3',5,[0,1]),('ไฟล์หายไปไหน','HEAD กลับมาที่ `main` ซึ่งยังอยู่ที่ S1','`ls` ไม่เห็น `check_data.py` เพราะไฟล์อยู่ใน D1 บน `check-data` เท่านั้น')),
 ('5','มินเพิ่มไฟล์',graph({**d2,'new':['2'],'act':(['echo \'# Wine KNN: accuracy 0.944 (k=5)\' > README.md','git add README.md','git commit -m "Record result in README"'],'main',-300,-185)}),folder('2',on('main'),{'README.md':'new','check_data.py':'gone'})+out('lab3',5,4),('งานของมิน','ได้โนด 2 บน `main` กราฟจึงแยกเป็นสองเส้นจาก S1','แต่ละฝั่งมีไฟล์ที่อีกฝั่งไม่มี เลื่อนชื่ออย่างเดียวไม่พอแล้ว')),
],q='ตอนนี้ไฟล์ `check_data.py` อยู่ที่ไหน',a='อยู่ใน commit D1 บน `check-data` พอย้ายกลับไป `git switch check-data` จะเห็นไฟล์ในโฟลเดอร์อีกครั้ง')
m1={'n':{'S1':S,'D1':D,'2':T,'M1':M},'b':{'main':('M1','u'),'check-data':('D1','d')},'head':'main'}
mark('mc')
scene('Merge commit: Git สร้างโนดใหม่มารวมสองเส้น','LAB 3 ขั้น 6-7',[
 ('6','merge',graph({**m1,'new':['M1'],'act':(['git merge --no-edit check-data'],'main',-250,-115)}),folder('M1',on('main'),{'check_data.py':'new'})+out('lab3',6,0),('ได้โนด M1','M1 มี Parent สองตัว คือ 2 ของมิน และ D1 ของก้อง','โฟลเดอร์มีครบ 4 ไฟล์ Git รวมให้เองเพราะสองคนแก้คนละไฟล์')),
 ('6','ดูกราฟ',graph(m1),folder('M1',on('main'))+out('lab3',6,1),('อ่านจาก terminal','เส้นแยกหลัง S1 แล้วกลับมารวมที่ M1 เหมือนในภาพ','`--no-edit` ใช้ข้อความที่ Git ตั้งให้ ถ้าไม่ใส่จะเปิดหน้าแก้ข้อความก่อน')),
 ('7','รันตรวจ',graph(m1),folder('M1',on('main'),acc=True)+out('lab3',7,[1,2]),('ยังต้องรันเอง','กราฟไม่เปลี่ยน','ข้อมูล 178 แถวไม่มีค่าว่าง และยังได้ 0.944 Git รวมไฟล์ให้ แต่ไม่ได้ตรวจว่าโค้ดถูก')),
 ('7','ลบ branch',graph({**m1,'gone':['check-data'],'act':(['git branch -d check-data'],'check-data',150,-22)}),folder('M1',on('main'))+out('lab3',7,[3,4]),('เก็บกวาด','ชื่อ `check-data` หายไป ส่วน D1 ยังอยู่ในประวัติของ `main`','จบ LAB 3: เหลือ `main` อันเดียว มี 4 ไฟล์ ได้ 0.944')),
],q='ถ้าลืมใส่ `--no-edit` แล้วเข้าไปในหน้าจอ vi ทำอย่างไร',a='กด Esc พิมพ์ `:wq` แล้วกด Enter จะได้ข้อความที่ Git ตั้งให้เหมือนกัน')
def small(st): return '<div class="pane">'+graph(st,txt=False)+'</div>'
free('ดูกราฟก่อน merge ก็รู้ว่าจะได้แบบไหน','LAB 3 ขั้น 7','<div class="cmp"><div><h3>Fast-forward</h3>'+small({**ff,'b':{'main':('1','u'),'add-scaling':('S1','r')}})+small({**fd,'b':{'main':('S1','u'),'add-scaling':('S1','r')}})+'<p>'+rich('`main` **ไม่มี** commit ใหม่ตั้งแต่แยกกัน<br>Git เลื่อนชื่อ `main` ไปข้างหน้า ไม่มีโนดเพิ่ม').replace('&lt;br&gt;','<br>')+'</p></div><div><h3>Merge commit</h3>'+small({**d2,'b':{'main':('2','r'),'check-data':('D1','r')}})+small({**m1,'b':{'main':('M1','r'),'check-data':('D1','r')}})+'<p>'+rich('**ทั้งสองฝั่ง**มี commit ใหม่<br>Git สร้างโนด M1 ที่มี Parent สองตัว').replace('&lt;br&gt;','<br>')+'</p></div></div>',
 'พิมพ์ `git merge ชื่อ` เหมือนกันทั้งสองแบบ Git เลือกให้เองจากรูปกราฟ',
 q='บน GitHub เห็นตัวเลือก Squash and merge กับ Rebase and merge คืออะไร',a='เป็นวิธีรวมอีกสองแบบที่ทำให้ประวัติเป็นเส้นตรง สัปดาห์นี้ใช้แค่ Create a merge commit')
A,T1,K=(120,250),(350,90),(350,250)
f1={'n':{'M1':A,'T1':T1},'b':{'main':('M1','d'),'min-k15':('T1','r')},'head':'main'}; f2={'n':{'M1':A,'T1':T1,'3':K},'b':{'main':('3','r'),'min-k15':('T1','r')},'head':'main'}
C['M']=('','งานรวมบน check-data','check-data',['D1','2'])
dr={'n':{'S1':S,'D1':D,'2':T},'b':{'main':('2','r'),'check-data':('D1','r')},'head':'check-data'}
qa('ลองทาย: merge แล้วจะได้แบบไหน','LAB 3 ขั้น 7',[
 ('โจทย์ 1',graph(f1),['อยู่ที่ `main` แล้วพิมพ์ `git merge min-k15`','ได้ fast-forward หรือ merge commit'],'ดูว่า `main` มี commit ที่ `min-k15` ไม่มีไหม'),
 ('เฉลย 1',graph({**f1,'b':{'main':('T1','u'),'min-k15':('T1','r')},'act':(['git merge min-k15'],'main',-370,-22)}),['**Fast-forward**','`main` ไม่มีงานใหม่ จึงเลื่อนไปที่ T1 ได้เลย'],'ไม่มีโนดใหม่เกิดขึ้น'),
 ('โจทย์ 2',graph(f2),['ก้อง commit โนด 3 บน `main` เพิ่มอีกหนึ่งตัว','พิมพ์คำสั่งเดิม ผลจะต่างไปไหม'],'ตอนนี้ทั้งสองฝั่งมีงานใหม่'),
 ('เฉลย 2',graph({**f2,'act':(['git merge min-k15'],'main',-40,80),'notes':[(60,440,'main ยังชี้ 3 จนกว่าจะแก้ค่าที่ชนกันแล้ว commit','#d62828')]}),['ต้องใช้ **merge commit** เพราะเส้นแยกแล้ว','แต่สองฝั่งแก้ค่า k บรรทัดเดียวกันไม่เหมือนกัน Git จึง**หยุดถามเราก่อน** เรียกว่า conflict'],'LAB 4 จะแก้จุดนี้จนได้ merge commit'),
 ('โจทย์ 3',graph(dr),['HEAD อยู่ที่ `check-data` แล้วพิมพ์ `git merge main`','branch ไหนได้งานเพิ่ม'],'งานถูกดึงเข้ามาหา HEAD'),
 ('เฉลย 3',graph({**dr,'n':{**dr['n'],'M':(580,420)},'b':{'main':('2','r'),'check-data':('M','r')},'new':['M'],'act':(['git merge main'],'M',-60,-130)},ex=True),['`check-data` ได้งานของ `main` เพิ่ม','`main` ไม่เปลี่ยน ถ้าอยากรวมเข้า `main` ต้อง `git switch main` ก่อน'],'ก่อน merge ให้ถามว่าตอนนี้ HEAD อยู่ที่ปลายทางหรือยัง'),
],q='merge commit แปลว่ามี conflict เสมอไหม',a='ไม่ merge commit เกิดเพราะสองเส้นแยกกัน ส่วน conflict เกิดเมื่อแก้จุดเดียวกันไม่เหมือนกัน')
# ==================== LAB 4 ====================
group('04 LAB 4 · แก้ conflict')
opener('LAB 4: สองคนแก้บรรทัดเดียวกันเป็นคนละค่า','LAB 4','lab4-conflict','มินถือ k = 15 ก้องถือ k = 75 ทั้งคู่ชี้ที่ params.json',
 ['ใน LAB 3 สองคนแก้**คนละไฟล์** Git จึงรวมให้เอง','คราวนี้มินกับก้องแก้ค่า k ใน `params.json` **บรรทัดเดียวกัน** เป็นคนละค่า','Git ไม่รู้ว่าค่าไหนถูก จึงหยุดให้คนตัดสิน เรียกว่า **conflict**'],
 [('มิน k=15','0.981'),('ก้อง k=75','0.870'),('merge','CONFLICT'),('อ่านไฟล์','`&lt;&lt;&lt; === &gt;&gt;&gt;`'.replace('&lt;','<').replace('&gt;','>')),('ถอยกลับ','`--abort`'),('แก้แล้วรวม','`add` `commit`'),('ตรวจ ลบ','0.981')],
 'conflict ไม่ใช่ความเสียหาย งานของทั้งสองคนยังอยู่ครบใน commit ของตัวเอง',
 q='ทำไม Git ไม่เลือกค่าที่ใหม่กว่าให้เลย',a='เวลาที่ commit ไม่ได้บอกว่าค่าไหนถูก ใน LAB นี้ก้อง commit ทีหลังแต่คะแนนแย่กว่า')
f0={'n':{'M1':A},'b':{'main':('M1','d')},'head':'main'}; t1={'n':{'M1':A,'T1':T1},'b':{'main':('M1','d'),'min-k15':('T1','r')},'head':'min-k15'}
two='<div class="v2">'+win('params.json','main','<mark>{"k": 75}</mark>')+win('params.json','min-k15','<mark>{"k": 15}</mark>')+'</div>'
scene('ก่อนชน: สองฝั่งแก้ params.json บรรทัดเดียวกัน','LAB 4 ขั้น 1-2',[
 ('1','มินลอง k=15',graph({**t1,'new':['T1'],'act':(['git switch -c min-k15','echo \'{"k": 15}\' > params.json','git add params.json','git commit -m "Set k to 15"'],'T1',-190,-200)}),folder('T1',on('min-k15'),{'params.json':'mod'},acc=True)+out('lab4',1,[4,6]),('งานของมิน','ได้โนด T1 บน `min-k15` ส่วน `main` ยังอยู่ที่ M1','k=15 ได้ 0.981 ดีกว่าเดิมที่ได้ 0.944')),
 ('2','ก้องตั้ง k=75',graph({**f2,'new':['3'],'act':(['git switch main','echo \'{"k": 75}\' > params.json','git add params.json','git commit -m "Set k to 75"'],'3',90,150)}),folder('3',on('main'),{'params.json':'mod'},acc=True)+out('lab4',2,[2,4]),('งานของก้อง','ได้โนด 3 บน `main` กราฟแยกเป็นสองเส้นจาก M1','k=75 ได้ 0.870 คะแนนบน `main` ตกทันที เพราะแก้บน `main` ตรง ๆ')),
 ('2','เทียบสองฝั่ง',graph(f2),two+out('lab4',2,5,cut=4),('จุดที่จะชน','โนด 3 กับ T1 ต่างแก้จาก `{"k": 5}` ใน M1','บรรทัดเดียวกัน แต่คนละค่า Git จะเลือกให้ไม่ได้')),
],q='ถ้าทั้งสองคนแก้เป็น k=15 เหมือนกัน จะ conflict ไหม',a='ไม่ เพราะผลลัพธ์ตรงกัน Git จึงรู้ว่าต้องใช้ค่าไหน')
MK='<div class="mk"><div class="win"><h4>params.json<span>ระหว่าง merge ที่ค้างอยู่</span></h4><div class="ml h"><code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code><span>เริ่มฝั่งของเรา คือ branch ที่ HEAD อยู่ (main)</span></div><div class="ml a"><code>{"k": 75}</code><span>ค่าของก้องบน main</span></div><div class="ml h"><code>=======</code><span>เส้นแบ่งสองฝั่ง</span></div><div class="ml b"><code>{"k": 15}</code><span>ค่าของมิน จาก branch ที่กำลังรวมเข้ามา</span></div><div class="ml h"><code>&gt;&gt;&gt;&gt;&gt;&gt;&gt; min-k15</code><span>จบฝั่ง min-k15</span></div></div><p class="cfn">'+rich('Git เขียนทั้งสองค่าลงในไฟล์จริง พร้อมเครื่องหมายคั่น หน้าที่ของเราคือ**ทำให้เหลือเนื้อหาที่ต้องการ และไม่เหลือเครื่องหมายเลย**')+'</p></div>'
mark('conflict'); mark('abort')
scene('รอบแรก: เจอ conflict อ่านให้เป็น แล้วถอยกลับ','LAB 4 ขั้น 3-5',[
 ('3','merge แล้วชน',graph({**f2,'act':(['git merge min-k15'],'main',-40,80),'notes':[(120,440,'ยังไม่มีโนดใหม่ merge ค้างอยู่','#d62828')]}),folder('3',on('main'),{'params.json':'conf'},raw={'params.json':'มีสองค่าปนกัน'})+out('lab4',3,0),('Git หยุดกลางทาง','กราฟไม่เปลี่ยน เพราะยังไม่ได้ commit','`CONFLICT` บอกชื่อไฟล์ที่ชน ไฟล์อื่นไม่มีปัญหา')),
 ('3','ดูสถานะ',graph({**f2,'notes':[(120,440,'ยังไม่มีโนดใหม่ merge ค้างอยู่','#d62828')]}),out('lab4',3,1),('อ่าน `git status`','merge ยังค้างอยู่','`both modified` คือไฟล์ที่ต้องแก้ และมีทางออกสองทาง: แก้แล้ว commit หรือ `--abort`')),
 ('4','อ่านเครื่องหมาย',MK,folder('3',on('main'),{'params.json':'conf'},raw={'params.json':'มีสองค่าปนกัน'})+out('lab4',4,1,keep=['json.decoder']),('อ่านไฟล์ที่ชน','merge ยังค้างอยู่','`train.py` รันไม่ได้ เพราะไฟล์มีเครื่องหมายปน ไม่ใช่ JSON แล้ว')),
 ('5','ถอยกลับ',graph({**f2,'act':(['git merge --abort'],'main',-40,80)}),folder('3',on('main'),{'params.json':'mod'})+out('lab4',5,[0,1,2]),('ยังไม่พร้อม ก็ถอยได้','กราฟเหมือนก่อนสั่ง merge','`params.json` กลับเป็น 75 และ working tree clean งานใน commit ไม่หาย')),
],q='`git merge --abort` ใช้ได้ถึงเมื่อไร',a='ใช้ได้จนกว่าจะ commit merge นั้น สิ่งที่แก้ค้างไว้ระหว่างแก้ conflict จะหายไป')
FX='<div class="cf two">'+win('params.json ก่อนแก้','มีเครื่องหมาย conflict','&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD\n{"k": 75}\n=======\n<mark>{"k": 15}</mark>\n&gt;&gt;&gt;&gt;&gt;&gt;&gt; min-k15')+win('params.json หลังแก้','เหลือค่าที่ทีมเลือก','<mark>{"k": 15}</mark>')+'<p class="cfn">'+rich('ทีมเลือก k=15 เพราะได้ 0.981 สูงกว่า 0.870 ใน LAB ใช้ `echo` เขียนทับได้เพราะมีบรรทัดเดียว ไฟล์ยาวให้เปิดใน VS Code แล้วลบเฉพาะส่วนที่ไม่ใช้')+'</p></div>'
m2={'n':{'M1':A,'T1':T1,'3':K,'M2':(580,250)},'b':{'main':('M2','r'),'min-k15':('T1','r')},'head':'main'}
mark('fix')
scene('รอบสอง: merge ใหม่ แก้ไฟล์ รัน add แล้ว commit','LAB 4 ขั้น 6-7',[
 ('6','merge แล้วแก้',FX,folder('M2',on('main'),{'params.json':'edit'})+out('lab4',6,[0,1],cut=2),('สั่ง merge อีกครั้งก่อน','merge ค้างอยู่เหมือนรอบแรก ยังไม่มีโนดใหม่','ถ้าข้ามคำสั่ง merge แล้ว commit เลย จะไม่ได้รวมงานของ `min-k15`')),
 ('6','รันตรวจ',graph({**f2,'notes':[(120,440,'ยังไม่มีโนดใหม่ merge ค้างอยู่','#d62828')]}),folder('M2',on('main'),{'params.json':'edit'},acc=True)+out('lab4',6,2),('รันก่อนบอกว่าเสร็จ','ยังไม่มีโนดใหม่','ได้ 0.981 แปลว่าไฟล์ไม่เหลือเครื่องหมาย และคะแนนตรงกับที่ตกลง')),
 ('6','บอกว่าแก้แล้ว',graph({**f2,'notes':[(120,440,'แก้ครบแล้ว รอ commit','#b45309')]}),out('lab4',6,[3,4]),('บอกว่าแก้แล้ว','ยังไม่มีโนดใหม่ `git status` บอกว่า still merging','เหลืออีกขั้นเดียวคือ `git commit`')),
 ('6','commit',graph({**m2,'new':['M2'],'act':(['git commit -m "Merge min-k15, keep k=15"'],'M2',-330,140)}),folder('M2',on('main'),{'params.json':'mod'})+out('lab4',6,5),('ได้โนด M2','M2 มี Parent สองตัว คือ 3 ของก้อง และ T1 ของมิน','งานของทั้งสองคนยังอยู่ในประวัติครบ')),
 ('7','ตรวจแล้วลบ',graph({**m2,'gone':['min-k15'],'act':(['git branch -d min-k15'],'min-k15',-60,-115)}),folder('M2',on('main'),acc=True)+out('lab4',7,[1,3,4]),('ปิดงาน','เหลือ `main` อันเดียว ชี้ M2','จบ LAB 4: `main` ได้ 0.981 พร้อมส่งขึ้น GitHub ใน LAB 5')),
],q='คำตอบของ conflict ต้องเลือกฝั่งใดฝั่งหนึ่งไหม',a='ไม่จำเป็น จะเก็บทั้งสองฝั่งหรือเขียนใหม่ก็ได้ ขอให้ไม่เหลือเครื่องหมายและรันผ่าน ส่วน `README.md` ยังเขียนผลรอบก่อน (0.944 ที่ k=5) งานจริงควรอัปเดตตาม')
def pairw(n1,t1_,a,n2,t2_,b): return '<div class="cf two">'+win(n1,t1_,a)+win(n2,t2_,b)+'</div>'
E1=html.escape
qa('ลองทาย: แบบไหนชน แบบไหนไม่ชน','LAB 4 ขั้น 7',[
 ('โจทย์ 1',pairw('README.md','มินแก้บน main','<mark># Wine KNN: accuracy 0.944 (k=5)</mark>','check_data.py','ก้องแก้บน check-data','<mark>print("Rows:", len(X), " Features:", X.shape[1])</mark>'),['แก้**คนละไฟล์**','merge แล้วชนไหม'],'นึกถึง LAB 3'),
 ('เฉลย 1',pairw('README.md','มินแก้บน main','<mark># Wine KNN: accuracy 0.944 (k=5)</mark>','check_data.py','ก้องแก้บน check-data','<mark>print("Rows:", len(X), " Features:", X.shape[1])</mark>'),['**ไม่ชน** ได้ครบทั้งสองไฟล์','คือ M1 ใน LAB 3'],'แก้คนละไฟล์ Git รวมให้เอง'),
 ('โจทย์ 2',pairw('train.py บรรทัดแรก','แก้บน add-title','<mark># Wine KNN</mark>\nimport json\n…','train.py บรรทัดสุดท้าย','แก้บน main','…\nmodel.fit(X_train, y_train)\n<mark>print(f"k={k} Test accuracy: …")</mark>'),['แก้**ไฟล์เดียวกัน** แต่คนละส่วนที่อยู่ห่างกัน','merge แล้วชนไหม'],'Git เทียบทีละบรรทัด ไม่ได้เทียบทั้งไฟล์'),
 ('เฉลย 2','<div class="cf two">'+out('lab4q',1,[6,7])+win('train.py หลัง merge','ได้ครบทั้งสองส่วน','<mark># Wine KNN</mark>\nimport json\n…\n<mark>print(f"k={k} Test accuracy: …")</mark>')+'</div>',['**ไม่ชน** Git ขึ้น `Auto-merging train.py`','ได้การแก้ทั้งสองจุดในไฟล์เดียว'],'ไฟล์เดียวกันไม่ได้แปลว่าต้องชน แต่ยังต้องรันตรวจทุกครั้ง'),
 ('โจทย์ 3',pairw('params.json','ก้องแก้บน main','<mark>{"k": 75}</mark>','params.json','มินแก้บน min-k15','<mark>{"k": 15}</mark>'),['แก้**บรรทัดเดียวกัน** เป็นคนละค่า','merge แล้วชนไหม'],'เพิ่งเจอใน LAB นี้'),
 ('เฉลย 3','<div class="pane" style="border:0">'+img('lab4-fixed','มินกับก้องเห็นผล k = 15 ได้ 0.981 ตรงกัน')+'</div>',['**ชน** ทีมต้องตัดสินเอง','ลำดับคือ แก้ไฟล์ → รัน → `git add params.json` → `git commit`'],'ใช้ผลของโมเดลช่วยตัดสิน แทนการเดาว่าใครถูก'),
],q='เลือก k จากคะแนนชุดทดสอบแบบนี้ใช้ในงานจริงได้ไหม',a='ใน LAB ใช้เทียบได้ แต่คะแนนมาจากชุดทดสอบ 54 แถวชุดเดียว งานจริงควรเลือก k ด้วยชุด validation หรือ cross-validation แล้วเก็บชุดทดสอบไว้วัดครั้งสุดท้าย')
