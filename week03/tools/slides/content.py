from deck import *
from gd import S, A as CA, B as CB, Bl as CBl, A0, B0, C as CC, R as CD, M as CM, up, dn, D

# --- Custom commit states matching wine-lab ---
C_B0 = ('B', 1, 0, 'Scale features', '0.944', ['A'])
C_C0 = ('C', 2, 0, 'Add data check', '', ['B'])
ST_CHAIN = S([CA, C_B0, C_C0], {}, None, dx=190, x0=110, oy=160)
ST_PTR = S([CA, CB], {'main': ('A', up), 'add-scaling': ('B', dn)}, None, dx=250, x0=200)
ST_INIT_A = S([CA], {'main': ('A', up)}, 'main', new=['A', 'main'], x0=200)
ST_DETACH = S([CA, C_B0], {'main': ('B', up)}, ('@', 'A'), new=['HEAD'], dx=260, x0=160)

# LAB 2 step 3 (git switch -c experiment)
ST_L2_03_BF = S([CA, CB], {'main': ('A', up), 'add-scaling': ('B', dn)}, 'main', dx=250, x0=200, oy=240)
ST_L2_03_AF = S([CA, CB], {'main': ('A', up), 'add-scaling': ('B', dn), 'experiment': ('A', up)}, 'experiment', new=['experiment', 'HEAD'], dx=250, x0=200, oy=240)

# LAB 3 Fast-forward 3 steps (สร้าง branch -> commit บน branch -> กลับ main แล้ว merge)
ST_FF1_BF = S([CA], {'main': ('A', up)}, 'main', x0=200)
ST_FF1_AF = S([CA], {'main': ('A', up), 'add-scaling': ('A', dn)}, 'add-scaling', new=['add-scaling', 'HEAD'], x0=200)
ST_FF2_BF = S([CA], {'main': ('A', up), 'add-scaling': ('A', dn)}, 'add-scaling', x0=200)
ST_FF2_AF = S([CA, CBl], {'main': ('A', up), 'add-scaling': ('B', dn)}, 'add-scaling', new=['B', 'add-scaling'], dx=300, x0=120)
ST_FF3_BF = S([CA, CBl], {'main': ('A', up), 'add-scaling': ('B', dn)}, 'add-scaling', dx=300, x0=120)
ST_FF3_AF = S([CA, CBl], {'main': ('B', up), 'add-scaling': ('B', dn)}, 'main', new=['main', 'HEAD'], dx=300, x0=120)

# LAB 3 Merge commit step 3/3 (ลบ branch หลัง merge)
ST_MC3_BF = S([A0, B0, CC, CD, CM], {'main': ('M', up), 'check-data': ('C', dn)}, 'main', dx=165)
ST_MC3_AF = S([A0, B0, CC, CD, CM], {'main': ('M', up)}, 'main', dx=165)

# Exercises (ห้ามไฮไลต์ HEAD สีส้มบนหน้าโจทย์)
Q1_B = ('B', 1, 0, 'Update', '', ['A'])
ST_Q1_AF = S([CA, Q1_B], {'main': ('B', up), 'feat': ('A', dn)}, 'main', new=['B', 'main'], dx=260, x0=180)

ST_Q2_BF = S([CA, CB], {'main': ('A', up), 'add-scaling': ('B', dn)}, 'main', dx=250, x0=200)
Q2_C = ('C', 1, 0, 'Tune k', '', ['A'])
ST_Q2_AF = S([CA, CB, Q2_C], {'main': ('A', up), 'tune-k': ('C', up), 'add-scaling': ('B', dn)}, 'add-scaling', new=['C', 'tune-k', 'HEAD'], dx=260, x0=180)

Q3_X = ('X', 1, 1, 'Try k=101', '0.667', ['A'])
ST_Q3 = S([CA, C_B0, Q3_X], {'merged': ('A', up), 'main': ('B', up), 'try-k': ('X', dn)}, 'main', dx=260, x0=150)

