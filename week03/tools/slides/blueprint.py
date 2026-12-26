"""Command blueprint: one source for the slides and the README."""
H=['คำสั่ง','ทำอะไร','ตัวอย่างใน wine-lab','ฝึกใน']
B=[
('แผนที่คำสั่ง 1 · ดู สร้าง และสลับ branch','เก้าคำสั่งนี้ใช้ทุกวัน จำแค่ว่าคำสั่งไหน**ย้าย HEAD**',[
 ['`git branch`','ดูรายชื่อ branch ในเครื่องทั้งหมด `*` คือ branch ที่เราอยู่ปัจจุบัน','`git branch`','LAB 1 ขั้น 4'],
 ['`git branch ชื่อ`','สร้าง branch ใหม่ โดยยังไม่ย้ายไป branch นั้น','`git branch add-scaling`','LAB 1 ขั้น 5'],
 ['`git branch -v`','ดูว่าแต่ละ branch ชี้ commit ไหน','`git branch -v`','LAB 1 ขั้น 5'],
 ['`git switch ชื่อ`','ย้าย HEAD ไป branch นั้น','`git switch add-scaling`','LAB 1 ขั้น 6'],
 ['`git checkout ชื่อ`','คำสั่งแบบเก่า มีผลเหมือน `git switch ชื่อ`','`git checkout main`','LAB 1 ขั้น 8'],
 ['`git switch -c ชื่อ`','สร้าง branch ใหม่ตามชื่อที่ตั้ง แล้วย้ายไป branch นั้น','`git switch -c experiment`','LAB 2 ขั้น 3'],
 ['`git log`','ดูประวัติแบบละเอียดของ branch ที่เราอยู่ปัจจุบัน','`git log`','ลองเพิ่มได้ทุก LAB'],
 ['`git log --oneline`','ย่อประวัติเหลือ commit ละ 1 บรรทัด','`git log --oneline`','LAB 1 ขั้น 3'],
 ['`git log --oneline --graph --all`','ดูประวัติของทุก branch เป็นกราฟ','`git log --oneline --graph --all`','LAB 2 ขั้น 8']]),
('แผนที่คำสั่ง 2 · เปลี่ยนชื่อและลบ branch','`-d` ตัวเล็กไม่ลบงานที่ยังไม่ได้ merge ส่วน `-D` ตัวใหญ่ลบทันที',[
 ['`git branch -m ใหม่`','เปลี่ยนชื่อ branch ที่เราอยู่ปัจจุบัน','`git branch -m k101`','LAB 2 ขั้น 5'],
 ['`git branch -m เก่า ใหม่`','เปลี่ยนชื่อ branch อื่น โดยไม่ต้องย้ายไป branch นั้น','`git branch -m k101 k101-bad`','LAB 2 ขั้น 7'],
 ['`git branch -d ชื่อ`','ลบ branch ที่ merge แล้ว ถ้ายังไม่ merge จะไม่ลบ','`git branch -d idea`','LAB 2 ขั้น 2'],
 ['`git branch -D ชื่อ`','ลบ branch นั้นทันที แม้ยังไม่ได้ merge','`git branch -D k101-bad`','LAB 2 ขั้น 9']]),
('แผนที่คำสั่ง 3 · รวมงานและแก้ conflict','ยืนที่ branch ปลายทางก่อนเสมอ แล้วค่อยสั่ง `git merge`',[
 ['`git merge ชื่อ`','รวม branch นั้นเข้า branch ที่เราอยู่ปัจจุบัน','`git merge add-scaling`','LAB 3 ขั้น 2'],
 ['`git merge --no-edit ชื่อ`','รวมโดยใช้ชื่อ commit ที่ Git ตั้งให้','`git merge --no-edit check-data`','LAB 3 ขั้น 6'],
 ['`git merge --abort`','ยกเลิก merge แล้วกลับไปสภาพก่อนสั่ง','`git merge --abort`','LAB 4 ขั้น 5'],
 ['`git add` แล้ว `git commit`','บอก Git ว่าแก้ conflict เสร็จแล้ว','`git add params.json`','LAB 4 ขั้น 6']]),
('แผนที่คำสั่ง 4 · ทำงานกับเพื่อนผ่าน GitHub','push ส่งขึ้น · pull รับลง · ระหว่างนั้นคือ Pull Request',[
 ['`git remote add origin URL`','ผูกโฟลเดอร์กับ repo บน GitHub','ใช้ URL ของ `wine-lab`','LAB 5 ขั้น 2'],
 ['`git push -u origin ชื่อ`','ส่ง branch ขึ้น GitHub','`git push -u origin add-report`','LAB 5 ขั้น 4'],
 ['`git pull`','รับงานใหม่แล้วรวมเข้าเครื่องเรา','`git pull`','LAB 5 ขั้น 8'],
 ['`git fetch --prune`','ล้างชื่อ `origin/...` ของ branch ที่ถูกลบบน GitHub แล้ว','`git fetch --prune`','LAB 5 ขั้น 9']]),
]
def md():
    o=[]
    for t,s,r in B: o+=[f'**{t.split(" · ")[1]}** · {s}','', '| '+' | '.join(H)+' |','|---|---|---|---|']+['| '+' | '.join(x)+' |' for x in r]+['']
    return '\n'.join(o)
