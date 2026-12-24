"""LAB 5 pages (GitHub) and the closing page."""
from deck import *
import theory
from deck import rich,_add
from labs9 import graph,folder,out,scene,opener,qa,C,xp,share
from lab12 import win
import html,re,labs9
on=lambda b:f'อยู่ที่ <code>{b}</code>'
theory.t_remote()
group('05 LAB 5 · Pull Request บน GitHub')
opener('LAB 5: ให้เพื่อนตรวจก่อน แล้วค่อยรวมเข้า main','LAB 5','lab5','ก้องส่ง Pull Request ให้มินตรวจก่อนรวม',
 ['ใน LAB 4 ก้องแก้ `main` ตรง ๆ แล้วคะแนนตก ทีมจึงตกลงว่า**ทุกงานต้องมีคนตรวจก่อน**','ก้องเพิ่มตาราง confusion matrix บน `add-report` แล้วเปิด PR เข้า `main` ให้มินตรวจว่าคะแนนยังได้ 0.981','เลือก **Create a merge commit** แล้วดูว่า `main` ในเครื่องตาม GitHub ทันตอนใด'],
 [('สร้าง repo','เบราว์เซอร์'),('ส่ง main','`git push`'),('ทำรายงาน','`add-report`'),('ส่ง branch','`git push`'),('เปิด PR','เบราว์เซอร์'),('ตรวจ','เบราว์เซอร์'),('รวม','เบราว์เซอร์'),('รับกลับ','`git pull`'),('เก็บกวาด','`--prune`')],
 'ขั้น 1, 5, 6, 7 ทำในเบราว์เซอร์ ส่วนขั้น 2, 3, 4, 8, 9 พิมพ์ใน devtools',
 q='`OWNER` ในคำสั่งและภาพคืออะไร',a='ชื่อสมมติ ให้เปลี่ยนเป็นชื่อบัญชี GitHub ของตัวเอง ถ้าพิมพ์ผิดแก้ด้วย `git remote set-url origin` ตามด้วยที่อยู่ใหม่')
def shots(title,lab,items,q='',a=''):
    """browser steps: items=[(LAB step, chip, picture, alt, [what to click], bottom line)]"""
    o=''
    for k,(n,ch,im,alt,L,cap) in enumerate(items):
        chips=''.join(f'<button class="chip{" cur" if i==k else (" done" if i<k else "")}" data-f="{i}"><i>{y[0]}</i>{rich(y[1])}</button>' for i,y in enumerate(items))
        body=f'<div class="pane">{img(im,alt)}</div>' if im else alt
        o+=f'<div class="fr{" on" if k==0 else ""}"><div class="chips">{chips}</div><div class="split p" style="flex:1">{body}<div class="side"><ul>'+''.join(f'<li>{rich(t)}</li>' for t in L)+f'</ul></div></div><p class="say">{rich(cap)}</p></div>'
    return _add(title,lab,o,'',q,a)
pic('สร้าง repo ว่างบน GitHub ก่อน','LAB 5 ขั้น 1','gh-1-new','หน้าสร้าง repo ใหม่บน GitHub',
 ['1) Repository name พิมพ์ `wine-lab`','2) Visibility เลือก **Private**','3) **Add README** ต้องเป็น Off แล้วกด **Create repository**','เตรียม **PAT** จาก Week 02 ให้มีสิทธิ์ Read and write กับ `wine-lab` ไว้วางในช่อง Password ตอน push'],
 'ต้องเป็น repo ว่าง เพราะเรามีประวัติในเครื่องแล้ว ถ้า GitHub มี commit ของตัวเอง `git push` จะถูกปฏิเสธ',
 q='ต้องเตรียมอะไรก่อน push',a='PAT จาก Week 02 ถ้าเป็นแบบ Fine-grained ให้เพิ่ม repo `wine-lab` และตั้ง Contents เป็น Read and write เมื่อ Git ถาม Password ให้วาง PAT ไม่ใช่รหัสผ่าน GitHub')
# --- two places side by side: my machine | GitHub
A,R,P=(130,260),(350,90),(570,260)
def gh(st): return '<div class="ghp"><h4>GitHub · OWNER/wine-lab</h4>'+(graph(st,txt=False) if st else '<p>ยังไม่มี commit</p>')+'</div>'
def loc(st): return '<div class="lcp"><h4>เครื่องเรา (devtools)</h4>'+graph(st)+'</div>'
def duo(title,lab,items,q='',a=''):
    """items=[(step,chip,local state,github state|None,extra html,(head,what,result))]"""
    I=[(n,c,l if isinstance(l,str) else loc(l),gh(g)+e,x) for n,c,l,g,e,x in items]; I=share(I,2); I=share(I,3); return scene(title,lab,I,q,a)