from deck import TOPIC,SL,_side,rich,cover,frames,demo,quiz,cmdmap,topic,mark,_tp
import story,gd
sp=story.panel
G0=gd.D
# ==================== 00 เปิดเรื่อง ====================
group('00 เปิดเรื่อง')
cover('06048208 MLOps · Week 03 (Git สัปดาห์ที่ 2 จาก 3)','Branch, Merge\nและ Pull Request','แยกทดลองโมเดลอย่างปลอดภัย\nแล้วรวมงานกับทีมบน GitHub','cover3d','ผศ. ดร.ทัศนัย พลอยสุวรรณ','คณะเทคโนโลยีสารสนเทศ\nสถาบันเทคโนโลยีพระจอมเกล้าเจ้าคุณทหารลาดกระบัง (KMITL)',
    q='ถ้ามินกับก้องแก้ไฟล์โมเดลเดียวกันพร้อมกันบน `main` จะเกิดอะไร',
    a='งานทดลองที่ยังไม่นิ่งจะปนกับโค้ดที่ใช้งานอยู่จริง สัปดาห์นี้จึงเรียนวิธีแยก branch แล้วรวมกลับอย่างเป็นระบบ')
free('ทบทวน git commit: สร้างจุด checkpoint ให้โปรเจกต์','LAB 1 ขั้น 3','<div class="pane" style="flex:none;height:232px">'+story.chain_scene()+'</div><div class="rv"><div class="pane">'+img('checkpoint','มินยืนข้างธง checkpoint หมายเลข 3 มีลูกศรประย้อนกลับไปธงหมายเลข 2')+'</div><div class="pts">'+''.join(f'<div><b>{rich(h)}</b><span>{rich(t)}</span></div>' for h,t in (
    ('commit คือ checkpoint ที่เราสั่งบันทึกเอง','เลือกไฟล์ด้วย `git add` แล้วสั่ง `git commit` เพื่อเก็บสถานะของทั้งโปรเจกต์'),
    ('ทุก checkpoint มีรหัสและข้อความ','เช่น จุดที่ 3 คือ `1a50d20` Add README ใช้รหัสนี้กลับไปดูงานรุ่นนั้นได้'),
    ('Parent บอกว่าต่อมาจากจุดไหน','ดูเส้นประในกราฟ Parent ของจุดที่ 3 คือ `8c4d1d6` จึงชี้กลับไปหารหัสของจุดที่ 2')))+'</div></div>',
    'เส้นทึบคือลำดับเวลา เส้นประคือ Parent · เมื่อหลายคนทำงานพร้อมกัน ต้องแยกเส้นของแต่ละงานด้วย **branch**',
    q='Git รู้ได้อย่างไรว่า commit ไหนเกิดก่อน และทำไมบางตำราวาดลูกศรกลับด้าน',
    a='แต่ละ commit เก็บรหัส parent ไว้ ไล่ย้อนได้จนถึงตัวแรกซึ่งไม่มี parent บทนี้วาดลูกศรตามเวลา จากเก่าไปใหม่ บางตำราวาดจาก commit ใหม่กลับไปหา parent เพราะรหัสถูกเก็บไว้ใน commit ใหม่ ทั้งสองแบบคือประวัติเดียวกัน ในเอกสารของ Git เรียกสิ่งที่ commit เก็บไว้ว่า snapshot')
_m='k=5 · Accuracy 0.722'; _s='k=5 · Accuracy 0.944 · ยังไม่ merge'; _k='k=15 · Accuracy 0.981 · ยังไม่ merge'; _wy=story.why
frames('ทำไมต้องมี branch: ดูโปรเจกต์ทายพันธุ์ไวน์โตทีละขั้น','LAB 1–3',[
    ('commit แรก',None,story.grow(1),_wy(1,('เริ่มงานบน `main`','ทีมบันทึกโค้ดอ่านข้อมูลไวน์เป็น commit 1 และ `main` ชี้ไปที่ commit นี้','ทุกคนเริ่มจากโค้ดและข้อมูลชุดเดียวกัน'),{'main':'ข้อมูล 178 แถว · 13 features'},['main'])),
    ('ทำต่อ',None,story.grow(2),_wy(2,('สร้างโมเดลตั้งต้น','commit 2 เพิ่มโมเดล KNN ที่ k=5 และ commit 3 เพิ่ม README แล้ว `main` เลื่อนมาชี้ 3','ได้ Accuracy 0.722 เป็นค่าอ้างอิงสำหรับเทียบการทดลองครั้งต่อไป'),{'main':_m},['main'])),
    ('แยกทดลอง',None,story.grow(3),_wy(3,('แยกงานทดลอง','มินสร้าง `add-scaling` จาก commit 3 แล้วเพิ่ม StandardScaler ใน S1 ส่วน `main` ยังชี้ 3','Accuracy เพิ่มจาก 0.722 เป็น 0.944 โดยโค้ดที่ทีมใช้บน `main` ไม่ถูกแก้'),{'main':_m,'add-scaling':_s},['add-scaling'])),
    ('main ไปต่อ',None,story.grow(4),_wy(4,('ทำงานต่อบน `main`','ทีมเพิ่ม `requirements.txt` ใน commit 4 บน `main` ส่วน `add-scaling` ยังชี้ S1','งานหลักเดินหน้าได้ โดยไม่ต้องรอให้การทดลองของมินเสร็จ'),{'main':_m,'add-scaling':_s},['main'])),
    ('อีก branch',None,story.grow(5),_wy(5,('แยกงานตรวจข้อมูล','ก้องสร้าง `check-data` จาก commit 4 แล้วเพิ่มสคริปต์ตรวจค่าที่หายไปใน D1','แยกคนละ branch กับงานปรับสเกล งานไหนเสร็จก่อนก็ merge ก่อนได้'),{'main':_m,'add-scaling':_s,'check-data':'ไม่พบค่าที่หายไป · ยังไม่ merge'},['check-data'])),
    ('ต่างคนต่างทำ',None,story.grow(6),_wy(6,('ทดลองต่อจากงานเดิม','ทุก branch มี commit ใหม่ของตัวเอง และมินสร้าง `tune-k` จาก S2 เพื่อลอง k=15','เทียบ k=5 กับ k=15 ได้บนข้อมูลที่ปรับสเกลแล้วเหมือนกัน ได้ 0.944 กับ 0.981'),{'main':_m,'add-scaling':_s,'check-data':'ตรวจครบแล้ว · พร้อม merge','tune-k':_k},['main','add-scaling','check-data','tune-k'])),
    ('รวมกลับ',None,story.grow(7),_wy(7,('รวมงานที่เสร็จแล้ว','ทีม merge `check-data` เข้า `main` ได้ commit M ซึ่งมี Parent สองตัว คือ 5 และ D2','`main` มี `check_data.py` เพิ่มขึ้น ส่วนโมเดลยังเป็นตัวเดิม Accuracy จึงยังเป็น 0.722'),{'main':'Accuracy 0.722 · มี check_data.py','add-scaling':_s,'check-data':'merge เข้า main แล้ว','tune-k':_k},['main','check-data'])),
    ('เส้นหลัก',None,story.grow(8),_wy(8,('บทบาทของแต่ละเส้น','`main` เก็บงานที่ตรวจแล้ว ส่วน branch อื่นรับงานทีละเรื่อง (เอกสารเก่าเรียก `main` ว่า `master`)','ทดลองได้ผลดีก็ merge เข้า `main` ถ้าไม่ได้ผลก็ลบ branch นั้น โค้ดที่ทีมใช้ไม่กระทบ'),{'main':'Accuracy 0.722 · มี check_data.py','add-scaling':_s,'check-data':'merge เข้า main แล้ว','tune-k':_k},['main'])),
],q='ถ้า `tune-k` ได้ผลแย่ ต้องแก้อะไรบน `main` ไหม และทำไม `tune-k` ไม่แตกจาก `main`',a='ไม่ต้องแก้ เพราะยังไม่ได้ merge ลบ branch ทิ้งได้เลย ส่วนที่แตกจาก `add-scaling` เพราะค่า k ที่ดีขึ้นกับว่าข้อมูลปรับสเกลแล้วหรือยัง ถ้าแตกจาก `main` จะไม่มี StandardScaler ให้ใช้ มินปรับสเกลเพราะ KNN วัดระยะ feature ที่ตัวเลขใหญ่กว่าจึงมีผลมากเกินไป')
free('ทำไมต้องแยก branch: ต่างคนต่างเพิ่มฟีเจอร์ได้พร้อมกัน','LAB 1–3','<div class="by"><div class="pane">'+img('parallel','มินทำงานบน add-scaling และก้องทำงานบน check-data พร้อมกัน โดย main อยู่ตรงกลาง')+'</div><div class="pts">'+''.join(f'<div><b>{rich(h)}</b><span>{rich(t)}</span></div>' for h,t in (
    ('ทำงานพร้อมกันได้','มินปรับสเกลบน `add-scaling` ขณะที่ก้องเพิ่มสคริปต์ตรวจข้อมูลบน `check-data`'),
    ('`main` ใช้งานได้ตลอด','งานที่ยังไม่เสร็จอยู่นอก `main` คนอื่นจึงรันโค้ดรุ่นเดิมได้ทุกเวลา'),
    ('เลือกรวมทีละงานได้','งานที่เสร็จและตรวจแล้ว merge ก่อน งานที่ไม่ได้ผลก็ลบ branch นั้นทิ้ง')))+'</div></div>',
    'หลักที่ใช้ทั้งบท: หนึ่งงานต่อหนึ่ง branch เสร็จและตรวจแล้วจึง merge กลับเข้า `main`',
    q='ถ้ามินกับก้องแก้งานของตัวเองบน `main` เส้นเดียว จะเจอปัญหาอะไร',a='งานที่ยังไม่เสร็จของคนหนึ่งจะไปอยู่ในโค้ดของอีกคนทันที ถ้ามี bug ทุกคนรันไม่ได้ และจะเลือกเอาเฉพาะงานที่เสร็จก็ทำได้ยาก ทั้งบทใช้โปรเจกต์ `wine-lab` ต่อเนื่องตั้งแต่ LAB 1 ถึง LAB 5')