M={'n':{'M2':A},'b':{'main':('M2','r')},'head':'main'}
MO={'n':{'M2':A},'b':{'main':('M2','r'),'origin/main':('M2','d')},'head':'main'}
RL={'n':{'M2':A,'R1':R},'b':{'main':('M2','r'),'origin/main':('M2','d'),'add-report':('R1','r')},'head':'add-report'}
RO={'n':{'M2':A,'R1':R},'b':{'main':('M2','r'),'origin/main':('M2','d'),'add-report':('R1','r'),'origin/add-report':('R1','u')},'head':'add-report'}
g1={'n':{'M2':A},'b':{'main':('M2','r')}}; g2={'n':{'M2':A,'R1':R},'b':{'main':('M2','r'),'add-report':('R1','r')}}
NEW3='<div class="cf two">'+win('train.py','เพิ่มที่กลุ่ม import','from sklearn.datasets import load_wine\n<mark>from sklearn.metrics import confusion_matrix</mark>\nfrom sklearn.model_selection import train_test_split\n…')+win('train.py','เพิ่มบรรทัดสุดท้าย','…\nprint(f"k={k} Accuracy: {model.score(X_test, y_test):.3f}")\n<mark>print(confusion_matrix(y_test, model.predict(X_test)))</mark>')+'<p class="cfn">'+rich('Accuracy บอกแค่ทายถูกกี่ส่วน **confusion matrix** บอกด้วยว่าไวน์ชนิดไหนถูกทายผิดเป็นชนิดไหน แถวคือชนิดจริง คอลัมน์คือชนิดที่ทาย')+'</p></div>'
mark('send')
duo('ส่ง main แล้วส่ง add-report: ดูว่าแต่ละฝั่งมีอะไร','LAB 5 ขั้น 2-4',[
 ('2','ก่อนส่ง',M,None,'',('เริ่มจาก LAB 4','เครื่องเรามี `main` ชี้ M2 ส่วน GitHub ยังว่าง','ประวัติทั้งหมดของ LAB 1–4 ยังอยู่แค่ในเครื่อง')),
 ('2','ส่ง main',{**MO,'new':['origin/main'],'act':(['git remote add origin https://github.com/OWNER/wine-lab.git','git push -u origin main'],'origin/main',120,-30)},g1,out('lab5',2,2,keep=['new branch','set up']),('GitHub ได้ `main` แล้ว','GitHub มี M2 และเครื่องเรามีป้าย `origin/main` เพิ่ม','`origin` คือชื่อเล่นของ repo บน GitHub · `-u` จำคู่ไว้ให้ · เปลี่ยน `OWNER` เป็นชื่อบัญชีของคุณ')),
 ('3','แก้ train.py',NEW3,g1,out('lab5',3,[0,2]),('เพิ่มสองบรรทัด','ยังไม่มีโนดใหม่ เพราะยังไม่ได้ commit','สร้าง `add-report` ก่อน แล้วเพิ่มโค้ดแสดง **confusion matrix** ใน `train.py`')),
 ('3','ทำรายงาน',{**RL,'new':['R1'],'act':(['python train.py','git add train.py','git commit -m "Add confusion matrix"'],'R1',60,-190)},g1,out('lab5',3,3),('ก้องเพิ่มรายงาน','ได้ R1 บน `add-report` ในเครื่อง GitHub ยังไม่รู้จัก','แนวทแยงคือทายถูก 53 จาก 54 มีไวน์ชนิดที่ 2 หนึ่งแถวถูกทายเป็นชนิดที่ 3')),
 ('4','ส่ง branch',{**RO,'new':['origin/add-report'],'act':(['git push -u origin add-report'],'origin/add-report',150,-22)},g2,out('lab5',4,0,keep=['pull/new','new branch']),('ส่งงานขึ้นไป','GitHub มี `add-report` แล้ว แต่ `main` ทั้งสองฝั่งยังอยู่ที่ M2','GitHub ให้ลิงก์สำหรับเปิด Pull Request มาด้วย')),
],q='`origin/main` กับ `main` บน GitHub เหมือนกันไหม',a='`origin/main` คือป้ายในเครื่องเราที่จำไว้ว่าครั้งล่าสุดที่ติดต่อกัน `main` บน GitHub อยู่ที่ไหน ไม่ได้อัปเดตเองตลอดเวลา')
shots('เปิด Pull Request','LAB 5 ขั้น 5',[
 ('5','กดจากแถบเหลือง','gh-5a-banner','แถบแจ้ง branch ใหม่และปุ่ม Compare & pull request',['เปิดหน้า repo จะเห็นแถบสีเหลืองแจ้งว่ามี branch ใหม่','1) กด **Compare & pull request**'],'PR เปิดได้เมื่อ branch อยู่บน GitHub แล้ว จึงต้อง push ก่อน'),
 ('5','กรอกแล้วส่ง','gh-5b-form','ช่องหัวข้อ คำอธิบาย และปุ่ม Create pull request',['ดูด้านบน: `base: main` ← `compare: add-report`','1) หัวข้อ บอกว่าเปลี่ยนอะไร','2) คำอธิบาย บอกคะแนนหลังเปลี่ยน','3) กด **Create pull request**'],'ลูกศรชี้เข้า `base` คือปลายทาง ถ้าสลับกันงานจะไปผิดทาง'),
],q='ทำไมต้องเขียนคะแนนในคำอธิบาย',a='คนตรวจจะได้รันเทียบได้ว่าตรงกับที่บอกไว้ไหม')
CK='<div class="pane chk"><table><tr><th>ตรวจอะไร</th><th>ดูที่ไหน</th><th>ใน PR นี้</th></tr>'+''.join('<tr>'+''.join(f'<td>{rich(c)}</td>' for c in r)+'</tr>' for r in (('แก้เฉพาะไฟล์ที่เกี่ยวข้อง','รายชื่อไฟล์','มีแค่ `train.py` เพิ่ม 2 บรรทัด'),('ไม่ได้เปลี่ยนวิธีแบ่งข้อมูลหรือค่า k','`train_test_split` และ `params.json`','คงเดิม'),('คะแนนตรงกับที่รันเอง','`python train.py` บน `add-report`','ได้ 0.981 ตรงกับคำอธิบาย')))+'</table></div>'
shots('มินตรวจงานก่อนรวม','LAB 5 ขั้น 6',[
 ('6','ดูสิ่งที่เปลี่ยน','gh-6-files','แท็บ Files changed แสดงบรรทัดที่เพิ่มใน train.py',['กดแท็บ **Files changed**','แถบเขียวที่มี `+` คือบรรทัดที่เพิ่ม','ที่นี่มีสองบรรทัด: import และ print ของ confusion matrix'],'อ่านให้รู้ว่าแก้อะไร ก่อนจะเชื่อคำอธิบาย'),
 ('6','เช็ก 3 ข้อ',None,CK,['งาน ML ต้องตรวจทั้ง**โค้ด** **ข้อมูล** และ**คะแนน**','ครบสามข้อจึงรวม'],'ใน LAB เล่นสองบทด้วยบัญชีเดียว GitHub จึงไม่ให้กด Approve งานตัวเอง ทีมจริงเพื่อนเป็นคนกด'),
],q='ถ้าค่า k ใน `params.json` ถูกเปลี่ยนมาด้วยโดยไม่บอก ควรทำอย่างไร',a='ยังไม่รวม ให้เขียนถามใน PR ก่อน เพราะคะแนนที่เปลี่ยนอาจมาจาก k ไม่ใช่จากงานที่บอกไว้')
shots('รวมบน GitHub แล้วลบ branch ทันที','LAB 5 ขั้น 7',[
 ('7','กดรวม','gh-7a-merge','ปุ่ม Merge pull request',['กลับไปแท็บ **Conversation** เห็น `No conflicts with base branch` แปลว่ารวมได้','ลูกศรข้างปุ่มต้องเป็นแบบ **Create a merge commit**','1) กด **Merge pull request**'],'ทำสิ่งเดียวกับ `git merge` แบบ merge commit ใน LAB 3 แต่ทำบน GitHub'),
 ('7','ยืนยัน','gh-7b-confirm','ปุ่ม Confirm merge',['กด **Confirm merge**','`main` บน GitHub จะได้ merge commit ใหม่'],'เกิดขึ้นบน GitHub เท่านั้น เครื่องเรายังไม่รู้'),
 ('7','ลบ branch','gh-7c-merged','รวมสำเร็จและปุ่ม Delete branch',['ขึ้น **Pull request successfully merged and closed**','1) กด **Delete branch**'],'ลบเฉพาะชื่อ `add-report` บน GitHub ชื่อในเครื่องจะเก็บกวาดในขั้น 9'),
],q='ถ้าเลือก Squash and merge จะต่างอย่างไร',a='GitHub จะสร้าง commit ใหม่ตัวเดียวแทน R1 ประวัติจะไม่ตรงกับในคู่มือ การลบด้วย `-d` อาจเตือนถ้า Git ตรวจเทียบกับ main เพราะย้อนจาก main ไปไม่ถึง R1')
BP={**RO,'head':'main'}; G3={'n':{'M2':A,'R1':R,'M3':P},'b':{'main':('M3','r')}}
AF={'n':{'M2':A,'R1':R,'M3':P},'b':{'main':('M3','r'),'origin/main':('M3','d'),'add-report':('R1','r'),'origin/add-report':('R1','u')},'head':'main'}
mark('back')
duo('git pull: รับงานที่รวมแล้วกลับลงเครื่อง','LAB 5 ขั้น 8',[
 ('8','ก่อน pull',{**BP,'prev':RO,'cmd':['git switch main']},G3,out('lab5',8,[0,1]),('GitHub นำหน้าไปแล้ว','GitHub มี M3 แล้ว แต่ `main` และ `origin/main` ในเครื่องยังอยู่ที่ M2','Git บอก up to date เพราะเทียบกับ `origin/main` ที่จำไว้ รันแล้วยังไม่มีตาราง')),
 ('8','pull',{**AF,'new':['M3'],'act':(['git pull'],'main',10,-130)},G3,out('lab5',8,2,keep=['->','Fast-forward','train.py']),('ดึงลงมาแล้วเลื่อน','ได้ M3 ลงมา แล้ว `main` กับ `origin/main` เลื่อนไปที่ M3','ครั้งนี้ `git pull` ทำ `git fetch` แล้ว `git merge` แบบ Fast-forward')),
 ('8','รันตรวจ',AF,G3,out('lab5',8,3),('หลักฐานว่าได้งานใหม่','สองฝั่งตรงกันแล้ว','คะแนนเท่าเดิม 0.981 แต่มีตาราง confusion matrix เพิ่มมา')),
],q='ทำไม merge บน GitHub ได้โนดใหม่ แต่ pull ในเครื่องเป็น Fast-forward',a='บน GitHub เลือก Create a merge commit จึงสร้าง M3 ส่วนในเครื่อง `main` ไม่มีงานใหม่ จึงแค่เลื่อนมาที่ M3')
E1={**AF,'gone':['add-report'],'act':(['git branch -d add-report'],'add-report',90,40)}
nb={'main':('M3','r'),'origin/main':('M3','d'),'origin/add-report':('R1','u')}
E2={**AF,'b':nb,'gone':['origin/add-report'],'act':(['git fetch --prune'],'origin/add-report',150,-22)}; E3={**AF,'b':{'main':('M3','r'),'origin/main':('M3','d')}}
mark('prune')
duo('เก็บกวาดชื่อที่ไม่ใช้แล้วในเครื่อง','LAB 5 ขั้น 9',[
 ('9','ลบในเครื่อง',E1,G3,out('lab5',9,0),('ชื่อแรก: `add-report`','ชื่อ `add-report` ในเครื่องหายไป R1 ยังอยู่ในประวัติของ `main`','`-d` ลบได้โดยไม่เตือน เพราะ pull งานที่รวมแล้วลงมาก่อน')),
 ('9','ล้างป้าย origin',E2,G3,out('lab5',9,1),('ชื่อที่สอง: `origin/…`','ป้าย `origin/add-report` หายไป ตรงกับ GitHub ที่ลบไปแล้ว','`--prune` ล้างป้ายของ branch ที่ไม่มีบน GitHub แล้ว')),
 ('9','ตรวจครั้งสุดท้าย',E3,G3,out('lab5',9,2),('สองฝั่งสะอาด','เหลือ `main` อย่างเดียว และ R1 ยังอยู่ในกราฟ','จบ LAB 5: ได้ 0.981 พร้อม confusion matrix ที่เพื่อนตรวจแล้ว')),
],q='ต้องลบชื่อ `add-report` ทั้งหมดกี่ที่',a='สามที่: บน GitHub ด้วยปุ่ม Delete branch ในเครื่องด้วย `git branch -d` และป้าย `origin/add-report` ด้วย `git fetch --prune`')
group('06 สรุป')
table('สรุปทั้งบท: ถามตัวเอง 5 ข้อนี้ทุกครั้งที่ทำงาน','',['ถามตัวเอง','คำสั่งที่ใช้','ฝึกใน'],[
 ['ตอนนี้ HEAD อยู่ที่ไหน','`git status` หรือ `git branch`','LAB 1'],['จะทดลองของใหม่ไหม','`git switch -c ชื่อ` ก่อนแก้ไฟล์','LAB 1, 2'],['ผลไม่ดี จะทิ้งงานไหม','`git switch main` แล้ว `git branch -D ชื่อ`','LAB 2'],
 ['ผลดี จะรวมงานอย่างไร','ทำคนเดียว: `git switch main` แล้ว `git merge ชื่อ` · ทำเป็นทีม: เปิด Pull Request','LAB 3, 5'],['merge แล้วชนกัน','แก้ไฟล์ → รัน → `git add ไฟล์ที่แก้` → `git commit`','LAB 4']],
 'วงจรของทุกงาน: สร้าง branch → commit → push → เปิด PR → ตรวจ → merge → pull → ลบ branch','คำสั่งไหนในบทนี้ย้าย HEAD','`git switch` และ `git checkout` ส่วน `git branch` ไม่ย้าย และ `git commit` กับ `git merge` เลื่อน branch ที่ HEAD ชี้อยู่')