_hs,_hi=story.head_scene,story.hinfo
frames('HEAD คือตำแหน่งที่เราอยู่ ส่วน git switch คือคำสั่งย้าย HEAD','LAB 1 ขั้น 4, 6–8',[
    ('HEAD ชี้ที่ไหน',None,_hs(1)+'<div class="hpic">'+img('head-crop','ลูกศรแดง HEAD ชี้ที่ป้าย main ซึ่งผูกอยู่กับ commit')+'</div>',_hi(1,[('ชี้ `main`',None),('`main` ชี้ commit M',None),('รุ่น M · Accuracy 0.722',None)],
        ('HEAD ชี้ `main`', 'HEAD ชี้ `main` และ `main` ชี้ commit M แปลว่าตอนนี้เราทำงานอยู่ที่ `main`', 'HEAD ชี้ชื่อ branch และชื่อ branch ชี้ commit ล่าสุดของเส้นนั้น เราอยู่ได้ครั้งละหนึ่ง branch'))),
    ('ย้ายไป tune-k',None,_hs(2),_hi(2,[('`main` → `tune-k`',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น K1 · Accuracy 0.981',True)],
        ('ย้าย HEAD ครั้งแรก', '`git switch tune-k` ย้าย HEAD จาก `main` ไปชี้ `tune-k` ส่วน commit ทุกตัวอยู่ที่เดิม', 'ไฟล์ในโฟลเดอร์เปลี่ยนเป็นรุ่น K1 รัน `train.py` จึงได้ 0.981'))),
    ('ย้ายไป add-scaling',None,_hs(3),_hi(3,[('`tune-k` → `add-scaling`',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น S2 · Accuracy 0.944',True)],
        ('สลับไปอีก branch', '`git switch add-scaling` ย้าย HEAD จาก `tune-k` มาชี้ `add-scaling`', 'ไฟล์เปลี่ยนเป็นรุ่น S2 จึงได้ 0.944 การย้าย HEAD ไม่ลบและไม่รวมงานของใคร'))),
    ('เพิ่ม commit',None,_hs(4),_hi(4,[('ชี้ `add-scaling`',False),('`add-scaling` S2 → S3',True),('รุ่น S3 · Accuracy 0.944',True)],
        ('เพิ่ม commit ใหม่', 'มินเขียนคะแนนลง README แล้วสั่ง `git add` และ `git commit` ได้ S3 และ `add-scaling` เลื่อนมาชี้ S3', 'งานใหม่ต่อที่ branch ที่ HEAD ชี้อยู่เท่านั้น branch อื่นไม่ขยับ'))),
    ('กลับ main',None,_hs(5),_hi(5,[('`add-scaling` → `main`',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น M · Accuracy 0.722',True)],
        ('กลับมาที่ `main`', '`git switch main` ย้าย HEAD กลับมาชี้ `main` ส่วน S3 ยังอยู่บน `add-scaling`', 'ได้ 0.722 เท่าเดิม ก่อน commit ทุกครั้งให้ตรวจว่า HEAD ชี้ branch ที่ตั้งใจไว้'))),
],q='`git switch` กับ `git commit` ทำให้อะไรขยับต่างกัน',a='`git switch` ย้าย HEAD ไปชี้ branch อื่น ชื่อ branch ไม่ขยับ ส่วน `git commit` สร้าง commit ใหม่แล้วเลื่อน branch ที่ HEAD ชี้อยู่ HEAD ยังชี้ branch เดิม ได้ลองพิมพ์เองใน LAB 1 ส่วนกรณี HEAD ชี้ commit เก่าอยู่ในหน้าถัดไป')
mark('detach'); _h2=story.head2_scene
frames('HEAD ไปที่ไหนได้บ้าง: branch อื่น หรือ commit เก่าอย่าง S1 และ S2','LAB 1 ขั้น 8',[
    ('ไปที่ branch',None,_h2(1),_hi(1,[('`main` → `add-scaling`',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น S3 · README 3 บรรทัด',True)],
        ('ไปที่ปลาย branch','HEAD ย้ายจาก `main` มาชี้ชื่อ `add-scaling` ซึ่งชี้ S3 อันเป็น commit ล่าสุดของเส้น','`git switch ชื่อ` พาไปที่ commit ล่าสุดของ branch นั้นเสมอ และไปได้ทุก branch'))),
    ('ย้อนไป S1',None,_h2(2),_hi(2,[('`add-scaling` → S1',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น S1 · README 1 บรรทัด',True)],
        ('ย้อนไปดู S1','พิมพ์ `git switch --detach` ตามด้วยรหัสใต้โนด S1 แล้ว HEAD จะไปชี้ S1 โดยไม่ผ่านชื่อ branch','ไฟล์ในโฟลเดอร์กลับเป็นรุ่น S1 สภาพนี้ชื่อ **detached HEAD** และไม่ใช่ error'))),
    ('ไปที่ S2',None,_h2(3),_hi(3,[('S1 → S2',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น S2 · README 2 บรรทัด',True)],
        ('ไปดู S2 ต่อ','เปลี่ยนเป็นรหัสใต้โนด S2 แล้ว HEAD ย้ายจาก S1 มาชี้ S2 ไป commit ไหนก็ได้ที่รู้รหัส','ดูและรันได้ แต่ถ้าจะ commit ต่อจากจุดนี้ ให้สร้าง branch ก่อนด้วย `git switch -c ชื่อใหม่`'))),
    ('กลับ branch',None,_h2(4),_hi(4,[('S2 → `add-scaling`',True),('อยู่ที่เดิมทุกชื่อ',False),('รุ่น S3 · README 3 บรรทัด',True)],
        ('กลับมาทำงานต่อ','`git switch add-scaling` พา HEAD กลับมาชี้ชื่อ branch จึงอยู่ที่ S3 อีกครั้ง','S3 ยังอยู่ครบ เพราะ `add-scaling` ชี้ไว้ตลอด จากนี้ commit ต่อได้ตามปกติ'))),
    ('สรุป',None,_h2(5),'<div class="why" style="order:9"><table><tr>'+''.join(f'<th>{h}</th>' for h in ('อยากไปที่ไหน','คำสั่ง','HEAD ชี้อะไร','commit ต่อได้ไหม'))+'</tr>'+''.join('<tr>'+''.join(f'<td>{rich(c)}</td>' for c in r)+'</tr>' for r in (
        ('branch อื่น เช่น `main`','`git switch main`','ชื่อ branch แล้วไปถึง commit ล่าสุด','ได้ branch จะเลื่อนตาม'),
        ('commit เก่า เช่น S1','`git switch --detach c712843`','commit นั้นโดยตรง','สร้าง branch ก่อน แล้วค่อย commit'),
        ('กลับจาก commit เก่า','`git switch add-scaling`','ชื่อ branch เหมือนเดิม','ได้ตามปกติ')))+'</table></div>'),
],q='ถ้า commit ตอนเป็น detached HEAD จะเกิดอะไร และเอกสารเก่าใช้คำสั่งไหน',a='commit เกิดขึ้นได้ แต่ไม่มีชื่อ branch ไหนชี้ถึง พอย้าย HEAD ไปที่อื่นจะหา commit นั้นยาก จึงควรสร้าง branch ด้วย `git switch -c ชื่อใหม่` ก่อน เอกสารเก่าใช้ `git checkout รหัส` ซึ่งได้ผลเหมือน `git switch --detach รหัส` และจะขึ้นข้อความ You are in detached HEAD state เพื่อเตือน')
mark('log'); _lt,_lg=story.log_term,story.log_graph
demo('git log ดูประวัติของกราฟเดิม: 4 แบบ เห็นต่างกันอย่างไร','LAB 1 ขั้น 3, 8',[
  ('git log','git log','ดูครบทุกรายละเอียดของแต่ละ commit',_lt('l1',[0],19),_lg('main',False,msg='แสดงเฉพาะ commit ที่ main ไล่ย้อนไปถึง'),'กลับมาที่ `main` แล้วพิมพ์ `git log` ได้รหัสเต็ม ผู้ทำ เวลา และข้อความ วงกลมท้ายบรรทัดบอกว่าคือโนดไหน · กด `q` เพื่อออก'),
  ('--oneline','git log --oneline','ย่อเหลือ commit ละหนึ่งบรรทัด',_lt('l2',[0]),_lg('main',False,msg='8 บรรทัด = 8 โนดที่เป็นสี'),'อ่านเร็วขึ้น เห็นรหัสย่อกับข้อความ D1 และ D2 อยู่ในรายการด้วย เพราะ merge เข้า `main` แล้ว แต่ยังไม่เห็นว่าเส้นแยกกันตรงไหน'),
  ('--graph','git log --oneline --graph','เพิ่มเส้นให้เห็นการแยกและการรวม',_lt('l3',[0]),_lg('main',True,msg='เส้นสีส้ม = เส้นที่ --graph วาดให้'),'`*` คือ commit หนึ่งตัว อ่านจากล่างขึ้นบน: เส้นแยกหลัง 4 แล้วกลับมารวมที่ M ตรงกับกราฟด้านขวา'),
  ('--graph --all','git log --oneline --graph --all','เห็นทุก branch ในภาพเดียว',_lt('l4',[0]),_lg('all',True,msg='ครบทั้ง 12 commit และทุก branch'),'`--all` เพิ่ม `add-scaling` และ `tune-k` ที่ยังไม่ได้ merge เข้ามา ใช้แบบนี้เมื่ออยากเห็นภาพรวมทั้งโปรเจกต์'),
  ('ย้าย HEAD แล้วดู','git switch → git log','git log เริ่มไล่จากจุดที่ HEAD อยู่',_lt('l5',[0,1]),_lg('add-scaling',False,'add-scaling',msg='เหลือ 6 commit ที่ S3 ไล่ย้อนไปถึง'),'คำสั่งเดิมแต่ HEAD อยู่ที่ `add-scaling` จึงได้คนละรายการ 4, 5, D1, D2 และ M ไม่แสดง แต่ไม่ได้หายไป ใส่ `--all` ก็เห็นครบ'),
],q='ถ้า commit ที่เพิ่งทำไม่ขึ้นใน `git log` ควรตรวจอะไรก่อน',a='ตรวจว่า HEAD อยู่ branch ไหนด้วย `git branch` เพราะ `git log` ไล่ย้อนตาม Parent จาก HEAD แล้วลอง `git log --oneline --graph --all` ถ้าอยากดูแค่ไม่กี่ตัวล่าสุดใช้ `git log --oneline -3` ส่วน `git log --oneline --all` จะเห็นครบทุก branch แต่ไม่มีเส้น')
cmdmap('คำสั่งทั้งหมดของบทนี้: คลิกเพื่อไปหน้าที่สอน',[[
  ('Branch และ HEAD','LAB 1','#006b61',[('list','git branch','ดูว่ามี branch อะไร และเราอยู่ที่ไหน'),('listv','git branch -v','ดูว่าแต่ละ branch ชี้ commit ไหน'),('new','git branch ชื่อ','สร้าง branch ใหม่ HEAD ยังอยู่ที่เดิม'),('switch','git switch ชื่อ','ย้าย HEAD ไป branch ที่มีอยู่แล้ว'),('checkout','git checkout ชื่อ','แบบเก่าของ `git switch ชื่อ`'),('switchc','git switch -c ชื่อ','สร้าง branch ใหม่ แล้วย้ายไปทันที'),('detach','git switch --detach รหัส','พา HEAD ไปดู commit เก่า'),('log','git log','ดูประวัติ เติม `--graph --all` ให้เห็นทุกเส้น')]),
  ('เปลี่ยนชื่อและลบ branch','LAB 2','#b04f0d',[('rename','git branch -m ชื่อใหม่','เปลี่ยนชื่อ branch ที่เราอยู่'),('delete','git branch -d ชื่อ','ลบ branch ที่ merge แล้ว'),('delete','git branch -D ชื่อ','ลบทันที แม้งานยังไม่ได้ merge')])],[
  ('Merge','LAB 3','#1d5c86',[('ff','git merge ชื่อ','รวมงานของ branch นั้นเข้า branch ที่เราอยู่'),('mc','git merge --no-edit ชื่อ','รวมโดยใช้ข้อความ commit ที่ Git ตั้งให้')]),
  ('Conflict','LAB 4','#c92a2a',[('conflict','git status','ดูว่าไฟล์ไหนชนกัน และต้องทำอะไรต่อ'),('abort','git merge --abort','ยกเลิก merge กลับไปก่อนเริ่มรวม'),('fix','git add → git commit','บอกว่าแก้ไฟล์แล้ว และปิดการ merge')]),
  ('GitHub และ Pull Request','LAB 5','#713f97',[('send','git remote add origin URL','ผูก repo ในเครื่องกับ repo บน GitHub'),('send','git push -u origin ชื่อ','ส่ง branch ขึ้น GitHub'),('back','git pull','รับ commit ใหม่จาก GitHub ลงเครื่อง'),('prune','git fetch --prune','ล้างชื่อ branch ที่ถูกลบบน GitHub แล้ว')])]],
  'ยังไม่ต้องจำ ใช้หน้านี้เป็นที่กลับมาค้นคำสั่ง แต่ละหัวข้อจะสอนทีละคำสั่งพร้อมผลรันจริง',q='มีคำสั่งไหนที่เคยใช้แล้วใน Week 02 บ้าง',a='`git branch`, `git log`, `git status`, `git add`, `git commit`, `git remote add`, `git push` และ `git pull` บทนี้ใช้ต่อกับหลาย branch')

_tp[0]=None
import lab12
import lab34
import lab5x
for k in ('ff','mc','conflict','abort','fix','send','back','prune'): TOPIC.setdefault(k,len(SL))
build('Week03_Git_Slides.html','Week 03 · Branch, Merge และ Pull Request ในงาน ML')
